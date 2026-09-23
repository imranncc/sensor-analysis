# 02 · Give each bounded effect a name

Proposed for additive errors. Each endpoint takes a dictionary from a
case-sensitive source name to a signed integer coefficient in µV. An absent
key means zero. Combine contributions to a single source before building
the dictionary. Repeated keys in Python literals overwrite earlier values.

For each source k choose one multiplier t[k] between −1 and 1. The change
in the voltage difference is the sum of (high[k] − low[k]) × t[k].
Each multiplier can take the sign of its coefficient difference at once.
That attains the sum of absolute differences. Reversing all signs attains
its negative. Divide by the same positive force span and unit factor as
the nominal slope. See [the corner check](../checks/02-sources.txt).

Summing endpoint magnitudes separately is safe but loses cancellation.
Source names preserve it at the cost of requiring the caller to justify
every shared key. A mistaken match can hide error. Revisit the model if
different keys cannot vary freely or force itself has error.

[NIST’s uncertainty overview](https://physics.nist.gov/cuu/Uncertainty/combination.html)
describes standard uncertainties. This example derives deterministic bounds
directly from the stated intervals. No distribution or coverage is assumed.
