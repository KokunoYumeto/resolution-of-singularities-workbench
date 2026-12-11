"""Track A by Claude: the statements of the human proof that have no provenance decision yet, with every piece of evidence
for each (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026; the user, ~22:3x UTC: no waiting for Gemini or
C6, no sub-agents, V1 quality today).

Active statements: records/C6/PRINT_BINDINGS.tsv of the checkpoint (what the build counts). Decided: the statement rows of
monograph_work/aggregated/PROVENANCE_MASTER.tsv (Gemini's Track A, A_01-A_11) and of claude_track_a/results/*.json (ours).
For each undecided statement: its chapter, number and title; the statement's TeX (PRINT_BINDINGS lines); the proof that follows;
the human sources C6 itself read for it (RES_HUMAN_1/PROVENANCE.tsv: names, work, locator, what is new and whose, the reading
receipt); the batch's existing leads (track_a/batches); every \\cite in the statement and proof, with the text after it.
Writes claude_track_a/work/W_NNN.md (about 30 statements each, in book order) and claude_track_a/UNDECIDED.json.
Usage: python -I -B track_a_claude_prep.py <checkpoint zip>"""
import csv
import glob
import io
import json
import os
import re
import sys
import zipfile

sys.stdout.reconfigure(encoding="utf-8")
BASE = "<local>/Documents_bulk/res_human_1_hexagon_v1"
WORK = BASE + "/monograph_work"
OUT = BASE + "/claude_track_a"
os.makedirs(OUT + "/work", exist_ok=True)
os.makedirs(OUT + "/results", exist_ok=True)
z = zipfile.ZipFile(sys.argv[1])
R = "SERIES_TOMES_REST/"


def tsv(name):
    return list(csv.DictReader(io.StringIO(z.read(R + name).decode("utf-8")), delimiter="\t"))


pb = tsv("records/C6/PRINT_BINDINGS.tsv")
prov = tsv("RES_HUMAN_1/PROVENANCE.tsv")
by_label = {}
for r in prov:
    m = re.search(r"\[([^\]]+)\]\s*$", r["statement"].strip())
    if m:
        by_label.setdefault(m.group(1), []).append(r)
decided = set()
with open(WORK + "/aggregated/PROVENANCE_MASTER.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r.get("relation") != "method":
            decided.add(r["label"].strip())
for p in glob.glob(OUT + "/results/*.json"):
    for s in json.load(open(p, encoding="utf-8")).get("statements", []):
        decided.add(s["label"])
leads = {}
for p in glob.glob(WORK + "/track_a/batches/A_*.json"):
    for s in json.load(open(p, encoding="utf-8"))["statements"]:
        if s.get("existing_leads"):
            leads[s["label"]] = s["existing_leads"]

chap_cache = {}


def chapter_lines(src):
    if src not in chap_cache:
        chap_cache[src] = z.read(R + src).decode("utf-8").split("\n")
    return chap_cache[src]


def proof_after(lines, last):
    """the proof environment that starts within 3 lines after the statement, as text (capped)"""
    i = last
    while i < min(len(lines), last + 3) and "\\begin{proof}" not in lines[i]:
        i += 1
    if i >= len(lines) or "\\begin{proof}" not in lines[i]:
        return ""
    out, depth = [], 0
    for ln in lines[i:]:
        out.append(ln)
        depth += ln.count("\\begin{proof}") - ln.count("\\end{proof}")
        if depth <= 0:
            break
    return "\n".join(out)


def cites(text):
    res = []
    for m in re.finditer(r"\\cite(?:\[([^\]]*)\])?\{([^}]*)\}", text):
        after = re.sub(r"\s+", " ", text[m.end():m.end() + 90])
        res.append("%s%s | %s" % (m.group(2), (" [" + m.group(1) + "]") if m.group(1) else "", after))
    return res


und = []
for r in pb:
    lab = r["label"].strip()
    if lab in decided:
        continue
    lines = chapter_lines(r["source"])
    a, b = int(r["first"]) - 1, int(r["last"])
    st = "\n".join(lines[a:b])
    pf = proof_after(lines, b)
    t = re.search(r"\\begin\{(\w+)\}(?:\[([^\]]*)\])?", st)
    und.append({"label": lab, "number": r["number"], "chapter": r["source"].split("/")[-1], "env": t.group(1) if t else "",
                "title": (t.group(2) or "") if t else "", "statement_tex": st, "proof_tex": pf,
                "c6_sources": [{k: x[k] for k in ("role", "names", "sources", "locators", "new_and_whose", "read")} for x in by_label.get(lab, [])],
                "leads": leads.get(lab, []), "cites": cites(st + "\n" + pf)})
json.dump(und, open(OUT + "/UNDECIDED.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

n = len(und)
w_src = sum(1 for u in und if u["c6_sources"])
w_lead = sum(1 for u in und if u["leads"])
w_cite = sum(1 for u in und if u["cites"])
none = sum(1 for u in und if not (u["c6_sources"] or u["leads"] or u["cites"]))
print("active", len(pb), "| decided", len(decided & {r['label'].strip() for r in pb}), "| undecided", n)
print("undecided with C6 read sources", w_src, "| with batch leads", w_lead, "| with \\cite in statement or proof", w_cite,
      "| with none of these", none)
roles = {}
for u in und:
    for s in u["c6_sources"]:
        roles[s["role"]] = roles.get(s["role"], 0) + 1
print("roles of C6 source rows on undecided statements:", sorted(roles.items(), key=lambda kv: -kv[1])[:12])

# work files: about 30 statements each, in book order (the PRINT_BINDINGS order), the proof capped at 1,600 characters
CAP = 1600
k = 0
for i in range(0, n, 30):
    k += 1
    md = []
    for u in und[i:i + 30]:
        md.append("### %s %s [%s] %s (%s)" % (u["env"], u["number"], u["label"], u["title"], u["chapter"]))
        md.append(u["statement_tex"].strip())
        p = u["proof_tex"].strip()
        md.append("PROOF%s: %s" % (" (first %d chars)" % CAP if len(p) > CAP else "", p[:CAP]))
        for s in u["c6_sources"]:
            md.append("C6 SOURCE [%s] %s | %s | %s | NEW: %s" % (s["role"], s["names"], s["sources"], s["locators"],
                                                                 s["new_and_whose"][:300]))
        for l in u["leads"]:
            md.append("LEAD %s" % json.dumps(l, ensure_ascii=False)[:400])
        for c in u["cites"]:
            md.append("CITE %s" % c)
        md.append("")
    open(OUT + "/work/W_%03d.md" % k, "w", encoding="utf-8").write("\n".join(md))
print("work files", k, "in", OUT + "/work")
