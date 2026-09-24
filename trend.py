"""Descriptive log-log fits for modest, well-separated synthetic scales."""
from dataclasses import dataclass
from math import fsum, log10, sqrt


@dataclass(frozen=True)
class Fit:
    pairs: int
    devices: int
    settings: int
    levels: int
    slope: float | None
    r2: float | None
    residual_sd: float | None
    reason: str = ""


def fit(rows):
    data = [r for r in rows.values() if not r.reason]
    n = len(data)
    levels = len({r.signal_uv for r in data})
    counts = (n, len({r.channel.device for r in data}),
              len({r.channel.setting for r in data}), levels)
    if n < 3:
        return Fit(*counts, None, None, None, "need three pairs")
    x = [log10(r.signal_uv) for r in data]
    y = [log10(r.channel.floor_uv) for r in data]
    if levels < 2 or len(set(x)) != levels:
        return Fit(*counts, None, None, None, "insufficient signal resolution")
    mx, my = fsum(x)/n, fsum(y)/n
    dx = [u - mx for u in x]
    dy = [v - my for v in y]
    if len(set(y)) == 1:
        if len({r.channel.floor_uv for r in data}) > 1:
            return Fit(*counts, None, None, None, "insufficient floor resolution")
        return Fit(*counts, 0.0, None, 0.0, "constant floor")
    slope = fsum(a*b for a, b in zip(dx, dy)) / fsum(a*a for a in dx)
    rss = fsum((b - slope*a)**2 for a, b in zip(dx, dy))
    return Fit(*counts, slope, 1 - rss/fsum(b*b for b in dy), sqrt(rss/(n-2)))


def by_family(rows):
    families = sorted({r.channel.family for r in rows.values()})
    return {f: fit({k: r for k, r in rows.items() if r.channel.family == f})
            for f in families}
