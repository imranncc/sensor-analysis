from unittest import TestCase
from pairs import Channel, evaluate, example
from distribution import summarize, Summary


def ledger(values):
    channels = [Channel("rig", str(i), "a", 1, 1) for i in range(len(values))]
    return evaluate(channels, {str(i): v for i, v in enumerate(values)}, 1)


class Distribution(TestCase):
    def test_two_denominators(self):
        stats, omitted = summarize(evaluate(*example()))
        self.assertEqual(omitted, {"missing force": 1, "unknown divider": 1})
        self.assertEqual(stats["fine"], Summary(3, 3, 1, 3, (0, 1, 1)))
        self.assertEqual(stats["coarse"], stats["fine"])

    def test_interpolate_in_log_space(self):
        s = summarize(ledger([1, 10000]))[0]["a"]
        self.assertEqual(s, Summary(2, 1, 1, 1, (1, 2, 3)))

    def test_inclusive_exact_boundaries(self):
        from fractions import Fraction
        tiny = Fraction(1, 10**25)
        s = summarize(ledger([1, 1+tiny, 10, 10+tiny]))[0]["a"]
        self.assertEqual((s.at_or_below, s.at_most_tenfold), (1, 3))

    def test_no_values(self):
        with self.assertRaises(ValueError):
            summarize({})
        cs, _, g = example()
        self.assertEqual(summarize(evaluate(cs, {}, g)), ({}, {"missing force": 8}))
        self.assertEqual(summarize(ledger([10]))[0]["a"].quartiles, (1, 1, 1))
