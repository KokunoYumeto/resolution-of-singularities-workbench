"""Rewrite the reader's guide's opening paragraph in v1_sections.py without production notes (build-layer, insert ledger),
against WHAT_MATHEMATICIANS_CARE_ABOUT.md section 4. Series session e2b8ab5c (Claude Opus 5.5 at effort max), 11 Dec 2026.
usage: python -I -B fix_guide_opening.py <v1_sections.py>"""
import sys

p = sys.argv[1]
t = open(p, encoding="utf-8").read()
start = t.index("This guide introduces the working edition of {human_date}.")
end = t.index("\n", start)
old = t[start:end]
if "{provisional_block}" in old:
    sys.exit("unexpected: the provisional block is on the same line")
new = (r"This guide states the main theorem, traces the human work behind it, and gives the plan of the proof. It makes no "
       r"mathematical claim of its own: each theorem and count below is taken from the proof chapters and their records. The "
       r"human sources of each statement, definition and method are credited where they are used; "
       r"\hyperlink{{hub:app-prov}}{{Appendix~{prov_letter}}} lists them statement by statement, and the records are in the "
       r"\href{{\recordsurl}}{{GitHub records archive}}.")
# keep whatever closes the old paragraph's last group on that line (the old line ended inside \href{...}{GitHub records archive})
tail = old[old.index("GitHub records archive}") + len("GitHub records archive}"):] if "GitHub records archive}" in old else ""
open(p + ".before_guide_opening", "w", encoding="utf-8", newline="").write(t)
t = t[:start] + new + tail + t[end:]
open(p, "w", encoding="utf-8", newline="").write(t)
print("replaced", len(old), "->", len(new) + len(tail), "| tail kept:", repr(tail))
