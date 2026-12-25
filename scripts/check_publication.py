#!/usr/bin/env python3
"""Reject common private artifacts in tracked or staged paths; inspect content separately."""

import re
import subprocess
import sys

args = (
    ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z"]
    if "--staged" in sys.argv
    else ["git", "ls-files", "-z"]
)
paths = subprocess.check_output(args).decode().split("\0")
patterns = [
    r"(^|/)(\.claude|\.codex|\.obsidian|\.scratch|private|private-notes|career-prep)/",
    r"(^|/)(INTERVIEW[^/]*|CAREER_DRAFTS[^/]*|PROFILE_DESCRIPTION)\.md$",
    r"(^|/)\.env(?:\..*)?$",
    r"\.(?:db|sqlite|sqlite3|duckdb)(?:-(?:wal|shm|journal))?$",
    r"\.(?:pem|key|p12|pfx|bak|backup|bundle|dump|session\.jsonl)$",
    r"(^|/)(?:backups?|private[-_]career|session[-_]logs|chat[-_]logs)/",
    r"\.(?:backup|bak)\.(?:zip|tar(?:\.gz)?|gz|7z)$",
]
blocked = [
    p
    for p in paths
    if p
    and not p.endswith(".env.example")
    and any(re.search(rule, p, re.I) for rule in patterns)
]
if blocked:
    print("Private publishing paths blocked:\n" + "\n".join(blocked))
    sys.exit(1)
print("Publishing path check passed. Review contents and media before publishing.")
