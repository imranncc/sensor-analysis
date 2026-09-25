"""Leave out one complete represented device at a time."""
from trend import fit


def leave_device_out(rows):
    devices = sorted({r.channel.device for r in rows.values() if not r.reason})
    return {device: fit({k: r for k, r in rows.items() if r.channel.device != device})
            for device in devices}
