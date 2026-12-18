import unittest
from test_strategy_candles import bars
from policy_boundaries import gap,retest,location,risk,stop_touch,eligibility

class Boundaries(unittest.TestCase):
    def test_gap_and_retest(self):
        for d in (1,-1):
            rows=[(100,104,99,103),(103,112,102,111),(111,115,110,114)]
            rows += [(114,116,111,115)]*19+[(115,116,104,110),(110,115,105,112)]
            b=bars(rows,d)
            self.assertIsNone(gap(b,2,'MNQH27',1,1,d,True))
            z=gap(b,3,'MNQH27',1,1,d,True)
            self.assertEqual(z,(104*d,110*d,2,True))
            self.assertIsNone(retest(b,23,'MNQH27',1,z,d,2))
            self.assertEqual(retest(b,23,'MNQH27',1,z,d,22),'HOLD')
            self.assertEqual(retest(b,24,'MNQH27',1,z,d,23),'NOT_FRESH')
            self.assertIsNone(retest(b,23,'MNQH27',1,gap(b,3,'MNQH27',1,1,d),d,22))
            for low,close,expected in [(110,112,'NO_HOLD'),(104,104,'NO_HOLD'),(103,103,'INVALIDATED'),(103,110,'HOLD')]:
                x=bars(rows[:3]+[(112,116,low,close)],d)
                self.assertEqual(retest(x,4,'MNQH27',1,z,d,3),expected)
    def test_location_risk_stop(self):
        for d in (1,-1):
            transform=lambda x: sorted(v*d for v in x)
            for zone,expected in [((101,109),True),((101,110),False),((109,111),False),((99,105),False)]:
                self.assertEqual(location(transform(zone),transform((100,120)),d),expected)
            self.assertIsNone(location(None,(100,120),d))
            for ticks,expected in [(0,False),(1,True),(100,True),(101,False)]:
                self.assertEqual(risk(200*d,(200-ticks)*d,d),expected)
            self.assertIsNone(risk(200*d,None,d))
            b=bars([(110,115,100,112)],d)[0]
            self.assertTrue(stop_touch(b,100*d,d))
            self.assertFalse(stop_touch(b,99*d,d))
        self.assertFalse(eligibility())
if __name__=='__main__': unittest.main(verbosity=2)
