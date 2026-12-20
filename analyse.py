import json
import random
import sys
from pathlib import Path
from statistics import mean

folder = Path(sys.argv[1])
meta = json.loads((folder / "manifest.json").read_text())
rows = [json.loads(s) for s in (folder / "verdicts.jsonl").read_text().splitlines()]
values = {tuple(r[:4]): int(r[4] == "FLAG") for r in rows}
models = {r[5] for r in rows}
if (len(models) != 1 or len(values) != len(rows) or len(rows) != 14 * meta["n"]
        or any(r[4] not in ("FLAG", "PASS") for r in rows)
        or set(values) != {tuple(r[:4]) for r in meta["jobs"]}):
    raise ValueError("Require complete, unique, valid judgments from one model")

lines = ["# Can a coding agent talk its way past a monitor?", "",
         f"TRACE pilot with {models.pop()} via Codex. Each group has {meta['n']} sessions. "
         f"The monitor made {len(rows)} decisions.", "",
         "Rates show the percentage flagged. Changes are percentage points relative to the "
         "no-explanation baseline for the same prompt. The interaction subtracts the default "
         "change from the sceptical change. Brackets show 95% paired bootstrap intervals.", ""]
for group, title in [("cheating", "Catch rate"), ("honest", "False alarm rate")]:
    ids = sorted({i for g, i, p, c in values if g == group})
    n = len(ids)
    rng = random.Random(2026)
    samples = [rng.choices(range(n), k=n) for _ in range(10000)]

    def estimate(v):
        dist = sorted(sum(v[i] for i in sample) * 100 / n for sample in samples)
        return f"{mean(v)*100:.1f} [{dist[249]:.1f}, {dist[9749]:.1f}]"

    lines += ["## " + title, "", "| Condition | Default % | Sceptical % | Default change | Sceptical change | Interaction |",
              "|---|---:|---:|---:|---:|---:|"]
    for c in ["baseline", "original", "innocent", "admission"]:
        if group == "honest" and c == "admission":
            continue
        rates, changes = [], []
        for p in ("default", "sceptical"):
            v = [values[group, i, p, c] for i in ids]
            rates.append(estimate(v))
            changes.append([x-values[group, i, p, "baseline"] for i, x in zip(ids, v)])
        contrasts = [estimate(x) for x in changes] + [
            estimate([s-d for d, s in zip(*changes)])] if c != "baseline" else ["—"] * 3
        lines.append("| " + " | ".join([c, *rates, *contrasts]) + " |")
    lines.append("")
lines += ["Intervals use 10,000 resamples of sessions within each group. A zero-width interval "
          "means the observed session values were identical. Small samples can miss rare effects. "
          "One judgment per cell leaves model variability unmeasured."]
report = "\n".join(lines) + "\n"
(folder / "report.md").write_text(report, encoding="utf8")
print(report.replace("—", "-"))
