from unittest import TestCase
from pairs import example, evaluate, Channel
from influence import leave_device_out


class Influence(TestCase):
    def test_remove_all_settings(self):
        rows = evaluate(*example())
        fits = leave_device_out(rows)
        self.assertEqual(list(fits), ["rig0", "rig1", "rig2"])
        self.assertEqual(len(rows), 8)
        for f in fits.values():
            self.assertEqual((f.pairs, f.devices), (4, 2))
        self.assertAlmostEqual(fits["rig1"].slope, 4/5, delta=1e-12)
        self.assertAlmostEqual(fits["rig0"].slope, 1, delta=1e-12)
        self.assertAlmostEqual(fits["rig2"].slope, 15/17, delta=1e-12)

    def test_keep_unavailable_fits(self):
        cs = [Channel(str(i), str(i), "a", 1, 1) for i in range(3)]
        fits = leave_device_out(evaluate(cs, {"0": 1, "1": 2, "2": 3}, 1))
        self.assertEqual([f.reason for f in fits.values()], ["need three pairs"]*3)
