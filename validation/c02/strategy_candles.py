"""C01-policy-v1.0 conditional candle predicates; integer ticks, offline only."""
from dataclasses import dataclass
from validate import evaluate
from test_candle_primitives import displacement

@dataclass(frozen=True)
class Bar:
    contract: str
    tf: int
    end: int
    receipt: int
    o: int
    h: int
    l: int
    c: int
    completed: bool = True

def prefix(bars, cutoff, contract, tf):
    visible = [b for b in bars if b.receipt <= cutoff]
    if not visible or any(b.contract != contract or b.tf != tf or not b.completed or
        not 0 <= b.end <= b.receipt or not b.l <= min(b.o,b.c) <= max(b.o,b.c) <= b.h
        for b in visible):
        return None
    if any(b.end-a.end != tf or b.receipt<a.receipt for a,b in zip(visible,visible[1:])):
        return None
    return visible

def pivot(bars, i, n, direction):
    if n not in (2,5) or direction not in (-1,1) or i<n or i+n>=len(bars):
        return None
    vals=[b.h if direction==1 else b.l for b in bars]
    if not evaluate('pivot',dict(n=n,i=i,d=direction,values=vals,known=len(vals)-1)):
        return None
    return (vals[i],i+n)

def structure(bars, i, ref, direction, prior_direction=None):
    if ref is None or not 0<=i<len(bars) or ref[1]>=i:
        return None
    if not evaluate('break',dict(d=direction,close=bars[i].c,level=ref[0],known=ref[1],at=i,completed=True)):
        return 'NO_BREAK'
    if prior_direction not in (-1,1):
        return 'BREAK'
    return 'BOS' if direction==prior_direction else 'CHOCH_CANDIDATE'

def sweep(bars,i,ref,direction):
    if ref is None or not 0<=i<len(bars) or ref[1]>=i:
        return None
    b=bars[i]
    return evaluate('sweep',dict(d=direction,level=ref[0],extreme=b.l if direction==1 else b.h,close=b.c,known=ref[1],at=i))

def conditional(bars, *, cutoff, contract, tf, direction, family, level, structure_ref,
                prior_direction, htf_direction, htf_assessed, indices):
    """Supplied reference selection is not approved production selection.
    Reversal indices: sweep, MSS/displacement, FVG third, hold.
    Continuation indices: break, acceptance, broken-level hold, micro BOS.
    """
    result={'confirmed':False,'entry_eligible':False,'state':'WAIT'}
    b=prefix(bars,cutoff,contract,tf)
    if b is None or tf not in (1,5) or direction not in (-1,1) or htf_direction!=direction or htf_assessed is not True:
        return result
    if len(indices)!=4 or any(type(i) is not int or not 0<=i<len(b) for i in indices):
        return result
    a,m,z,h=indices
    if not a<m<z<h or level is None or structure_ref is None:
        return result
    raw=[(x.o,x.h,x.l,x.c) for x in b]
    if family=='reversal':
        if not sweep(b,a,level,direction) or structure(b,m,structure_ref,direction,prior_direction)!='CHOCH_CANDIDATE' or not displacement(raw,m,direction) or z!=m+1:
            return result
        first=b[m-1].h if direction==1 else b[m-1].l
        third=b[z].l if direction==1 else b[z].h
        if direction*(third-first)<1 or h-z>20:
            return result
        lo,hi=sorted((first,third))
        # Actual intersection, positive penetration, strict close beyond far edge.
        def touches(x): return min(x.h,hi)>max(x.l,lo)
        def full(x): return x.l<=lo if direction==1 else x.h>=hi
        if any(full(x) or direction*(x.c-first)<0 for x in b[z+1:h]):
            return result
        result['confirmed']=touches(b[h]) and direction*(b[h].c-first)>0
        if any(direction*(x.c-first)<0 for x in b[h+1:]):
            result['confirmed']=False
            result['state']='INVALIDATED'
    elif family=='continuation':
        if structure(b,a,level,direction,prior_direction)!='BOS' or not displacement(raw,a,direction):
            return result
        price=level[0]
        if direction*(b[m].c-price)<=0 or not b[z].l<=price<=b[z].h or direction*(b[z].c-price)<=0:
            return result
        # Micro pivot supplied by index, independently confirmed 2L/2R.
        micro=pivot(b,structure_ref[0],2,direction)
        if micro is None or structure_ref[0]<=a or micro[1]>=h:
            return result
        result['confirmed']=structure(b,h,micro,direction,direction)=='BOS'
    return result
