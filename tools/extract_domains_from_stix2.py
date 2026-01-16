#!/usr/bin/env python3
"""
Extract domains from a STIX2 JSON bundle (defensive hunting).

Usage:
  python tools/extract_domains_from_stix2.py <file.stix2>
"""

import json
import re
import sys
from pathlib import Path

# Matches patterns like: [domain-name:value = 'example.com']
DOMAIN_RE = re.compile(r"domain-name:value\s*=\s*'([^']+)'")

def main(stix_path: str):
    data = json.loads(Path(stix_path).read_text(encoding="utf-8"))
    domains = set()

    for obj in data.get("objects", []):
        if obj.get("type") != "indicator":
            continue
        pattern = obj.get("pattern", "")
        for d in DOMAIN_RE.findall(pattern):
            domains.add(d.lower())

    for d in sorted(domains):
        print(d)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: extract_domains_from_stix2.py <file.stix2>")
    main(sys.argv[1])
