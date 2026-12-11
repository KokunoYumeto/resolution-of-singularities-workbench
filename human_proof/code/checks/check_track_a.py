"""Structural check of Gemini's Track A provenance rows (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026).

Usage: python -I -B check_track_a.py <track_a/results folder> [<out.json>]
Checks, over every finished batch A_01..A_24:
  a) every human source of a row is cited (\\cite{key}) in its printed credit line or method line;
  b) every \\cite key in a printed line is in some batch bibliography;
  c) bibliography entries agree across batches (same key, same work; same work, one key);
  d) every human-source locator names a numbered place (Thm., Prop., p., Section, eq., Tag, ...);
  e) method lines that claim derivation ("follows", "adapted from", "taken from", ...) for rows whose relation is only a shared idea or method;
  f) AI-origin rows: the AI source named, and whether the printed line cites a bibliography entry for it;
  g) labels unique across batches;
  h) origin and relation consistent.
"""
import collections
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
files = sorted(f for f in V.glob("A_*.json") if re.fullmatch(r"A_\d\d\.json", f.name) and f.name != "A_00.json")

CITE = re.compile(r"\\cite[tp]?\*?(?:\[[^\]]*\])?\{([^}]*)\}")
NUMBERED = re.compile(r"(Thm|Theorem|Prop|Lem|Lemma|Cor|Def|Rem|Ex|Exp|Expos|Prob|Chap|Ch\.|Sec|\\S|§|p\.|pp\.|eq\.|\(\d|Tag|Satz|S[aä]tze|Th\.|Appendix|App\.|Fact|Claim|Step|Example|Exercise|Proposition|Corollary|Definition|Remark|Section|Chapter|Part|Book|Vol|art\.|no\.|n°)", re.I)
DERIVE = re.compile(r"\b(follows|following|adapted from|taken from|derived from|reproduces|after the proof of|is the proof of|as in the proof of)\b", re.I)

bib = {}            # key -> (authors, title, year, file)
bib_conflicts = []
rows = []
for f in files:
    d = json.load(open(f, encoding="utf-8"))
    for b in d.get("bibliography", []):
        k = b.get("key", "")
        sig = (re.split(r",| and ", b.get("authors", "").strip())[0].split()[-1:] and re.split(r",| and ", b.get("authors", "").strip())[0].split()[-1], re.sub(r"\W+", " ", b.get("title", "")).strip().lower(), str(b.get("year", "")).strip())
        if k in bib and bib[k][:3] != sig:
            bib_conflicts.append((k, bib[k], sig, f.name))
        bib.setdefault(k, sig + (f.name,))
    for r in d.get("statements", []):
        rows.append((f.name, r))

by_work = collections.defaultdict(set)
for k, (a, t, y, fn) in bib.items():
    by_work[(t, y)].add(k)
same_work_two_keys = {w: ks for w, ks in by_work.items() if len(ks) > 1}

issues = collections.defaultdict(list)
labels = collections.Counter()
for fn, r in rows:
    lab = r.get("label", "")
    labels[lab] += 1
    printed = (r.get("credit_line_tex") or "") + " " + (r.get("proof_method_line_tex") or "")
    cited = set()
    for m in CITE.finditer(printed):
        cited.update(x.strip() for x in m.group(1).split(",") if x.strip())
    hs = r.get("human_sources") or []
    for h in hs:
        k = h.get("bibkey", "")
        if k and k not in cited:
            issues["a_human_source_not_cited"].append((fn, lab, k))
        loc = (h.get("locator") or "").strip()
        if not loc:
            issues["d_locator_empty"].append((fn, lab, k))
        elif not NUMBERED.search(loc):
            issues["d_locator_vague"].append((fn, lab, k, loc[:80]))
        if "online" in loc.lower() or "section level" in loc.lower():
            issues["d_locator_online_or_section_level"].append((fn, lab, k, loc[:80]))
    for k in cited:
        if k not in bib:
            issues["b_cite_not_in_bibliography"].append((fn, lab, k))
    rel, cat = r.get("relation", ""), r.get("origin_category", "")
    ml = r.get("proof_method_line_tex") or ""
    if rel in ("same_idea_or_method", "standard"):
        for m in DERIVE.finditer(ml):
            tail = ml[m.end():m.end() + 6].lower()
            head = ml[max(0, m.start() - 4):m.start()].lower()
            if m.group(0).lower() == "follows" and (tail.startswith(" from") or head.endswith("it ")):
                continue   # logical consequence, not a claim of derivation
            issues["e_derivation_wording_on_method_precedent"].append((fn, lab, rel, m.group(0), ml[max(0, m.start() - 60):m.end() + 140]))
            break
    if cat in ("ai_origin", "both"):
        if not (r.get("ai_origin_source") or "").strip():
            issues["f_ai_source_missing"].append((fn, lab))
        if "AI" not in printed:
            issues["f_ai_not_in_printed_line"].append((fn, lab))
        if cat == "ai_origin" and not cited:
            issues["f_ai_origin_printed_without_any_cite"].append((fn, lab))
    if cat == "human_source" and rel == "no_human_source_found":
        issues["h_human_origin_but_no_source_found"].append((fn, lab))
    if cat == "ai_origin" and rel in ("same_result", "standard"):
        issues["h_ai_origin_but_known_result"].append((fn, lab, rel))
    if cat in ("human_source", "both") and not hs:
        issues["h_human_origin_without_sources"].append((fn, lab))
    if not (r.get("credit_line_tex") or "").strip():
        issues["credit_line_empty"].append((fn, lab))

dups = {l: c for l, c in labels.items() if c > 1}
print("batches:", [f.name for f in files], "| rows:", len(rows), "| distinct labels:", len(labels), "| bibliography keys:", len(bib))
print("origin:", dict(collections.Counter(r["origin_category"] for _, r in rows)))
print("c) same key, different work:", len(bib_conflicts), "| same work, several keys:", len(same_work_two_keys))
for x in bib_conflicts[:6]:
    print("   ", x)
for w, ks in list(same_work_two_keys.items())[:6]:
    print("   ", w, sorted(ks))
print("g) labels in more than one batch:", len(dups), list(dups.items())[:8])
for k in sorted(issues):
    print(k, len(issues[k]))
    for x in issues[k][:5]:
        print("    ", x)
if OUT:
    OUT.write_text(json.dumps({"issues": issues, "bib_conflicts": bib_conflicts,
                               "same_work_two_keys": {" | ".join(w): sorted(ks) for w, ks in same_work_two_keys.items()},
                               "duplicate_labels": dups}, ensure_ascii=False, indent=1, default=list), encoding="utf-8")
