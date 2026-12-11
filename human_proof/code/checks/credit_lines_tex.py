"""Make every printed credit line compile, and prove it (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026).

    python -I -B credit_lines_tex.py <monograph_work> <build_hexagon dir of a previous build> [--fix]

Every printed line, as provenance_injector prints it, is set in one test document with the edition's preamble and compiled with
pdflatex; each LaTeX error is reported with the row it comes from.
--fix  repairs ONLY the lines that fail: maths written outside math mode is put in $...$ (\\mathrm{IV}_4, p_i, \\alpha), and bare
       underscores inside \\texttt{...} are escaped. The test is then run again on every line. Fixed lines are written back to
       aggregated/PROVENANCE_MASTER.tsv and aggregated/METHOD_CREDITS.tsv (backups <name>.before_tex_fix; log aggregated/TEX_FIXES.tsv).
Exit status 1 if any line still fails. Run after aggregate_tracks.py and dedupe_aggregate_bib.py, before build_v1.py.
"""
import csv
import pathlib
import re
import shutil
import subprocess
import sys

csv.field_size_limit(10 ** 9)
M = pathlib.Path(sys.argv[1])
BH = pathlib.Path(sys.argv[2])
FIX = "--fix" in sys.argv
AGG = M / "aggregated"
sys.path.insert(0, str(M))
import provenance_injector as PI  # noqa: E402

VERBATIM_ARG = {"texttt", "url", "cite", "citet", "citep", "ref", "eqref", "label", "href", "pageref", "hyperref", "nocite"}
MATH_ONLY = set("""mathrm mathcal mathbb mathfrak mathbf mathsf mathscr mathit operatorname alpha beta gamma delta epsilon varepsilon
zeta eta theta vartheta iota kappa lambda mu nu xi pi varpi rho varrho sigma tau upsilon phi varphi chi psi omega Gamma Delta Theta
Lambda Xi Pi Sigma Upsilon Phi Psi Omega le ge leq geq neq to mapsto subset subseteq supset supseteq in notin cap cup bigcup bigcap
otimes oplus times cdot infty sum prod int partial nabla circ setminus mid ell wedge vee frac sqrt overline underline hat tilde bar
widehat widetilde vec dot ddot langle rangle lvert rvert lVert rVert prime ast star simeq cong equiv approx sim hookrightarrow
twoheadrightarrow longrightarrow rightarrow leftarrow""".split())


def brace_end(s, i):
    """s[i] == '{': the index after the matching brace."""
    depth = 0
    j = i
    while j < len(s):
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return len(s)


def fix_text(seg):
    """Plain text without backslashes: a word carrying a bare _ or ^ (p_i, x^2) is put in math mode."""
    def one(m):
        tok = m.group(0)
        return "$" + tok + "$" if re.search(r"[_^]", tok) else tok
    return re.sub(r"(?:[A-Za-z0-9]+|'|[_^](?:\{[^{}]*\}|[A-Za-z0-9]))+", one, seg)


def take_scripts(s, j):
    """After a math command: its brace arguments, then any _x, ^{..}, primes."""
    while j < len(s) and s[j] == "{":
        j = brace_end(s, j)
    while j < len(s) and s[j] in "_^'":
        if s[j] == "'":
            j += 1
            continue
        j += 1
        if j < len(s) and s[j] == "{":
            j = brace_end(s, j)
        elif j < len(s) and s[j] == "\\":
            m = re.match(r"\\[A-Za-z]+", s[j:])
            j += m.end() if m else 2
        elif j < len(s):
            j += 1
    return j


def fix_line(s):
    out, buf, i = [], [], 0

    def flush():
        if buf:
            out.append(fix_text("".join(buf)))
            buf.clear()

    while i < len(s):
        c = s[i]
        if s.startswith("\\(", i) or s.startswith("\\[", i):
            flush()
            close = "\\)" if s[i + 1] == "(" else "\\]"
            j = s.find(close, i + 2)
            j = len(s) if j < 0 else j + 2
            out.append(s[i:j]); i = j; continue
        if c == "$":
            flush()
            j = i + 1
            while j < len(s) and not (s[j] == "$" and s[j - 1] != "\\"):
                j += 1
            j = min(len(s), j + 1)
            out.append(s[i:j]); i = j; continue
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+)\*?", s[i:])
            if not m:                                   # control symbol: \_ \$ \% \& \# \{ \} \\ \, \~ ...
                flush()
                out.append(s[i:i + 2]); i += 2; continue
            name = m.group(1)
            flush()
            j = i + m.end()
            if name in VERBATIM_ARG:
                while j < len(s) and s[j] == "[":
                    k = s.find("]", j)
                    j = len(s) if k < 0 else k + 1
                if j < len(s) and s[j] == "{":
                    k = brace_end(s, j)
                    arg = s[j:k]
                    if name == "texttt":
                        arg = re.sub(r"(?<!\\)_", r"\\_", arg)
                    out.append(s[i:j] + arg)
                    j = k
                    if name == "href" and j < len(s) and s[j] == "{":
                        k = brace_end(s, j)
                        out.append("{" + fix_line(s[j + 1:k - 1]) + "}")
                        j = k
                else:
                    out.append(s[i:j])
                i = j
                continue
            if name in MATH_ONLY:
                j = take_scripts(s, j)
                out.append("$" + s[i:j] + "$")
                i = j
                continue
            out.append(s[i:j]); i = j; continue
        buf.append(c); i += 1
    flush()
    return "".join(out)


TABLES = (("PROVENANCE_MASTER.tsv", ("credit_line_tex", "proof_method_line_tex")), ("METHOD_CREDITS.tsv", ("method_line_tex",)))


def load():
    data = {}
    for name, cols in TABLES:
        with open(AGG / name, encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh, delimiter="\t"))
        data[name] = (rows, list(rows[0].keys()) if rows else [], cols)
    return data


def printed(name, r, c, t):
    if name == "METHOD_CREDITS.tsv" and (r.get("target_scope") or "") == "chapter":
        return PI.normalize_chapter_strategy_tex(t)
    if c == "credit_line_tex":
        return PI.normalize_statement_credit_tex(t)
    return PI.normalize_proof_method_tex(t)


def test(data, tag):
    lines = []
    for name, (rows, fields, cols) in data.items():
        for idx, r in enumerate(rows):
            for c in cols:
                t = r.get(c) or ""
                if t:
                    lines.append((name, idx, c, r.get("label", "") or r.get("chapter", ""), printed(name, r, c, t)))
    main = (BH / "res_human_1_v1.tex").read_text(encoding="utf-8")
    pre = main[:main.index("\\begin{document}")]
    T = M / ("tex_test_credit_lines_" + tag)
    if T.exists():
        shutil.rmtree(T)
    T.mkdir()
    for pat in ("*.sty", "*.cls", "*.def", "*.cfg"):
        for f in BH.glob(pat):
            shutil.copy2(f, T / f.name)
    body = ["\\begin{document}"] + ["\\typeout{@@L %d}%s\\par" % (k, x[4]) for k, x in enumerate(lines)]
    body += ["\\typeout{@@END}", "\\end{document}"]
    (T / "t.tex").write_text(pre + "\n".join(body) + "\n", encoding="utf-8")
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "-draftmode", "t.tex"], cwd=T, capture_output=True)
    logtxt = (T / "t.log").read_text(encoding="utf-8", errors="replace")
    cur, errs = None, {}
    for ln in logtxt.splitlines():
        m = re.match(r"@@L (\d+)", ln)
        if m:
            cur = int(m.group(1)); continue
        if ln.startswith("! ") and cur is not None:
            errs.setdefault(cur, []).append(ln[2:90])
    fatal = "@@END" not in logtxt
    return lines, errs, fatal, T


data = load()
lines, errs, fatal, T = test(data, "before")
print("printed lines tested:", len(lines), "| failing:", len(errs), ("| the run stopped early: " + str(T)) if fatal else "")
for k in sorted(errs)[:20]:
    name, idx, c, lab, ins = lines[k]
    print("  FAIL", name, lab, c, "|", errs[k][:2], "|", ins.strip()[:220])

if FIX and errs:
    log = []
    for k in sorted(errs):
        name, idx, c, lab, ins = lines[k]
        rows = data[name][0]
        old = rows[idx][c]
        new = fix_line(old)
        if new != old:
            rows[idx][c] = new
            log.append((name, lab, c, old, new))
    lines2, errs2, fatal2, T2 = test(data, "after")
    print("fixed:", len(log), "| after the fix, failing:", len(errs2), ("| the run stopped early: " + str(T2)) if fatal2 else "")
    for k in sorted(errs2)[:20]:
        name, idx, c, lab, ins = lines2[k]
        print("  STILL", name, lab, c, "|", errs2[k][:2], "|", ins.strip()[:220])
    for row in log:
        a, b = row[3], row[4]
        i = 0
        while i < min(len(a), len(b)) and a[i] == b[i]:
            i += 1
        print("  FIX", row[1], "|", a[max(0, i - 60):i + 60], "\n     ->", b[max(0, i - 60):i + 70])
    if log:
        for name, (rows, fields, cols) in data.items():
            if not any(x[0] == name for x in log):
                continue
            p = AGG / name
            shutil.copy2(p, p.with_name(p.name + ".before_tex_fix"))
            with open(p, "w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
        with open(AGG / "TEX_FIXES.tsv", "w", encoding="utf-8") as fh:
            fh.write("table\tlabel\tcolumn\told\tnew\n")
            for row in log:
                fh.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in row) + "\n")
    sys.exit(1 if errs2 or fatal2 else 0)
sys.exit(1 if errs or fatal else 0)
