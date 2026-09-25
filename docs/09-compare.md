# 09 · Print the comparison from a single fixture

Proposed. compare.py uses the built-in example only. Group summaries and
fits share the baseline ledger. The force substitution recomputes the
same inputs and reports crossings separately. A cached results file could
survive a fixture edit. Rebuilding in memory keeps this tiny report tied to
one run. The cost is losing a persistent run history.

The fixed prose describes this example only. For other designs use the
individual APIs and inspect Fit.reason before formatting. Revisit a file
format only if a second consumer needs it. See [output checks](../checks/09-compare.txt).
