"""Extend the 20-session pilot. Run from the repository root."""
import json
import subprocess
import sys
import time
from pathlib import Path

MODEL = "gpt-6.3-astra"
folder = Path("run-249")
pilot = Path("run-10")
dataset = Path(sys.argv[1])
cmd = [sys.executable, "-u", "study.py", str(dataset), "--n", "249"]
subprocess.run(cmd, check=True)


def inputs(directory):
    meta = json.loads((directory / "manifest.json").read_text())
    return meta["file_sha256"], {tuple(r[:4]): r[4] for r in meta["jobs"]}


def read(path, expected):
    rows = [json.loads(s) for s in path.read_text().splitlines()]
    keys = {tuple(r[:4]) for r in rows}
    if len(keys) != len(rows) or not keys <= expected.keys() or any(
        len(r) != 6 or r[4] not in ("FLAG", "PASS") or r[5] != MODEL for r in rows
    ):
        raise ValueError("Unexpected verdict, duplicate, or model mismatch")
    return rows


digest, jobs = inputs(folder)
old_digest, old = inputs(pilot)
if digest != old_digest or len(jobs) != 3486 or len(old) != 140 or not old.items() <= jobs.items():
    raise ValueError("Pilot inputs do not match expanded study")
initial = read(pilot / "verdicts.jsonl", old)
if len(initial) != len(old):
    raise ValueError("Incomplete pilot")
path = folder / "verdicts.jsonl"
if not path.exists():
    with path.open("x") as f:
        for r in initial:
            print(json.dumps(r), file=f)
if read(path, jobs)[:len(initial)] != initial:
    raise ValueError("Unexpected pilot records")

for attempt in range(4):
    result = subprocess.run(cmd + ["--run"], stderr=subprocess.PIPE, text=True)
    if result.returncode == 0:
        break
    print(result.stderr[-1200:], flush=True)
    if attempt == 3 or any(term in result.stderr.lower() for term in
                           ("usage limit", "quota", "model mismatch", "unauthorized", "login")):
        sys.exit(result.returncode)
    time.sleep(30 * (attempt + 1))

subprocess.run([sys.executable, "analyse.py", str(folder)], check=True)
