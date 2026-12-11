"""Second clean-up of the cleaned Track A rows (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026).

Gemini's clean_track_a.py leaves references to our own runs in printed lines ("RES\\_HUMAN\\_1 C3",
"\\textit{RES\\_HUMAN\\_1} Ch.~153"). A reader cannot resolve them, and the run's chapter numbers are not the edition's.
They are replaced by "this article". Run after clean_track_a.py and before aggregate_tracks.py:

    python -I -B clean_run_names.py <monograph_work/track_a/cleaned> [--write]

Without --write it only counts. With --write it backs up each changed file as <name>.before_run_names and logs every
change to RUN_NAME_REWRITES.tsv in the same folder.
"""
import json
import pathlib
import re
import shutil
import sys

C = pathlib.Path(sys.argv[1])
WRITE = "--write" in sys.argv

# The name is either wrapped whole, \textit{RES\_HUMAN\_1} or \texttt{RES\_HUMAN\_1} (the wrapper and its own closing brace go
# with it), or bare, RES\_HUMAN\_1 (then no brace is taken: a brace after it closes some other command, e.g. \texttt{...}).
# (the TeX fields escape the underscores; the plain-text fields printed in Appendix D do not)
NAME = r"(?:\\text(?:it|tt|sf|rm|bf)\{RES\\?_HUMAN\\?_1\}|RES\\?_HUMAN\\?_1)"
CHAPS = r"\s*(?:Chs?\.|Chapters?)~?\s*\d+(?:\.\d+)?(?:\s*(?:,|and|--|–)\s*\d+(?:\.\d+)?)*"
RUNS = r"\s*(?:CP\d+|C[1-6](?:/C[1-6])*)(?:\s*(?:checkpoint|cp)~?\s*\d+)?"
RULES = [
    # "the RES\_HUMAN\_1 C4/C5 audit": the earlier runs' audits of the text
    (re.compile(r"\bthe\s+" + NAME + RUNS + r"\s+audits?"), "the earlier audits of this article"),
    # "\textit{RES\_HUMAN\_1} Ch.~153", "\textit{RES\_HUMAN\_1} Chs.~157, 160", "RES\_HUMAN\_1 Ch. 153"
    (re.compile(NAME + CHAPS), "this article"),
    # "RES\_HUMAN\_1 C3", "RES\_HUMAN\_1 CP30", "RES\_HUMAN\_1 C4/C5", "RES\_HUMAN\_1 C5 checkpoint 08"
    (re.compile(NAME + RUNS + r"\b"), "this article"),
    # any remaining mention
    (re.compile(NAME), "this article"),
    # the source file names of the run's chapters, e.g. \texttt{prior\_005.tex}, \texttt{07\_charts.tex}
    (re.compile(r"\\texttt\{[A-Za-z0-9_\\]+\.tex\}"), "this article"),
    # run names standing alone in a credit ("and C5/C6 SC branch refinement", "C5/C6 reconstruction"): 11 Dec 2026, 16:0x UTC
    (re.compile(r"\bC[1-6](?:/(?:\\allowbreak\{\})?C[1-6])+\s+(SC branch(?: refinement)?|reconstruction)\b"), r"the \1 of this article"),
]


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
# the printed credit lines, and the fields that Appendix D's provenance table prints (human_sources, ai_origin_source)
FIELDS = ("credit_line_tex", "proof_method_line_tex", "method_line_tex", "relation_detail", "chapter_opening_tex",
          "human_sources", "ai_origin_source")

log = []
unbalanced = []
total = 0
for f in sorted(C.glob("A_[0-9][0-9].json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    changed = False
    for group in ("statements", "method_credits", "definition_credits", "chapter_strategy_credits"):
        for r in d.get(group, []):
            for k in FIELDS:
                t = r.get(k)
                if not isinstance(t, str) or ("RES" not in t and ".tex}" not in t and "this article" not in t):
                    continue
                new = t
                for rx, rep in RULES:
                    new = rx.sub(rep, new)
                new = re.sub(r"this article(?:(?:\s+and\s+|,\s*|;\s*|\s+)this article)+", "this article", new)
                new = re.sub(r"this article\s*\(this article\)", "this article", new)
                new = re.sub(r"\(this article\)\s*\(", "(", new)
                new = re.sub(r"\bthe this article\b", "this article", new)
                if balanced(t) and not balanced(new):
                    print("SKIPPED (the rewrite would unbalance braces):", f.name, r.get("label") or "", k)
                    unbalanced.append((f.name, r.get("label") or "", k))
                    continue
                if new != t:
                    total += 1
                    changed = True
                    log.append((f.name, group, r.get("label") or r.get("label_or_anchor", ""), k, t, new))
                    r[k] = new
    if changed and WRITE:
        shutil.copy2(f, f.with_name(f.name + ".before_run_names"))
        f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")

print("lines changed:", total, "(written)" if WRITE else "(count only)", "| skipped, braces:", len(unbalanced))
if WRITE and log:
    with open(C / "RUN_NAME_REWRITES.tsv", "w", encoding="utf-8") as fh:
        fh.write("batch\tgroup\tlabel\tfield\told\tnew\n")
        for row in log:
            fh.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in row) + "\n")
for row in log[:4]:
    print(row[0], row[2], "|", row[4][:160], "\n      ->", row[5][:160])
