"""Count rows of the C6 run's registers (TOME_references.bib notes, LITERATURE.tsv, PROVENANCE.tsv) whose locator text runs one
cited passage into the next without a separator, or repeats a passage (series session e2b8ab5c, Claude Opus 5.5 at effort max,
11 Dec 2026). usage: python -I -B register_locator_runs.py <checkpoint.zip>"""
import re
import sys
import zipfile

LOC = (r"(?:\\S|Lemmas?|Propositions?|Theorems?|Corollar(?:y|ies)|Sections?|Chapters?|Definitions?|Remarks?|Examples?|"
       r"Exercises?|Appendix|pp?\.|Physical PDF)")
RUN = re.compile(r"\bpp?\.\s*\d+(?:\s*(?:-{1,3}|–)\s*\d+)?\s+" + LOC)
REP = re.compile(r"(.{12,}?)\s+\1")   # a passage of 12 or more characters printed twice in a row


def bad(s):
    return bool(RUN.search(s) or REP.search(s))


z = zipfile.ZipFile(sys.argv[1])
base = "SERIES_TOMES_REST/RES_HUMAN_1/"
bib = z.read(base + "TOME_references.bib").decode("utf-8", "replace")
notes = re.findall(r"note\s*=\s*\{(.*?)\},?\s*\n", bib)
print("TOME_references.bib notes:", len(notes), "| run together or repeated:", sum(1 for n in notes if bad(n)))
for name in ("LITERATURE.tsv", "PROVENANCE.tsv"):
    rows = z.read(base + name).decode("utf-8", "replace").splitlines()
    hits = [r for r in rows[1:] if bad(r)]
    print(name, "rows:", len(rows) - 1, "| run together or repeated:", len(hits))
    for r in hits[:3]:
        m = RUN.search(r) or REP.search(r)
        print("   e.g.", r[max(0, m.start() - 80):m.end() + 40].replace("\t", " | "))
