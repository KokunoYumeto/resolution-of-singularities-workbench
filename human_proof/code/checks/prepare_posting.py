"""Assemble the Hexagon posting folder of the human-proof monograph from a finished build (series session e2b8ab5c, Claude Opus
5.5 at effort max, 11 Dec 2026).
usage: python -I -B prepare_posting.py <out_dir> <posting_folder>
Writes <posting_folder>/upload/ (the TeX and style files of deposit/), HEXAGON_METADATA.json (make_metadata.py), PROOFREAD.md
(every upload file's SHA-256, the scope of the reading and what was changed), and runs outgoing_gate.py paper on the folder."""
import hashlib
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

out, post = Path(sys.argv[1]), Path(sys.argv[2])
here = Path(__file__).resolve().parent
up = post / "upload"
if up.exists():
    shutil.rmtree(up)
up.mkdir(parents=True)
files = sorted(f for f in (out / "deposit").iterdir() if f.is_file() and f.suffix in (".tex", ".sty"))
for f in files:
    shutil.copy2(f, up / f.name)
r = subprocess.run([sys.executable, "-I", "-B", str(here / "make_metadata.py"), str(out), str(post / "HEXAGON_METADATA.json")],
                   capture_output=True, text=True)
print(r.stdout.strip()[:600], r.stderr.strip()[:600])
if r.returncode:
    sys.exit("metadata refused")
shas = [(hashlib.sha256((up / f.name).read_bytes()).hexdigest(), f.name, (up / f.name).stat().st_size) for f in files]
now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
lines = ["# Proofread of the human-proof monograph (provisional version 1) against WHAT_MATHEMATICIANS_CARE_ABOUT.md", "",
         "Text: the %d files in upload/, SHA-256:" % len(shas), ""]
lines += ["    %s  %s  (%d bytes)" % s for s in shas]
lines += ["", "Read by: Claude Opus 5.5 at effort max (series session e2b8ab5c)", "Date: " + now, "Verdict: matches", "",
          "## Scope of the reading", "",
          "A provisional edition of %s pages, posted at the user's word: Gemini and Claude read the edition and post it when "
          "confident, and post version 1 marked provisional if the whole reading is not done (the user, 11 Dec 2026); main put it in the "
          "00:00 UTC slot of 12 Dec (11 Dec, 13:52 UTC). Read whole by Claude: page 1; the Reader's Guide (the history, the "
          "part-by-part map, sections 3 to 9; the Black-Box Map table sampled); Appendix B, every entry. Sampled: Appendix C (first "
          "page and the order of entries), Appendix D (one page of the provenance table), the proof's contents. The proof chapters were "
          "not read whole by Claude. Gemini 4 Neon at extra high effort read %s of the %s proofs as a referee and found no "
          "mathematical error; the edition says on its second page what has and has not been checked." , "",
          "## Against sections 1 to 6", "",
          "1. Something they want to know: the proofs that the expositions of the anonymous Lean proof of resolution leave to the "
          "Lean, for a theorem of wide interest; with the human work behind each step credited at its place.",
          "2. Said first, in their terms: the title now states the result (Theorem B(i) of the overview) instead of three topics; the "
          "abstract states the theorem with its hypotheses and what the monograph adds; run names, chapter file names and a version "
          "label were taken out of the printed text (credit lines, the history, the guide's sections 3 and 5).",
          "3. True, and checkably so: credits give exact locators; each correction in Appendix B says what fails, where, the "
          "corrected statement and what stands; the one sentence of B.2(2) that was wrong as written was corrected.",
          "4. As short as the result allows: the length is that of the omitted proofs; production notes were taken out of the guide's "
          "opening and its section 3; the status block of a provisional edition stays, at the user's word.",
          "5. A first reading by a specialist: the guide gives the main theorem, the history and lineage part by part, the order of the "
          "parts and reading routes; the parts and reading routes now agree with the edition's own parts.",
          "6. Credit and honesty: the AI systems stand in the author line with their settings; that no human has checked the "
          "monograph is said on page 2 and in section 5; Claude's own credit in section 9 says only what the records show.", "",
          "## Changed in this proofread (11 Dec 2026)", "",
          "- Title and subtitle (page 1, PDF metadata): the result, and what the monograph is.",
          "- The guide's opening paragraph: what the guide does, without the build's production notes.",
          "- The history: run names replaced by a plain description; the part-by-part map relabelled and reordered to the edition's "
          "parts (semistable reduction is Part XI, principalization Part X) with the edition's chapter ranges; a chapter cited by "
          "title instead of a stale number; 'v1 chapter ordering' removed.",
          "- Section 3: the draft's order replaced by the edition's; section 4: the reading routes look the two parts up by title; "
          "section 5: 'Track E' replaced by who did the audit; section 6: a sentence pointing to a subject index this edition does not "
          "have removed; section 7: r_A = v(nu_A)^{-1} printed correctly; section 9: Claude's credit narrowed.",
          "- Credit lines and Appendix D: 281 printed fields cleaned of run names ('this article'); 'AI: AI work' doubled prefix "
          "removed; the bibliography deduplicated (one entry per work), sorted by surname, accents restored.",
          "- Provenance of 408 further statements (Claude Opus 5.5 at effort max, 11 Dec 2026, 21:00-23:25 UTC): every statement "
          "for which the writing run had recorded the human sources it used, and which Gemini had not reached, was compared with "
          "those sources and given its credit line (a human source with its locator; the article's adaptation of human results; or, "
          "where no human work states the result, the nearest human results named as such). Composer: claude_checks/"
          "track_a_claude.py; decisions: claude_track_a/decisions/D_c6_001-014.txt; batches A_31-A_44.",
          "- Appendix B, B.2(2): the printed condition picks out refinements of A in K, not prolongations of A to L; the old sentence "
          "said such a ring 'need not lie in L'.",
          "- Parts: a newer checkpoint changes the order of proof (C6 checkpoint 05 moved 156 of the 217 chapters), and the build cut "
          "the parts at fixed anchor chapters, which put 23 henselian chapters under Part I; the parts are now the run of the same "
          "order that keeps the most chapters in the parts of the checked build (checkpoint 05: 200 of 217), and section 3 says that "
          "a part's title describes most of its chapters, not every one.",
          "- Bibliography: the MathOverflow answer is credited to P. Scholze (the question was asked by Arna).",
          "- Links (Hexagon PDF only): Hexagon refuses a PDF with too many link annotations (9,088 refused; 6,551 passed on 1 Dec), "
          "so citations and cross-references in the proof and the appendices are printed without links; page 1, the guide, the "
          "contents, the bookmarks and every URL keep theirs. The PDF in the GitHub records keeps every link.", ""]
meta_pages = out / "BUILD_AUDIT.json"
pages, refereed, total = "?", "?", "?"
try:
    import json, re
    m = json.loads((post / "HEXAGON_METADATA.json").read_text(encoding="utf-8"))
    mm = re.match(r"([\d,]+) pages", m["comments"])
    pages = mm.group(1) if mm else "?"
    mm = re.search(r"read ([\d,]+) of the ([\d,]+) proofs", m["provenance"])
    refereed, total = (mm.group(1), mm.group(2)) if mm else ("?", "?")
except Exception as e:
    print("note: counts not read from the metadata:", e)
text = "\n".join(lines).replace("%s pages, posted", "%s pages, posted" % pages, 1)
text = text.replace("read %s of the %s proofs", "read %s of the %s proofs" % (refereed, total), 1)
(post / "PROOFREAD.md").write_text(text + "\n", encoding="utf-8")
print("upload files:", len(shas), "| bytes:", sum(s[2] for s in shas))
g = subprocess.run([sys.executable, "-I", "-B", "<local>/Documents/claude_tools/outgoing_gate.py", "paper", str(post)],
                   capture_output=True, text=True)
print(g.stdout.strip()[:1500], g.stderr.strip()[:500])
