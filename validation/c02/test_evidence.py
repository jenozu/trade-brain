import unittest
from dataclasses import replace
from evidence import Event, inspect, identity

class EvidenceTests(unittest.TestCase):
    def test_mirrored_chains(self):
        for family,kinds in [('reversal',('sweep','mss','zone','hold')),('continuation',('break','accept','hold','micro_bos'))]:
            for direction in (-1,1):
                kw=dict(contract='MNQH27',session='synthetic-session',direction=direction,family=family,source='fixture-origin',cutoff=50)
                events=[Event(kw['contract'],kw['session'],direction,k,kw['source'],10+i*10,11+i*10,True) for i,k in enumerate(kinds)]
                good=inspect(events,**kw)
                self.assertTrue(good['chain_observed'])
                self.assertFalse(good['entry_eligible'])
                self.assertEqual(good['state'],'WAIT')
                self.assertEqual(inspect(events+[replace(events[-1],close=60,receipt=61)],**kw),good)
                for change in [dict(contract='MNQM27'),dict(session='other'),dict(direction=-direction),dict(source='unrelated'),dict(completed=False),dict(receipt=51),dict(close=45),dict(revision=1),dict(kind='unrelated')]:
                    with self.subTest(family=family,direction=direction,change=change):
                        bad=inspect(events[:2]+[replace(events[2],**change)]+events[3:],**kw)
                        self.assertFalse(bad['chain_observed'])
                        self.assertFalse(bad['entry_eligible'])
                for bad in (events[:-1],events+[events[-1]],events[::-1],events[:2]+[replace(events[2],close=events[1].close)]+events[3:]):
                    self.assertFalse(inspect(bad,**kw)['chain_observed'])
    def test_identity(self):
        args=('MNQH27','session',1,'reversal','source')
        self.assertEqual(identity(*args),identity(*args))
        for i,v in enumerate(('MNQM27','other',-1,'continuation','other')):
            a=list(args);a[i]=v
            self.assertNotEqual(identity(*a),identity(*args))
        for d in (0,True,None):
            with self.assertRaises(ValueError): identity('MNQH27','session',d,'reversal','source')
if __name__=='__main__': unittest.main(verbosity=2)
