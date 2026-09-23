"""Compare two assumptions about a fictional force transducer."""
from math import ceil, floor
from budget import bounds
from sensitivity import Reading, slope


def display(limits):
    """Enclose both exact endpoints to two decimal places."""
    low, high = limits
    if low > high:
        raise ValueError("reversed limits")

    def decimal(ticks):
        whole, part = divmod(abs(ticks), 100)
        return f"{'-' if ticks < 0 else ''}{whole}.{part:02d}"

    return f"[{decimal(floor(low * 100))}, {decimal(ceil(high * 100))}]"


def report():
    low = Reading(2, 1, "mV")
    high = Reading(5, 6000, "uV")
    lines = [f"Synthetic sensitivity = {slope(low, high)} mV/N"]
    for label, key in (("Shared zero", "zero"), ("Separate zeroes", "reset")):
        interval = bounds(low, high, {"zero": 300, "first": 40},
                          {key: 300, "last": 40})
        lines.append(f"{label}  {display(interval)} mV/N")
    return "\n".join(lines)


if __name__ == "__main__":
    print(report())
