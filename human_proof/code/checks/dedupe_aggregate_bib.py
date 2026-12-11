"""One key per work in the aggregated records the build reads (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026).

aggregate_tracks.py merges bibliographies by key, so works that the cleaned Track A rows hold under one key come back under a
second key from A_00 and from the checkpoint-02 priority locators. This step, run after aggregate_tracks.py and before
build_v1.py, keeps one entry per work and rewrites every \\cite key in the files the build reads:

    python -I -B dedupe_aggregate_bib.py <monograph_work> [--write]

Files: aggregated/NEW_BIBLIOGRAPHY.json, aggregated/PROVENANCE_MASTER.tsv (credit_line_tex, proof_method_line_tex),
aggregated/METHOD_CREDITS.tsv (method_line_tex), track_a/results/A_00_history_of_problem.tex. Each changed file is backed up as
<name>.before_dedupe (once; an existing backup is kept). The key map goes to aggregated/BIB_KEY_MAP.tsv.
"""
import csv
import json
import pathlib
import re
import shutil
import sys
import unicodedata

csv.field_size_limit(10 ** 9)
M = pathlib.Path(sys.argv[1])
WRITE = "--write" in sys.argv
AGG = M / "aggregated"
CANON = M / "track_a" / "cleaned" / "CANONICAL_BIBLIOGRAPHY.json"


sys.path.insert(0, str(M.parent))
from v1_sections import _tex_accents_to_unicode  # noqa: E402


def norm(s):
    s = _tex_accents_to_unicode(s or "").replace("ß", "ss")
    s = re.sub(r"\\[`'\"^~=.uvHckb]\{?([A-Za-z])\}?", r"\1", s)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"\W+", " ", s).strip().lower()
    # German umlauts written as oe/ae/ue ("Koerper", "Ueber") are the same title as "Körper", "Über"
    return s.replace("oe", "o").replace("ae", "a").replace("ue", "u")


def bucket(b):
    a = re.split(r",| and ", (b.get("authors") or "").strip())[0].split()
    return (norm(a[-1]) if a else "", norm(b.get("title"))[:60], str(b.get("year") or "").strip())


# Titles as their authors printed them (11 Dec 2026): Gemini's records spell some German titles in ASCII, and the build keeps the
# longer of two spellings of one title, so "Koerper" beat "Körper"; and maths in a title must be in math mode.
TITLE_FIXES = [
    (re.compile(r"\bvom Grad p\^n\b"), "vom Grad $p^n$"),
    (re.compile(r"\bCharakteristik p\b"), "Charakteristik $p$"),
    (re.compile(r"\bRestklassenkoerper\b"), "Restklassenkörper"),
    (re.compile(r"\bKoerper\b"), "Körper"),
    (re.compile(r"^(?:Ueber|Uber)\b"), "Über"),
]
bib = json.loads((AGG / "NEW_BIBLIOGRAPHY.json").read_text(encoding="utf-8"))
title_fixes = 0
for b in bib:
    t0 = b.get("title") or ""
    t = t0
    for rx, rep in TITLE_FIXES:
        t = rx.sub(rep, t)
    if t != t0:
        b["title"] = t
        title_fixes += 1
    outside = re.sub(r"\$[^$]*\$", "", t)
    if re.search(r"(?<!\\)[\^_]", outside):
        print("TITLE WITH ^ OR _ OUTSIDE MATH:", b.get("key"), "|", t[:120])
canon_keys = {b["key"] for b in json.loads(CANON.read_text(encoding="utf-8"))} if CANON.exists() else set()
groups = {}
for b in bib:
    groups.setdefault(bucket(b), []).append(b)
key_map, kept = {}, []
for g in groups.values():
    pref = [b for b in g if b["key"] in canon_keys] or sorted(g, key=lambda b: (len(b["key"]), b["key"]))
    keep = dict(pref[0])
    for b in g:   # the fullest author list and venue of the group ("Emil Artin and Otto Schreier" over "E. Artin and O. Schreier")
        for fld in ("authors", "venue"):
            if len(str(b.get(fld) or "")) > len(str(keep.get(fld) or "")):
                keep[fld] = b[fld]
    kept.append(keep)
    for b in g:
        if b["key"] != keep["key"]:
            key_map[b["key"]] = keep["key"]
print("titles corrected:", title_fixes)

CITE = re.compile(r"(\\cite[tp]?\*?(?:\[[^\]]*\])?\{)([^}]*)(\})")


def rewrite(tex):
    def one(m):
        keys = [k.strip() for k in m.group(2).split(",")]
        out = []
        for k in keys:
            k2 = key_map.get(k, k)
            if k2 not in out:
                out.append(k2)
        return m.group(1) + ",".join(out) + m.group(3)
    return CITE.sub(one, tex or "")


changes = {}


def backup(p):
    b = p.with_name(p.name + ".before_dedupe")
    if not b.exists():
        shutil.copy2(p, b)


for name, cols in (("PROVENANCE_MASTER.tsv", ("credit_line_tex", "proof_method_line_tex")), ("METHOD_CREDITS.tsv", ("method_line_tex",))):
    p = AGG / name
    with open(p, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
        fields = list(rows[0].keys()) if rows else []
    n = 0
    for r in rows:
        for c in cols:
            new = rewrite(r.get(c))
            if new != (r.get(c) or ""):
                r[c] = new
                n += 1
    changes[name] = n
    if WRITE and n:
        backup(p)
        with open(p, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)

hist = M / "track_a" / "results" / "A_00_history_of_problem.tex"
if hist.exists():
    t = hist.read_text(encoding="utf-8")
    new = rewrite(t)
    changes[hist.name] = int(new != t)
    if WRITE and new != t:
        backup(hist)
        hist.write_text(new, encoding="utf-8")

changes["NEW_BIBLIOGRAPHY.json entries"] = "%d -> %d" % (len(bib), len(kept))
if WRITE:
    backup(AGG / "NEW_BIBLIOGRAPHY.json")
    (AGG / "NEW_BIBLIOGRAPHY.json").write_text(json.dumps(sorted(kept, key=lambda b: b["key"]), indent=2, ensure_ascii=False), encoding="utf-8")
    with open(AGG / "BIB_KEY_MAP.tsv", "w", encoding="utf-8") as fh:
        fh.write("duplicate_key\tkept_key\n" + "".join("%s\t%s\n" % kv for kv in sorted(key_map.items())))
print("duplicate keys mapped:", len(key_map), "| changes:", changes, "| written" if WRITE else "| count only")
