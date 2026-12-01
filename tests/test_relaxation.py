import math
import unittest
from projects.pilot.relaxation import longitudinal_recovery

class TestLongitudinalRecovery(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(longitudinal_recovery(0, 1000), 0)
    def test_one_t1(self):
        self.assertAlmostEqual(longitudinal_recovery(1000, 1000), 1-math.exp(-1), places=12)
    def test_monotonic_and_bounded(self):
        values = [longitudinal_recovery(t, 1000) for t in (0, 10, 100, 1000, 10000)]
        self.assertTrue(all(0 <= v <= 1 for v in values))
        self.assertTrue(all(a < b for a,b in zip(values, values[1:])))
    def test_long_time(self):
        self.assertAlmostEqual(longitudinal_recovery(100000, 1000), 1, places=12)
    def test_small_time(self):
        self.assertAlmostEqual(longitudinal_recovery(1e-10, 1000)/1e-13, 1, places=10)
    def test_invalid(self):
        for t, t1 in [(-1,1000),(0,0),(1,-1),(math.nan,1),(1,math.inf),(math.inf,1),(1,math.nan),(True,1),(1,False),("1",1),(1,None)]:
            with self.subTest(t=t,t1=t1):
                with self.assertRaises(ValueError):
                    longitudinal_recovery(t,t1)

if __name__ == "__main__":
    unittest.main()
