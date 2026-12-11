"""Replace the files and metadata of the human-proof monograph's Hexagon draft with those of the posting folder, then queue a
compile preview (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026). Never commits.
usage: python -I -B refresh_draft.py <posting_folder> [--no-preview]
The posting folder holds HEXAGON_STATE.json (draft id and its uploads), HEXAGON_METADATA.json and upload/ (written by
prepare_posting.py). Every recorded upload is deleted from the draft; res_human_1_v1.tex goes in as the main file, every other
file in upload/ as a source asset; the metadata is patched keeping the draft's stored author block."""
import json
import subprocess
import sys
from pathlib import Path

HX = Path("<local>/Documents/s6_pro_prompts_20261112_work/S6_HEXAGON_DEPOSITS_20261120")
post = Path(sys.argv[1])
state, meta, up = post / "HEXAGON_STATE.json", post / "HEXAGON_METADATA.json", post / "upload"
MAIN = "res_human_1_v1.tex"


def api(*args):
    r = subprocess.run([sys.executable, "-I", "-B", "hexagon_api.py", *map(str, args)], cwd=HX, capture_output=True, text=True)
    codes = [w for w in r.stdout.split() if w.isdigit() and len(w) == 3]
    return r.returncode, r.stdout, r.stderr


st = json.loads(state.read_text(encoding="utf-8"))
if st.get("draft_id") == "21cb8f12" or str(st.get("draft_id", "")).startswith("21cb8f12"):
    sys.exit("refusing: 21cb8f12 is the test draft")
old = st.get("uploads") or []
kept = []
for u in old:
    rc, out, err = api("delete-upload", state, u["id"])
    ok = ("HTTP 200" in out) or ("HTTP 204" in out) or ("HTTP 404" in out)
    print("delete", u["file"], "->", " ".join(l for l in out.splitlines() if l.startswith("HTTP"))[:40])
    if not ok:
        kept.append(u)
st["uploads"] = kept
state.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
if kept:
    sys.exit("some uploads were not deleted: %s" % [u["file"] for u in kept])
files = [up / MAIN] + sorted(f for f in up.iterdir() if f.is_file() and f.name != MAIN)
for f in files:
    args = ["upload", state, f] + ([] if f.name == MAIN else ["--asset"])
    rc, out, err = api(*args)
    print("upload", f.name, "->", " ".join(l.split(" of ")[0] if l.startswith("part") else l for l in out.splitlines()
                                            if l.startswith("HTTP") or l.startswith("part"))[:60])
    if rc:
        sys.exit("upload failed: %s\n%s\n%s" % (f.name, out[-800:], err[-400:]))
rc, out, err = api("patch-keep-author", state, meta)
print("metadata:", " ".join(l for l in out.splitlines() if l.startswith("HTTP"))[:40])
rc, out, err = api("verify-meta", state, meta)
diff = [l for l in out.splitlines() if "DIFFERENT" in l or "EMPTY" in l]
print("verify-meta:", "all fields the same" if not diff else diff)
if "--no-preview" not in sys.argv:
    rc, out, err = api("preview", state)
    print("preview:", " ".join(l for l in out.splitlines() if l.startswith("HTTP"))[:40],
          "| status", (out.split('"status": "')[1].split('"')[0] if '"status": "' in out else "?"))
