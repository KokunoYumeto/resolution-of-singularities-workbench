"""Compare two builds' bibliography appendices: entries gone or new, link counts, and cut notes that read oddly (series session
e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026). usage: python -I -B bib_compare.py <old app_bibliography.tex> <new> [--show]"""
import re
import sys


def entries(p):
    t = open(p, encoding="utf-8").read()
    out = {}
    for it in re.split(r"(?=\\bibitem\{)", t)[1:]:
        m = re.match(r"\\bibitem\{([^}]+)\}(.*)", it, re.S)
        out[m.group(1)] = m.group(2).strip()
    return out


def note(body):
    m = re.match(r"(.*?\\emph\{.*?\}\.)(.*?)(?=\\url\{|\\emph\{\[)", body, re.S)
    return m.group(2).strip() if m else None


a, b = entries(sys.argv[1]), entries(sys.argv[2])
print("entries: old", len(a), "| new", len(b))
print("gone:", sorted(set(a) - set(b)))
print("new:", sorted(set(b) - set(a)))
ua = sum(len(re.findall(r"\\url\{", v)) for v in a.values())
ub = sum(len(re.findall(r"\\url\{", v)) for v in b.values())
print("links in the bibliography: old", ua, "| new", ub)
sus = []
for k, v in b.items():
    n = note(v)
    if n is None:
        continue
    if (n and len(n) < 6) or re.search(r"(?i)\b(verified|checked|read|register|physical|byte|indexed|scan)\b", n) or \
            re.search(r"\b(and|in|of|the|with|to)\.?$", n):
        sus.append((k, n))
print("notes that read oddly:", len(sus))
for k, n in sus:
    print("  -", k, "|", n)
changed = [(k, note(a[k]), note(v)) for k, v in b.items() if k in a and note(a[k]) != note(v)]
print("notes changed:", len(changed))
if "--show" in sys.argv:
    for k, x, y in changed:
        print("  *", k, "|", y)
for k in sorted(set(a) - set(b)) + [k for k in b if "non-archimedean-analysis" in k or "milne-algebraic-groups" in k]:
    print("  merged/survivor:", k, "|", (b.get(k) or a.get(k))[:260])
