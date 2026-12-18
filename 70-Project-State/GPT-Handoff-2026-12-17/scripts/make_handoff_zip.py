#!/usr/bin/env python3
"""Build the GPT handoff ZIP from the coordinator folder, excluding secrets and bulk.

Usage: python make_handoff_zip.py <coordinator_dir> <output_zip>
Includes: handoff/*.md, handoff/*.json, handoff/scripts/*, and from evidence/ only small text
files (md, log, json, js, cjs, mjs, py, txt) of at most 300 KB. Excludes env files, keys,
screenshots, dependency/venv dirs, review copies of source trees. Re-scans every included file
for credential patterns and aborts if one matches.
"""
import re
import sys
import zipfile
from pathlib import Path

MAX = 300_000
TEXT = {".md", ".log", ".json", ".js", ".cjs", ".mjs", ".py", ".txt", ".ps1"}
SKIP_DIRS = {"node_modules", ".venv", "__pycache__", "copy", "mut", "mutpy", "parent", "in", "probes_copy"}
PAT = re.compile(r"(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|AKIA[0-9A-Z]{16}|"
                 r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----|xox[abprs]-[A-Za-z0-9-]{10,}|"
                 r"(?i:authorization['\"]?\s*[:=]\s*['\"]?bearer\s+[A-Za-z0-9._\-]{20,})")


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2])
    files = []
    for p in (root / "handoff").rglob("*"):
        if p.is_file() and p.suffix.lower() in TEXT | {".json"} and not (SKIP_DIRS & set(p.parts)):
            files.append(p)
    ev = root / "evidence"
    for p in ev.rglob("*"):
        if (p.is_file() and p.suffix.lower() in TEXT and p.stat().st_size <= MAX
                and not (SKIP_DIRS & set(p.relative_to(ev).parts))):
            files.append(p)
    if (root / "LEDGER.md").exists():
        files.append(root / "LEDGER.md")
    bad = []
    for p in files:
        try:
            if PAT.search(p.read_text(encoding="utf-8", errors="replace")):
                bad.append(str(p))
        except OSError:
            pass
    if bad:
        print("ABORT: credential-like content in", *bad, sep="\n  ")
        sys.exit(1)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(set(files)):
            z.write(p, p.relative_to(root))
    print(f"wrote {out} with {len(set(files))} files, {out.stat().st_size/1e6:.2f} MB")


if __name__ == "__main__":
    main()
