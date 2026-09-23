"""Two exact force settings, integer voltage ticks."""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Reading:
    force_N: int
    ticks: int
    unit: str

    def __post_init__(self):
        if type(self.force_N) is not int or type(self.ticks) is not int:
            raise TypeError("use whole newtons and integer voltage ticks")
        if self.unit not in ("uV", "mV"):
            raise ValueError("expected uV or mV")

    @property
    def microvolts(self):
        return self.ticks * (1000 if self.unit == "mV" else 1)


def slope(low: Reading, high: Reading) -> Fraction:
    """Signed sensitivity in mV/N."""
    span = high.force_N - low.force_N
    if span <= 0:
        raise ValueError("force must increase")
    return Fraction(high.microvolts - low.microvolts, 1000 * span)
