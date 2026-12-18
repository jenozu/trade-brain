import unittest
from dataclasses import replace
from strategy_candles import Bar,prefix,pivot,structure,sweep,conditional

def bars(rows,d=1):
    return [Bar('MNQH27',1,i+1,i+1,o*d,h if d==1 else -l,l if d==1 else -h,c*d) for i,(o,h,l,c) in enumerate(rows)]

class StrategyCandles(unittest.TestCase):
    def test_structure_and_sweep(self):
        for d in (1,-1):
            b=bars([(100,102,98,100),(100,104,98,101),(101,108,99,102),(102,104,99,102),(102,105,99,103),(103,110,98,109),(109,112,108,110),(110,112,99,110)],d)
            self.assertIsNone(pivot(b[:4],2,2,d))
            ref=pivot(b,2,2,d)
            self.assertEqual(ref,(108*d,4))
            self.assertEqual(structure(b,5,ref,d,d),'NO_BREAK')
            self.assertEqual(structure(b,6,ref,d,d),'BOS')
            self.assertEqual(structure(b,6,ref,d,-d),'CHOCH_CANDIDATE')
            self.assertEqual(structure(b,6,ref,d),'BREAK')
            self.assertTrue(sweep(b,7,(100*d,4),d))
            self.assertIsNone(sweep(b,7,(100*d,7),d))
    def test_reversal(self):
        rows=[(100,104,99,102)]*20+[(102,104,96,102),(102,116,101,116),(116,118,110,117),(117,118,108,115)]
        for d in (1,-1):
            b=bars(rows,d)
            kw=dict(cutoff=24,contract='MNQH27',tf=1,direction=d,family='reversal',level=(99*d,10),structure_ref=(104*d,10),prior_direction=-d,htf_direction=d,htf_assessed=True,indices=(20,21,22,23))
            good=conditional(b,**kw)
            self.assertTrue(good['confirmed'])
            self.assertFalse(good['entry_eligible'])
            self.assertEqual(conditional(b+[replace(b[-1],end=25,receipt=25)],**kw),good)
            invalid=replace(b[-1],end=25,receipt=25,o=105*d,c=103*d,h=106 if d==1 else -102,l=102 if d==1 else -106)
            self.assertEqual(conditional(b+[invalid],**{**kw,'cutoff':25})['state'],'INVALIDATED')
            for change in (dict(cutoff=23),dict(htf_direction=-d),dict(htf_assessed=False),dict(level=None),dict(prior_direction=d),dict(indices=(20,21,22,22))):
                self.assertFalse(conditional(b,**{**kw,**change})['confirmed'])
            for change in (dict(completed=False),dict(contract='MNQM27'),dict(receipt=25)):
                self.assertFalse(conditional(b[:-1]+[replace(b[-1],**change)],**kw)['confirmed'])
    def test_continuation(self):
        rows=[(100,104,99,102)]*20+[(102,116,101,116),(116,118,112,117),(117,120,111,118),(118,119,109,115),(115,118,104,110),(110,124,109,123)]
        for d in (1,-1):
            b=bars(rows,d)
            kw=dict(cutoff=26,contract='MNQH27',tf=1,direction=d,family='continuation',level=(104*d,10),structure_ref=(22,0),prior_direction=d,htf_direction=d,htf_assessed=True,indices=(20,21,24,25))
            self.assertTrue(conditional(b,**kw)['confirmed'])
            for change in (dict(indices=(20,20,24,25)),dict(indices=(20,21,23,25)),dict(cutoff=25),dict(structure_ref=(24,0)),dict(htf_direction=None)):
                self.assertFalse(conditional(b,**{**kw,**change})['confirmed'])
    def test_prefix(self):
        b=bars([(100,104,99,102)]*4)
        self.assertEqual(prefix(b,3,'MNQH27',1),b[:3])
        self.assertIsNone(prefix(b[:1]+b[2:],4,'MNQH27',1))
        self.assertIsNone(prefix(b[::-1],4,'MNQH27',1))
if __name__=='__main__': unittest.main(verbosity=2)
