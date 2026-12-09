"""Build Cindy Terminal v2 (index.html) from template.html and the locked CINDER data.

Run: python3 "Cindy Terminal v2/build.py"   (from /Volumes/T7/AUSSEF)

Nothing is re-estimated. Ranks and outlines are copied from TOOL/data.json, which TOOL/build_data.py builds from
locked result files only (CINDER v2, Experiment 65). The 2026-27 list hash is checked against
Experiment 57_forward_test/B_2026_27_v2/FREEZE_v2.txt before anything is written.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "TOOL" / "data.json"
FREEZE = ROOT / "Experiment 57_forward_test" / "B_2026_27_v2" / "FREEZE_v2.txt"
WATCH = ROOT / "Experiment 57_forward_test" / "B_2026_27_v2" / "WATCH_LIST_2026_CINDER_v2.csv"

d = json.loads(SRC.read_text())

# 1. The 2026-27 list must be the frozen one.
frozen = [l.split()[0] for l in FREEZE.read_text().splitlines() if l.strip().endswith("WATCH_LIST_2026_CINDER_v2.csv")][0]
assert d["seasons"]["2026-27"]["sha"] == frozen, "2026-27 list in TOOL/data.json is not the frozen list"
if WATCH.exists():
    assert hashlib.sha256(WATCH.read_bytes()).hexdigest() == frozen, "watch list file changed since freeze"

# 2. Slim the data to what the terminal shows.
shapes = [{k: s[k] for k in ("id", "name", "st", "d", "cx", "cy", "uninc")} for s in d["geo"]["shapes"]]
out = {
    "geo": {"w": d["geo"]["w"], "h": d["geo"]["h"], "shapes": shapes},
    "seasons": {k: {kk: v[kk] for kk in ("rank", "n", "n_watch", "per_state", "sha")} for k, v in d["seasons"].items()},
    "black_summer": d["black_summer"],
    "forward": {k: d["forward"][k] for k in ("n_councils", "n_damaged", "homes", "damaged")},
    "facts": d["facts"],
    "built_from": "TOOL/data.json (sha256 " + hashlib.sha256(SRC.read_bytes()).hexdigest()[:12] + ")",
}

html = (HERE / "template.html").read_text()
assert "/*__DATA__*/null" in html
html = html.replace("/*__DATA__*/null", json.dumps(out, separators=(",", ":")))
(HERE / "index.html").write_text(html)
print("wrote", HERE / "index.html", f"{len(html)/1024:.0f} KB; 2026-27 hash ok:", frozen[:12])
