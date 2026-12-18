"""Offline evidence envelope; never grants entry eligibility."""
from dataclasses import dataclass
from hashlib import sha256
import json

@dataclass(frozen=True)
class Event:
    contract: str
    session: str
    direction: int
    kind: str
    source: str
    close: int
    receipt: int
    completed: bool
    revision: int = 0

def identity(contract, session, direction, family, source):
    if not all(isinstance(x,str) and x.strip() for x in (contract,session,source)) or type(direction) is not int or direction not in (-1,1) or family not in ('reversal','continuation'):
        raise ValueError('invalid scenario identity')
    return sha256(json.dumps([contract,session,direction,family,source],separators=(',',':')).encode()).hexdigest()

def inspect(events, *, contract, session, direction, family, source, cutoff):
    """Check supplied event chain only; does not detect or qualify structure."""
    sid = identity(contract,session,direction,family,source)
    expected = ('sweep','mss','zone','hold') if family=='reversal' else ('break','accept','hold','micro_bos')
    visible = [e for e in events if e.receipt <= cutoff]
    valid = len(visible)==4 and tuple(e.kind for e in visible)==expected
    valid = valid and all(e.contract==contract and e.session==session and e.direction==direction and e.source==source and e.completed is True and 0<=e.close<=e.receipt<=cutoff and e.revision==0 for e in visible)
    valid = valid and all(a.close<b.close and a.receipt<=b.receipt for a,b in zip(visible,visible[1:]))
    return {'scenario_id':sid,'chain_observed':bool(valid),'entry_eligible':False,'state':'WAIT'}
