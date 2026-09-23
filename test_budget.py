from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from budget import bounds
from sensitivity import Reading


class Budget(TestCase):
    low = Reading(2, 1, "mV")
    high = Reading(5, 6000, "uV")

    def test_shared_zero(self):
        limits = bounds(self.low, self.high, {"z": 300}, {"z": 300})
        self.assertEqual(limits, (F(5, 3), F(5, 3)))

    def test_separate_zeroes(self):
        limits = bounds(self.low, self.high, {"a": 300}, {"b": 300})
        self.assertEqual(limits, (F(22, 15), F(28, 15)))

    def test_signed_sources_against_all_corners(self):
        limits = bounds(self.low, self.high, {"z": 300, "a": 70},
                        {"z": -100, "b": 20})
        values = [F((6000 - 100*z + 20*b) - (1000 + 300*z + 70*a), 3000)
                  for z, a, b in product((-1, 1), repeat=3)]
        self.assertEqual(limits, (min(values), max(values)))

    def test_invalid_terms(self):
        for name in ("", " z", 1):
            with self.assertRaises(ValueError):
                bounds(self.low, self.high, {}, {name: 5})
        with self.assertRaises(TypeError):
            bounds(self.low, self.high, {"a": True}, {})
