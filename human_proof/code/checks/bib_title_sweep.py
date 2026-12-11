"""Sweep a built bibliography for titles a reader would see as broken (series session e2b8ab5c, 11 Dec 2026).

    python -I -B bib_title_sweep.py <app_bibliography.tex>

Reports: German titles spelling umlauts as oe/ae/ue; ^ or _ outside math in a title; entries printed with no title or with
"Unknown author"; the same title printed twice.
"""
import collections
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1], encoding="utf-8").read()
items = re.findall(r"\\bibitem\{([^}]*)\}(.*)", t)
GERMAN = re.compile(r"\b(der|die|das|und|über|ueber|zur|zum|einer|eines|mit|von|vom|Theorie|Körper|Koerper|Zahlen|Ringe)\b")
SKIP = {"quelques", "question", "questions", "unique", "uniques", "queue", "aequatio", "aequationum", "michael", "israel", "raphael",
        "samuel", "manuel", "emanuel", "duel", "fuel", "cruel", "continue", "continued", "value", "values", "valued", "issue",
        "true", "residue", "residues", "argue", "unequal", "sequel", "goethe", "boehm", "poems", "does", "shoe", "phoenix",
        "aerospace", "algebraic", "israel", "rafael", "joel", "noel", "zoe", "chloe", "manuela", "samuelson", "gruenberg"}
print("bibliography items:", len(items))
n = 0
for k, rest in items:
    m = re.search(r"\\emph\{((?:[^{}]|\{[^{}]*\})*)\}", rest)
    title = m.group(1) if m else ""
    if GERMAN.search(title):
        hits = [w for w in re.findall(r"\b\w+\b", title) if re.search(r"oe|ae|ue", w, re.I) and w.lower() not in SKIP]
        if hits:
            n += 1
            print("  UMLAUT", k[:55], "|", title[:120], "|", hits)
print("German titles spelling umlauts as oe/ae/ue:", n)
n = 0
for k, rest in items:
    m = re.search(r"\\emph\{((?:[^{}]|\{[^{}]*\})*)\}", rest)
    title = m.group(1) if m else ""
    plain = re.sub(r"\$[^$]*\$|\\\(.*?\\\)", "", title)
    if re.search(r"(?<!\\)[\^_]", plain):
        n += 1
        print("  MATH", k[:55], "|", title[:140])
print("titles with ^ or _ outside math:", n)
untitled = [k for k, rest in items if "\\emph{" not in rest]
unknown = [k for k, rest in items if "Unknown author" in rest]
print("entries with no title:", len(untitled), untitled[:6], "| with 'Unknown author':", len(unknown), unknown[:6])
g = collections.defaultdict(list)
for k, rest in items:
    m = re.search(r"\\emph\{((?:[^{}]|\{[^{}]*\})*)\}", rest)
    if m:
        g[re.sub(r"\W+", " ", m.group(1)).strip().lower()[:60]].append(k)
d = {x: v for x, v in g.items() if len(v) > 1 and x}
print("titles printed more than once:", len(d))
for x, v in list(d.items())[:15]:
    print("  TWICE", x[:60], "|", v)
# the order: first authors' names as printed, every 40th entry, and any doubled period
heads = [re.split(r",| and ", rest.strip())[0][:30] for k, rest in items]
print("order sample:", " | ".join(heads[::40]))
print("entries with '..' before a link:", sum(1 for k, rest in items if re.search(r"\.\.\s*\\url", rest)))
spaced = [k for k, rest in items if re.search(r"\\ss\{\} [a-z]", rest)]
print("titles with a space after \\ss{}:", len(spaced), spaced[:3])
