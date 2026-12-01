"""Ergänzende Tests zu PILOT-001 (ergänzen, ersetzen aber nicht test_relaxation.py)."""

import math
import unittest
from decimal import Decimal
from fractions import Fraction

from projects.pilot.relaxation import longitudinal_recovery


class TestKnownValues(unittest.TestCase):
    def test_one_t1_reference_value(self):
        self.assertAlmostEqual(longitudinal_recovery(1000, 1000), 0.6321205588, places=9)

    def test_ln2_t1_gives_one_half(self):
        self.assertAlmostEqual(longitudinal_recovery(math.log(2) * 800.0, 800.0), 0.5, places=12)

    def test_depends_only_on_ratio(self):
        self.assertAlmostEqual(
            longitudinal_recovery(300, 900), longitudinal_recovery(0.3, 0.9), places=12
        )

    def test_int_and_float_inputs_agree(self):
        self.assertEqual(longitudinal_recovery(500, 1000), longitudinal_recovery(500.0, 1000.0))


class TestNumericalBehaviour(unittest.TestCase):
    def test_zero_is_positive_zero_float(self):
        for t in (0, 0.0, -0.0):
            with self.subTest(t=t):
                result = longitudinal_recovery(t, 1000)
                self.assertIsInstance(result, float)
                self.assertEqual(math.copysign(1.0, result), 1.0)

    def test_tiny_time_is_not_flushed_to_zero(self):
        result = longitudinal_recovery(1e-300, 1.0)
        self.assertGreater(result, 0.0)
        self.assertAlmostEqual(result / 1e-300, 1.0, places=12)

    def test_very_long_time_is_exactly_one_and_never_above(self):
        for t in (1e5, 1e10, 1e300, 1.7976931348623157e308):
            with self.subTest(t=t):
                self.assertEqual(longitudinal_recovery(t, 1000), 1.0)

    def test_extreme_ratio_does_not_raise(self):
        self.assertEqual(longitudinal_recovery(1.0, 5e-324), 1.0)
        self.assertEqual(longitudinal_recovery(1e308, 1e-300), 1.0)

    def test_huge_t1_gives_tiny_positive_value(self):
        result = longitudinal_recovery(1.0, 1e300)
        self.assertGreaterEqual(result, 0.0)
        self.assertLess(result, 1e-290)

    def test_values_always_within_unit_interval(self):
        for t1 in (1e-3, 1.0, 1000.0, 1e6):
            for t in (0, 1e-9, 1e-3, 1.0, 100.0, 1e4, 1e9):
                with self.subTest(t=t, t1=t1):
                    self.assertTrue(0.0 <= longitudinal_recovery(t, t1) <= 1.0)


class TestInputContract(unittest.TestCase):
    def test_non_numeric_types_raise_value_error(self):
        bad = [None, "1", b"1", [1], (1,), {"t": 1}, 1 + 0j, Decimal("1"), Fraction(1, 2), object()]
        for value in bad:
            with self.subTest(value=repr(value)):
                with self.assertRaises(ValueError):
                    longitudinal_recovery(value, 1000)
                with self.assertRaises(ValueError):
                    longitudinal_recovery(1, value)

    def test_negative_infinity_and_zero_t1_raise(self):
        for t, t1 in [(-math.inf, 1), (1, -math.inf), (1, 0.0), (1, -0.0), (-1e-300, 1)]:
            with self.subTest(t=t, t1=t1):
                with self.assertRaises(ValueError):
                    longitudinal_recovery(t, t1)

    def test_integers_not_representable_as_float_raise_value_error(self):
        with self.assertRaises(ValueError):
            longitudinal_recovery(10**400, 1000)
        with self.assertRaises(ValueError):
            longitudinal_recovery(1000, 10**400)

    def test_both_arguments_invalid(self):
        with self.assertRaises(ValueError):
            longitudinal_recovery(math.nan, -1)


if __name__ == "__main__":
    unittest.main()
