from unittest import TestCase
from pathlib import Path
from subprocess import check_output
from sys import executable
from tempfile import TemporaryDirectory


class Report(TestCase):
    def test_offline_report(self):
        with TemporaryDirectory() as d:
            output = check_output([executable, "-B", str(Path(__file__).with_name("compare.py").resolve())],
                                  cwd=d, text=True)
            self.assertEqual(list(Path(d).iterdir()), [])
        for line in ("6/8 pairs used from 3 devices", "rig3/fine1  unknown divider",
                     "rig0/spare  missing force", "rig0/fine0 crosses unity  1/10 -> 2",
                     "pooled slope 0.857  R² 0.812", "omit rig2  4 pairs  slope 0.882"):
            self.assertIn(line, output)
        self.assertEqual(output.count("slope 0.000"), 2)
