# 01 · Keep voltage differences exact

Proposed for the two-point interface. Reading(force_N, ticks, unit) accepts
integer newtons, integer ticks and exactly uV or mV. Convert mV to µV before
subtraction. Divide by 1000 times the positive force span to return a signed
Fraction in mV/N. Two points determine a secant, including a flat or falling one.

Floating-point volts would admit finer inputs but make equality depend on
representation. Integer ticks make mixed units interchangeable at the cost
of rejecting sub-µV inputs. Revisit the resolution if finer inputs matter.
Check [the mixed-unit example](../checks/01-units.txt).

The [NIST SI prefix table](https://www.nist.gov/pml/owm/metric-si-prefixes)
supplies the prefix scales. The readings and code are original examples.
