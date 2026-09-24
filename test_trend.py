from unittest import TestCase
from math import sqrt
from pairs import Channel, example, evaluate
from trend import fit, by_family


def series(xs, ys):
    cs = [Channel("rig", str(i), "x", y, 1) for i, y in enumerate(ys)]
    return evaluate(cs, {str(i): x for i, x in enumerate(xs)}, 1)


class Trend(TestCase):
    def test_pooled_confounding(self):
        rows = evaluate(*example())
        pooled = fit(rows)
        self.assertEqual((pooled.pairs, pooled.devices, pooled.levels), (6, 3, 6))
        self.assertAlmostEqual(pooled.slope, 6/7, delta=1e-12)
        self.assertAlmostEqual(pooled.r2, 108/133, delta=1e-12)
        for local in by_family(rows).values():
            self.assertAlmostEqual(local.slope, 0, delta=1e-12)
            self.assertAlmostEqual(local.residual_sd, sqrt(2/3), delta=1e-12)

    def test_exact_power_law(self):
        f = fit(series([1, 10, 100], [10000, 100, 1]))
        self.assertEqual((f.slope, f.r2, f.residual_sd), (-2, 1, 0))

    def test_undefined_statistics(self):
        for x in ([1, 2], [1, 1, 1], [10**20, 10**20+1, 10**20+2]):
            self.assertIsNone(fit(series(x, [1, 2, 3][:len(x)])).slope)
        flat = fit(series([1, 2, 3], [7, 7, 7]))
        self.assertEqual((flat.slope, flat.r2, flat.reason), (0, None, "constant floor"))

    def test_repeated_signal_counts(self):
        f = fit(series([1, 1, 10, 10], [1, 100, 10, 1000]))
        self.assertEqual((f.settings, f.levels, f.devices, f.slope), (4, 2, 1, 1))
