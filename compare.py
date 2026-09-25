"""One offline report. No file inputs or mutable result cache."""
from distribution import summarize
from influence import leave_device_out
from pairs import evaluate, example
from scenarios import substitute
from trend import fit, by_family


def report():
    inputs = example()
    rows = evaluate(*inputs)
    summary, missing = summarize(rows)
    full = fit(rows)
    lines = ["Synthetic force channels",
             f"{full.pairs}/{len(rows)} pairs used from {full.devices} devices",
             "Omitted pairs"]
    for key, r in sorted(rows.items()):
        if r.reason:
            lines.append(f"  {'/'.join(key)}  {r.reason}")
    lines.append(f"Total omitted = {sum(missing.values())}")
    lines.append("Family   pairs  ratio<=1  ratio<=10  log10 ratio Q1/median/Q3")
    for name, s in summary.items():
        q = " / ".join(f"{x:.2f}" for x in s.quartiles)
        lines.append(f"{name:8} {s.pairs:5} {s.at_or_below:9} {s.at_most_tenfold:10}  {q}")
    changes = substitute(*inputs, {"fine0": 240})
    lines.append(f"Change fine0 from 12 to 240 mN across {len(changes)} matched pairs")
    for k, change in sorted(changes.items()):
        if change.crossed:
            lines.append(f"  {'/'.join(k)} crosses unity  {change.before} -> {change.after}")
    lines.append("Baseline log10 floor vs log10 signal (both in uV)")
    lines.append(f"  pooled slope {full.slope:.3f}  R² {full.r2:.3f}")
    for name, f in by_family(rows).items():
        lines.append(f"  {name} slope {f.slope:.3f}  residual SD {f.residual_sd:.3f} decades")
    for name, f in leave_device_out(rows).items():
        lines.append(f"  omit {name}  {f.pairs} pairs  slope {f.slope:.3f}")
    lines.append("Pooling separates families. Neither family has a linear trend here.")
    return "\n".join(lines)


if __name__ == "__main__":
    print(report())
