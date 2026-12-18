#!/usr/bin/env python3
"""Run a named group of local checks and write machine-readable results.

Usage:
  python run_checks.py <group> <worktree_dir> <results_dir>
Groups:
  topstep-node      npm test (node --test tests/*.test.js)
  topstep-python    p04.test_contextual and live_first unittests
  producer          B06-A unittest + node verify.mjs (trade-alerts preparation/b06_a)
  b02-focused       the five B02 focused pytest targets (trade-alerts)
  b02-provenance    the Windows provenance pytest group (trade-alerts)
  b02-full          the full pytest suite (about 20 minutes: run alone)
Writes <results_dir>/<group>.json: command, return code, duration, parsed counts, log path.
Exit code 0 only if every command exits 0. Counts are parsed from the tool output; the log
is authoritative. Uses `python -m pip`-installed packages only (create a venv first, see
LOCAL_EXECUTION.md). No network access is needed or used by these groups.
"""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

GROUPS = {
    "topstep-node": [["npm", "test"]],
    "topstep-python": [
        [sys.executable, "-m", "unittest", "p04.test_contextual", "-v"],
        [sys.executable, "-m", "unittest", "discover", "-s", "live_first", "-p", "test_*.py", "-v"],
    ],
    "producer": [
        [sys.executable, "-m", "unittest", "discover", "-s", "preparation/b06_a", "-p", "test_*.py", "-v"],
        ["node", "preparation/b06_a/verify.mjs"],
    ],
    "b02-focused": [[sys.executable, "-m", "pytest", "-q",
                     "tests/test_b02_context_first.py", "tests/test_b02_refresh_partial.py",
                     "tests/test_b02_cme_calendar.py", "tests/test_a07_combined_runtime.py",
                     "tests/test_independent_chart_levels.py"]],
    "b02-provenance": [[sys.executable, "-m", "pytest", "-q",
                        "tests/test_isolated_cache_replay.py", "tests/test_linked_derivation.py",
                        "tests/test_isolated_rollover_check.py", "tests/test_isolated_feature_build.py"]],
    "b02-full": [[sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]],
}


def parse_counts(text):
    out = {}
    m = re.search(r"(\d+) passed", text)
    if m:
        out["passed"] = int(m.group(1))
    m = re.search(r"(\d+) failed", text)
    out["failed"] = int(m.group(1)) if m else 0
    m = re.search(r"(?m)^# pass (\d+)", text)
    if m:
        out["passed"] = int(m.group(1))
    m = re.search(r"(?m)^# fail (\d+)", text)
    if m:
        out["failed"] = int(m.group(1))
    m = re.search(r"Ran (\d+) tests?", text)
    if m:
        out["ran"] = int(m.group(1))
    return out


def main():
    group, wt, results = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    results.mkdir(parents=True, exist_ok=True)
    runs, ok = [], True
    for i, cmd in enumerate(GROUPS[group]):
        log = results / f"{group}.{i}.log"
        t0 = time.time()
        shell = sys.platform == "win32" and cmd[0] == "npm"
        p = subprocess.run(cmd, cwd=wt, capture_output=True, text=True, errors="replace", shell=shell)
        log.write_text((p.stdout or "") + "\n--- stderr ---\n" + (p.stderr or ""), encoding="utf-8")
        counts = parse_counts((p.stdout or "") + (p.stderr or ""))
        runs.append({"command": cmd, "returncode": p.returncode,
                     "seconds": round(time.time() - t0, 1), "counts": counts, "log": str(log)})
        ok = ok and p.returncode == 0
    head = subprocess.run(["git", "-C", str(wt), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    (results / f"{group}.json").write_text(json.dumps(
        {"group": group, "worktree": str(wt), "head": head, "all_passed": ok, "runs": runs}, indent=2),
        encoding="utf-8")
    print(json.dumps({"group": group, "head": head, "all_passed": ok}))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
