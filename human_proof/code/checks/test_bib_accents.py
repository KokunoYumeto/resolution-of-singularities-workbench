"""Round-trip test of the bibliography accent handling in v1_sections.py (series session e2b8ab5c, 11 Dec 2026)."""
import sys

sys.path.insert(0, r"<local>/Documents_bulk\res_human_1_hexagon_v1")
sys.stdout.reconfigure(encoding="utf-8")
import v1_sections as V  # noqa: E402

cases = [
    (r"M. Musta\c{t}\u{a} and J. Nicaise", r"M. Musta\c{t}\u{a} and J. Nicaise"),
    ("M. Mustaţă and J. Nicaise", r"M. Musta\c{t}\u{a} and J. Nicaise"),
    (r"Ast\'{e}risque 264", r"Ast\'{e}risque 264"),
    (r"K\"{o}rper", r"K\"{o}rper"),
    (r"{\"U}ber die Methode", r"\"{U}ber die Methode"),
    ("Über die Methode", r"\"{U}ber die Methode"),
    (r"P. Erd\H{o}s", r"P. Erd\H{o}s"),
    ("P. Erdős", r"P. Erd\H{o}s"),
    (r"S. {\O}stvar and K. Kn{\o}rr", r"S. {\O}stvar and K. Kn{\o}rr"),
    (r"Ch.~III, \S4.5", r"Ch.~III, \S4.5"),
    (r"characteristic $p$ and $p^n$", r"characteristic $p$ and $p^n$"),
    (r"J. Koll\'ar", r"J. Koll\'{a}r"),
    (r"T. {\L}uczak", r"T. \L{}uczak"),
    ("Hironaka, Résolution", r"Hironaka, R\'{e}solution"),
    ("Dvořák, Vojtěch", r"Dvo\v{r}\'{a}k, Vojt\v{e}ch"),
    (r"Gro\ss{}e", r"Gro\ss{}e"),
    ("Gödel", r"G\"{o}del"),
    (r"$\otimes$ and $\times$ and \textit{x}", r"$\otimes$ and $\times$ and \textitx"),
]
bad = 0
for inp, want in cases:
    got = V._escape_plain_bib_field(inp)
    ok = got == want
    bad += not ok
    print("OK  " if ok else "BAD ", repr(inp), "->", repr(got), "" if ok else "(wanted %r)" % want)
print("failures:", bad)
