#!/usr/bin/env python3
"""
Generate Suricata DNS rules from a domain list (defensive detection).

Usage:
  python tools/domains_to_suricata.py domains.txt > pegasus_dns.rules

domains.txt format: one domain per line.
"""

import sys
from pathlib import Path

RULE_HEADER = "alert dns any any -> any any"
MSG_PREFIX = "IOC domain match"
SID_BASE = 9900000  # local/lab SID range

def main(domains_file: str):
    p = Path(domains_file)
    if not p.exists():
        raise SystemExit(f"Domains file not found: {p}")

    sid = SID_BASE
    for raw in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        d = raw.strip().lower()
        if not d or d.startswith("#"):
            continue

        # Defensive DNS query match. Tune to your environment if needed.
        rule = (
            f'{RULE_HEADER} (msg:"{MSG_PREFIX}: {d}"; '
            f'dns.query; content:"{d}"; nocase; '
            f'classtype:trojan-activity; sid:{sid}; rev:1;)'
        )
        print(rule)
        sid += 1

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: domains_to_suricata.py <domains.txt>")
    main(sys.argv[1])
