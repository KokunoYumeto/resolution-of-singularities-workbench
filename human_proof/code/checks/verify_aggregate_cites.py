"""Every \\cite key in the aggregated printed lines resolves, and no work is listed twice (series session e2b8ab5c, 11 Dec 2026).

    python -I -B verify_aggregate_cites.py <monograph_work> [<built app_bibliography.tex>]
"""
import collections
import csv
import json
import pathlib
import re
import sys
import unicodedata

csv.field_size_limit(10 ** 9)
M = pathlib.Path(sys.argv[1])
AGG = M / "aggregated"
CITE = re.compile(r"\\cite[tp]?\*?(?:\[[^\]]*\])?\{([^}]*)\}")


def norm(s):
    s = re.sub(r"\\[`'\"^~=.uvHckb]\{?([A-Za-z])\}?", r"\1", s or "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"\W+", " ", s).strip().lower()


items = json.loads((AGG / "NEW_BIBLIOGRAPHY.json").read_text(encoding="utf-8"))
keys = {x["key"] for x in items}
groups = collections.defaultdict(list)
for x in items:
    a = re.split(r",| and ", (x.get("authors") or "").strip())[0].split()
    groups[(norm(a[-1]) if a else "", norm(x.get("title"))[:60], str(x.get("year") or ""))].append(x["key"])
dups = {k: v for k, v in groups.items() if len(v) > 1}

miss, work_keys, n_cites = collections.Counter(), collections.Counter(), 0
for name, cols in (("PROVENANCE_MASTER.tsv", ("credit_line_tex", "proof_method_line_tex")), ("METHOD_CREDITS.tsv", ("method_line_tex",))):
    with open(AGG / name, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            for c in cols:
                for m in CITE.finditer(r.get(c) or ""):
                    for k in (x.strip() for x in m.group(1).split(",")):
                        if not k:
                            continue
                        n_cites += 1
                        if k.startswith("work:"):
                            work_keys[k] += 1
                        elif k not in keys:
                            miss[k] += 1
print("bibliography entries:", len(items), "| works listed twice:", len(dups), list(dups.values())[:5])
print("cites in printed lines:", n_cites, "| unresolved (not work:*):", sum(miss.values()), miss.most_common(8))
print("work:* keys cited (resolved by the edition's own bibliography):", len(work_keys), work_keys.most_common(4))

if len(sys.argv) > 2:
    t = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
    items2 = re.findall(r"\\bibitem\{([^}]*)\}\s*(.{0,220})", t)
    g2 = collections.defaultdict(list)
    for k, rest in items2:
        title = re.search(r"\\emph\{([^}]*)\}", rest)
        g2[norm(title.group(1) if title else rest)[:50]].append(k)
    d2 = {k: v for k, v in g2.items() if len(v) > 1 and k}
    print("built bibliography:", len(items2), "items | titles printed twice:", len(d2))
    for k, v in list(d2.items())[:10]:
        print("   ", k[:50], v)
