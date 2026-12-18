"""Independent C01-policy-v1.0 predicates, not an entry engine."""
from strategy_candles import prefix
from validate import evaluate

def gap(bars, cutoff, contract, tf, middle, direction, linked=False):
    b=prefix(bars,cutoff,contract,tf)
    if b is None or direction not in (-1,1) or not 1<=middle<len(b)-1:
        return None
    first=b[middle-1].h if direction==1 else b[middle-1].l
    third=b[middle+1].l if direction==1 else b[middle+1].h
    if direction*(third-first)<1:
        return None
    return (first,third,middle+1,linked is True)

def retest(bars, cutoff, contract, tf, zone, direction, index):
    b=prefix(bars,cutoff,contract,tf)
    if b is None or zone is None or direction not in (-1,1):
        return None
    far,near,created,linked=zone
    if not linked or not 0<=created<index<len(b) or direction*(near-far)<1:
        return None
    lo,hi=sorted((far,near))
    def full(x): return x.l<=lo if direction==1 else x.h>=hi
    def invalid(x): return direction*(x.c-far)<0
    if any(invalid(x) for x in b[created+1:index+1]):
        return 'INVALIDATED'
    if index-created>20 or any(full(x) for x in b[created+1:index]):
        return 'NOT_FRESH'
    x=b[index]
    return 'HOLD' if min(x.h,hi)>max(x.l,lo) and direction*(x.c-far)>0 else 'NO_HOLD'

def location(zone, named_range, direction):
    if zone is None or named_range is None or direction not in (-1,1):
        return None
    return evaluate('eq',dict(zone=zone,range=named_range,d=direction))

def risk(edge, stop, direction):
    if edge is None or stop is None or direction not in (-1,1):
        return None
    return evaluate('risk',dict(edge=edge,stop=stop,d=direction))

def stop_touch(bar, stop, direction):
    if stop is None or not bar.completed or direction not in (-1,1):
        return None
    return evaluate('stop',dict(extreme=bar.l if direction==1 else bar.h,stop=stop,d=direction))

def eligibility():
    return False
