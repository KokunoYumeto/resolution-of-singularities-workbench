"""List bibliography entries of the RES_HUMAN_1 build where one cited passage runs into the next without a separator (a page
followed directly by another locator: "pp. 13--14 \\S 2.2", "p. 107 p. 73"), or where a passage is printed twice (series
session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026).
usage: python -I -B bib_locator_runs.py <app_bibliography.tex> [--all]"""
import re
import sys

t = open(sys.argv[1], encoding="utf-8").read()
items = re.split(r"(?=\\bibitem\{)", t)[1:]
LOC = (r"(?:\\S|Lemmas?|Propositions?|Theorems?|Corollar(?:y|ies)|Sections?|Chapters?|Definitions?|Remarks?|Examples?|"
       r"Exercises?|Appendix|pp?\.|Physical PDF)")
RUN = re.compile(r"\bpp?\.\s*\d+(?:\s*-{1,3}\s*\d+)?\s+" + LOC)
runs, reps = [], []
for it in items:
    m = re.match(r"\\bibitem\{([^}]+)\}(.*)", it, re.S)
    key, body = m.group(1), m.group(2)
    text = re.sub(r"\\url\{[^}]*\}", "", body)
    if RUN.search(text):
        runs.append((key, text.strip()))
    chunks = [c.strip(" .") for c in re.split(r",\s+|;\s+", text) if len(c.strip(" .")) > 12]
    if len(chunks) != len(set(chunks)):
        reps.append((key, text.strip()))
print("entries", len(items), "| a page run into the next locator:", len(runs), "| a passage printed twice:", len(reps))
for k, n in (runs if "--all" in sys.argv else runs[:10]):
    print("-", k, "|", n[:300])
for k, n in reps[:10]:
    print("= rep", k, "|", n[:300])
