"""Replace the run names in the history section (A_00_history_of_problem.tex) by a plain description, keeping line endings.
Series session e2b8ab5c (Claude Opus 5.5 at effort max), 11 Dec 2026, against WHAT_MATHEMATICIANS_CARE_ABOUT.md section 2
(no run names). usage: python -I -B fix_history_runs.py <A_00_history_of_problem.tex>"""
import sys

p = sys.argv[1]
b = open(p, "rb").read()
crlf = b"\r\n" in b
t = b.decode("utf-8").replace("\r\n", "\n")
old = ("revision runs of this project (\\texttt{RES\\_HUMAN\\_1} through\n"
       "\\texttt{RES\\_HUMAN\\_1\\_C6}, including supplementary calculations on semistable\n"
       "reduction by Gemini~4 Neon on 10~December 2026).")
new = ("revision runs of this project (six successive runs of GPT-6 Astra in\n"
       "ChatGPT Pro mode, with supplementary calculations on semistable reduction by\n"
       "Gemini~4 Neon at extra high effort on 10~December 2026).")
n = t.count(old)
if n != 1:
    sys.exit("expected the passage once, found %d" % n)
t = t.replace(old, new)
t = t.replace("the specific\nreconstruction run), identifying", "the specific\nreconstruction), identifying")
open(p, "wb").write((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
print("ok", "crlf" if crlf else "lf")
