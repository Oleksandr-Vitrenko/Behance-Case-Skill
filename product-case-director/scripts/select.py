"""Rank local reference notes by matching tags. No network or dependencies."""
import argparse
import re
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("terms", nargs="*")
parser.add_argument("--limit", type=int, default=6)
parser.add_argument("--tags", action="store_true")
args = parser.parse_args()
atlas = Path(__file__).resolve().parents[1] / "references" / "atlas.md"
rows = []
all_tags = set()
terms = {s.casefold() for s in args.terms}
for line in atlas.read_text(encoding="utf-8").splitlines():
    if not line.startswith("- A"):
        continue
    tags = set(line.split(chr(96))[1].split())
    all_tags.update(tags)
    words = set(re.findall(r"[a-z0-9]+", line.split(" — ")[-1].lower()))
    score = 5 * len(terms & tags) + len((terms - tags) & words)
    if score:
        rows.append((score, line))
if args.tags:
    print(" ".join(sorted(all_tags)))
elif not rows:
    parser.error("No match. Use --tags to list keywords.")
elif args.limit < 1:
    parser.error("Use a positive limit.")
else:
    for _, line in sorted(rows, key=lambda row: -row[0])[:args.limit]:
        print(line)
