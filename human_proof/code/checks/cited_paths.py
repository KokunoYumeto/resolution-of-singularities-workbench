"""List the record files that the edition's guide and appendices print, and whether each is in a C6 checkpoint zip.
Series session e2b8ab5c (Claude Opus 5.5 at effort max), 11 Dec 2026.
usage: python -I -B cited_paths.py <deposit_dir> <checkpoint.zip>"""
import re
import sys
import zipfile
from pathlib import Path

dep, zp = Path(sys.argv[1]), sys.argv[2]
BS = chr(92)
text = ""
for f in ("guide.tex", "app_provenance.tex", "app_exploring.tex", "app_errata.tex", "app_chapmap.tex"):
    p = dep / f
    if p.is_file():
        text += p.read_text(encoding="utf-8") + "\n"
text = text.replace(BS + "allowbreak{}", "").replace(BS + "_", "_")
paths = set()
for m in re.finditer(re.escape(BS) + r"(?:texttt|path|url|nolinkurl)\{([^{}]+)\}", text):
    s = m.group(1).strip()
    for piece in re.split(r"[\s,;]+", s):
        piece = piece.strip("().")
        if re.search(r"\.(tsv|md|tex|json|py|lean|txt|pdf|csv)$", piece) or ("/" in piece and not piece.startswith("http")):
            paths.add(piece)
names = zipfile.ZipFile(zp).namelist()
base = "SERIES_TOMES_REST/"
found, missing = [], []
for p in sorted(paths):
    hits = [n for n in names if n == base + p or n.endswith("/" + p) or n == p]
    (found if hits else missing).append((p, hits[:2]))
print("cited paths:", len(paths), "| in the checkpoint:", len(found), "| not found:", len(missing))
for p, h in found:
    print("  FOUND", p, "->", h[0] if h else "")
for p, _ in missing:
    print("  MISSING", p)
