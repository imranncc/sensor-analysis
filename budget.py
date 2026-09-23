"""Each key represents one unknown multiplier in [-1, 1]."""
from fractions import Fraction
from sensitivity import slope


def bounds(low, high, low_terms, high_terms):
    """Return exact lower and upper sensitivity in mV/N."""
    center = slope(low, high)
    for terms in (low_terms, high_terms):
        for name, coefficient in terms.items():
            if not isinstance(name, str) or not name or name.strip() != name:
                raise ValueError("use a nonempty source name without outer spaces")
            if type(coefficient) is not int:
                raise TypeError("use signed integer coefficients in uV")
    # A shared source can move both endpoints. Subtract before taking magnitudes.
    width_uv = sum(abs(high_terms.get(k, 0) - low_terms.get(k, 0))
                   for k in low_terms.keys() | high_terms.keys())
    radius = Fraction(width_uv, 1000 * (high.force_N - low.force_N))
    return center - radius, center + radius
