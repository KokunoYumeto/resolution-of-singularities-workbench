"""Fit of a build's parts against a reference build's part membership (series session e2b8ab5c, 11 Dec 2026).
usage: python -I -B part_fit_ref.py <reference_out_dir> <out_dir>"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part_drift import best_cut  # noqa: E402

def rows(d):
    r = list(csv.DictReader(open(Path(d) / "ORDER.tsv", encoding="utf-8"), delimiter="\t"))
    r.sort(key=lambda x: int(x["new_pos"]))
    return r

ref, new = rows(sys.argv[1]), rows(sys.argv[2])
member = {r["unit"]: r["part_title"] for r in ref}
order = []
for r in ref:
    if r["part_title"] not in order:
        order.append(r["part_title"])
seq = [member.get(r["unit"], "?") for r in new]
built = [r["part_title"] for r in new]
print("as built: %d of %d chapters in their reference part" % (sum(a == b for a, b in zip(seq, built)), len(new)))
sc, cuts = best_cut(seq, order)
print("best contiguous cut in the reference's part order: %d of %d" % (sc, len(new)))
for t, a, b in cuts:
    strays = [new[i]["chapter_title"][:38] + " [" + seq[i].split()[0] + "]" for i in range(a - 1, b) if seq[i] != t]
    print("  %3d-%3d %-45s %2d of %2d | strays: %s" % (a, b, t[:45], (b - a + 1) - len(strays), b - a + 1, "; ".join(strays)[:300]))
