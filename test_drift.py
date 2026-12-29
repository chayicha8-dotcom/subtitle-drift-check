import unittest
from subtitle_drift_check import analyze


class TestDrift(unittest.TestCase):
    def test_delay(self):
        self.assertEqual(analyze([(1, 401), (2, 402), (3, 403)]), (-400, [0, 0, 0]))

    def test_stretch(self):
        shift, errors = analyze([(1120, 1131.2), (49560, 50055.6), (89620, 90516.2)])
        self.assertAlmostEqual(shift, -495.6)
        self.assertAlmostEqual(errors[0], -484.4)
        self.assertAlmostEqual(errors[-1], 400.6)

    def test_invalid(self):
        for rows in [[], [(0, 1), (0, 2), (3, 4)], [(0, 1), (1, 2), (3, float("nan"))]]:
            with self.assertRaises(ValueError):
                analyze(rows)
