# 07 · Read the grouped fits alongside the pooled line

Proposed. Regress log10 floor on log10 signal, both expressed in µV.
Use centered sums with a fitted intercept. R² is one minus residual over
total sum of squares. Residual SD divides squared error by n−2 before the
square root. See [NIST on least squares](https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd431.htm).

A pooled line can mostly describe gaps between families. Show within-family
slopes and counts of pairs, devices, settings and distinct signals. Repeated
devices and settings prevent treating pairs as independent replicates.
Omit confidence intervals. Revisit inference only with a sampling model.

Require three eligible pairs and distinct signal levels. Return a reason for
an unavailable line. A constant floor has zero slope and undefined R².
Use ordinary floating logs only on modest, separated scales. Check the
[constructed counterexample](../checks/07-trend.txt) before interpreting a fit.
