"""Wait for Hexagon's compile preview of the RES_HUMAN_1 draft, then save its PDF and count its pages and links, and compare
the page count with our own build (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026). Never commits.
usage: python -I -B wait_preview.py <posting_folder> <our_hexagon_pdf> [max_minutes]"""
import re
import subprocess
import sys
import time
from pathlib import Path

HX = Path("<local>/Documents/s6_pro_prompts_20261112_work/S6_HEXAGON_DEPOSITS_20261120")
post = Path(sys.argv[1])
ours = Path(sys.argv[2])
limit = float(sys.argv[3]) if len(sys.argv) > 3 else 60
state = post / "HEXAGON_STATE.json"


def api(*args):
    r = subprocess.run([sys.executable, "-I", "-B", "hexagon_api.py", *map(str, args)], cwd=HX, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def field(block, name):
    m = re.search(r'"%s":\s*("([^"]*)"|null|true|false|-?\d+)' % name, block)
    if not m:
        return None
    return m.group(2) if m.group(2) is not None else m.group(1)


t0 = time.time()
while True:
    rc, out, err = api("get", state, "preview")
    m = re.search(r'"preview":\s*\{(.*?)\}', out, re.S)
    block = m.group(1) if m else ""
    st = field(block, "status")
    if st not in ("running", "queued", None):
        break
    if time.time() - t0 > limit * 60:
        print("preview still", st, "after", limit, "minutes")
        sys.exit(1)
    time.sleep(60)

print("preview:", st, "| created", field(block, "createdAt"), "| completed", field(block, "completedAt"),
      "| errorCode", field(block, "errorCode"), "| message", field(block, "message"), "| pdf bytes", field(block, "pdfSizeBytes"))
if st != "succeeded" or field(block, "hasPdf") != "true":
    sys.exit(2)

import pypdf  # noqa: E402

out_pdf = post / "HEXAGON_PREVIEW.pdf"
rc, out, err = api("pdf", state, out_pdf)
print(out.strip()[:200])


def count(path):
    r = pypdf.PdfReader(str(path))
    links = 0
    for pg in r.pages:
        for a in pg.get("/Annots") or []:
            if a.get_object().get("/Subtype") == "/Link":
                links += 1
    return len(r.pages), links


hp, hl = count(out_pdf)
op, ol = count(ours)
print("Hexagon's PDF: pages %d, links %d | our build: pages %d, links %d | pages %s" % (hp, hl, op, ol, "EQUAL" if hp == op else "DIFFER"))
