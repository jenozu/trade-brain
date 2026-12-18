#!/usr/bin/env python3
"""Scan the lines a git range ADDS for credentials or unwanted files.

Usage: python scan_secrets.py <repo_dir> <base_ref> <head_ref>
Exit 0 = clean, 1 = findings (printed as JSON). Never prints matched secret values,
only file, line number, rule and a masked 4-character prefix.
Python 3.9+, standard library only.
"""
import json
import re
import subprocess
import sys

RULES = [
    ("github_token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("github_pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{40,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_key_block", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
    ("slack_token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("bearer_header", re.compile(r"(?i)authorization['\"]?\s*[:=]\s*['\"]?bearer\s+[A-Za-z0-9._\-]{20,}")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("assigned_secret", re.compile(
        r"(?i)\b(api[_-]?key|secret|token|passwd|password|apikey)\b['\"]?\s*[:=]\s*['\"][A-Za-z0-9/+_\-]{20,}['\"]")),
]
BAD_PATHS = re.compile(
    r"(^|/)(\.env(\..*)?|.*\.(pem|pfx|p12|key|har|sqlite|db))$|(^|/)(node_modules|\.venv|__pycache__)/", re.I)
MAX_BYTES = 5_000_000


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout


def main():
    repo, base, head = sys.argv[1:4]
    findings = []
    names = git(repo, "diff", "--name-only", "--diff-filter=AM", f"{base}...{head}").splitlines()
    for n in names:
        if BAD_PATHS.search(n) and n != ".env.example":
            findings.append({"file": n, "rule": "unwanted_path"})
        try:
            size = int(git(repo, "cat-file", "-s", f"{head}:{n}").strip())
            if size > MAX_BYTES:
                findings.append({"file": n, "rule": "file_over_5MB", "bytes": size})
        except subprocess.CalledProcessError:
            pass
    cur = None
    lineno = 0
    diff = subprocess.run(["git", "-C", repo, "diff", "-U0", "--no-color", f"{base}...{head}"],
                          capture_output=True, text=True, errors="replace").stdout
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            cur = line[6:]
        elif line.startswith("@@"):
            m = re.search(r"\+(\d+)", line)
            lineno = int(m.group(1)) - 1 if m else 0
        elif line.startswith("+") and not line.startswith("+++"):
            lineno += 1
            for rule, rx in RULES:
                m = rx.search(line)
                if m:
                    findings.append({"file": cur, "line": lineno, "rule": rule,
                                     "masked": m.group(0)[:4] + "..."})
    print(json.dumps({"repo": repo, "range": f"{base}...{head}", "files_added_or_modified": len(names),
                      "findings": findings}, indent=2))
    sys.exit(1 if findings else 0)


if __name__ == "__main__":
    main()
