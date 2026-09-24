from fractions import Fraction as F
from unittest import TestCase
from pairs import Channel, example
from scenarios import substitute, Change


class Scenarios(TestCase):
    def test_crossing_and_unchanged_pairs(self):
        cs, f, g = example()
        original = f.copy()
        delta = substitute(reversed(cs), f, g, {"fine0": 240})
        self.assertEqual(f, original)
        self.assertEqual(len(delta), 6)
        self.assertEqual(delta["rig0", "fine0"], Change(F(1, 10), 2))
        self.assertEqual([k for k, v in delta.items() if v.crossed], [("rig0", "fine0")])

    def test_shared_setting_and_equality(self):
        cs = [Channel(k, "s", "f", floor, 1) for k, floor in (("a", 10), ("b", 5))]
        delta = substitute(cs, {"s": 20}, 1, {"s": 10})
        self.assertTrue(delta["a", "s"].crossed)
        self.assertEqual(delta["b", "s"], Change(4, 2))
        self.assertFalse(delta["b", "s"].crossed)

    def test_no_silent_noops(self):
        for patch in ({}, {"spare": 2}, {"x": 3}, {"fine0": 12}, {"fine0": 0}):
            with self.assertRaises(ValueError):
                substitute(*example(), patch)
