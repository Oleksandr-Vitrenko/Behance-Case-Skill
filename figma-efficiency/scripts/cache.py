"""Initialize a private working set or check its screen-to-block coverage."""
import argparse
import json
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("action", choices=["init", "check"])
p.add_argument("folder", type=Path)
p.add_argument("--source", required=True)
p.add_argument("--scope", required=True)
p.add_argument("--phones", action="store_true", help="Require a phone treatment on each mobile placement")
a = p.parse_args()
root = a.folder
identity = {"source": a.source, "scope": a.scope}
if a.action == "init":
    if root.exists():
        p.error("Use a new private folder. Existing caches are never overwritten.")
    root.mkdir(mode=0o700, parents=True)
    for name in ("project-context", "references", "design-rules"):
        (root / (name + ".md")).write_text("# " + name + "\n", encoding="utf-8")
    for name in ("screens", "design-tokens", "components"):
        data = dict(identity, revision=None, items=[])
        (root / (name + ".json")).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print("Created private cache. Populate screens.json before checking.")
else:
    data = json.loads((root / "screens.json").read_text(encoding="utf-8"))
    if any(data.get(k) != v for k, v in identity.items()):
        p.error("Source or scope mismatch")
    rows = data.get("items")
    if not isinstance(rows, list) or not rows:
        p.error("Empty inventory")
    seen = set()
    for row in rows:
        node = row.get("id")
        if not node or node in seen:
            p.error("Missing or repeated screen ID")
        seen.add(node)
        if str(row.get("exclusion") or "").strip():
            if row.get("placements"):
                p.error(f"{node} both excluded and placed")
            continue
        if not row.get("placements") or row.get("device") not in ("mobile", "desktop", "tablet", "other"):
            p.error(f"{node} needs device and placements")
        for place in row["placements"]:
            if not place.get("block") or not place.get("treatment"):
                p.error(f"{node} incomplete placement")
            if a.phones and row["device"] == "mobile" and place["treatment"] not in ("phone", "phone-detail", "phone-scene"):
                p.error(f"{node} missing phone mockup")
    print(f"{len(seen)} IDs accounted for. Verify freshness, exclusions and rendered pixels separately.")
