"""Offline smoke tests for both installable archives."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
def run(*args, ok=True):
    done = subprocess.run([sys.executable, *args], capture_output=True, text=True)
    assert (done.returncode == 0) == ok, (args, done.stderr)

with tempfile.TemporaryDirectory() as tmp:
    for name in ("product-case-director", "figma-efficiency"):
        with ZipFile(root / (name+".zip")) as z:
            assert z.testzip() is None
            for path in z.namelist():
                assert path.startswith(name+"/") and ".." not in Path(path).parts
                assert z.read(path) == (root/path).read_bytes()
            z.extractall(tmp)
        folder = Path(tmp)/name
        body = (folder/"SKILL.md").read_text(encoding="utf-8")
        assert body.startswith("---\nname: "+name+"\ndescription: ")
        assert len(body.splitlines()[2]) < 1024 and body.splitlines()[3] == "---"
        for doc in folder.rglob("*.md"):
            for link in re.findall(r'\]\(([^)]+\.md)\)',doc.read_text(encoding="utf-8")):
                if "://" not in link:
                    assert (doc.parent/link).is_file(), link
        cache = folder/"scripts/cache.py"
        work = folder/"work"
        args = [work, "--source", "demo", "--scope", "10:20"]
        run(cache, "init", *args)
        assert len(list(work.iterdir())) == 6
        run(cache, "init", *args, ok=False)
        run(cache, "check", *args, ok=False)
        path = work/"screens.json"
        data = json.loads(path.read_text())
        data["items"] = [{"id":str(i),"device":"mobile","placements":[{"block":str(i),"treatment":"phone"}]} for i in range(1,18)]
        path.write_text(json.dumps(data))
        run(cache, "check", *args, "--phones")
        run(cache, "check", *args[:-1], "wrong", ok=False)
        data["items"][3]["placements"].append({"block":"10","treatment":"bare"})
        path.write_text(json.dumps(data))
        run(cache, "check", *args, "--phones", ok=False)
        if name == "product-case-director":
            run(folder/"scripts/select.py", "editorial", "--limit", "3")
        print(name, "passed")
