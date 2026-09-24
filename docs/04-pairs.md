# 04 · Keep every device and setting visible

Proposed. Each Channel selects one positive floor in µV and an integer
divider of at least one. A missing divider is unknown. A divider of one
means a direct path. The setting supplies a positive force increment in mN.
The invented channels have constant gain by construction. They reuse the
nominal slope as a scale factor only. No error terms are carried over.

evaluate returns a dictionary keyed by (device, setting). Reject a duplicate
even when one row would be excluded. A simple inner join would discard
unmatched pairs. Instead report the first missing input, force before
divider. A malformed supplied value stops the calculation. Resolve duplicate
configurations explicitly before trying again. Revisit the key if two
configurations per setting are needed. See [arithmetic](../checks/04-pairs.txt).
