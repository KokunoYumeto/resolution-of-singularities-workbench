"""Put the human-proof edition's records into the public workbench repository, folder human_proof/ (the edition's records link).
Series session e2b8ab5c (Claude Opus 5.5 at effort max), 11 Dec 2026.

usage: python -I -B publish_records.py <checkpoint.zip> <out_dir> <repo_dir> [--write]

human_proof/ gets: README.md; human_proof.pdf (the full PDF); sources/ (the TeX that goes to Hexagon); the run's registers that
the guide and Appendix D cite, at the paths they cite (RES_HUMAN_1/..., records/C5/..., records/C6/...); the build's ledgers and
the consolidated provenance tables at the top; gemini_tracks/ (the results of Gemini's tracks); code/ (the build).
Every text file is scrubbed of local paths (replaced by <local>/); the run refuses to write if any file holds an e-mail address
or a token. Without --write it only reports."""
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

zp, out, repo = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
WRITE = "--write" in sys.argv
W = out.parent
M = W / "monograph_work"
dest = repo / "human_proof"
base = "SERIES_TOMES_REST/"
CITED = ["RES_HUMAN_1/CHECK_EVENTS.tsv", "RES_HUMAN_1/PROVENANCE.tsv", "RES_HUMAN_1/LITERATURE.tsv",
         "RES_HUMAN_1/TAKEN_FROM_DROP_EXPOSITIONS.tsv", "RES_HUMAN_1/OPEN_ROWS.tsv", "RES_HUMAN_1/ADDITIONAL_OPEN_ROWS.tsv",
         "RES_HUMAN_1/GATES.md", "RES_HUMAN_1/TOME.tex",
         "records/C5/INDEPENDENT.tsv", "records/C5/HYPOTHESIS_CHECKS.tsv", "records/C5/RELOCATIONS.tsv",
         "records/C6/EVENTS.tsv", "records/C6/HYPOTHESES.tsv", "records/C6/PRINT_BINDINGS.tsv", "records/C6/RETIREMENTS.tsv",
         "records/C6/localcheck/comparison.md"]
LEDGERS = ["ORDER.tsv", "MANIFEST.tsv", "RELOCATIONS.tsv", "FORWARD_REFS.tsv", "PROVENANCE_INSERTS.tsv", "BLACK_BOX_MAP.tsv",
           "CHAPTER_EXPOSITION_MAP.tsv", "SIZE_REPORT.tsv", "BUILD_AUDIT.json"]
TABLES = ["PROVENANCE_MASTER.tsv", "METHOD_CREDITS.tsv", "EXPOSITION_BY_STATEMENT.tsv", "PROVENANCE_CHECK_EVENTS.tsv",
          "REFEREE_CHECK_EVENTS.tsv", "H53_AUDIT.tsv", "INDEPENDENT_GEMINI.tsv", "DEFINITION_CREDITS.json", "NEW_BIBLIOGRAPHY.json",
          "AGGREGATE_SUMMARY.json", "BIB_KEY_MAP.tsv", "TEX_FIXES.tsv", "RUN_NAME_REWRITES_TABLES.tsv"]
CODE = [(W / "build_v1.py", "build_v1.py"), (W / "v1_sections.py", "v1_sections.py")] + \
       [(M / n, n) for n in ("aggregate_tracks.py", "clean_track_a.py", "provenance_injector.py", "prepare_all_tracks.py")] + \
       [(p, "checks/" + p.name) for p in sorted((W / "claude_checks").glob("*.py")) + sorted((W / "claude_checks").glob("*.sh"))]
TEXT = {".tsv", ".md", ".tex", ".json", ".py", ".sh", ".txt", ".sty", ".csv", ".bib"}

LOCAL = re.compile(r"(?i)(?:[a-z]:|/[a-z])(?:[\\/]+)Users(?:[\\/]+)[^\\/\s\"'<>|]+(?:[\\/]+)")  # any account name (12 Dec 2026: the pattern no longer names one)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
TOKEN = re.compile(r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|\bsk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{30,}|Bearer\s+[A-Za-z0-9._-]{20,}")
EMAIL_OK = re.compile(r"(?i)^(?:noreply@anthropic\.com|[0-9]+\+?[A-Za-z0-9-]*@users\.noreply\.github\.com)$")

files = []  # (relative destination, bytes)
z = zipfile.ZipFile(zp)
names = set(z.namelist())
for c in CITED:
    n = base + c
    if n in names:
        files.append((c, z.read(n)))
    else:
        print("not in the checkpoint:", c)
for n in LEDGERS:
    if (out / n).is_file():
        files.append((n, (out / n).read_bytes()))
for n in TABLES:
    if (M / "aggregated" / n).is_file():
        files.append((n, (M / "aggregated" / n).read_bytes()))
for f in sorted((out / "deposit").iterdir()):
    if f.is_file():
        files.append(("sources/" + f.name, f.read_bytes()))
for t in ("track_a", "track_b", "track_c", "track_d", "track_e"):
    for sub in ("results", "cleaned", "comparisons", "blind_derivations"):
        d = M / t / sub
        if d.is_dir():
            for f in sorted(d.rglob("*")):
                if f.is_file() and f.suffix in TEXT and not f.name.endswith((".before_run_names", ".before_dedupe")):
                    # a Track A result the build did not aggregate (no cleaned copy) is work for a later version, not a
                    # record of this one (12 Dec 2026: batches A_45-A_47 written after the v1 build)
                    if (t == "track_a" and sub == "results" and re.fullmatch(r"A_\d\d\.json", f.name)
                            and not (M / t / "cleaned" / f.name).is_file()):
                        continue
                    files.append(("gemini_tracks/%s/%s/%s" % (t, sub, f.relative_to(d).as_posix()), f.read_bytes()))
# Claude's provenance decisions for the statements Gemini's pass did not reach (batches A_31-A_44 among the track_a results);
# the author-points file stays private (a note goes to an author before any public word on their work). A decision file goes
# in only when every statement it decides is in an aggregated (cleaned) batch, so that the records match the posted build.
CT = W / "claude_track_a"
_agg = set()
for f in (M / "track_a" / "cleaned").glob("A_*.json"):
    for s in json.loads(f.read_text(encoding="utf-8")).get("statements", []):
        _agg.add(s.get("label"))
for f in sorted((CT / "decisions").glob("D_*.txt")) + [CT / "NEWWORKS.json"]:
    if f.is_file():
        if f.suffix == ".txt":
            labs = [ln.split("|")[0].strip() for ln in f.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
            if not labs or any(l not in _agg for l in labs):
                print("left out (not in this build):", f.name)
                continue
        files.append(("claude_track_a/" + f.relative_to(CT).as_posix(), f.read_bytes()))
for src, rel in CODE:
    if src.is_file():
        files.append(("code/" + rel, src.read_bytes()))
pdf = out / "res_human_1_v1_github_full.pdf"
files.append(("human_proof.pdf", pdf.read_bytes()))

# README from the Hexagon metadata (--meta <HEXAGON_METADATA.json> [--hexagon <id>]), so that the two say the same thing
if "--meta" in sys.argv:
    meta = json.loads(Path(sys.argv[sys.argv.index("--meta") + 1]).read_text(encoding="utf-8"))
    hid = sys.argv[sys.argv.index("--hexagon") + 1] if "--hexagon" in sys.argv else ""
    prov = meta["provenance"].split("\n\n")
    body = [p for p in prov if p.startswith(("How it was produced", "How it was checked"))]
    where = ("Posted on Hexagon as [hexagon:%s](https://hexagonmath.org/%s)." % (hid, hid)) if hid else \
            "Posted on Hexagon on 12 December 2026; the link is added here once the posting is public."
    readme = "\n".join([
        "# Human-readable proofs for the anonymous Lean proof of resolution of singularities (provisional edition)", "",
        "**" + meta["title"] + "**", "",
        meta["abstract"], "",
        "[`human_proof.pdf`](human_proof.pdf) is the edition. " + where, "",
        "## Status", "", meta["comments"], "",
        "## How it was produced and checked", ""] + [p + "\n" for p in body] + [
        "## What is here", "",
        "- [`human_proof.pdf`](human_proof.pdf): the edition.",
        "- [`sources/`](sources/): its TeX, as posted.",
        "- [`RES_HUMAN_1/`](RES_HUMAN_1/), [`records/C5/`](records/C5/), [`records/C6/`](records/C6/): the writing run's registers "
        "that the reader's guide and Appendix D cite, at the paths they cite (check events, provenance and literature registers, "
        "open rows, retirements, hypothesis checks).",
        "- The tables at the top: the consolidated provenance (`PROVENANCE_MASTER.tsv`, `METHOD_CREDITS.tsv`, "
        "`DEFINITION_CREDITS.json`, `EXPOSITION_BY_STATEMENT.tsv`, `NEW_BIBLIOGRAPHY.json`, the check events of the provenance and "
        "referee passes) and the build's ledgers (`ORDER.tsv`, `MANIFEST.tsv`, `PROVENANCE_INSERTS.tsv`, `FORWARD_REFS.tsv`, "
        "`RELOCATIONS.tsv`, `BLACK_BOX_MAP.tsv`, `CHAPTER_EXPOSITION_MAP.tsv`, `BUILD_AUDIT.json`).",
        "- [`gemini_tracks/`](gemini_tracks/): the results of Gemini's passes (A: human provenance; B: the map to the expositions; "
        "C: referee reading; D: blind derivations; E: the audit of the statements proved under stated hypotheses). In "
        "`gemini_tracks/track_a/`, batches A_31 to A_44 are Claude's, not Gemini's (below).",
        "- [`claude_track_a/`](claude_track_a/): Claude's provenance decisions (Claude Opus 5.5 at effort max, 11 December 2026) "
        "for the 408 statements whose human sources the writing run had recorded and which Gemini's pass had not reached: one "
        "line per statement (label, origin, relation, the sources used, the detail printed); the composer that turns them into "
        "batches A_31 to A_44 is `code/checks/track_a_claude.py`.",
        "- [`code/`](code/): the build.", "",
        "Local paths in these files are replaced by `<local>/`.", "",
        "## Licence", "",
        "What we wrote is dedicated to the public domain under CC0 1.0 (see [`../LICENSE`](../LICENSE)). The Lean proof and its "
        "expositions are the anonymous author's; every human work cited keeps its own rights.", ""])
    files.append(("README.md", readme.encode("utf-8")))

problems, scrubbed = [], 0
clean = []
for rel, data in files:
    if Path(rel).suffix in TEXT:
        s = data.decode("utf-8", errors="surrogateescape")
        s2, k = LOCAL.subn("<local>/", s)
        scrubbed += k
        for e in set(EMAIL.findall(s2)):
            if not EMAIL_OK.match(e) and not re.match(r"^[\w.-]+@[\d.]+$", e):
                problems.append("e-mail %s in %s" % (e, rel))
        for tk in TOKEN.findall(s2):
            problems.append("token-like string %s... in %s" % (tk[:8], rel))
        data = s2.encode("utf-8", errors="surrogateescape")
    clean.append((rel, data))

total = sum(len(d) for _, d in clean)
print("files:", len(clean), "| bytes: %.1f MB" % (total / 1e6), "| local paths replaced:", scrubbed)
for p in problems[:30]:
    print("PROBLEM:", p)
if problems:
    sys.exit("REFUSED: %d problems; nothing written" % len(problems))
big = [(r, len(d)) for r, d in clean if len(d) > 50e6]
if big:
    sys.exit("REFUSED: files over 50 MB: %s" % big)
if not WRITE:
    print("(report only)")
    sys.exit(0)
if dest.exists():
    shutil.rmtree(dest)
for rel, data in clean:
    p = dest / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)
print("written to", dest)
