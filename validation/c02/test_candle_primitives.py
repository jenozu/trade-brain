"""Offline candle-derived checks of approved primitives, not entry detection."""
from fractions import Fraction
from statistics import median
import unittest
from validate import evaluate


def mirror(bar):
    o,h,l,c = bar
    return -o,-l,-h,-c


def displacement(bars, at, direction):
    # Contiguous synthetic completed bars only; caller supplies the as-of index.
    prefix = bars[:at+1]
    if len(prefix) < 21:
        return None
    tr = [max(h-l, abs(h-prefix[i-1][3]), abs(l-prefix[i-1][3]))
          for i, (o,h,l,c) in enumerate(prefix) if i]
    atr = sum(map(Fraction,tr[:14])) / 14
    for value in tr[14:]:
        atr = (13*atr+value)/14
    prior = median([abs(c-o) for o,h,l,c in prefix[-21:-1]])
    o,h,l,c = prefix[-1]
    return evaluate('displacement', dict(d=direction, open=o, high=h, low=l,
                    close=c, atr=atr, median=prior))


class CandlePrimitives(unittest.TestCase):
    def test_displacement_causal_mirrors(self):
        baseline = [(100,104,99,102)]*20
        for direction in (1,-1):
            for candidate, expected in [((102,114,101,114),True),
                                        ((102,114,101,104),False),
                                        ((102,114,101,102),False)]:
                bars = baseline+[candidate]
                if direction == -1:
                    bars = list(map(mirror,bars))
                with self.subTest(direction=direction,candidate=candidate):
                    self.assertEqual(displacement(bars,20,direction),expected)
                    self.assertEqual(displacement(bars+[(0,1000,-1000,0)],20,direction),expected)
                    self.assertIsNone(displacement(bars,19,direction))

    def test_fvg_completed_third_candle(self):
        for direction in (1,-1):
            for third_low, expected in [(105,True),(104,False),(103,False)]:
                bars = [(100,104,99,103),(103,112,102,111),(third_low,115,third_low,114)]
                if direction == -1:
                    bars = list(map(mirror,bars))
                first = bars[0][1 if direction==1 else 2]
                third = bars[2][2 if direction==1 else 1]
                args = dict(d=direction,first=first,third=third,linked=True,completed=True,known=2,at=2)
                with self.subTest(direction=direction,third_low=third_low):
                    self.assertEqual(evaluate('fvg',args),expected)
                    for change in ({'completed':False},{'linked':False},{'at':1}):
                        self.assertFalse(evaluate('fvg',{**args,**change}))


if __name__ == '__main__':
    unittest.main(verbosity=2)
