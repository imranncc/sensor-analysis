from unittest import TestCase
from fractions import Fraction as F
from pairs import Channel, evaluate, example


class Pairs(TestCase):
    def test_counts_and_reasons(self):
        rows = evaluate(*example())
        self.assertEqual(len(rows), 8)
        self.assertEqual(len({k[0] for k in rows}), 4)
        self.assertEqual(rows["rig0", "spare"].reason, "missing force")
        with self.assertRaisesRegex(ValueError, "unknown divider"):
            _ = rows["rig3", "fine1"].ratio

    def test_divide_once(self):
        row = evaluate(*example())["rig0", "fine0"]
        self.assertEqual(row.signal_uv, 10)
        self.assertEqual(row.ratio, F(1, 10))
        self.assertAlmostEqual(row.decades, -1, delta=1e-12)

    def test_repeated_device_distinct_settings(self):
        cs, f, g = example()
        self.assertEqual(len(evaluate([cs[0], cs[3]], f, g)), 2)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            evaluate([cs[0], cs[0]], f, g)

    def test_invalid_inputs(self):
        cs, f, g = example()
        for v in (0, -1, False, 2.5):
            for args in ((cs, f, v), (cs, {"fine0": v}, g),
                         ([Channel("a", "b", "c", v, 1)], {}, g),
                         ([Channel("a", "b", "c", 1, v)], {}, g)):
                with self.assertRaises(ValueError):
                    evaluate(*args)
