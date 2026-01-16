#!/usr/bin/env python3
"""
Summarize MVT JSON outputs (defensive / forensic).

Usage:
  python tools/summarize_mvt_output.py <mvt_output_dir>
"""

import json
from pathlib import Path

def load_json(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None

def count_hits(obj) -> int:
    """Heuristic counting across common detection keys."""
    if not isinstance(obj, dict):
        return 0

    for key in ("detections", "matches", "indicators", "results", "warnings"):
        v = obj.get(key)
        if isinstance(v, list):
            return len(v)

    hits = 0
    for k, v in obj.items():
        if any(t in k.lower() for t in ("detect", "match", "indicator", "ioc")) and isinstance(v, list):
            hits += len(v)
    return hits

def main(out_dir: str):
    base = Path(out_dir)
    if not base.exists():
        raise SystemExit(f"Output dir not found: {base}")

    rows = []
    for p in sorted(base.rglob("*.json")):
        obj = load_json(p)
        if obj is None:
            continue
        hits = count_hits(obj)
        rows.append((hits, str(p.relative_to(base))))

    rows.sort(reverse=True)

    print(f"Scanned JSON files: {len(rows)}")
    print("Top files by hit count:")
    shown = 0
    for hits, rel in rows:
        if hits:
            print(f"  {hits:>4}  {rel}")
            shown += 1
        if shown >= 25:
            break

    total = sum(h for h, _ in rows)
    print(f"\nTotal (heuristic) hits across JSON: {total}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        raise SystemExit("Usage: summarize_mvt_output.py <mvt_output_dir>")
    main(sys.argv[1])
