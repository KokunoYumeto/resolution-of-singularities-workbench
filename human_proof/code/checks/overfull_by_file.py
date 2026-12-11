"""Overfull boxes of a pdflatex log, grouped by the source file they occur in (series session e2b8ab5c, 11 Dec 2026).

    python -I -B overfull_by_file.py <file.log> [threshold_pt=2]

The file is tracked from the log's "(./name.tex" opens and their closing parentheses.
"""
import collections
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
log = open(sys.argv[1], encoding="utf-8", errors="replace").read()
thr = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
stack, out = [], []
i = 0
pat_file = re.compile(r"\((\./[^\s()]+|[A-Za-z]:[^\s()]+)")
pat_over = re.compile(r"Overfull \\([hv])box \(([0-9.]+)pt too (wide|high)\) (in paragraph at lines (\d+)--(\d+)|detected at line (\d+)|in alignment at lines (\d+)--(\d+))")
n = len(log)
while i < n:
    c = log[i]
    if c == "(":
        m = pat_file.match(log, i)
        if m:
            stack.append(m.group(1))
            i = m.end()
            continue
        stack.append(None)
    elif c == ")":
        if stack:
            stack.pop()
    elif c == "O" and log.startswith("Overfull", i):
        m = pat_over.match(log, i)
        if m:
            f = next((s for s in reversed(stack) if s), "?")
            line = m.group(5) or m.group(7) or m.group(8)
            snippet = log[m.end():m.end() + 160].replace("\n", " ")
            out.append((f.split("/")[-1], float(m.group(2)), line, snippet))
            i = m.end()
            continue
    i += 1
big = [o for o in out if o[1] > thr]
print("overfull boxes:", len(out), "| over %.0fpt:" % thr, len(big), "| max: %.1fpt" % max([o[1] for o in out] or [0]))
by = collections.defaultdict(list)
for o in big:
    by[o[0]].append(o)
for f, L in sorted(by.items(), key=lambda kv: -len(kv[1])):
    print("  %-34s %4d over %.0fpt, max %.1fpt" % (f, len(L), thr, max(x[1] for x in L)))
for o in sorted(big, key=lambda o: -o[1])[:8]:
    print("    %s l.%s %.1fpt | %s" % (o[0], o[2], o[1], o[3][:130]))
