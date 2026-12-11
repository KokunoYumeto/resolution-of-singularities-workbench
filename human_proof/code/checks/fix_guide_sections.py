"""Guide fixes in v1_sections.py against WHAT_MATHEMATICIANS_CARE_ABOUT.md (no internal labels, no history of how the work was
done, honest credit). Series session e2b8ab5c (Claude Opus 5.5 at effort max), 11 Dec 2026.
usage: python -I -B fix_guide_sections.py <v1_sections.py>"""
import sys

p = sys.argv[1]
t = open(p, encoding="utf-8").read()
R = [
    # section 3: the draft order is history of the work; the reader needs the edition's order
    ("In the original draft order, the {n_orig_chapters} chapters stand in reverse-excavation order: main applications appear "
     "first, followed by intermediate descent chapters, prerequisite lemmas, and the valued-field foundations at the end. That "
     "arrangement leaves {orig_fwd_proof_edges} of {orig_total_proof_edges} distinct proof-only chapter-to-chapter references "
     "pointing forward.",
     "The chapters are ordered so that each proof uses only what has been proved before it, foundations first."),
    # section 5: "Track E" is an internal label
    ("Independent Track~E attack audited {n_h53_done_s5}/{stats['n_h_labels']} conditional statements ($H$) across all "
     "downstream call sites ({n_h53_fails_s5} failures).",
     "An independent audit by Gemini 4 Neon at extra high effort checked {n_h53_done_s5} of the {stats['n_h_labels']} "
     "conditional statements ($H$) at every downstream call site ({n_h53_fails_s5} failures)."),
    # section 9: what Claude did, as far as the records show
    ("directed the editorial series workflow, performed identifier verification, conducted targeted readings of the front matter, "
     "appendices, changed chapters, foliation, and semistable-reduction sections, verified errata counterexample arithmetic, and "
     "directed the reorganization review.",
     "coordinated the work, checked identifiers and the counterexample arithmetic of Appendix~B, merged the provenance records "
     "into this edition, built it, and read its first pages, the Reader's Guide and Appendix~B before posting."),
]
for a, b in R:
    n = t.count(a)
    if n != 1:
        sys.exit("expected once, found %d: %s" % (n, a[:70]))
    t = t.replace(a, b)
# section 7: a superscript without braces, r_A = v(nu_A)^-1
bad = "v(\\nu_A)^-1"
if t.count(bad) == 1:
    t = t.replace(bad, "v(\\nu_A)^{{-1}}")
else:
    print("notation: found %d of %s" % (t.count(bad), bad))
open(p + ".before_guide_sections", "w", encoding="utf-8", newline="").write(open(p, encoding="utf-8").read())
open(p, "w", encoding="utf-8", newline="").write(t)
print("ok")
