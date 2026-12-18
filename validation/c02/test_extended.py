"""C02 independent offline boundary, mirror, causal & security regression checks.

This is an additive local test layer for the recovered v1.0.0 validator.
It DOES NOT authorize entry eligibility, live trading, or policy defaults.
"""
import hashlib
import json
import unittest
from pathlib import Path

from validate import evaluate

HERE = Path(__file__).resolve().parent
REGISTER = HERE / 'C01-source-snapshot.md'


def row(op, inp, expected):
    return (op, inp, expected)


CASES = [
    # All price differences in these primitive inputs use quarter-tick scaled units.
    row('break', {'d': 1, 'close': 5, 'level': 4, 'known': 2, 'at': 2, 'completed': True}, False),
    row('break', {'d': 1, 'close': 5.00001, 'level': 4, 'known': 2, 'at': 2, 'completed': True}, True),
    row('break', {'d': -1, 'close': 3, 'level': 4, 'known': 2, 'at': 2, 'completed': True}, False),
    row('break', {'d': -1, 'close': 2.99999, 'level': 4, 'known': 2, 'at': 2, 'completed': True}, True),
    row('break', {'d': 1, 'close': 9, 'level': 4, 'known': 3, 'at': 2, 'completed': True}, False),
    row('break', {'d': -1, 'close': -9, 'level': 4, 'known': 2, 'at': 2, 'completed': False}, False),
    row('sweep', {'d': 1, 'level': 4, 'extreme': 3, 'close': 4, 'known': 1, 'at': 2}, False),
    row('sweep', {'d': 1, 'level': 4, 'extreme': 3, 'close': 4.01, 'known': 1, 'at': 2}, True),
    row('sweep', {'d': -1, 'level': 4, 'extreme': 5, 'close': 4, 'known': 1, 'at': 2}, False),
    row('sweep', {'d': -1, 'level': 4, 'extreme': 5, 'close': 3.99, 'known': 1, 'at': 2}, True),
    row('sweep', {'d': 1, 'level': 4, 'extreme': 0, 'close': 5, 'known': 3, 'at': 2}, False),
    row('fvg', {'d': 1, 'third': 4, 'first': 3, 'linked': True, 'completed': True, 'known': 3, 'at': 3}, True),
    row('fvg', {'d': -1, 'third': 2, 'first': 3, 'linked': True, 'completed': True, 'known': 3, 'at': 3}, True),
    row('fvg', {'d': 1, 'third': 4, 'first': 3, 'linked': False, 'completed': True, 'known': 3, 'at': 3}, False),
    row('fvg', {'d': 1, 'third': 4, 'first': 3, 'linked': True, 'completed': False, 'known': 3, 'at': 3}, False),
    row('fvg', {'d': -1, 'third': 2, 'first': 3, 'linked': True, 'completed': True, 'known': 4, 'at': 3}, False),
    row('retest', {'d': 1, 'age': 1, 'penetration': 0, 'close': 1, 'far': 0, 'previous_full': False}, False),
    row('retest', {'d': -1, 'age': 20, 'penetration': 1, 'close': -1, 'far': 0, 'previous_full': False}, True),
    row('retest', {'d': 1, 'age': 20, 'penetration': 1, 'close': 1, 'far': 0, 'previous_full': True}, False),
    row('retest', {'d': -1, 'age': 20, 'penetration': 1, 'close': 0, 'far': 0, 'previous_full': False}, False),
    row('risk', {'d': 1, 'edge': 100, 'stop': 0}, True),
    row('risk', {'d': 1, 'edge': 100.0001, 'stop': 0}, False),
    row('risk', {'d': -1, 'edge': -100, 'stop': 0}, True),
    row('risk', {'d': -1, 'edge': -100.0001, 'stop': 0}, False),
    row('risk', {'d': 1, 'edge': 0, 'stop': 0}, False),
    row('risk', {'d': -1, 'edge': 0, 'stop': 0}, False),
    row('room', {'d': 1, 'edge': 80, 'stop': 0, 'obstacle': 132}, '13/20'),
    row('room', {'d': -1, 'edge': -80, 'stop': 0, 'obstacle': -132}, '13/20'),
    row('room', {'d': 1, 'edge': 1, 'stop': 1, 'obstacle': 100}, None),
    row('room', {'d': -1, 'edge': -1, 'stop': -1, 'obstacle': -100}, None),
    row('snr', {'delta': 5, 'atr': 4, 'completed': True}, 0),
    row('snr', {'delta': -5, 'atr': 4, 'completed': True}, 0),
    row('snr', {'delta': 5.00001, 'atr': 4, 'completed': True}, 1),
    row('snr', {'delta': -5.00001, 'atr': 4, 'completed': True}, -1),
    row('snr', {'delta': 99, 'atr': 0, 'completed': True}, None),
    row('snr', {'delta': 99, 'atr': 4, 'completed': False}, None),
    row('alignment', {'values': [-1, -1, -1]}, 'aligned'),
    row('alignment', {'values': [0, 0, 0]}, 'neutral'),
    row('alignment', {'values': [-1, 1, -1]}, 'mixed'),
    row('alignment', {'values': [1, None, 1]}, None),
    row('eq', {'d': 1, 'range': [0, 10], 'zone': [0, 4.99]}, True),
    row('eq', {'d': 1, 'range': [0, 10], 'zone': [0, 5]}, False),
    row('eq', {'d': -1, 'range': [0, 10], 'zone': [5, 10]}, False),
    row('eq', {'d': -1, 'range': [0, 10], 'zone': [5.01, 10]}, True),
    row('eq', {'d': 1, 'range': [0, 10], 'zone': [-1, 4]}, False),
    row('eq', {'d': -1, 'range': [0, 10], 'zone': [6, 11]}, False),
    row('sequence', {'family': 'reversal', 'times': [1, 2, 2, 3], 'linked': True, 'asof': 3}, True),
    row('sequence', {'family': 'reversal', 'times': [1, 2, 2, 3], 'linked': True, 'asof': 2}, False),
    row('sequence', {'family': 'reversal', 'times': [1, 2, 2, 3], 'linked': False, 'asof': 3}, False),
    row('sequence', {'family': 'continuation', 'times': [1, 2, 3, 3], 'linked': True, 'asof': 4}, False),
    row('sequence', {'family': 'continuation', 'times': [1, 2, 3, 4], 'linked': True, 'asof': 4}, True),
    row('sequence', {'family': 'continuation', 'times': [1, 2, 3, 4], 'linked': True, 'asof': 3}, False),
    row('window', {'ts': '2026-01-15T14:29:59+00:00'}, False),
    row('window', {'ts': '2026-01-15T14:30:00+00:00'}, True),
    row('window', {'ts': '2026-01-15T15:29:59+00:00'}, True),
    row('window', {'ts': '2026-01-15T15:30:00+00:00'}, False),
    row('window', {'ts': '2026-07-15T13:29:59+00:00'}, False),
    row('window', {'ts': '2026-07-15T13:30:00+00:00'}, True),
    row('window', {'ts': '2026-07-15T14:29:59+00:00'}, True),
    row('window', {'ts': '2026-07-15T14:30:00+00:00'}, False),
    row('stop', {'d': 1, 'extreme': 10, 'stop': 10}, True),
    row('stop', {'d': -1, 'extreme': 10, 'stop': 10}, True),
    row('ambiguous', {'stop': True, 'target': True}, None),
    row('ambiguous', {'stop': True, 'target': False}, 'stop'),
    row('ambiguous', {'stop': False, 'target': True}, 'target'),
    row('ambiguous', {'stop': False, 'target': False}, 'none'),
    row('ordering', {'submit': 1, 'receipt': 5, 'observation': 4}, False),
    row('ordering', {'submit': 4, 'receipt': 2, 'observation': 4}, False),
    row('ordering', {'submit': 1, 'receipt': 2, 'observation': 4}, True),
    row('excursion', {'d': 1, 'entry': 20, 'favorable': 19, 'adverse': 21}, [0, 0]),
    row('excursion', {'d': -1, 'entry': 20, 'favorable': 21, 'adverse': 19}, [0, 0]),
    row('ready', {}, False),
    row('transport', {}, False),
]


class C02ExtendedOfflineTests(unittest.TestCase):
    def test_existing_source_fingerprint_and_coverage(self):
        rules = json.loads((HERE / 'rules.v1.json').read_text())
        self.assertEqual(hashlib.sha256(REGISTER.read_bytes()).hexdigest(), rules['source_sha256'])
        self.assertEqual(len(rules['rules']), 29)
        self.assertEqual({f'D{i:02d}' for i in range(1, 30)}, {r['decision'] for r in rules['rules']})
        self.assertEqual(sum(r['authority'] == 'explicit' for r in rules['rules']), 16)
        self.assertEqual(sum(r['authority'] == 'standing' for r in rules['rules']), 13)
        self.assertEqual(sum(r['status'] == 'partial primitive coverage' for r in rules['rules']), 16)
        self.assertEqual(sum(r['status'] == 'specification only' for r in rules['rules']), 13)
        self.assertTrue(all(r['entry_activation'] is False for r in rules['rules']))

    def test_independent_synthetic_cases(self):
        for index, (op, inputs, expected) in enumerate(CASES, 1):
            with self.subTest(case=index, operation=op):
                self.assertEqual(evaluate(op, inputs), expected)

    def test_future_suffix_invariance_for_confirmed_pivots(self):
        # Appending later, unconfirmed candles must not alter a confirmed 2L/2R observation.
        for direction in (-1, 1):
            for suffix in ([], [1000], [1000, -1000], [-1000, 1000, 12345]):
                base = [0, direction * 1, direction * 3, direction * 1, 0]
                args = {'d': direction, 'n': 2, 'i': 2, 'values': base + suffix, 'known': 4}
                with self.subTest(direction=direction, suffix=suffix):
                    self.assertTrue(evaluate('pivot', args))
                    self.assertFalse(evaluate('pivot', {**args, 'known': 3}))

    def test_deferred_and_spec_only_not_entry_active(self):
        policies = json.loads((HERE / 'rules.v1.json').read_text())['rules']
        for policy in policies:
            with self.subTest(policy=policy['decision']):
                self.assertFalse(policy['entry_activation'])
        self.assertFalse(evaluate('ready', {}))
        self.assertFalse(evaluate('transport', {}))


if __name__ == '__main__':
    unittest.main(verbosity=2)
