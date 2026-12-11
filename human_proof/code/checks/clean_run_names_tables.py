"""Run-name clean-up of the aggregated tables themselves (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026).

clean_run_names.py cleans Track A's batches before aggregation, and only fields that mention RES_HUMAN_1; credits merged from other
inputs (C6's priority locators, the definition and construction records) and bare run names ("and C5/C6 SC branch refinement")
reach the tables untouched. This pass applies the same rules, plus the bare-run rule, to every printed field of
aggregated/PROVENANCE_MASTER.tsv, METHOD_CREDITS.tsv and DEFINITION_CREDITS.json. Run after dedupe_aggregate_bib.py:

    python -I -B clean_run_names_tables.py <monograph_work> [--write]

With --write it backs each changed file up as <name>.before_run_names_tables and logs the changes to
aggregated/RUN_NAME_REWRITES_TABLES.tsv.
"""
import csv
import json
import pathlib
import re
import shutil
import sys

csv.field_size_limit(10 ** 9)
A = pathlib.Path(sys.argv[1]) / "aggregated"
WRITE = "--write" in sys.argv

NAME = r"(?:\\text(?:it|tt|sf|rm|bf)\{RES\\?_HUMAN\\?_1\}|RES\\?_HUMAN\\?_1)"
CHAPS = r"\s*(?:Chs?\.|Chapters?)~?\s*\d+(?:\.\d+)?(?:\s*(?:,|and|--|–)\s*\d+(?:\.\d+)?)*"
RUNS = r"\s*(?:CP\d+|C[1-6](?:/C[1-6])*)(?:\s*(?:checkpoint|cp)~?\s*\d+)?"
RULES = [
    (re.compile(r"\bthe\s+" + NAME + RUNS + r"\s+audits?"), "the earlier audits of this article"),
    (re.compile(NAME + CHAPS), "this article"),
    (re.compile(NAME + RUNS + r"\b"), "this article"),
    (re.compile(NAME), "this article"),
    (re.compile(r"\\texttt\{[A-Za-z0-9_\\]+\.tex\}"), "this article"),
    (re.compile(r"\bC[1-6](?:/(?:\\allowbreak\{\})?C[1-6])+\s+(SC branch(?: refinement)?|reconstruction)\b"), r"the \1 of this article"),
]
FIELDS = ("credit_line_tex", "proof_method_line_tex", "method_line_tex", "relation_detail", "chapter_opening_tex",
          "human_sources", "ai_origin_source", "definition_line_tex", "construction_line_tex")


def balanced(s):
    depth, i = 0, 0
    while i < len(s):
        if s[i] == "\\":
            i += 2
            continue
        depth += {"{": 1, "}": -1}.get(s[i], 0)
        if depth < 0:
            return False
        i += 1
    return depth == 0


def clean(t):
    new = t
    for rx, rep in RULES:
        new = rx.sub(rep, new)
    new = re.sub(r"this article(?:(?:\s+and\s+|,\s*|;\s*|\s+)this article)+", "this article", new)
    new = re.sub(r"this article\s*\(this article\)", "this article", new)
    new = re.sub(r"\(this article\)\s*\(", "(", new)
    new = re.sub(r"\bthe this article\b", "this article", new)
    if balanced(t) and not balanced(new):
        return t
    return new


log = []
for name in ("PROVENANCE_MASTER.tsv", "METHOD_CREDITS.tsv"):
    p = A / name
    if not p.is_file():
        continue
    raw = p.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.split(nl)
    if lines and lines[-1] == "":
        lines.pop()
    rows = [ln.split("\t") for ln in lines]
    head = rows[0]
    idx = [i for i, h in enumerate(head) if h in FIELDS]
    changed = 0
    for r in rows[1:]:
        for i in idx:
            if i < len(r) and r[i]:
                new = clean(r[i])
                if new != r[i]:
                    log.append((name, r[0] if r else "", head[i], r[i], new))
                    r[i] = new
                    changed += 1
    print(name, "fields changed:", changed)
    if changed and WRITE:
        shutil.copy2(p, p.with_name(name + ".before_run_names_tables"))
        p.write_bytes((nl.join("\t".join(r) for r in rows) + nl).encode("utf-8"))

p = A / "DEFINITION_CREDITS.json"
if p.is_file():
    d = json.loads(p.read_text(encoding="utf-8"))
    items = d if isinstance(d, list) else [x for v in d.values() if isinstance(v, list) for x in v]
    changed = 0
    for r in items:
        if not isinstance(r, dict):
            continue
        for k in FIELDS:
            if isinstance(r.get(k), str):
                new = clean(r[k])
                if new != r[k]:
                    log.append((p.name, r.get("label") or r.get("label_or_anchor") or "", k, r[k], new))
                    r[k] = new
                    changed += 1
    print(p.name, "fields changed:", changed)
    if changed and WRITE:
        shutil.copy2(p, p.with_name(p.name + ".before_run_names_tables"))
        p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")

if WRITE and log:
    with open(A / "RUN_NAME_REWRITES_TABLES.tsv", "w", encoding="utf-8", newline="\n") as fh:
        fh.write("file\tlabel\tfield\told\tnew\n")
        for row in log:
            fh.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in row) + "\n")
for row in log[:6]:
    print(" ", row[0], row[1], row[2], "|", row[3][:110], "\n     ->", row[4][:110])
