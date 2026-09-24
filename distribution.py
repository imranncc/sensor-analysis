"""Summarize pairs without rounding a decision boundary."""
from dataclasses import dataclass
from collections import Counter
from statistics import median


@dataclass(frozen=True)
class Summary:
    pairs: int
    devices: int
    at_or_below: int
    at_most_tenfold: int
    quartiles: tuple[float, float, float]


def summarize(rows):
    if not rows:
        raise ValueError("empty ledger")
    groups = {}
    omitted = Counter()
    for row in rows.values():
        if row.reason:
            omitted[row.reason] += 1
        else:
            groups.setdefault(row.channel.family, []).append(row)
    stats = {}
    for key, group in sorted(groups.items()):
        values = sorted(r.decades for r in group)

        def quartile(q):
            i, rem = divmod((len(values) - 1) * q, 4)
            if not rem:
                return values[i]
            return values[i] + (values[i + 1] - values[i]) * rem / 4

        stats[key] = Summary(len(group), len({r.channel.device for r in group}),
                             sum(r.ratio <= 1 for r in group),
                             sum(r.ratio <= 10 for r in group),
                             (quartile(1), median(values), quartile(3)))
    return stats, omitted
