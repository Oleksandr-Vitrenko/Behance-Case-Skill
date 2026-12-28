"""Build both packages and no-install guides from the repository root."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
case = root / "product-case-director"
eff = root / "figma-efficiency"
for src, dst in [(eff/"SKILL.md", case/"references/efficiency.md"),
                 (eff/"references/queries.md", case/"references/queries.md"),
                 (eff/"scripts/cache.py", case/"scripts/cache.py")]:
    body = src.read_text(encoding="utf-8")
    if src.name == "SKILL.md":
        body = body.split("---\n", 2)[2].lstrip().replace("(references/queries.md)", "(queries.md)")
    dst.write_text(body, encoding="utf-8")
for folder, title in [(case,"Product-Case-Director"), (eff,"Figma-Efficiency")]:
    documents = [folder / "SKILL.md", *sorted((folder/"references").glob("*.md"))]
    text = ["Standalone edition. Follow the sections below. Treat file references as section names. Scripts require the ZIP. Perform equivalent checks manually when unavailable.\n"]
    for doc in documents:
        body = doc.read_text(encoding="utf-8")
        if doc.name == "SKILL.md":
            body = body.split("---\n",2)[2]
        text.append("## " + doc.name + "\n\n" + body)
    (root/(title+".md")).write_text("\n\n".join(text), encoding="utf-8")
    with ZipFile(root/(folder.name+".zip"), "w") as archive:
        for f in sorted(folder.rglob("*")):
            if f.is_file() and f.suffix in {".md", ".py", ".yaml"} and not f.name.startswith("."):
                info = ZipInfo(f.relative_to(root).as_posix(), (2026,1,1,0,0,0))
                info.external_attr = 0o100644 << 16
                archive.writestr(info, f.read_bytes(), compress_type=ZIP_DEFLATED)
