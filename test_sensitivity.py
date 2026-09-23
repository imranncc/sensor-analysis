from fractions import Fraction
from unittest import TestCase
from sensitivity import Reading, slope


class Sensitivity(TestCase):
    def test_mixed_units_and_nonzero_origin(self):
        a = Reading(2, 1, "mV")
        self.assertEqual(slope(a, Reading(5, 6000, "uV")), Fraction(5, 3))
        self.assertEqual(slope(a, Reading(5, 6, "mV")), Fraction(5, 3))

    def test_signed_and_zero(self):
        a = Reading(0, 2, "mV")
        self.assertEqual(slope(a, Reading(2, 0, "uV")), -1)
        self.assertEqual(slope(a, Reading(2, 2000, "uV")), 0)

    def test_force_order(self):
        for end in (1, 2):
            with self.assertRaises(ValueError):
                slope(Reading(2, 0, "mV"), Reading(end, 4, "mV"))

    def test_invalid_dimensions(self):
        with self.assertRaises(ValueError):
            Reading(0, 1, "V")
        for value in (False, 0.5, float("nan")):
            with self.assertRaises(TypeError):
                Reading(0, value, "uV")
            with self.assertRaises(TypeError):
                Reading(value, 0, "uV")
