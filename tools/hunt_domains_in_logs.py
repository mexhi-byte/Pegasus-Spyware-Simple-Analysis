#!/usr/bin/env python3
"""
Defensive hunting helper: match a domain IOC list against a text log.

Example:
  python tools/hunt_domains_in_logs.py pegasus_domains.txt /var/log/proxy.log

- domains.txt: one domain per line
- logfile: any text log (DNS/proxy/firewall)
"""

import sys
import re
from pathlib import Path

def load_domains(path: Path):
    domains = []
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        s = line.strip().lower()
        if not s or s.startswith("#"):
            continue
        domains.append(re.escape(s))
    return domains

def main(domains_file: str, log_file: str):
    dpath = Path(domains_file)
    lpath = Path(log_file)
    if not dpath.exists():
        raise SystemExit(f"Domains file not found: {dpath}")
    if not lpath.exists():
        raise SystemExit(f"Log file not found: {lpath}")

    domains = load_domains(dpath)
    if not domains:
        raise SystemExit("No domains loaded (file empty?).")

    pattern = re.compile(r"(" + "|".join(domains) + r")", re.IGNORECASE)

    hits = 0
    for i, line in enumerate(lpath.open("r", encoding="utf-8", errors="ignore"), start=1):
        m = pattern.search(line)
        if m:
            hits += 1
            print(f"[HIT] line {i}: domain={m.group(1)} :: {line.rstrip()}")

    print(f"\nTotal hits: {hits}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: hunt_domains_in_logs.py <domains.txt> <logfile.txt>")
    main(sys.argv[1], sys.argv[2])
