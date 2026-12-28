"""Check numbered PNG headers and dimensions. Run a visual review separately."""
import argparse
import re
import struct
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("folder", type=Path)
parser.add_argument("--scale", type=int, choices=[1, 2], default=2)
args = parser.parse_args()
if not args.folder.is_dir():
    parser.error("Expected an upload folder.")
files = sorted(p for p in args.folder.iterdir() if p.is_file() and not p.name.startswith("."))
if len(files) < 2:
    parser.error("Expected a cover and at least one block.")
issues = []
for i, path in enumerate(files):
    if not re.fullmatch(fr"{i:02d}-.+\.png", path.name, re.I):
        issues.append(f"{path.name} expected {i:02d}-Name.png")
        continue
    with path.open("rb") as stream:
        header = stream.read(24)
    if len(header) < 24 or not header.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"):
        issues.append(f"{path.name} invalid PNG header")
        continue
    w, h = struct.unpack(">II", header[16:24])
    if w != (1400 if i else 808) * args.scale or not h or (not i and h != 632 * args.scale):
        issues.append(f"{path.name} unexpected dimensions {w} x {h}")
if issues:
    raise SystemExit("\n".join(issues))
print(f"Cover and {len(files)-1} blocks passed naming and dimensions at {args.scale}x.")
