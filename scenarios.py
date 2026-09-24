"""Recompute a paired comparison with a different force assumption."""
from dataclasses import dataclass
from fractions import Fraction
from pairs import evaluate, positive


@dataclass(frozen=True)
class Change:
    before: Fraction
    after: Fraction

    @property
    def crossed(self):
        return (self.before > 1) != (self.after > 1)


def substitute(channels, forces_mn, gain, replacements):
    channels = tuple(channels)
    baseline = evaluate(channels, forces_mn, gain)
    supported = {r.channel.setting for r in baseline.values() if not r.reason}
    if not replacements or not replacements.keys() <= supported:
        raise ValueError("choose settings with matched comparisons")
    for key, value in replacements.items():
        if positive(value) == forces_mn[key]:
            raise ValueError("unchanged force")
    variant = evaluate(channels, {**forces_mn, **replacements}, gain)
    return {k: Change(r.ratio, variant[k].ratio) for k, r in baseline.items()
            if not r.reason}
