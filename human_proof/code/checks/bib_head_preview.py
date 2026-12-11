"""Preview: cut each printed bibliography note of the RES_HUMAN_1 build to its bibliographic head (venue, year, version,
identifiers), dropping the run's lists of cited passages, which the provenance line at each statement already gives; and
list works printed twice under two titles (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026).
usage: python -I -B bib_head_preview.py <app_bibliography.tex> [--all]"""
import re
import sys
import unicodedata

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from v1_sections import bib_note_head  # noqa: E402

t = open(sys.argv[1], encoding="utf-8").read()
items = re.split(r"(?=\\bibitem\{)", t)[1:]
changed = []
works = []
for it in items:
    m = re.match(r"\\bibitem\{([^}]+)\}(.*)", it, re.S)
    key, body = m.group(1), m.group(2)
    m2 = re.match(r"(.*?\\emph\{(.*?)\}\.)(.*?)(?=\\url\{|\\emph\{\[)", body, re.S)
    if not m2:
        continue
    auth_title, title, note = m2.group(1), m2.group(2), m2.group(3).strip()
    head = bib_note_head(note.rstrip("."))
    if head != note.rstrip("."):
        changed.append((key, note, head))
    auth = auth_title[: auth_title.find("\\emph{")].strip(" ,")
    works.append((key, auth, title, note))

print("entries", len(items), "| notes cut to their head:", len(changed), "| empty after the cut:", sum(1 for c in changed if not c[2]))
for k, n, h in (changed if "--all" in sys.argv else changed[:25]):
    print("-", k, "\n    was:", n[:220], "\n    now:", h)


def norm(s):
    s = unicodedata.normalize("NFKD", re.sub(r"\\.|[{}$]", "", s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]+", " ", s).split()


print("\nworks under two titles (same first author surname, one title a prefix of the other):")
for i, (k1, a1, t1, _) in enumerate(works):
    for k2, a2, t2, _ in works[i + 1:]:
        s1, s2 = norm(a1)[:3], norm(a2)[:3]
        n1, n2 = norm(t1), norm(t2)
        if not n1 or not n2 or not (set(s1) & set(s2)):
            continue
        short, long_ = (n1, n2) if len(n1) <= len(n2) else (n2, n1)
        if len(short) >= 2 and long_[: len(short)] == short:
            print("  ", k1, "|", t1[:70], "||", k2, "|", t2[:70])
