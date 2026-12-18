# Local execution on Windows (no AI session required)

Run in PowerShell. Set the root once; it must contain `trade-alerts`, `topstep` and (optionally)
`trade-brain` clones. On the original machine the topstep and trade-brain clones are under
`A07-Integration`, so pass `-TopstepClone` and `-TradeBrainClone`.

```powershell
$Root = "C:\path\to\Trading"
```

The scripts `setup_worktrees.ps1`, `run_checks.py` and `provenance_crlf_check.ps1` were written for
this handoff and **have only been syntax-checked, not executed**. Their test commands are copied from
the repos' workflow files and the agents' reports. `scan_secrets.py` has been executed.

Prerequisites: Git, Python 3.12, Node 22 (CI version; the original machine has Node 26.13.1, which
hid a failure), `gh` for CI queries. Use `python -m pip`, never `pip.exe`.

## 1. Worktrees at the recovery branches

```powershell
powershell -ExecutionPolicy Bypass -File "$Root\handoff\scripts\setup_worktrees.ps1" -Root $Root
```

## 2. Python environments (one per worktree that needs it)

trade-alerts worktrees:

```powershell
python -m venv "$Root\wt\b02-d1-d2\.venv"
```

```powershell
& "$Root\wt\b02-d1-d2\.venv\Scripts\python.exe" -m pip install -r "$Root\wt\b02-d1-d2\requirements.txt" -r "$Root\wt\b02-d1-d2\requirements-live-integration.txt" pytest playwright
```

Producer (`b06a-contract`): `python -m pip install -r preparation/b06_a/requirements.txt` in its venv.

## 3. Checks, with machine-readable results

```powershell
& "$Root\wt\b02-d1-d2\.venv\Scripts\python.exe" "$Root\handoff\scripts\run_checks.py" b02-focused "$Root\wt\b02-d1-d2" "$Root\results\b02"
```

Other groups: `b02-provenance`, `b02-full` (about 20 minutes, run alone), `producer` (against
`wt\b06a-contract`), `topstep-node` and `topstep-python` (against `wt\b06-integration`).
Each writes `<group>.json` plus logs; exit code 1 if any command failed.

CRLF reproduction of the hosted Windows job:

```powershell
powershell -ExecutionPolicy Bypass -File "$Root\handoff\scripts\provenance_crlf_check.ps1" -Repo "$Root\trade-alerts" -Ref origin/recovery/b02-d1-d2-WIP-unverified-cb2be18 -Out "$Root\results\crlf" -Python "$Root\wt\b02-d1-d2\.venv\Scripts\python.exe"
```

## 4. The integration failure needs Linux + Node 22

Hosted CI is Linux/Node 22. Options: WSL with Node 22, or Docker:

```powershell
docker run --rm --network none -v "$Root\wt\b06-integration:/w" -w /w node:22 node --test tests/b06-integration.test.js
```

(`--network none` blocks all network. Neither WSL nor Docker was verified on the original machine.)

## 5. Browser checks (topstep): safety first

Run only with every non-local request blocked and a canary request that must fail. They once loaded
the real topstepx.com with cached Playwright 1.51.1; CI pins 1.58.2. Do not edit the test files to
block traffic; use a preload shim or a launch flag. See `evidence/b06c/REPORT.md` for the approach
used.

## 6. Secret scan before any push

```powershell
python -I "$Root\handoff\scripts\scan_secrets.py" "$Root\topstep" origin/feat/b07-synthetic-safety HEAD
```

## 7. Hosted CI status for an exact SHA

```powershell
gh api repos/jenozu/trade-alerts/commits/244baec15447b6602c9ae3a2fc1748c0ee4a99b9/check-runs --jq ".check_runs[] | [.name, .conclusion] | @tsv"
```

A job with 0 steps and no runner is a billing block, not a test failure.

## 8. Owner-only manual steps (do not automate)

Practice-chart B07 checks, Windows acceptance B08 (cold/warm plot attempts, six SNR checks,
reconnect, synthetic rollover), extension installation and permission approval, any ProjectX
authentication. Procedure: Trade Brain PR3 and `B08_WINDOWS_ACCEPTANCE_PREP_2026-12-16.md`.
