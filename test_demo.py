from fractions import Fraction as F
from unittest import TestCase
from demo import display, report


class Report(TestCase):
    def test_matched_example(self):
        self.assertEqual(report(), "Synthetic sensitivity = 5/3 mV/N\n"
                         "Shared zero  [1.64, 1.70] mV/N\n"
                         "Separate zeroes  [1.44, 1.90] mV/N")

    def test_negative_and_exact_grid(self):
        self.assertEqual(display((F(-1, 300), F(1, 100))), "[-0.01, 0.01]")
        self.assertEqual(display((F(-5, 3), F(-1, 3))), "[-1.67, -0.33]")

    def test_reversed(self):
        with self.assertRaises(ValueError):
            display((1, 0))
