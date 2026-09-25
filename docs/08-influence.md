# 08 · Remove every setting of the same device

Proposed. leave_device_out returns one fit per device with eligible pairs.
Omitting only a conspicuous point would leave that device in another
family. Remove all its settings together, then recompute means and slope.
An unfit subset retains its reason. An excluded-only device has no estimate
to perturb.

This reveals sensitivity to device membership without selecting omissions
after seeing the result. It costs one fit per represented device. It cannot
identify the cause of the change or estimate generalization. Revisit the
unit of deletion for shared hardware. See [the refits](../checks/08-influence.txt).
