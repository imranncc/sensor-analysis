# How much can a zero reset change sensitivity?

A fictional force transducer reads 1 mV at 2 N and 6000 µV at 5 N. A zero
adjustment can shift each reading by up to 300 µV. Does that shift affect
the measured slope?

Run from this directory with Python 3.10 or later. Only the standard library
is used. The demo reads no files and writes to standard output.

```sh
python3 -B demo.py
python3 -B -m unittest discover -v
```

```text
Synthetic sensitivity = 5/3 mV/N
Shared zero  [1.64, 1.70] mV/N
Separate zeroes  [1.44, 1.90] mV/N
```

Each reading also has its own ±40 µV error. A constant zero cancels in
subtraction. Two separate zero settings can shift in opposite directions,
adding 600 µV to the worst possible difference error. Over 3 N that costs
0.20 mV/N on each side. The nominal slope stays fixed.

## Reproduce the calculation

```python
from sensitivity import Reading, slope
from budget import bounds

a, b = Reading(2, 1, "mV"), Reading(5, 6000, "uV")
print(slope(a, b))  # 5/3
print(bounds(a, b, {"z": 300, "a": 40}, {"z": 300, "b": 40}))
# (Fraction(41, 25), Fraction(127, 75))
```

[Reading and slope](docs/01-units.md) normalize integer ticks.
[The error budget](docs/02-sources.md) carries exact fractions through
subtraction. [The display](docs/03-display.md) rounds once, outwards.
See [calculation checks](checks/) for independent arithmetic.

## Diagnose a mismatch

If both rows match, check whether the two zeroes accidentally have the same
key. If the shared range collapses, check that the two reading errors have
distinct keys. Stop if you cannot justify which effects are shared. Restore
the literals above and run the tests before changing one assumption at a time.
Keep examples synthetic and exclude instrument exports.

These are conditional worst cases for two exact force settings and additive
voltage errors. The example says nothing about probability, response between
settings, drift over time, or the performance of a physical device.
