"""One selected channel floor for each instrument and setting."""
from dataclasses import dataclass
from fractions import Fraction
from math import log10
from sensitivity import Reading, slope


def positive(value):
    if type(value) not in (int, Fraction) or value <= 0:
        raise ValueError("expected a positive exact magnitude")
    return Fraction(value)


@dataclass(frozen=True)
class Channel:
    device: str
    setting: str
    family: str
    floor_uv: int
    divider: int | None

    @property
    def key(self):
        return self.device, self.setting


@dataclass(frozen=True)
class Comparison:
    channel: Channel
    signal_uv: Fraction | None
    reason: str = ""

    @property
    def ratio(self):
        if self.reason:
            raise ValueError(self.reason)
        return self.signal_uv / self.channel.floor_uv

    @property
    def decades(self):
        r = self.ratio
        return log10(r.numerator) - log10(r.denominator)


def evaluate(channels, forces_mn, gain):
    """Return every pair, including exclusions. Gain is in mV/N or µV/mN."""
    gain = positive(gain)
    result = {}
    for c in channels:
        if any(type(k) is not str or not k or k.strip() != k
               for k in (c.device, c.setting, c.family)):
            raise ValueError("invalid label")
        if c.key in result:
            raise ValueError("duplicate device and setting")
        positive(c.floor_uv)
        if c.divider is not None and (type(c.divider) is not int or c.divider < 1):
            raise ValueError("invalid divider")
        if c.setting not in forces_mn:
            result[c.key] = Comparison(c, None, "missing force")
        else:
            force = positive(forces_mn[c.setting])
            if c.divider is None:
                result[c.key] = Comparison(c, None, "unknown divider")
            else:
                result[c.key] = Comparison(c, gain * force / c.divider)
    return result


def example():
    # Invented constant-gain channels. Each family spans three settings.
    gain = slope(Reading(2, 1, "mV"), Reading(5, 6000, "uV"))
    channels = []
    forces = {}
    for family, scale in (("fine", 1), ("coarse", 10000)):
        for i, floor in enumerate((100, 10, 100)):
            setting = family + str(i)
            forces[setting] = 12 * scale * 10**i
            channels.append(Channel("rig" + str(i), setting, family, floor * scale, 2))
    channels.extend([Channel("rig0", "spare", "fine", 20, 1),
                     Channel("rig3", "fine1", "fine", 20, None)])
    return tuple(channels), forces, gain
