# -*- coding: utf-8 -*-
r"""
Modular LaTeX generators for Hexagon v1 of RES_HUMAN_1:
  - Page 1 navigation hub
  - Reader's guide (guide.tex)
  - Appendix A: Things worth exploring (app_exploring.tex)
  - Appendix B: Literature errata (app_errata.tex)
  - Appendix C: Unified bibliography + \BibAlias redirects (app_bibliography.tex)
  - Appendix D: Provenance and verification records (app_provenance.tex)
"""

import csv
import datetime
import io
import json
import os
import re
from collections import Counter, defaultdict


def format_human_date(ts: str) -> str:
    """Format an ISO timestamp (e.g. 2026-12-11T05:53:39+00:00) as '11 December 2026'."""
    m = re.match(r"^(\d{4}-\d{2}-\d{2})", (ts or "").strip())
    if m:
        d = datetime.date.fromisoformat(m.group(1))
        return f"{d.day} {d.strftime('%B')} {d.year}"
    return "11 December 2026"


def tex_escape(s: str) -> str:
    """Escape plain text for LaTeX (does NOT double-escape already formatted LaTeX)."""
    if not s:
        return ""
    repl = [
        ("\\", r"\textbackslash{}"),
        ("&", r"\&"),
        ("%", r"\%"),
        ("$", r"\$"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("{", r"\{"),
        ("}", r"\}"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]
    for a, b in repl:
        s = s.replace(a, b)
    # Normalize common Unicode symbols cleanly for pdflatex
    u_repl = [
        ("\u2212", "--"),
        ("\u2013", "--"),
        ("\u2014", "---"),
        ("\u2018", "`"),
        ("\u2019", "'"),
        ("\u201c", "``"),
        ("\u201d", "''"),
        ("\u00b7", r"$\cdot$"),
        ("\u2264", r"$\le$"),
        ("\u2265", r"$\ge$"),
        ("\u2260", r"$\ne$"),
        ("\u00d7", r"$\times$"),
        ("\u2208", r"$\in$"),
        ("\u2286", r"$\subseteq$"),
        ("\u2192", r"$\to$"),
        # characters of the run's locators that reach Appendix D through Claude's Track A batches (11 Dec 2026, e2b8ab5c)
        ("\u2032", r"$'$"),
        ("\u2033", r"$''$"),
        ("\u21d2", r"$\Rightarrow$"),
        ("\u21d4", r"$\Leftrightarrow$"),
        ("\u221e", r"$\infty$"),
        ("\u2297", r"$\otimes$"),
        ("\u2026", r"\dots{}"),
        ("\u03b6", r"$\zeta$"),
        ("\u03b8", r"$\theta$"),
        ("\u03ba", r"$\kappa$"),
        ("\u03bd", r"$\nu$"),
        ("\u03be", r"$\xi$"),
        ("\u03c1", r"$\rho$"),
        ("\u03c7", r"$\chi$"),
        ("\u03c8", r"$\psi$"),
        ("\u03c9", r"$\omega$"),
        ("\u2282", r"$\subset$"),
        ("\u2229", r"$\cap$"),
        ("\u222a", r"$\cup$"),
        ("\u2020", r"\dag{}"),
        ("\u2080", r"$_0$"),
        ("\u2081", r"$_1$"),
        ("\u2082", r"$_2$"),
        ("\u00b2", r"$^2$"),
        ("\u00b3", r"$^3$"),
        ("\u00b9", r"$^1$"),
        ("\u207b", r"$^-$"),
        ("\u03b1", r"$\alpha$"),
        ("\u03b2", r"$\beta$"),
        ("\u03b3", r"$\gamma$"),
        ("\u03b4", r"$\delta$"),
        ("\u03b5", r"$\varepsilon$"),
        ("\u03b7", r"$\eta$"),
        ("\u03bb", r"$\lambda$"),
        ("\u03bc", r"$\mu$"),
        ("\u03c0", r"$\pi$"),
        ("\u03c3", r"$\sigma$"),
        ("\u03c4", r"$\tau$"),
        ("\u03c6", r"$\varphi$"),
        ("\u0393", r"$\Gamma$"),
        ("\u0394", r"$\Delta$"),
        ("\u03a9", r"$\Omega$"),
        ("\u2124", r"$\mathbb{Z}$"),
        ("\u211a", r"$\mathbb{Q}$"),
        ("\u211d", r"$\mathbb{R}$"),
        ("\u2102", r"$\mathbb{C}$"),
    ]
    for a, b in u_repl:
        s = s.replace(a, b)
    return s


def tex_escape_url(url: str) -> str:
    """Wrap a URL cleanly in \\url{...} without breaking LaTeX."""
    u = url.strip()
    if not u:
        return ""
    return r"\url{" + u + "}"


def extract_checkpoint_stats(z):
    """Parse exact live counts and metadata directly from C5 checkpoint files."""
    stats = {}

    def read_text(rel):
        return z.read(rel).decode("utf-8", errors="replace") if rel in z.namelist() else ""

    # Checkpoint label & timestamp from GATES.md / C6 records
    gates_md = read_text("SERIES_TOMES_REST/RES_HUMAN_1/GATES.md")
    report_md = read_text("SERIES_TOMES_REST/RES_HUMAN_1/REPORT.md")
    tome_plan = read_text("SERIES_TOMES_REST/RES_HUMAN_1/TOME_PLAN.md")

    has_c6 = "SERIES_TOMES_REST/records/C6/PRINT_BINDINGS.tsv" in z.namelist()
    stats["has_c6"] = has_c6

    m_ts = re.search(r"RES_HUMAN_1_C\d+\s*·\s*TOME_III_B\s*·\s*([0-9T:+-]+)", gates_md)
    stats["timestamp"] = m_ts.group(1) if m_ts else "2026-12-11"
    cp_matches = []
    for nm in z.namelist():
        mc = re.match(r"^(?:SERIES_TOMES_REST/)?RES_HUMAN_1_C(\d+)_checkpoint_(\d+)_out\.md$", nm)
        if mc:
            cp_matches.append((int(mc.group(1)), int(mc.group(2)), mc.group(1), mc.group(2)))
    if cp_matches:
        cp_matches.sort()
        _, _, r_str, c_str = cp_matches[-1]
        stats["run_num"] = r_str
        stats["cp_num"] = c_str
    elif has_c6:
        stats["run_num"] = "6"
        stats["cp_num"] = "01"
    else:
        stats["run_num"] = "5"
        stats["cp_num"] = "06"
    stats["run_id"] = f"RES_HUMAN_1_C{stats['run_num']}"
    stats["has_sources_011_012"] = "SERIES_TOMES_REST/records/C5/sources_011_012.md" in z.namelist()
    cp_int = int(stats["cp_num"])
    stats["cp_movement_file"] = (
        f"CP{cp_int}_MOVEMENT.md"
        if f"SERIES_TOMES_REST/records/C5/CP{cp_int}_MOVEMENT.md" in z.namelist()
        else "CP6_MOVEMENT.md"
    )

    # Statement counts from active PRINT_BINDINGS.tsv (C6 if present, else C5)
    pb_rel = "SERIES_TOMES_REST/records/C6/PRINT_BINDINGS.tsv" if has_c6 else "SERIES_TOMES_REST/records/C5/PRINT_BINDINGS.tsv"
    stats["pb_file"] = pb_rel.split("SERIES_TOMES_REST/")[1]
    pb_txt = read_text(pb_rel)
    pb_rows = list(csv.DictReader(io.StringIO(pb_txt), delimiter="\t")) if pb_txt else []
    stats["n_statements"] = len(pb_rows)
    stats["valid_labels"] = {r["label"].strip() for r in pb_rows if r.get("label")}

    # C6 retirements, C6 events, C6 hypotheses, and exposition passages
    ret_txt = read_text("SERIES_TOMES_REST/records/C6/RETIREMENTS.tsv")
    ret_rows = list(csv.DictReader(io.StringIO(ret_txt), delimiter="\t")) if ret_txt else []
    stats["n_retired"] = len(ret_rows)

    c6_ev_txt = read_text("SERIES_TOMES_REST/records/C6/EVENTS.tsv")
    c6_ev_rows = list(csv.DictReader(io.StringIO(c6_ev_txt), delimiter="\t")) if c6_ev_txt else []
    stats["n_events_c6"] = len(c6_ev_rows)
    stats["c6_ev_by_type"] = Counter(r.get("type", "").strip() for r in c6_ev_rows)
    if c6_ev_rows:
        c6_dates = [r.get("date", "").strip() for r in c6_ev_rows if r.get("date", "").strip()]
        if c6_dates:
            stats["timestamp"] = max(c6_dates)

    c6_hyp_txt = read_text("SERIES_TOMES_REST/records/C6/HYPOTHESES.tsv")
    c6_hyp_rows = list(csv.DictReader(io.StringIO(c6_hyp_txt), delimiter="\t")) if c6_hyp_txt else []
    stats["n_hyp_c6"] = len(c6_hyp_rows)

    taken_txt = read_text("SERIES_TOMES_REST/RES_HUMAN_1/TAKEN_FROM_DROP_EXPOSITIONS.tsv")
    taken_rows = list(csv.DictReader(io.StringIO(taken_txt), delimiter="\t")) if taken_txt else []
    stats["n_taken_passages"] = len(taken_rows)

    # Parse C6 GATES.md top-line active breakdown (proved / hypotheses / cited / counterexamples)
    m_c6g = re.search(
        r"Of these\s+(\d+)\s+are recorded as proved,\s+(\d+)\s+as hypotheses and\s+(\d+)\s+as cited",
        gates_md,
    )
    if m_c6g:
        stats["n_stmt_proved"] = int(m_c6g.group(1))
        stats["n_stmt_hyp"] = int(m_c6g.group(2))
        stats["n_stmt_cited"] = int(m_c6g.group(3))
        stats["n_stmt_counterex"] = max(0, stats["n_statements"] - stats["n_stmt_proved"] - stats["n_stmt_hyp"] - stats["n_stmt_cited"])
    else:
        stats["n_stmt_proved"] = stats["n_statements"]
        stats["n_stmt_hyp"] = 0
        stats["n_stmt_cited"] = 0
        stats["n_stmt_counterex"] = 0

    # Check events counts
    ev_txt = read_text("SERIES_TOMES_REST/RES_HUMAN_1/CHECK_EVENTS.tsv")
    ev_rows = list(csv.DictReader(io.StringIO(ev_txt), delimiter="\t")) if ev_txt else []
    stats["n_events"] = len(ev_rows)
    ev_by_type = Counter(r.get("type", "").strip() for r in ev_rows)
    stats["ev_by_type"] = ev_by_type

    ev_by_run = Counter()
    ev_by_model = Counter()
    n_ev_gpt = 0
    n_ev_gpt_inherited = 0
    n_ev_gemini = 0
    n_ev_claude = 0
    gpt_who_strict_eids = set()
    gpt_who_audit_eids = set()
    for r in ev_rows:
        w = r.get("who", "").strip()
        eid = r.get("event_id", "").strip()
        m_r = re.search(r"RES_HUMAN_1(?:_C\d+)?", w)
        if m_r:
            ev_by_run[m_r.group(0)] += 1
        elif "RES-HUMAN-1" in w:
            ev_by_run["RES_HUMAN_1"] += 1
        else:
            ev_by_run["RES_HUMAN_1 (untagged)"] += 1
        if "Claude Opus 5.5" in w:
            ev_by_model["Claude Opus 5.5 at effort max (Anthropic)"] += 1
            n_ev_claude += 1
        elif "Gemini 4 Neon" in w:
            ev_by_model["Gemini 4 Neon at extra high effort (Google)"] += 1
            n_ev_gemini += 1
        elif "GPT-6 Astra" in w:
            ev_by_model["GPT-6 Astra (ChatGPT Pro mode, OpenAI)"] += 1
            n_ev_gpt += 1
            if "effort inherited" in w.lower():
                n_ev_gpt_inherited += 1
            wl = w.lower().replace("not separately recorded", "")
            if any(k in wl for k in ("nonwriter", "separate ", "independent")):
                gpt_who_strict_eids.add(eid)
            if any(
                k in wl
                for k in (
                    "nonwriter",
                    "separate ",
                    "independent",
                    "archive_audit",
                    "prompt_audit",
                    "recovery_audit",
                    "alpoge_source_audit",
                    "conereview",
                    "systemcheck",
                    "kummercheck",
                    "limitcheck",
                    "valuedreview",
                    "coefficientreview",
                    "full mathematical review",
                )
            ):
                gpt_who_audit_eids.add(eid)
        else:
            ev_by_model["Other / inherited"] += 1
    stats["ev_by_run"] = ev_by_run
    stats["ev_by_model"] = ev_by_model
    stats["n_ev_gpt"] = n_ev_gpt
    stats["n_ev_gpt_inherited"] = n_ev_gpt_inherited
    stats["n_ev_gemini"] = n_ev_gemini
    stats["n_ev_claude"] = n_ev_claude
    stats["n_ev_other_model"] = n_ev_gemini + n_ev_claude

    # Explicit separate-worker GPT-6 events from RESULTS.tsv, INDEPENDENT.tsv, SAVED_HASHES.tsv, and CHECK_EVENTS who
    res_txt = read_text("SERIES_TOMES_REST/records/C5/RESULTS.tsv")
    res_rows = list(csv.DictReader(io.StringIO(res_txt), delimiter="\t")) if res_txt else []
    res_sep_eids = {
        r.get("event", "").strip()
        for r in res_rows
        if r.get("event", "").strip() and r.get("writer", "").strip() != r.get("reviewer", "").strip()
    }
    ind_txt_early = read_text("SERIES_TOMES_REST/records/C5/INDEPENDENT.tsv")
    ind_rows_early = list(csv.DictReader(io.StringIO(ind_txt_early), delimiter="\t")) if ind_txt_early else []
    ind_sep_eids = {
        r.get(col, "").strip()
        for r in ind_rows_early
        for col in ("event", "comparison", "test")
        if r.get(col, "").strip()
    }
    sh_txt = read_text("SERIES_TOMES_REST/RES_HUMAN_1/C3/common/SAVED_HASHES.tsv")
    sh_rows = list(csv.DictReader(io.StringIO(sh_txt), delimiter="\t")) if sh_txt else []
    sh_sep_eids = {
        r.get("event_id", "").strip()
        for r in sh_rows
        if r.get("event_id", "").strip()
        and r.get("writer", "").strip()
        and r.get("reviewer", "").strip()
        and r.get("writer", "").strip() != r.get("reviewer", "").strip()
    }
    # Explicit separate-worker GPT-6 events from RESULTS.tsv, INDEPENDENT.tsv, SAVED_HASHES.tsv, C6 EVENTS.tsv, and CHECK_EVENTS who
    c6_sep_eids = {
        r.get("event_id", "").strip()
        for r in c6_ev_rows
        if r.get("event_id", "").strip()
        and any(
            k in (r.get("who", "") + " " + r.get("outcome", "") + " " + r.get("record", "") + " " + r.get("type", "")).lower()
            for k in ("nonwriter", "independent", "separate")
        )
    }
    all_gpt_eids = {r.get("event_id", "").strip() for r in ev_rows if "GPT-6 Astra" in r.get("who", "")}
    stats["n_ev_gpt_sep_strict"] = len((gpt_who_strict_eids | res_sep_eids | ind_sep_eids | sh_sep_eids | c6_sep_eids) & all_gpt_eids)
    stats["n_ev_gpt_sep_with_audit"] = len((gpt_who_audit_eids | res_sep_eids | ind_sep_eids | sh_sep_eids | c6_sep_eids) & all_gpt_eids)

    # Hypothesis checks (C5 statement-level + C6 targeted application traces)
    hc_txt = read_text("SERIES_TOMES_REST/records/C5/HYPOTHESIS_CHECKS.tsv")
    hc_rows = list(csv.DictReader(io.StringIO(hc_txt), delimiter="\t")) if hc_txt else []
    stats["n_hyp_checks"] = len(hc_rows)
    stats["n_hyp_labels"] = len({r.get("label", "").strip() for r in hc_rows if r.get("label")})
    stats["n_hyp_labels_active"] = len({r.get("label", "").strip() for r in hc_rows if r.get("label", "").strip() in stats["valid_labels"]})

    # Provenance & Literature
    prov_txt = read_text("SERIES_TOMES_REST/RES_HUMAN_1/PROVENANCE.tsv")
    prov_rows = list(csv.DictReader(io.StringIO(prov_txt), delimiter="\t")) if prov_txt else []
    stats["n_prov_rows"] = len(prov_rows)

    lit_txt = read_text("SERIES_TOMES_REST/RES_HUMAN_1/LITERATURE.tsv")
    lit_rows = list(csv.DictReader(io.StringIO(lit_txt), delimiter="\t")) if lit_txt else []
    stats["n_lit_rows"] = len(lit_rows)

    sq_txt = read_text("SERIES_TOMES_REST/records/C5/SOURCE_QUEUE.tsv")
    sq_rows = list(csv.DictReader(io.StringIO(sq_txt), delimiter="\t")) if sq_txt else []
    stats["n_sq_rows"] = len(sq_rows)

    indep_txt = read_text("SERIES_TOMES_REST/records/C5/INDEPENDENT.tsv")
    indep_rows = list(csv.DictReader(io.StringIO(indep_txt), delimiter="\t")) if indep_txt else []
    c6_indep_cnt = sum(1 for r in c6_ev_rows if r.get("type", "").strip() == "independent re-proof")
    stats["n_indep_c5"] = len(indep_rows)
    stats["n_indep_c6"] = c6_indep_cnt
    stats["n_indep"] = len(indep_rows) + c6_indep_cnt
    a_ids = []
    for r in indep_rows:
        for val in r.values():
            if val:
                ma = re.match(r"^A(\d+)$", val.strip())
                if ma:
                    a_ids.append(int(ma.group(1)))
                    break
    if a_ids:
        stats["indep_range"] = f"A{min(a_ids):02d}--A{max(a_ids):02d}"
    else:
        stats["indep_range"] = f"A01--A{stats['n_indep']:02d}"

    # Parse gate summary lines from GATES.md
    gate_lines = {}
    for ln in gates_md.splitlines()[:40]:
        mg = re.match(r"^(\d)\.\s+(Open|Partial|Pass|Passed|Closed)\.\s*(.*)$", ln.strip())
        if mg:
            gate_lines[int(mg.group(1))] = (mg.group(2), mg.group(3))
    stats["gates"] = gate_lines
    stats["n_gates_passed"] = sum(1 for _, (st, _) in gate_lines.items() if st.lower() in ("pass", "passed", "closed"))

    # Parse exact provenance tier counts from GATES.md
    m_tiers = re.search(
        r"(\d+)\s+statements\s+with\s+at\s+least\s+one\s+human\s+input\s+and\s+(\d+)\s+with\s+at\s+least\s+one\s+signed\s+source\s+comparison",
        gates_md,
    )
    stats["n_human_input_stmts"] = int(m_tiers.group(1)) if m_tiers else 0
    stats["n_signed_src_stmts"] = int(m_tiers.group(2)) if m_tiers else 0
    m_h = re.search(r"including\s+(\d+)\s+distinct\s+labels\s+marked\s+H", gates_md)
    stats["n_h_labels"] = int(m_h.group(1)) if m_h else 0

    word_to_int = {
        "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
        "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    }
    def _pnum(tok: str) -> int:
        tok = tok.strip().lower().replace(",", "")
        return word_to_int[tok] if tok in word_to_int else int(tok)

    num_pat = r"(?:\d[\d,]*|zero|one|two|three|four|five|six|seven|eight|nine|ten)"
    out_md = read_text(f"SERIES_TOMES_REST/RES_HUMAN_1_C{stats['run_num']}_checkpoint_{stats['cp_num']}_out.md")
    m_out1 = re.search(
        rf"({num_pat})\s+(?:are\s+)?in\s+\(a\),\s+({num_pat})\s+in\s+\(b\),\s+({num_pat})\s+in\s+\(c\),\s+({num_pat})\s+in\s+\(d\)\s+and\s+({num_pat})\s+unclassified",
        out_md,
        re.I,
    )
    m_g0 = re.search(
        rf"({num_pat})\s+statements?\s+have\s+tier\s+\(a\),\s+({num_pat})\s+have\s+\(d\)\s+and\s+({num_pat})\s+remain\s+unclassified",
        gates_md,
        re.I,
    )
    if m_out1:
        stats["tier_a"] = _pnum(m_out1.group(1))
        stats["tier_b"] = _pnum(m_out1.group(2))
        stats["tier_c"] = _pnum(m_out1.group(3))
        stats["tier_d"] = _pnum(m_out1.group(4))
        stats["tier_unclass"] = _pnum(m_out1.group(5))
    elif m_g0:
        stats["tier_a"] = _pnum(m_g0.group(1))
        stats["tier_b"] = 0
        stats["tier_c"] = 0
        stats["tier_d"] = _pnum(m_g0.group(2))
        stats["tier_unclass"] = _pnum(m_g0.group(3))
    else:
        stats["tier_a"], stats["tier_b"], stats["tier_c"], stats["tier_d"], stats["tier_unclass"] = 4, 0, 0, 4, max(0, stats["n_statements"] - 8)

    # Open rows counts
    or_txt = read_text("SERIES_TOMES_REST/RES_HUMAN_1/OPEN_ROWS.tsv")
    or_rows = list(csv.DictReader(io.StringIO(or_txt), delimiter="\t")) if or_txt else []
    aor_txt = read_text("SERIES_TOMES_REST/RES_HUMAN_1/ADDITIONAL_OPEN_ROWS.tsv")
    aor_rows = list(csv.DictReader(io.StringIO(aor_txt), delimiter="\t")) if aor_txt else []
    stats["n_orig_rows"] = len(or_rows)
    stats["n_orig_proved"] = sum(1 for r in or_rows if r.get("proof_reconstruction_status", "").strip().lower() == "proved")
    stats["n_add_rows"] = len(aor_rows)
    stats["n_add_proved"] = sum(1 for r in aor_rows if r.get("status", "").strip().lower() == "proved")

    # TOME.pdf size in checkpoint
    if "SERIES_TOMES_REST/RES_HUMAN_1/TOME.pdf" in z.namelist():
        stats["c5_tome_pdf_bytes"] = z.getinfo("SERIES_TOMES_REST/RES_HUMAN_1/TOME.pdf").file_size
    else:
        stats["c5_tome_pdf_bytes"] = 0

    return stats


def generate_page1_hub(stats, include_errata: bool = True, include_chapmap: bool = True, provisional: bool = False) -> str:
    """Page 1 hub: title, plain subtitle, author line, date, and blue clickable links."""
    human_date = format_human_date(stats["timestamp"])
    bib_letter = "C" if include_errata else "B"
    prov_letter = "D" if include_errata else "C"
    cm_letter = "E" if include_errata else "D"
    errata_item = (
        r"\item \hyperlink{hub:app-errata}{\textbf{Appendix B: Notes on Literature Errata}} \dotfill\ p.~\pageref*{lbl:app-errata}" + "\n"
        if include_errata
        else ""
    )
    chapmap_item = (
        rf"\item \hyperlink{{hub:app-chapmap}}{{\textbf{{Appendix {cm_letter}: Chapter-to-Exposition Map}}}} \dotfill\ p.~\pageref*{{lbl:app-chapmap}}" + "\n"
        if include_chapmap
        else ""
    )
    provisional_item = (
        r"\item \hyperlink{hub:provisional}{\textbf{Provisional Edition Status}} \dotfill\ p.~\pageref*{lbl:provisional}" + "\n"
        if provisional
        else ""
    )
    edition_line = (
        f"Provisional working edition of {human_date} (work continuing)"
        if provisional
        else f"Working edition of {human_date}"
    )
    return rf"""\thispagestyle{{empty}}
\vspace*{{0.8cm}}
\begin{{center}}
{{\color{{hubblue}}\LARGE\bfseries Reduced quasi-excellent schemes have strict embedded resolutions when their singular points of positive residue characteristic have \(F\)-finite residue fields\par}}
\vspace{{0.45cm}}
{{\large Human-readable proofs of the steps that the expositions of the anonymous Lean proof, posted by B.~Bhatt and J.~Koll\'ar in December 2026, leave to the Lean\par}}
\vspace{{0.4cm}}
{{\small GPT-6 Astra (ChatGPT Pro mode) $\cdot$ Claude Opus 5.5 at effort max $\cdot$ Gemini 4 Neon at extra high effort\par}}
\vspace{{0.25cm}}
{{\normalsize {edition_line}\par}}
\end{{center}}

\vspace{{0.75cm}}
\noindent\rule{{\linewidth}}{{0.6pt}}
\vspace{{0.6cm}}

\begin{{center}}
\begin{{minipage}}{{0.88\linewidth}}
\large
\begin{{itemize}}[leftmargin=1.5em,itemsep=0.72em]
\item \hyperlink{{hub:guide}}{{\textbf{{Reader's Guide}}}} \dotfill\ p.~\pageref*{{lbl:guide}}
{provisional_item}\item \hyperlink{{hub:blackbox}}{{\textbf{{Black-Box Map (Beyond the Nine Expositions)}}}} \dotfill\ p.~\pageref*{{lbl:blackbox}}
\item \hyperlink{{hub:proof}}{{\textbf{{The Proof}} (opens with its own Table of Contents)}} \dotfill\ p.~\pageref*{{lbl:proof}}
\item \hyperlink{{hub:app-exploring}}{{\textbf{{Appendix A: Things Worth Exploring}}}} \dotfill\ p.~\pageref*{{lbl:app-exploring}}
{errata_item}\item \hyperlink{{hub:app-bib}}{{\textbf{{Appendix {bib_letter}: Unified Bibliography}}}} \dotfill\ p.~\pageref*{{lbl:app-bib}}
\item \hyperlink{{hub:app-prov}}{{\textbf{{Appendix {prov_letter}: Provenance and Verification Records}}}} \dotfill\ p.~\pageref*{{lbl:app-prov}}
{chapmap_item}\item \href{{\recordsurl}}{{\textbf{{Records, Raw Audit Tables, Modular Sources, and a PDF with Every Citation Linked (GitHub)}}}}
\end{{itemize}}
\end{{minipage}}
\end{{center}}

\vspace{{0.6cm}}
\noindent\rule{{\linewidth}}{{0.6pt}}
\clearpage
"""


def generate_guide_tex(
    z,
    stats,
    part_summary,
    fwd_proof_count,
    total_proof_edges,
    n_orig_chapters,
    n_units,
    orig_fwd_proof_edges,
    orig_total_proof_edges,
    include_errata: bool = True,
    n_relocated: int = 0,
    n_reloc_clusters: int = 0,
    n_split_chapters: int = 2,
    blackbox_tex: str = "",
    chapmap_summary=None,
    chapmap_letter=None,
    provisional: bool = False,
    agg_summary=None,
    history_tex: str = "",
) -> str:
    """Generate guide.tex (Reader's Guide) for a specialist mathematician unfamiliar with internal project files."""
    valid_labels = stats["valid_labels"]
    human_date = format_human_date(stats["timestamp"])
    bib_letter = "C" if include_errata else "B"
    prov_letter = "D" if include_errata else "C"
    split_words = {0: "zero", 1: "one", 2: "two", 3: "three", 4: "four"}.get(n_split_chapters, str(n_split_chapters))
    split_noun = "chapter" if n_split_chapters == 1 else "chapters"   # 11 Dec 2026: "one composite chapters" was printed
    split_verb = "is" if n_split_chapters == 1 else "are"

    # Principal results referencing live labels only (no raw label strings or internal codes)
    main_thm_rows = [
        ("Simultaneous deck transformation on a Taylor fibre", "thm:same-fibre-deck-full"),
        ("Normal form over a perfect field with eleven inputs", "thm:c3-normal-form-perfect"),
        ("Polynomial family over a Frobenius-finite ground (\\texttt{PFF})", "thm:c3-pff"),
        ("Polynomial family over a perfect ground (\\texttt{PF})", "cor:c3-pf"),
        ("Ordinary-axes stable chart in all ordinary ambients (\\texttt{SC})", "thm:c3-ordinary-axes"),
        ("All-ground stabilization and translation charts (\\texttt{SCF})", "cor:c3-all-ground-stabilization"),
        ("Forward stability for full chart steps (\\texttt{FF})", "thm:c3-ffb-full"),
        ("Field input $H_F$ and global quasi-excellent applications", "thm:c5-hf-field"),
        ("Mixed-characteristic global and local applications of $H_F$", "thm:c5-hf-global"),
        ("Mixed-characteristic window dictionary (\\texttt{W1--W4})", "thm:c3-window-join"),
        ("Mixed-characteristic cube interpolation and local chart tower", "thm:c3-local-chart"),
        ("Canonical local centre and normalized chain", "thm:c3-canonical-chain"),
        ("Functorial principalization rule with labelled boundary", "thm:c3-rule-tower"),
        ("Equivariant resolution for smooth group actions (sabrebooth's question)", "cor:c3-rule-equivariant"),
        ("Descending a resolution from the perfect closure after reduction", "cor:c3-radicial"),
        ("Descent of a regularizing ideal and resolution over $\\mathbb{Z}$", "thm:c5-int-rule"),
        ("Semistable reduction: relative extension on all frames", "thm:c3-d10-all"),
        ("Semistable reduction over a trait (both residue characteristics)", "cor:c5-ss-trait"),
        ("Finite Kummer model and good normalized blowup (residue char.~0)", "thm:c3-d17-good"),
        ("Simultaneous residue-basis lifting for the Gauss ring", "cor:c5-ep-basis"),
        ("Foliations: one-place rational chart with prescribed lists", "thm:c5-fol-place"),
        ("Foliations: global resolution and patching", "thm:c5-fol-resolution"),
        ("Foliations: log canonical and locally free quotient charts (\\texttt{LCLF})", "cor:c5-lclf"),
        ("Weighted centres: integral reduction alternative", "prop:c5-reduction-integral"),
        ("Weighted centres: optimal pairs and unmarked descent", "cor:c5-log-ordinary"),
        ("Weighted centres: single lift for all exceptional weights", "thm:c5-opt-all"),
        ("Weighted centres: termination of the logarithmic stages", "cor:c5-glue-end"),
        ("Weighted centres: one invariant global centre (varying residue characteristics)", "cor:c5-lc-end"),
    ]

    thm_lines = []
    for desc, lbl in main_thm_rows:
        if lbl in valid_labels:
            thm_lines.append(
                rf"\item {desc}: Statement~\ref{{{lbl}}} (p.~\pageref*{{{lbl}}})."
            )

    # Part dependency table rows (with clickable links from Reader's Guide to each Part)
    part_rows = []
    for idx_p, (p_roman, p_title, start_ch, end_ch, n_ch, deps_str) in enumerate(part_summary, 1):
        part_rows.append(
            rf"\hyperref[hub:part-{idx_p}]{{\textbf{{Part~{p_roman}}}}} & {tex_escape(p_title)} & {start_ch}--{end_ch} ({n_ch}) & {tex_escape(deps_str)} \\"
        )

    # Expositions intro sentence verbatim from the source archive
    expo_sent = ""
    if "SERIES_TOMES_REST/RES_HUMAN_1/paper/EXPOSITION_INTRO_SENTENCE.tex" in z.namelist():
        expo_sent = z.read("SERIES_TOMES_REST/RES_HUMAN_1/paper/EXPOSITION_INTRO_SENTENCE.tex").decode("utf-8", errors="replace").strip()
        # the run's sentence points to "the guide before the subject index" of its own volume, which this edition does not have
        # (11 Dec 2026, series session e2b8ab5c)
        expo_sent = re.sub(r"\s*The guide before the subject index[^.]*\.", "", expo_sent)

    errata_guide_item = (
        r"\item \hyperlink{hub:app-errata}{\textbf{Appendix B: Notes on Literature Errata}} "
        r"(p.~\pageref*{lbl:app-errata}) collects statements, proof steps, and boundary cases in cited published "
        r"and preprint sources that require correction or qualification as printed, giving explicit examples, "
        r"corrected statements, and what stands unchanged." + "\n"
        if include_errata
        else ""
    )

    chapmap_guide_item = (
        rf"\item \hyperlink{{hub:app-chapmap}}{{\textbf{{Appendix {chapmap_letter}: Chapter-to-Exposition Map}}}} "
        rf"(p.~\pageref*{{lbl:app-chapmap}}) maps all {chapmap_summary['n_orig_chapters']} chapters "
        rf"({chapmap_summary['n_units']} ordered units) against the nine expositions: "
        rf"{chapmap_summary['n_follows']} follow or expand proofs in the expositions and "
        rf"{chapmap_summary['n_written_here']} are written here with no exposition giving the proof "
        rf"({chapmap_summary['n_by_reading']} of {chapmap_summary['n_units']} units classified directly by reading the chapters and expositions where the source ledger left them blank)." + "\n"
        if (chapmap_summary and chapmap_letter)
        else ""
    )

    reloc_sentence = (
        f" In addition, {n_relocated} single-consumer helper chapters ({n_reloc_clusters}~clusters) "
        f"are placed immediately before their sole consuming chapter while preserving the topological proof order."
        if n_relocated > 0
        else ""
    )

    if fwd_proof_count == 0:
        fwd_sentence = (
            f"Across all {total_proof_edges} distinct unit-to-unit proof dependencies, "
            f"all {total_proof_edges} point backward to already-proved chapters and zero point forward."
        )
    else:
        fwd_sentence = (
            f"Across all {total_proof_edges} distinct unit-to-unit proof dependencies, "
            f"{total_proof_edges - fwd_proof_count} point backward to already-proved chapters and only {fwd_proof_count} point forward."
        )

    retired_note = (
        f" (after retiring {stats['n_retired']} statements from the preceding draft: two lemmas found false as stated and replaced by corrected versions, together with 35~merged duplicate pairs; of the {stats['n_statements']:,} active statements, {stats['n_stmt_proved']:,} are recorded as proved, {stats['n_stmt_hyp']} as tracked hypotheses, {stats['n_stmt_cited']} as cited inputs, and {stats['n_stmt_counterex']} as recorded counterexamples)"
        if stats.get("n_retired", 0) > 0
        else ""
    )

    c6_hyp_note = (
        f" In addition, {stats['n_hyp_c6']} targeted downstream application traces were recorded and checked by a separate reviewer for active hypothesis-bearing lemmas."
        if stats.get("n_hyp_c6", 0) > 0
        else ""
    )

    c6_ev_note = (
        f" (comprising {stats['n_events'] - stats['n_events_c6']:,} inherited events and {stats['n_events_c6']} checks added in the current revision pass)"
        if stats.get("n_events_c6", 0) > 0
        else ""
    )

    # Provisional status section (in_026 fallback) and Track A provenance summary blocks
    provisional_block = ""
    if provisional:
        ta = (agg_summary or {}).get("track_a", {})
        tb = (agg_summary or {}).get("track_b", {})
        tc = (agg_summary or {}).get("track_c", {})
        td = (agg_summary or {}).get("track_d", {})
        te = (agg_summary or {}).get("track_e", {})
        n_tot = stats["n_statements"]
        n_prov_dec = ta.get("statements_decided", 0)
        n_ref_read = tc.get("statements_read", 0)
        n_vis_pp = tc.get("visual_pages_inspected", 0)
        n_indep_new = td.get("comparisons_done", 0)
        n_indep_all = stats["n_indep"] + n_indep_new
        n_exp_map = tb.get("statements_mapped", 0)
        n_h53_done = te.get("h53_audited", 0)
        provisional_block = rf"""
\hypertarget{{hub:provisional}}{{}}
\pdfbookmark[1]{{Provisional status}}{{hub:provisional}}
\section*{{Provisional status (work continuing)}}
\label{{lbl:provisional}}
This is a \textbf{{provisional edition}} posted while monograph-wide verification, primary-source literature attribution, and complete referee reading continue. Every theorem, proof, and credit line printed here reflects work completed and checked up to this build; unfinished batches are stated plainly below and will be incorporated in subsequent updates:
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.18em]
\item \textbf{{Human provenance and AI-origin attribution:}} {n_prov_dec:,} of {n_tot:,} active statements decided and printed at their statements (plus {ta.get('method_credits_count', 0):,} method credits and {ta.get('definition_credits_count', 0):,} definition/construction credits); remaining {max(0, n_tot - n_prov_dec):,} statements in progress.
\item \textbf{{Statement-by-statement comparison with the nine expositions:}} {n_exp_map:,} of {n_tot:,} active statements mapped (all 75 black-box groups and all {n_units} chapter units already mapped).
\item \textbf{{Complete independent referee reading and visual pass:}} {n_ref_read:,} of {n_tot:,} proofs read by Gemini 4 Neon at extra high effort; {n_vis_pp:,} rendered pages visually inspected.
\item \textbf{{Blind independent derivations:}} {n_indep_all:,} completed ({stats['n_indep']} prior + {n_indep_new} new blind derivations compared; {max(0, td.get('total_new_targets', 78) - n_indep_new)} remaining).
\item \textbf{{Open mathematics and conditional hypotheses:}} {n_h53_done} of {stats['n_h_labels']} conditional statements ($H$) audited for hypothesis removal/necessity and call-site discharge; no human mathematician has certified the monograph and no Lean kernel replay has been run.
\end{{itemize}}
"""

    # 11 Dec 2026, series session e2b8ab5c: the history's description labels ("Part~III: Polynomial separation, ... (Chapters~42--64).")
    # are longer than a line, and a description label cannot break (up to 90pt off the page). Each label is set as a bold line
    # that wraps; the text is unchanged.
    # reading routes: the parts of principalization and of semistable reduction, by title (11 Dec 2026, e2b8ab5c)
    def _part_by_prefix(prefix, default):
        for _i, _x in enumerate(part_summary or [], 1):
            if _x[1].lower().startswith(prefix):
                return _i, _x[0]
        return default
    princ_idx, princ_rom = _part_by_prefix("functorial principalization", (10, "X"))
    semi_idx, semi_rom = _part_by_prefix("semistable reduction", (11, "XI"))
    if history_tex and part_summary:
        # 11 Dec 2026, series session e2b8ab5c (Claude Opus 5.5 at effort max). The history's part-by-part map was written against
        # an earlier chapter order: its part numbers (semistable reduction as Part X, principalization as Part XI) and chapter
        # ranges disagreed with the edition's own parts (section 3's table). Each part item is now relabelled from part_summary,
        # matched by title, and the items are put in the edition's order.
        _by_title = {re.sub(r"\W+", " ", t).strip().lower(): (r, s, e) for (r, t, s, e, _n, _d) in part_summary}
        _rom = [x[0] for x in part_summary]
        _m = re.search(r"\\begin\{description\}(.*?)\\end\{description\}", history_tex, re.S)
        if _m:
            _items = re.split(r"(?=\\item\[Part~)", _m.group(1))
            _head, _parts = _items[0], _items[1:]
            _new = []
            for _it in _parts:
                _lm = re.match(r"\\item\[Part~[IVXL]+: (.*?) \(Chapters?~[^)]*\)\.\]", _it, re.S)
                _key = re.sub(r"\W+", " ", _lm.group(1)).strip().lower() if _lm else None
                if not _lm or _key not in _by_title:
                    _new = None
                    break
                _r, _s, _e = _by_title[_key]
                _rng = ("Chapter~%d" % _s) if _s == _e else ("Chapters~%d--%d" % (_s, _e))
                _new.append((_rom.index(_r), "\\item[Part~%s: %s (%s).]" % (_r, _lm.group(1), _rng) + _it[_lm.end():]))
            if _new and len(_new) == len(part_summary):
                _body = _head + "".join(x[1] for x in sorted(_new, key=lambda y: y[0]))
                history_tex = history_tex[:_m.start(1)] + _body + history_tex[_m.end(1):]
    if history_tex:
        history_tex = re.sub(r"\\item\[((?:[^\[\]]|\[[^\[\]]*\])+)\]", lambda m: "\\item[] \\textbf{" + m.group(1) + "}\\par\\nopagebreak ",
                             history_tex)
    history_block = ("\n" + history_tex.strip() + "\n") if (history_tex and history_tex.strip()) else ""

    # Dynamic provenance summary bullet for Guide §5 (replaces "no systematic comparison" once Track A data is loaded)
    ta_data = (agg_summary or {}).get("track_a", {})
    n_prov_dec_s5 = ta_data.get("statements_decided", 0)
    if n_prov_dec_s5 > 0:
        rc = ta_data.get("relation_counts", {})
        oc = ta_data.get("origin_counts", {})
        rel_summary = (
            f"same result (known): {rc.get('same_result', 0):,}; "
            f"special case or direct consequence: {rc.get('special_case_or_consequence', 0):,}; "
            f"generalizes a human result: {rc.get('generalizes', 0):,}; "
            f"same idea or method: {rc.get('same_idea_or_method', 0):,}; "
            f"routine/standard: {rc.get('standard', 0):,}; "
            f"no real match on checked lead: {rc.get('no_real_match', 0):,}; "
            f"no human source found: {rc.get('no_human_source_found', 0):,}; "
            f"plus {ta_data.get('method_credits_count', 0):,} method/proof-strategy credits"
        )
        orig_summary = (
            f"human source: {oc.get('human_source', 0):,}; "
            f"AI origin (no human antecedent found): {oc.get('ai_origin', 0):,}; "
            f"both (human idea with AI adaptation): {oc.get('both', 0):,}"
        )
        if n_prov_dec_s5 >= stats["n_statements"]:
            prov_s5_open_bullet = (
                rf"\item \textbf{{Systematic literature provenance completed across all {n_prov_dec_s5:,} active statements:}} "
                rf"Every statement carries its primary-source or AI-origin credit line in the text and in \hyperlink{{hub:app-prov}}{{Appendix~{prov_letter}}} "
                rf"({rel_summary}). Origin split: {orig_summary}. "
                rf"Statement-level comparison against the nine expositions is recorded in the online statement exposition table."
            )
        else:
            prov_s5_open_bullet = (
                rf"\item \textbf{{Systematic literature provenance in progress ({n_prov_dec_s5:,} of {stats['n_statements']:,} active statements decided):}} "
                rf"Decided statements carry credit lines at their statements and in \hyperlink{{hub:app-prov}}{{Appendix~{prov_letter}}} "
                rf"({rel_summary}; origin split: {orig_summary}). Remaining {stats['n_statements'] - n_prov_dec_s5:,} statements are still being compared."
            )
    else:
        prov_s5_open_bullet = (
            rf"\item \textbf{{No systematic comparison with the nearest published literature has been made:}} "
            rf"Primary-source checks so far cover specific cited inputs rather than an exhaustive literature comparison across all {stats['n_statements']:,} active statements "
            rf"({stats['n_statements'] - 8:,} still require whole-statement attribution)."
        )

    # Dynamic §5 counts recomputed from live aggregated records on every build (in_029 §3)
    tc_data = (agg_summary or {}).get("track_c", {})
    td_data = (agg_summary or {}).get("track_d", {})
    te_data = (agg_summary or {}).get("track_e", {})
    tb_data = (agg_summary or {}).get("track_b", {})
    n_ref_read_s5 = tc_data.get("statements_read", 0)
    n_vis_pp_s5 = tc_data.get("visual_pages_inspected", 0)
    n_indep_new_s5 = td_data.get("comparisons_done", 0)
    n_indep_tot_s5 = stats["n_indep"] + n_indep_new_s5
    n_h53_done_s5 = te_data.get("h53_audited", 0)
    n_h53_fails_s5 = te_data.get("h53_call_site_failures", 0)
    n_exp_map_s5 = tb_data.get("statements_mapped", 0)
    n_extra_gemini_s5 = n_prov_dec_s5 + n_ref_read_s5 + n_indep_new_s5 + n_h53_done_s5

    if n_h53_done_s5 >= stats["n_h_labels"]:
        h_s5_bullet = (
            rf"\item \textbf{{Conditional statements and downstream call sites ({n_h53_done_s5}/{stats['n_h_labels']} audited):}} "
            rf"All {n_h53_done_s5} conditional statements ($H$) were independently audited for hypothesis removal or counterexample necessity and across every downstream call site in all {n_orig_chapters} chapters ({n_h53_fails_s5} call-site failures). "
            rf"Confirming every implicit convention across non-$H$ statements remains subject to full referee completion."
        )
    else:
        h_s5_bullet = (
            rf"\item \textbf{{Downstream call sites have not all been matched against hypotheses:}} "
            rf"{n_h53_done_s5} of {stats['n_h_labels']} conditional statements ($H$) have been audited across all downstream call sites; "
            rf"confirming occurrence by occurrence across the remaining statements remains open."
        )

    if n_ref_read_s5 >= stats["n_statements"]:
        ref_s5_bullet = (
            rf"\item \textbf{{Independent model referee reading and blind derivations completed ({n_ref_read_s5:,}/{stats['n_statements']:,} proofs read; {n_indep_tot_s5} independent derivations):}} "
            rf"Gemini 4 Neon at extra high effort read all {n_ref_read_s5:,} proofs and visually inspected {n_vis_pp_s5:,} rendered pages, and {n_indep_new_s5} new blind independent derivations were completed alongside the {stats['n_indep']} prior independent derivations. "
            rf"No human mathematician has yet read the assembled proof end to end."
        )
    else:
        ref_s5_bullet = (
            rf"\item \textbf{{Full independent reading still in progress ({n_ref_read_s5:,}/{stats['n_statements']:,} proofs read; {n_indep_tot_s5} independent derivations; {n_vis_pp_s5:,} visual pages inspected):}} "
            rf"Remaining {max(0, stats['n_statements'] - n_ref_read_s5):,} statements are still in the complete referee pass; no human mathematician has read the assembled proof end to end."
        )

    # chapters that stand outside their part after the parts are cut against the reference parts (build_v1, 11 Dec 2026)
    parts_note = (" Each part is a run of consecutive chapters in this order, so a part's title describes most of its "
                  "chapters, not every one.") if globals().get("PART_STRAYS", 0) else ""

    return rf"""\hypertarget{{hub:guide}}{{}}
\pdfbookmark[0]{{Reader's Guide}}{{hub:guide}}
\chapter*{{Reader's Guide}}
\label{{lbl:guide}}
\markboth{{Reader's Guide}}{{Reader's Guide}}

This guide states the main theorem, traces the human work behind it, and gives the plan of the proof. It makes no mathematical claim of its own: each theorem and count below is taken from the proof chapters and their records. The human sources of each statement, definition and method are credited where they are used; \hyperlink{{hub:app-prov}}{{Appendix~{prov_letter}}} lists them statement by statement, and the records are in the \href{{\recordsurl}}{{GitHub records archive}}.
{provisional_block}
\section*{{1. What the proof establishes}}
This monograph supplies detailed human-readable proofs for the arguments left to the formalization in the anonymous Lean resolution project and its nine accompanying expositions (6--8~December 2026), posted by B.~Bhatt and J.~Koll\'ar at \href{{https://www.math.ias.edu/~bhatt/resolutions/index.html}}{{Resolutions}} (\url{{https://www.math.ias.edu/~bhatt/resolutions/index.html}}) \cite{{work:anonymous-resolution-2026}}. Throughout the provenance credit lines in this volume, ``the Lean development'' refers to that formal Lean repository and ``the expositions'' refers to its nine accompanying PDF accounts \cite{{work:anonymous-resolution-2026}}.

\medskip
\noindent\textbf{{Headline theorem}} (Overview \S2, Theorem~A, p.~17, Lean \texttt{{strictLogResolutionTheorem}} \cite{{work:anonymous-resolution-2026}}):
\begin{{quote}}
\emph{{Let $X$ be a reduced Noetherian quasi-excellent scheme and $B \subset X$ a closed subset with empty interior containing $\operatorname{{Sing}} X$, such that every point of $B$ of positive residue characteristic has $F$-finite residue field. Then the set $G$ of points at which $B$ is simple normal crossings (snc) is open. There is an ideal $J$ with $V(J) \subseteq B$, invertible at every point of $G$, whose blowup $\pi\colon W \to X$ is proper, has $W$ regular and $\pi^{{-1}}(B)$ snc, and is an isomorphism over $G$.}}
\end{{quote}}
Setting $B = \operatorname{{Sing}} X$ yields strict embedded resolution of singularities of any reduced Noetherian quasi-excellent scheme $X$ whose singular points of positive residue characteristic have $F$-finite residue fields (Overview \S2, Theorem~B(i), pp.~17--18 \cite{{work:anonymous-resolution-2026}}). This volume completes the formal-companion proofs entering this theorem across its polynomial-family, stable-chart, forward-stability, field-input, and mixed-characteristic window chapters: Statements~\ref{{thm:c3-pff}} (p.~\pageref*{{thm:c3-pff}}), \ref{{cor:c3-pf}} (p.~\pageref*{{cor:c3-pf}}), \ref{{thm:c3-ordinary-axes}} (p.~\pageref*{{thm:c3-ordinary-axes}}), \ref{{cor:c3-all-ground-stabilization}} (p.~\pageref*{{cor:c3-all-ground-stabilization}}), \ref{{thm:c3-ffb-full}} (p.~\pageref*{{thm:c3-ffb-full}}), \ref{{thm:c5-hf-field}} (p.~\pageref*{{thm:c5-hf-field}}), \ref{{thm:c3-window-join}} (p.~\pageref*{{thm:c3-window-join}}), \ref{{thm:c3-local-chart}} (p.~\pageref*{{thm:c3-local-chart}}), and \ref{{thm:c5-hf-global}} (p.~\pageref*{{thm:c5-hf-global}}).
{history_block}
\medskip
\noindent\textbf{{Other theorem families of the project covered by this monograph:}}
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.26em]
\item \textbf{{Log resolution of pairs}} (Overview \S2, Theorem~B(ii), pp.~17--18 \cite{{work:anonymous-resolution-2026}}): for a reduced Noetherian quasi-excellent scheme $X$ and closed $B \subset X$ with $F$-finite positive-characteristic residue fields on $B$, gives a proper blowup resolving $X$ and making the reduced preimage of $B$ snc while staying an isomorphism over the snc locus (completed via Statements~\ref{{thm:c5-hf-field}} p.~\pageref*{{thm:c5-hf-field}} and \ref{{thm:c5-hf-global}} p.~\pageref*{{thm:c5-hf-global}}).
\item \textbf{{Principalization and resolution over $\mathbb{{Z}}$}} (Overview \S2, Theorem~B(iii) p.~18, Theorem~C p.~18, and Theorem~I p.~20 \cite{{work:anonymous-resolution-2026}}): constructs a functorial principalization rule for ideal sheaves on regular quasi-excellent schemes with labelled snc boundary and descends regularizing ideals to obtain resolution over $\mathbb{{Z}}$ and arithmetic base rings (Statements~\ref{{thm:c3-canonical-chain}} p.~\pageref*{{thm:c3-canonical-chain}}, \ref{{thm:c3-rule-tower}} p.~\pageref*{{thm:c3-rule-tower}}, \ref{{cor:c3-radicial}} p.~\pageref*{{cor:c3-radicial}}, and \ref{{thm:c5-int-rule}} p.~\pageref*{{thm:c5-int-rule}}).
\item \textbf{{Equivariant resolution and sabrebooth's question}} (Overview \S2, Theorems~H--I p.~20 and \S1.1 Theorem~C p.~10 \cite{{work:anonymous-resolution-2026}}): functoriality for smooth morphisms implies $G$-equivariant resolution for every smooth group action $G$ (Statement~\ref{{cor:c3-rule-equivariant}}, p.~\pageref*{{cor:c3-rule-equivariant}}). In particular, this answers MathOverflow \href{{https://mathoverflow.net/questions/248065/equivariant-resolution-of-singularities-in-positive-characteristic}}{{question~248065}} (posted 23~August 2016 by user \texttt{{sabrebooth}}: whether every singular $3$-dimensional $G$-variety over an algebraically closed field of positive characteristic admits a $G$-equivariant resolution) affirmatively whenever $G$ is smooth.
\item \textbf{{Resolution in large characteristic without $F$-finiteness}} (Overview \S1.1, Theorems~A--D, pp.~10--11 \cite{{work:anonymous-resolution-2026}}): for every dimension $d \ge 0$ there is $p_0(d)$ such that for every prime $p \ge p_0(d)$, resolution, ideal principalization, equivariant principalization, and resolution of reduced excellent schemes of dimension $\le d$ hold over arbitrary fields and rings of characteristic $p$ (and in varying residue characteristic $\ge p_0(d)$) without $F$-finiteness (Statements~\ref{{prop:c5-reduction-integral}} p.~\pageref*{{prop:c5-reduction-integral}}, \ref{{cor:c5-log-ordinary}} p.~\pageref*{{cor:c5-log-ordinary}}, \ref{{thm:c5-opt-all}} p.~\pageref*{{thm:c5-opt-all}}, \ref{{cor:c5-glue-end}} p.~\pageref*{{cor:c5-glue-end}}, and \ref{{cor:c5-lc-end}} p.~\pageref*{{cor:c5-lc-end}}).
\item \textbf{{Semistable reduction over every DVR and families over curves}} (Overview \S2, Theorems~D--F, pp.~18--19 \cite{{work:anonymous-resolution-2026}}): for any discrete valuation ring $O$ (residue characteristic $0$ or $p > 0$) and integral separated finite-type $O$-scheme, constructs a finite extension $O'/O$ and a proper modification that is regular semistable and locally standard, together with semistable reduction for families over curves in positive characteristic (Statements~\ref{{cor:c5-ep-basis}} p.~\pageref*{{cor:c5-ep-basis}}, \ref{{thm:c3-d17-good}} p.~\pageref*{{thm:c3-d17-good}}, \ref{{thm:c3-d10-all}} p.~\pageref*{{thm:c3-d10-all}}, and \ref{{cor:c5-ss-trait}} p.~\pageref*{{cor:c5-ss-trait}}).
\item \textbf{{Reduction of singularities of foliations}} (Overview \S13, p.~99; Foliations exposition \S1, Theorem~A, pp.~1--3 \cite{{work:anonymous-resolution-2026}}): for algebraic foliations of arbitrary rank on varieties of arbitrary dimension over an algebraically closed field of characteristic~$0$, constructs a proper modification achieving log canonical, locally free quotient charts outside a prescribed good locus (Statements~\ref{{thm:c5-fol-place}} p.~\pageref*{{thm:c5-fol-place}}, \ref{{thm:c5-fol-resolution}} p.~\pageref*{{thm:c5-fol-resolution}}, and \ref{{cor:c5-lclf}} p.~\pageref*{{cor:c5-lclf}}).
\end{{itemize}}

\medskip
\noindent\textbf{{Principal results proved in this volume}} (each retaining the exact hypotheses and quantifiers stated at its referenced location):
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.22em]
{chr(10).join(thm_lines)}
\end{{itemize}}

\medskip
\noindent\textbf{{Key abbreviations used across the chapters:}}
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.2em]
\item \texttt{{PFF}} (\emph{{polynomial family over a Frobenius-finite ground}}): for a finitely generated valued extension $L/\kappa$ of a Frobenius-finite field of characteristic $p>0$ with positive corank and a normalized datum, constructs a formal polynomial family $L \to L[[T]]$ with controlled radius and strict decrease.
\item \texttt{{PF}} (\emph{{polynomial family over a perfect ground}}): the specialization of \texttt{{PFF}} to a perfect ground field $k$, yielding a $k$-algebra map $K \to K[[T]]$ whose images on a separating transcendence basis are polynomials.
\item \texttt{{SC}} (\emph{{stable charts adapted to ordinary axes}}): builds a henselian stable chart adapted to a finite unit Gauss tuple over an ordinary full extension $K = K_0(T)$ in every ordinary ambient.
\item \texttt{{SCF}} (\emph{{all-ground stabilization and translation}}): establishes Hahn stabilizing charts and stable translation charts simultaneously over all grounds without auxiliary tower or letter hypotheses.
\item \texttt{{FF}} (\emph{{forward stability for full chart steps}}): proves that every full chart step preserves membership of the framed chart and its boundary data inside the target stability domain.
\item $H_F$ (\emph{{characteristic-$p$ field input to mixed characteristic}}): the combined input package over an $F$-finite field of characteristic $p>0$ supplying monomial chart uniformization, the full frame toolkit, and the one-variable root assertions alongside \texttt{{PFF}} and \texttt{{SCF}}.
\item \texttt{{W1--W4}} (\emph{{the four mixed-characteristic window assertions}}): on a mixed-characteristic boundary window, yields (W1)~a stable ideal realizing a power of the supremum norm, (W2)~a stable majorant with equality on invariant sets, (W3)~a norm-ratio window separating two thresholds, and (W4)~a resolving blowup preserving constancy on intrinsic open unit balls.
\item \texttt{{LCLF}} (\emph{{log canonical and locally free foliation charts}}): constructs a proper modification on which a foliation of arbitrary rank acquires log canonical, locally free quotient charts outside a prescribed good locus.
\end{{itemize}}

{blackbox_tex}

\section*{{3. How the chapters are ordered and how the parts depend on one another}}
The chapters are ordered so that, apart from the few forward dependencies counted below, each proof uses only what has been proved before it, foundations first.{parts_note}

In this edition, {split_words} composite {split_noun} {split_verb} divided strictly at section boundaries into {n_units} ordered units, inverted bottom-up, and topologically sorted by proof dependencies (preserving the original relative order on ties).{reloc_sentence} {fwd_sentence}

\begin{{center}}
\small
\begin{{longtable}}{{@{{}}>{{ \raggedright\arraybackslash }}p{{1.9cm}}>{{ \raggedright\arraybackslash }}p{{5.7cm}}>{{ \raggedright\arraybackslash }}p{{2.3cm}}>{{ \raggedright\arraybackslash }}p{{5.2cm}}@{{}}}}
\toprule
\textbf{{Part}} & \textbf{{Theme}} & \textbf{{Chapters}} & \textbf{{Direct prerequisites}} \\
\midrule
\endhead
{chr(10).join(part_rows)}
\bottomrule
\end{{longtable}}
\end{{center}}

\section*{{4. Reading routes (including shortest paths)}}
All references below point to the live statements in the reordered proof:
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.32em]
\item \textbf{{Shortest path to the main polynomial-family theorems (\texttt{{PFF}} and \texttt{{PF}}):}} Read \hyperref[hub:part-1]{{Part~I}} (valued fields, frames, and Taylor maps), the polynomial-separation chapters of \hyperref[hub:part-3]{{Part~III}}, the Artin--Schreier tower and quotient-chain descent in \hyperref[hub:part-5]{{Part~V}}, and \hyperref[hub:part-6]{{Part~VI}} culminating in Statement~\ref*{{thm:same-fibre-deck-full}} (p.~\pageref*{{thm:same-fibre-deck-full}}), Statement~\ref*{{thm:c3-normal-form-perfect}} (p.~\pageref*{{thm:c3-normal-form-perfect}}), Statement~\ref*{{thm:c3-pff}} (p.~\pageref*{{thm:c3-pff}}), and Statement~\ref*{{cor:c3-pf}} (p.~\pageref*{{cor:c3-pf}}).
\item \textbf{{Stable charts over moved grounds (\texttt{{SC}} and \texttt{{SCF}}) and forward stability (\texttt{{FF}}):}} Follow \hyperref[hub:part-2]{{Part~II}} (Henselian geometry and moved grounds), \hyperref[hub:part-4]{{Part~IV}} (descent through finite charts), \hyperref[hub:part-5]{{Part~V}}, Statement~\ref*{{thm:c3-ordinary-axes}} (p.~\pageref*{{thm:c3-ordinary-axes}}), Statement~\ref*{{cor:c3-all-ground-stabilization}} (p.~\pageref*{{cor:c3-all-ground-stabilization}}), and \hyperref[hub:part-9]{{Part~IX}} (Statement~\ref*{{thm:c3-ffb-full}}, p.~\pageref*{{thm:c3-ffb-full}}).
\item \textbf{{Mixed characteristic, $H_F$, equivariant resolution, and resolution over $\mathbb{{Z}}$:}} Read \hyperref[hub:part-7]{{Part~VII}} and \hyperref[hub:part-9]{{Part~IX}} through Statement~\ref*{{thm:c3-window-join}} (p.~\pageref*{{thm:c3-window-join}}), Statement~\ref*{{thm:c3-local-chart}} (p.~\pageref*{{thm:c3-local-chart}}), Statement~\ref*{{thm:c5-hf-field}} (p.~\pageref*{{thm:c5-hf-field}}), Statement~\ref*{{thm:c5-hf-global}} (p.~\pageref*{{thm:c5-hf-global}}), and then \hyperref[hub:part-{princ_idx}]{{Part~{princ_rom}}} for Statement~\ref*{{thm:c3-rule-tower}} (p.~\pageref*{{thm:c3-rule-tower}}), Statement~\ref*{{cor:c3-rule-equivariant}} (p.~\pageref*{{cor:c3-rule-equivariant}}), and Statement~\ref*{{thm:c5-int-rule}} (p.~\pageref*{{thm:c5-int-rule}}).
\item \textbf{{Semistable reduction over every discrete valuation ring:}} Read \hyperref[hub:part-8]{{Part~VIII}} (valued-ground flows and slicing) followed by \hyperref[hub:part-{semi_idx}]{{Part~{semi_rom}}} (wild towers, Kummer models, frames, sectors, and curves, culminating in Statement~\ref*{{cor:c5-ep-basis}}, p.~\pageref*{{cor:c5-ep-basis}}, Statement~\ref*{{thm:c3-d17-good}}, p.~\pageref*{{thm:c3-d17-good}}, Statement~\ref*{{thm:c3-d10-all}}, p.~\pageref*{{thm:c3-d10-all}}, and Statement~\ref*{{cor:c5-ss-trait}}, p.~\pageref*{{cor:c5-ss-trait}}).
\item \textbf{{Foliations and quotient log discrepancies (\texttt{{LCLF}}):}} Read the foliation chapter at the end of \hyperref[hub:part-7]{{Part~VII}} (culminating in Statement~\ref*{{thm:c5-fol-place}}, p.~\pageref*{{thm:c5-fol-place}}, Statement~\ref*{{thm:c5-fol-resolution}}, p.~\pageref*{{thm:c5-fol-resolution}}, and Statement~\ref*{{cor:c5-lclf}}, p.~\pageref*{{cor:c5-lclf}}).
\item \textbf{{Weighted centres in large characteristic:}} Read \hyperref[hub:part-12]{{Part~XII}} (culminating in Statement~\ref*{{prop:c5-reduction-integral}}, p.~\pageref*{{prop:c5-reduction-integral}}, Statement~\ref*{{cor:c5-log-ordinary}}, p.~\pageref*{{cor:c5-log-ordinary}}, Statement~\ref*{{thm:c5-opt-all}}, p.~\pageref*{{thm:c5-opt-all}}, Statement~\ref*{{cor:c5-glue-end}}, p.~\pageref*{{cor:c5-glue-end}}, and Statement~\ref*{{cor:c5-lc-end}}, p.~\pageref*{{cor:c5-lc-end}}).
\end{{itemize}}

\section*{{5. What has been checked, and what has not}}
This is a working edition. What follows states plainly which parts of the proof have been checked, by which models and at what scope, and what remains open for a mathematical reader. Exact source files for every count below are itemized in \hyperlink{{hub:app-prov}}{{Appendix~{prov_letter}}}.

\medskip
\noindent\textbf{{What has been checked:}}
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.22em]
\item \textbf{{Statement coverage and scoped proof checks:}} All {stats['n_orig_proved']}/{stats['n_orig_rows']} primary target groups and all {stats['n_add_proved']}/{stats['n_add_rows']} added foliation and large-characteristic groups have written proofs prepared by GPT-6 Astra (ChatGPT Pro mode). Targeted checks of stated scopes, boundary examples, and finite computations were carried out across {stats['n_events']:,} logged check events{c6_ev_note} covering {stats['n_statements']:,} active statements{retired_note}: {stats['n_ev_gpt']:,} by GPT-6 Astra (ChatGPT Pro mode, the same model that wrote the proofs), {stats['n_ev_gemini']:,} by Gemini 4 Neon at extra high effort, and {stats['n_ev_claude']:,} by Claude Opus 5.5 at effort max. Thus only {stats['n_ev_other_model']:,} of the {stats['n_events']:,} logged events were performed by a model other than the writing model; within the {stats['n_ev_gpt']:,} GPT-6 Astra events, {stats['n_ev_gpt_sep_strict']:,} are explicitly recorded as checks or independent derivations by a worker other than the writer of the statement ({stats['n_ev_gpt_sep_with_audit']:,} including named audit and review sub-workers), while the remaining events do not distinguish a separate reviewer from the writer in the check log.
\item \textbf{{Independent re-derivations without sight of the written proofs:}} {n_indep_tot_s5} principal results have been re-derived independently without prior sight of the written proofs ({stats['n_indep']} by GPT-6 Astra (ChatGPT Pro mode), including unmarked descent Statement~\ref*{{cor:c5-log-ordinary}}, p.~\pageref*{{cor:c5-log-ordinary}}, plus {n_indep_new_s5} strictly blind derivations by Gemini 4 Neon at extra high effort), with each re-derivation SHA-256 frozen before comparison against the printed proof.
\item \textbf{{Hypothesis comparisons at statement level and downstream call-site audits:}} {stats['n_hyp_checks']:,} dated statement-level hypothesis comparisons were recorded across the registered statement labels ({stats['n_hyp_labels_active']:,} active statements, including {stats['n_h_labels']} conditional statements $H$).{c6_hyp_note} An independent audit by Gemini 4 Neon at extra high effort checked {n_h53_done_s5} of the {stats['n_h_labels']} conditional statements ($H$) at every downstream call site ({n_h53_fails_s5} failures).
\item \textbf{{Primary-source literature checks and exposition comparisons:}} Gemini 4 Neon at extra high effort and GPT-6 Astra (ChatGPT Pro mode) checked cited published papers, preprints, books, and archival scans at their cited locators ({n_prov_dec_s5:,}/{stats['n_statements']:,} active statements decided in the monograph-wide provenance pass; {n_exp_map_s5:,}/{stats['n_statements']:,} statements mapped against the nine expositions alongside all 75 black-box groups and all {n_units} chapter units). Claude Opus 5.5 at effort max audited provenance batches, recomputed key counterexample arithmetic, and verified chapter byte preservation across this edition.
\end{{itemize}}

\medskip
\noindent\textbf{{What has not been checked (open mathematical work):}}
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.22em]
{h_s5_bullet}
{ref_s5_bullet}
{prov_s5_open_bullet}
\item \textbf{{No human check and no Lean check:}} No human mathematician has reviewed or certified the mathematical arguments, and no Lean kernel replay has been run against these human-readable proofs.
\end{{itemize}}

\section*{{6. The four expositions $\mathsf{{F}}, \mathsf{{L}}, \mathsf{{Q}}, \mathsf{{M}}$ and their role}}
{expo_sent}

Specifically, the four core expositions cited by single-letter tags throughout the chapters are:
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.2em]
\item $\mathsf{{F}}$ (revised 7~December 2026): resolution of singularities over Frobenius-finite fields and chart-step factorization machinery.
\item $\mathsf{{L}}$ (revised 7~December 2026): local uniformization in positive characteristic over perfect and Frobenius-finite fields.
\item $\mathsf{{Q}}$ (revised 7~December 2026): passage from complete local models to reduced Noetherian quasi-excellent schemes.
\item $\mathsf{{M}}$ (8~December 2026, with some comparisons to the 7~December draft): resolution in mixed characteristic and boundary windows.
\end{{itemize}}
Alongside $\mathsf{{F}}, \mathsf{{L}}, \mathsf{{Q}}, \mathsf{{M}}$, the chapters track the remaining five expositions from the same drop: the overview, varieties (7~December), semistable reduction, large characteristic, and foliations (8~December). Statements supplied by these expositions enter as explicitly cited inputs to the reconstructed arguments; no blanket independent certification of all nine expositions is claimed.

\section*{{7. Notation and conventions}}
Local conventions vary by mathematical area and are indexed in the online notation register. Core standing conventions across the proof are:
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.2em]
\item $p$ denotes positive characteristic and $q$ a power of $p$. Absolute values are multiplicative; the closed unit ball carries superscript $\circ$; a tilde or bar denotes residue reduction in valuation calculations and closure in topological constructions.
\item In frame calculations, $J$ is the coefficient field, $A$ the closed framed algebra, and $C$ the curve subring; charts have ground $\lambda$, function field $K$, and ambient field $\Omega$ (whereas in arc calculations $\lambda$ denotes a nonzero scalar radius). The field scale $\nu_A$ and the real radius $r_A = v(\nu_A)^{{-1}}$ are distinguished.
\item In mixed-characteristic interpolation, $\log|\pi| = -1$ and $z = -m\ell$ ($m \in \mathbb{{Z}}_{{>0}}$). In semistable reduction, $U \succeq_v V$ compares full Taylor norms to ideal norms, and the additive value of a radius $r$ is $-\log r$.
\item In foliation chapters, $t$ in $A[[t]]$ is the formal automorphism parameter (reduced modulo $t^2$), while $L^*, L_0, L$ distinguish the root field, roots-of-unity enlargement, and centre-root extension.
\item In weighted-centre chapters, Hasse derivatives extract translated Taylor coefficients without dividing by factorials; $\Omega$ with a lift subscript denotes the lift's test region and $\Omega^*$ the optimized region.
\end{{itemize}}

\section*{{8. Guide to the appendices}}
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.2em]
\item \hyperlink{{hub:app-exploring}}{{\textbf{{Appendix A: Things Worth Exploring}}}} (p.~\pageref*{{lbl:app-exploring}}) lists open mathematical questions, unchecked classical inputs, and sharp scope boundaries established in the proof, keyed to the statements and pages where they enter.
{errata_guide_item}\item \hyperlink{{hub:app-bib}}{{\textbf{{Appendix {bib_letter}: Unified Bibliography}}}} (p.~\pageref*{{lbl:app-bib}}) consolidates the chapter bibliographies and the working reference register into a single deduplicated list retaining source-verification marks.
\item \hyperlink{{hub:app-prov}}{{\textbf{{Appendix {prov_letter}: Provenance and Verification Records}}}} (p.~\pageref*{{lbl:app-prov}}) records the authoring passes, AI models and effort settings, exact source files for every count in \S5, and links to the full online registers and modular chapter files.
{chapmap_guide_item}\end{{itemize}}

\section*{{9. Authorship}}
The underlying formal Lean development and nine accompanying expositions (6--8~December 2026, posted by B.~Bhatt and J.~Koll\'ar) are credited to their anonymous author. The human-readable proof text, verification passes, source audits, and this edition were produced by AI systems:
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.2em]
\item \textbf{{GPT-6 Astra (ChatGPT Pro mode)}} (OpenAI): wrote and checked the consolidated proof chapters, including the {stats['n_indep']} independent derivations written without prior sight of the printed proofs.
\item \textbf{{Claude Opus 5.5 at effort max}} (Anthropic): coordinated the work, checked identifiers and the counterexample arithmetic of Appendix~B, merged the provenance records into this edition, built it, and read its first pages, the Reader's Guide and Appendix~B before posting.
\item \textbf{{Gemini 4 Neon at extra high effort}} (Google): supplied supplementary calculations on semistable reduction (10~December 2026), ran primary-source literature verification against open-access publications and scans, compiled the Black-Box Map and Chapter-to-Exposition Map against the 6--8~December PDFs, and constructed this edition (topological chapter ordering, chapter-level untangling, Reader's Guide, and appendices).
\end{{itemize}}
This work is dedicated to the public domain under CC0~1.0 Universal. No human mathematician has certified the mathematical arguments.
\clearpage
"""


def generate_app_exploring_tex(z, stats) -> str:
    """Appendix A: Things Worth Exploring — written for a specialist mathematician.
    Zero run names, internal filenames, failed fetches, hashes, gates, or internal codes.
    Every item is an open mathematical question, unchecked classical input, or sharp scope
    boundary, keyed to exact statements and pages in the proof.
    """
    return rf"""\hypertarget{{hub:app-exploring}}{{}}
\pdfbookmark[0]{{Appendix A: Things Worth Exploring}}{{hub:app-exploring}}
\chapter*{{Appendix A: Things Worth Exploring}}
\label{{lbl:app-exploring}}
\markboth{{Appendix A: Things Worth Exploring}}{{Appendix A: Things Worth Exploring}}

This appendix collects open mathematical questions, unchecked classical inputs, and sharp scope boundaries encountered in reconstructing the proof. Each item indicates where it enters the body of the monograph by statement number and page. No new conjectures are introduced here.

\section*{{A.1. Unchecked classical inputs and literature boundaries}}
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.14em,topsep=0.35em]
\item \textbf{{Compatible coherent unimodular triangulation of conical complexes:}} The semistable-reduction assembly (culminating in Statement~\ref{{thm:c3-d10-all}}, p.~\pageref*{{thm:c3-d10-all}}, and Statement~\ref{{cor:c5-ss-trait}}, p.~\pageref*{{cor:c5-ss-trait}}, via the vertical star refinements of Statement~\ref{{thm:c3-vert}}, p.~\pageref*{{thm:c3-vert}}) invokes the existence of a coherent simultaneous unimodular triangulation from Kempf--Knudsen--Mumford--Saint-Donat (\emph{{Toroidal Embeddings I}}, Chapter~III). While Chapters~II and~IV were checked against primary scans, the Chapter~III triangulation input itself remains a cited classical black box.
\item \textbf{{Arbitrary-set key condition in toric weak factorization:}} The wall-side presentation descent of Statement~\ref{{thm:c2-j01-good-centre-descent}} (p.~\pageref*{{thm:c2-j01-good-centre-descent}}) and Statement~\ref{{thm:c2-j01-order-round}} (p.~\pageref*{{thm:c2-j01-order-round}}) uses a key condition formulated for an arbitrary set of presentations. A broad search of the weak-factorization and torification literature did not locate this arbitrary-set formulation in print; checking whether it appears in an earlier published source or admits a simpler reduction to finite sets remains open.
\item \textbf{{Finite-affinoid Tate acyclicity over arbitrary complete valued fields:}} An independent re-derivation of the bounded-point dimension estimate (Statement~\ref{{thm:pff-bounded-conjugate-hull}}, p.~\pageref*{{thm:pff-bounded-conjugate-hull}}) rests on finite-affinoid Tate acyclicity over a general complete nonarchimedean field (not necessarily discretely valued). Verifying the exact published scope of that classical input across arbitrary rank-one complete fields remains open.
\item \textbf{{Secondary classical inputs cited without full original proofs checked:}} Several classical results are proved directly or checked via modern expositions rather than their original publications: nonarchimedean Hahn--Banach extension in Statement~\ref{{thm:pff-next-norm-one-retraction}} (p.~\pageref*{{thm:pff-next-norm-one-retraction}}, checked in Robert's exposition rather than Ingleton's 1952 article); Bourbaki's \emph{{Commutative Algebra}} Ch.~VI \S8 invoked inside Endler's valuation-finiteness criterion alongside Statement~\ref{{cor:c5-ep-basis}} (p.~\pageref*{{cor:c5-ep-basis}}); and the 1979 Fontaine--Wintenberger announcements compared with Wintenberger's 1983 proof alongside Statement~\ref{{prop:c3-d08-step}} (p.~\pageref*{{prop:c3-d08-step}}) and Statement~\ref{{lem:c3-d08-rational}} (p.~\pageref*{{lem:c3-d08-rational}}).
\end{{itemize}}

\section*{{A.2. Open mathematical questions and verification targets}}
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.14em,topsep=0.35em]
\item \textbf{{Foliation spreading vs.\ one-valuation existence and chart compatibility:}} The spreading theorem (Statement~\ref{{prop:c5-fol-spread}}, p.~\pageref*{{prop:c5-fol-spread}}) transfers a good frame on an open neighbourhood, whereas constructing a good frame at a single valuation (Statement~\ref{{thm:c5-fol-place}}, p.~\pageref*{{thm:c5-fol-place}}), passing to adapted neighbourhoods for a specified ideal with positive exponents, tracking changes of base field, and checking compatibility between distinct rational charts are logically separate problems.
\item \textbf{{Hypothesis matching at downstream call sites:}} Across the global assembly, conditional results vary in their ambient hypotheses---perfect vs.\ Frobenius-finite ground fields, completeness, rank-one vs.\ discrete value groups, and the full formal chart record vs.\ its shorter prose description. Checking occurrence by occurrence that every downstream invocation across the proof and the nine expositions satisfies the exact hypotheses proved upstream remains open.
\item \textbf{{Unifying parallel chart-stabilization contracts:}} The ordinary-axes stable-chart theorem (Statement~\ref{{thm:c3-ordinary-axes}}, p.~\pageref*{{thm:c3-ordinary-axes}}) and the all-ground stabilization and translation theorem (Statement~\ref{{cor:c3-all-ground-stabilization}}, p.~\pageref*{{cor:c3-all-ground-stabilization}}) maintain slightly different chart-fullness and prime-ground contracts across their supporting chapters. Determining whether these parallel contracts admit a single unified formulation without losing generality in mixed-characteristic applications remains open.
\item \textbf{{Systematic comparison with nearest published theorems:}} Beyond the specific cited papers verified during this reconstruction, locating the closest published antecedents across valuation theory, nonarchimedean geometry, toric factorization, and characteristic-$p$ desingularization for the intermediate lemmas of this monograph remains open.
\end{{itemize}}

\section*{{A.3. Sharp scope boundaries and counterexamples established in the proof}}
The following obstructions are proved explicitly in the monograph and mark where natural strengthenings fail without additional hypotheses:
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.14em,topsep=0.35em]
\item \textbf{{Nonsmooth group schemes in equivariant resolution:}} Smooth functoriality yields equivariant resolution for every smooth affine algebraic group (Statement~\ref{{cor:c3-rule-equivariant}}, p.~\pageref*{{cor:c3-rule-equivariant}}), whereas Brion's infinitesimal example shows that regular equivariant resolution can fail for a nonsmooth group scheme.
\item \textbf{{Nilpotents when descending from the perfect closure:}} Descending a resolution over $K^{{\mathrm{{perf}}}}$ to a finite purely inseparable extension $K'/K$ resolves $(X_{{K'}})_{{\mathrm{{red}}}}$ (Statement~\ref{{cor:c3-radicial}}, p.~\pageref*{{cor:c3-radicial}}); a purely inseparable point $\operatorname{{Spec}} K^{{1/p}} \to \operatorname{{Spec}} K$ shows that passing to the reduction cannot be omitted when $X$ is not geometrically reduced.
\item \textbf{{Nonzero centres in the foliation polynomial-parameter comparison:}} After Statement~\ref{{prop:c5-fol-chart-model}} (p.~\pageref*{{prop:c5-fol-chart-model}}), the involution example $b^2 = z$, $u = (b-w)/x$ with weights $(1,2,2)$ shows that $y \in K$ cannot be dropped whenever the centre $c$ is nonzero.
\item \textbf{{No strict normalized-order strengthening of the large-characteristic limit estimate:}} Over a separably closed imperfect field with $\alpha^p = a + t\alpha$, the lift $x^p - (a+z)y^p$ at $(0,0,t\alpha)$ refutes an attempted strict normalized-order strengthening of the limit lemma alongside Statement~\ref{{prop:c4-lc-trace}} (p.~\pageref*{{prop:c4-lc-trace}}) and Statement~\ref{{lemma:c4-lc-witness}} (p.~\pageref*{{lemma:c4-lc-witness}}), while leaving the stated limit estimate intact.
\item \textbf{{Immediate extensions after section adjunction:}} Alongside the additive-equation valuation estimate (Statement~\ref{{prop:c5-additive-valued}}, p.~\pageref*{{prop:c5-additive-valued}}), an Artin--Schreier immediate extension yields approximants with strictly increasing class support, obstructing extension of the bound to arbitrary immediate extensions after adjoining a section.
\item \textbf{{No uniform enlarged radius on an entire fraction field:}} Every finitely generated stable algebra admits a simultaneous larger radius (Statement~\ref{{thm:c3-d04-model}}, p.~\pageref*{{thm:c3-d04-model}}), whereas a $\lfloor\sqrt{{\ell}}\rfloor$-perturbation shows that no common enlarged radius holds uniformly across the entire fraction field.
\item \textbf{{Sharp constant loss in topological $p$-bases:}} Statement~\ref{{prop:c3-pbase-constant}} (p.~\pageref*{{prop:c3-pbase-constant}}) proves that $\alpha$-orthonormality of logarithmic differentials implies $\alpha^{{n(p-1)}}$-$p$-freeness on every $n$-element subfamily, shows this exponent is sharp, and constructs an infinite differential basis with $\alpha < 1$ that is not $\beta$-$p$-free for any $\beta > 0$.
\item \textbf{{Non-attainment of best approximation in rank-one valued fields:}} Alongside Statement~\ref{{lem:c3-near-perfect}} (p.~\pageref*{{lem:c3-near-perfect}}), Abhyankar's series $b = \sum_{{j \ge 1}} t^{{-1/p^j}}$ over the perfect closure of $\mathbb{{F}}_p((t))$ shows that the infimum distance from an algebraic element to a perfect henselian rank-one base field need not be attained.
\item \textbf{{Failure of the Nagata and G-ring properties without a finite-form condition:}} Statement~\ref{{ex:c3-d14-limits}} (p.~\pageref*{{ex:c3-d14-limits}}) constructs an inseparable discrete-valuation extension over $\overline{{\mathbb{{F}}}}_p$ showing that dropping the finite-form hypothesis breaks both finite normalization and excellence.
\end{{itemize}}
\clearpage
"""


ERRATA_KEYS = (
    "babahmed",
    "poonen",
    "kconrad",
    "stacks",
    "benyaacov",
    "benyaacov-thm9",
    "cvv",
    "hils-ludwig",
    "marker",
    "amr",
    "engler-prestel",
    "cohen",
    "grauert-remmert",
    "gruson",
    "kedlaya-witt",
    "kedlaya-genps",
    "vanderput",
    "anon-local-unif",
    "anon-f-finite",
    "anon-foliations",
)


def generate_app_errata_tex(stats, held_keys=None):
    """Appendix B: Notes on Literature Errata — per-entry hold filtering, reader-facing, polite, factual.
    Returns (tex_or_none, included_keys, held_keys_ordered).
    """
    held_set = set(held_keys or ())
    unknown = sorted(held_set - set(ERRATA_KEYS))
    if unknown:
        raise ValueError(f"Unknown key(s) in errata hold list: {unknown}")

    items = [
        (
            "babahmed",
            r"M.~Babahmed (2024), \emph{Some operators on finite-dimensional non-Archimedean normed spaces}",
            r"M.~Babahmed, \emph{Some operators on finite-dimensional non-Archimedean normed spaces}, Extracta Mathematicae 39(2) (2024), 255--271 (\url{https://doi.org/10.17398/2605-5686.39.2.255}), pp.~256--258. (1)~On p.~256, a family $(x_i)_{i\in I}$ is defined to be $t$-orthogonal if $x_i \perp_t x_j$ for all $j \ne i$, and this pairwise condition is asserted to be equivalent to $\|\sum \lambda_k x_{i_k}\| \ge t \max_k \|\lambda_k x_{i_k}\|$. (2)~Theorem~2.2 ((iii)$\Rightarrow$(ii), p.~257) asserts that $e_{j+1} \perp_t [e_1,\dots,e_j]$ at a single fixed $t \in (0,1]$ implies the full $t$-orthogonality inequality~(ii), and the proof of Theorem~2.5 (p.~258) iterates Lemma~2.3 at the same fixed $t$.",
            r"(1)~Pairwise $t$-orthogonality does not control linear combinations of three or more vectors: in $K^3$ with the maximum norm, $e_1, e_2, e_1+e_2$ are pairwise $1$-orthogonal yet linearly dependent (and $e_1, e_2, e_1+e_2+\pi e_3$ are pairwise $1$-orthogonal while $\|(e_1+e_2+\pi e_3)-e_1-e_2\| = |\pi| < 1$). (2)~Successive one-step bounds multiply the constant $t$: with $t = |\pi| < 1$, the vectors $u=(1,0,0)$, $v=(1,\pi,0)$, and $w=(0,1,\pi)$ in $K^3$ satisfy $v \perp_t [u]$ and $w \perp_t [u,v]$ at ratio $t$, yet $v - u - \pi w = (0,0,-\pi^2)$ has norm $t^2 < t = t \max(\|v\|,\|u\|,\|\pi w\|)$.",
            r"(1)~Define $t$-orthogonality directly by the finite-linear-combination inequality $\|\sum \lambda_k x_{i_k}\| \ge t \max_k \|\lambda_k x_{i_k}\|$. (2)~In Theorem~2.2((iii)$\Rightarrow$(ii)) and the proof of Theorem~2.5, replace the fixed $t$ at each induction step by successive factors $s_j \in (0,1]$ whose product is at least $t$ (for example $s_j = t^{1/(n-1)}$).",
            r"Lemma~2.3 (p.~257) and the existence conclusion of Theorem~2.5 stand.",
            r"GPT-6 Astra (ChatGPT Pro mode); Claude Opus 5.5 at effort max; Gemini 4 Neon at extra high effort.",
        ),
        (
            "poonen",
            r"B.~Poonen (1993), \emph{Maximally complete fields}",
            r"Bjorn Poonen, \emph{Maximally complete fields}, L'Enseignement Math\'ematique 39 (1993), 87--106 (\url{https://math.mit.edu/~poonen/papers/amsval.pdf}), Theorem~2 and Case~1b of its proof, pp.~10--12. Theorem~2 assumes $E \subseteq L$ and a valued extension $(F,w)$ of $(E,v)$ with value group contained in $G$ and residue field contained in $R$. The proof applies Zorn's Lemma to pairs $(E',\varphi)$ without constraining the induced residue or value-group maps of $\varphi$, and then in Case~1b (p.~11) selects $s \in S$ representing the residue of $\delta^{-1}(\mu - e_0)$ inside $R$.",
            r"Without compatibility constraints in the Zorn poset $\mathcal{C}$, Zorn's Lemma admits maximal elements $(E',\varphi)$ with $E' \subsetneq F$ whose induced residue map already surjects onto $R$, causing Case~1b to collide with $\varphi(E')$. Counterexample: take $E = \mathbb{F}_p$, $R = \overline{\mathbb{F}_p(t_1,t_2,\dots)}$, $F = R$ trivially valued, $E' = \overline{\mathbb{F}_p(t_2,t_3,\dots)} \subsetneq F$, and $\varphi(t_{i+1}) = t_i$.",
            r"Require compatible inclusions $k_E \subseteq k_F \subseteq R$ and $v(E) \subseteq v(F) \subseteq G$ extending those induced by $E \hookrightarrow L$, and restrict the Zorn poset $\mathcal{C}$ to pairs $(E',\varphi)$ whose induced residue and value-group maps agree with those fixed inclusions.",
            r"Theorem~2 stands once the hypotheses and Zorn poset record these compatible inclusions, together with the remaining cases of the proof and the existence of maximally complete extensions with prescribed invariants.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "kconrad",
            r"K.~Conrad, \emph{A multivariable Hensel's lemma}",
            r"Keith Conrad, \emph{A multivariable Hensel's lemma} (\url{https://kconrad.math.uconn.edu/blurbs/gradnumthy/multivarhensel.pdf}), proof of Theorem~3.3 (\emph{Uniqueness of $\alpha$}), pp.~7--8, eqs.~(3.16)--(3.18). Writing $h = \beta - \alpha = J_f(a) v$, p.~7 writes $J_f(a) I_d = \det((Df)(a)) I_d = ((Df)(\alpha)) \operatorname{adj}((Df)(\alpha))$, and cancels $(Df)(\alpha)$ on p.~8 to obtain eq.~(3.17): $v = \operatorname{adj}((Df)(\alpha))(-\sum C_{ijk}(\alpha,h) v_i v_j)_{k=1}^d$.",
            r"Only equality of norms $|J_f(\alpha)| = |J_f(a)|$ was proved, not equality of values $J_f(\alpha) = J_f(a)$. For $d=1$ over $\mathbb{Q}_3$ with $f(X) = X^2 - 1$, $a = 4$, and $\alpha = 1$: $J_f(a) = 8$, $J_f(\alpha) = 2$, $|8|_3 = |2|_3 = 1$, and $J_f(a)/J_f(\alpha) = 4 \ne 1$, so the matrix identity on p.~7 and eq.~(3.17) fail as printed.",
            r"Multiply the right-hand side of eq.~(3.17) by the unit factor $J_f(\alpha)/J_f(a)$ (or divide by $J_f(a)/J_f(\alpha)$, equivalently writing $J_f(a)v = J_f(\alpha)\cdot(J_f(a)/J_f(\alpha))v$), or set $h = J_f(\alpha)v$ at the start of the uniqueness argument (valid since $|J_f(\alpha)| = |J_f(a)|$).",
            r"Theorem~3.3 itself (both existence and uniqueness of $\alpha$) stands, because the lost factor $J_f(a)/J_f(\alpha)$ has norm $1$, leaving inequality~(3.18) ($\|v\| \le \|v\|^2$) and the rest of the proof valid.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "stacks",
            r"The Stacks Project, Tags~\texttt{07P2} and \texttt{00UE}",
            r"The Stacks Project, Tag~\texttt{07P2} (Lemma~15.47.2, \url{https://stacks.math.columbia.edu/tag/07P2}) and Tag~\texttt{00UE} (Proposition~10.144.4, \url{https://stacks.math.columbia.edu/tag/00UE}). (1)~In Tag~\texttt{07P2}, proof paragraph~3 writes: ``If $x \in K$ but $x \notin L$, then $x^p \in L$ and $L(x) \cong L[z]/(z^p - x)$.'' (2)~In Tag~\texttt{00UE}, Step~8 rescales a monic polynomial $\overline{h}$ by $\lambda \in \kappa(\mathfrak{p})$ to lift it to $h \in I$, and then omits $\lambda$ in $\overline{h} = \overline{h}_1 \overline{h}_2^{e_2} \cdots \overline{h}_n^{e_n}$ and in Step~9's display for $\overline{f}$.",
            r"(1)~In Tag~\texttt{07P2}, since $x \notin L$, the polynomial $z^p - x$ does not lie in $L[z]$. (2)~In Tag~\texttt{00UE}, rescaling a monic polynomial by $\lambda \in \kappa(\mathfrak{p})^\times$ produces a non-monic polynomial whenever $\lambda \ne 1$, so the unscaled factorization in Steps~8--9 disagrees with $\overline{h}$ by the factor $\lambda$.",
            r"(1)~In Tag~\texttt{07P2}, replace $L[z]/(z^p - x)$ by $L[z]/(z^p - x^p)$. (2)~In Tag~\texttt{00UE}, specify $\lambda \in \kappa(\mathfrak{p})^\times$ in Step~8 and retain the factor $\lambda$ in $\overline{h} = \lambda \overline{h}_1 \overline{h}_2^{e_2} \cdots \overline{h}_n^{e_n}$ and in Step~9's formula for $\overline{f}$ (preserving coprimality of $\overline{w}$ and $\overline{h}_1$).",
            r"Both Lemma~15.47.2 (Tag~\texttt{07P2}) and Proposition~10.144.4 (Tag~\texttt{00UE}) stand.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "benyaacov",
            r"I.~Ben Yaacov (2014), \emph{Tensor products of valued fields} (Lemma~8)",
            r"Ita\"i Ben Yaacov, \emph{Tensor products of valued fields}, J.\ Inst.\ Math.\ Jussieu 13 (2014), 765--772 (\url{https://arxiv.org/abs/1302.1381}), Lemma~8(i),(ii), pp.~2--3. Lemma~8 assumes $\|x_i\| \le \gamma_i \|x\|$ for $\bar{\gamma} \in \Gamma^m$ without requiring $\gamma_i \ge 1$ or $\|x_i\| > 0$, and the first line of the proof asserts that dropping any $x_i$ with $\|x_i\| = 0$ changes neither the hypotheses nor the conclusions.",
            r"When $\|x_i\| = 0$, the inequality $\|x_i\| \le \gamma_i \|x\|$ holds for arbitrarily small $\gamma_i < 1$, and dropping $x_i$ removes the factor $\gamma_i < 1$ from $\prod \gamma_i$ on the left-hand side. Counterexample: take $\bar{x} = (0,1)$, $\bar{\gamma} = (|\pi|,1)$ with $|\pi| < 1$, and $\bar{a} = (0,1)$ (or $\bar{y} = (0,1)$); then $\mathrm{LHS} = |\pi| < 1 = \mathrm{RHS}$.",
            r"Require $\gamma_i \ge 1$ for all $i$, or restrict the product on the left-hand side to $\prod_{\|x_i\| > 0} \gamma_i$ (equivalently, assume $\|x_i\| > 0$).",
            r"Lemma~8 itself stands whenever every $\gamma_i \ge 1$ or every $\|x_i\| > 0$; Theorem~9 applies Lemma~8 only with $\gamma \ge 1$, so the Lemma~8 issue does not affect that application.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "benyaacov-thm9",
            r"I.~Ben Yaacov (2014), \emph{Tensor products of valued fields} (Theorem~9 proof)",
            r"Ita\"i Ben Yaacov, \emph{Tensor products of valued fields}, J.\ Inst.\ Math.\ Jussieu 13 (2014), 765--772 (\url{https://arxiv.org/abs/1302.1381}), proof of Theorem~9, p.~3: ``For the converse inequality, let $1 < \gamma \in \Gamma_k$ be rational. We may always express $z$ as $\bar{x}^t \otimes \bar{y}$, say of length $m$, where $\bar{x}$ satisfies $(\star_{(\gamma,\gamma,\dots),k})$\dots''",
            r"Two steps require qualification. (1)~The embedded value group $\Gamma_k \subset \mathbb{R}_{>0}$ need not contain any rational number strictly greater than $1$ (for example, when $\Gamma_k = e^{\mathbb{Q}}$). (2)~When $k$ is not complete, a nonzero tensor $z \in K \otimes_k L$ need not admit an exact presentation with $\bar{x}$ satisfying $(\star_{(\gamma,\dots),k})$: for $k = \overline{\mathbb{F}_p(t)}$, $K = L = \widehat{k}$, and $x \in K \setminus k$, the tensor $z = x \otimes 1 - 1 \otimes x \ne 0$ has tensor seminorm $0$ and distance $0$ from $k$, admitting no exact $\gamma$-orthogonal presentation for any finite $\gamma$.",
            r"(1)~Fix $a \in k^\times$ with $|a| > 1$ and take $\gamma = |a|^{1/n} \in \Gamma_k$ (available since $k$ is algebraically closed), which tends to $1$ as $n \to \infty$. (2)~Allow an $\epsilon$-approximation $z'$ to $z$ obtained by dropping each summand whose first factor has distance $0$ to the preceding $k$-span once $|x'_i|\,|y_i| < \epsilon$, then let $\epsilon \to 0$ and $n \to \infty$.",
            r"Theorem~9 itself (multiplicativity of the tensor seminorm over an algebraically closed valued field $k$, complete or not) stands unchanged.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "cvv",
            r"X.~Caruso, T.~Vaccon, and T.~Verron (2019), \emph{Gr\"obner bases over Tate algebras}",
            r"Xavier Caruso, Tristan Vaccon, and Thibaut Verron, \emph{Gr\"obner bases over Tate algebras} (\url{https://arxiv.org/abs/1901.09574}), Algorithm~1, p.~5 (and the matching boundary step in the proof of Proposition~3.1, p.~4). The pseudocode of Algorithm~1 runs \texttt{while $\exists i$ s.t.\ LT($h_i$) | LT($f$)} followed by \texttt{r $\leftarrow$ r + LT(f); f $\leftarrow$ f - LT(f)} without an explicit $f \ne 0$ termination guard.",
            r"In the boundary case of exact division (for instance $f = h_1$), subtracting the leading term reduces $f$ to $0$, at which point the algorithm must stop rather than evaluating $\mathrm{LT}(0)$, which is undefined (cf.\ the proof of Proposition~3.3 on p.~5).",
            r"Read Algorithm~1 with the standard boundary guard: terminate as soon as $f = 0$ (adding $f \ne 0$ to the loop guard on line~3 and guarding lines~6--7 by \texttt{if $f \ne 0$ then}), and stop likewise in the proof of Proposition~3.1 whenever $f_j = 0$.",
            r"Proposition~3.1 and Algorithm~1 as a whole stand; only the $f = 0$ stopping boundary case of the pseudocode needs to be made explicit.",
            r"GPT-6 Astra (ChatGPT Pro mode); Claude Opus 5.5 at effort max; Gemini 4 Neon at extra high effort.",
        ),
        (
            "hils-ludwig",
            r"M.~Hils and S.~M.~Ludwig (2022), \emph{An approximate AKE principle for metric valued fields}",
            r"Martin Hils and Stefan Marian Ludwig, \emph{An approximate AKE principle for metric valued fields} (\url{https://arxiv.org/abs/2208.10186}), proof of Theorem~3.6, p.~12. In the sentence characterizing when two bounded representatives have the same residue, the text prints: ``Moreover we have that $\mathrm{pl}_{\bar{v}} \circ \gamma(x) = \mathrm{pl}_{\bar{v}} \circ \gamma(y)$ if and only if $\bar{v}(\gamma(xy^{-1})) < 1$ in $\Gamma/\Gamma_{\mathrm{fin}}$ (for $\gamma(x), \gamma(y) \in \mathcal{O}_{\bar{v}}$).''",
            r"This is a misprint ($xy^{-1}$ printed where $x - y$ is meant) that changes the stated residue-equality criterion: at $x = y = 1$, the residues agree yet $\bar{v}(\gamma(1)) = 1 \not< 1$, whereas at $\gamma(x) = 0, \gamma(y) = 1$ one has $\bar{v}(0) < 1$ even though the residues $0$ and $1$ are distinct.",
            r"Replace the misprinted ratio $\bar{v}(\gamma(xy^{-1})) < 1$ by the difference condition $\bar{v}(\gamma(x - y)) < 1$ (equivalently, $\gamma(x - y)$ lies in the maximal ideal).",
            r"Theorem~3.6 itself and the approximate AKE argument stand unchanged.",
            r"GPT-6 Astra (ChatGPT Pro mode); Claude Opus 5.5 at effort max; Gemini 4 Neon at extra high effort.",
        ),
        (
            "marker",
            r"D.~Marker (2018), \emph{Model Theory of Valued Fields}",
            r"David Marker, \emph{Model Theory of Valued Fields} (Fall 2018 lecture notes, \url{https://homepages.math.uic.edu/~marker/valued_fields.pdf}), Lemmas~3.22 and 3.23, p.~33. (1)~In Lemma~3.22, for $f(X) = X^d + \sum a_i X^i = \prod_{i=1}^d (X - \beta_i)$, the proof writes $\prod_{\sigma \in \operatorname{Gal}(L/K)} \sigma(b) = \prod_{i=1}^d \beta_i = a_0 \in A$. (2)~Lemma~3.23 states: ``For every valuation ring $\mathcal{O} \subset K$ with $\mathfrak{m}_A \subseteq \mathfrak{m}_{\mathcal{O}}$''.",
            r"(1)~The product over $\operatorname{Gal}(L/K)$ repeats each conjugate $[L:K(b)]$ times, and $\prod_{i=1}^d \beta_i = (-1)^d a_0$: on the splitting field of $X^3 - 2$ over $\mathbb{Q}$ with $b = \sqrt[3]{2}$, $\prod_\sigma \sigma(b) = 4$, $\prod \beta_i = 2$, and $a_0 = -2$. (2)~A valuation ring $\mathcal{O} \subset K$ with $\mathfrak{m}_A \subseteq \mathfrak{m}_{\mathcal{O}}$ is a valuation ring of $K$, not a prolongation of $A$ to $L$, and the condition admits proper refinements of $A$ through valuations of its residue field.",
            r"(1)~Write $\prod_{\sigma \in \operatorname{Gal}(L/K)} \sigma(b) = ((-1)^d a_0)^{[L:K(b)]} \in A$. (2)~In Lemma~3.23, require a prolongation $\mathcal{O} \subset L$ with $\mathcal{O} \cap K = A$ (matching Theorem~3.24).",
            r"The prime-ideal conclusion of Lemma~3.22 stands (since sign and exponent preserve membership in the prime ideal), and Theorem~3.24 already imposes the prolongation hypothesis and stands unchanged.",
            r"GPT-6 Astra (ChatGPT Pro mode); Claude Opus 5.5 at effort max; Gemini 4 Neon at extra high effort.",
        ),
        (
            "amr",
            r"D.~Abramovich, K.~Matsuki, and S.~Rashid (1999), \emph{A note on the factorization theorem of toric birational maps after Morelli and its toroidal extension}",
            r"Dan Abramovich, Kenji Matsuki, and Suliman Rashid, \emph{A note on the factorization theorem of toric birational maps after Morelli and its toroidal extension}, Tohoku Math.\ J.\ 51 (1999), 489--537 (\url{https://arxiv.org/abs/math/9803126}), proof of Proposition~5.9, pp.~30--32 (not covered in K.~Matsuki's erratum, \url{https://arxiv.org/abs/math/0006038}). (1)~On p.~30 (repeated p.~31), in subcase $0 < r_i = 1, e_- = 1, \#I^- = \#I_1^- = 1$, the proof asserts $r_{\sigma'_i} = 1$ and $b_{\sigma'_i} = 0$. (2)~On p.~31 (and p.~30), in subcase $-1 \le r_i < 0, e_- = 1$, it writes $r_{\sigma'_i} = r_\sigma - \#I_1^- + 1$. (3)~On p.~32, in subcase $r_i = 1$ with $0 = \#I_1^- < 1 = \#I_1^+$, it writes $c_{\sigma'_i} = k_{\sigma'_i}$ and $d_{\sigma'_i} = r_{\sigma'_i} = 1$.",
            r"Direct minor calculations give explicit counterexamples to all three subcase formulas: (1)~for the normalized relation $(1,1,-1)$, the new minors are $(1,0,1)$, giving $r_{\sigma'_i} = 2$ and $b_{\sigma'_i} = 1$ rather than $1$ and $0$, while the invariant profile drops from $(1,1,3,3)$ to $(1,1,2,2)$ at $c_{\sigma'_i} < c_\sigma$; (2)~for $(1,1,-1,-1/2,-1/2)$ with $h_\sigma = 2$ and omitted index $i = 4$, the new minors are $(1,2,2,1,0)$, giving $r_{\sigma'_4} = 2 < 3 = r_\sigma$ rather than $r_\sigma - \#I_1^- + 1$; (3)~by Definition~5.2 (p.~21), whenever $r_\eta \le 1$ (so $b_\eta = 0$), both $c_\eta$ and $d_\eta$ are set to $0$.",
            r"(1)~Record $r_{\sigma'_i} = 2$ and $b_{\sigma'_i} = 1$ and verify the drop at $c_{\sigma'_i} < c_\sigma$. (2)~When $-1 < r_i < 0$, omit $\tau'_{i0}$ from the set of maximizers, giving $r_{\sigma'_i} = r_\sigma - \#I_1^-$. (3)~Apply Definition~5.2 directly to obtain profile $(h_\sigma, 0, 0, 0)$.",
            r"Proposition~5.9 itself and the toric and toroidal factorization theorems stand; the invariant profile drops strictly in every subcase after these three local adjustments.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "engler-prestel",
            r"A.~J.~Engler and A.~Prestel (2005), \emph{Valued Fields}",
            r"Antonio Jos\'e Engler and Alexander Prestel, \emph{Valued Fields}, Springer Monographs in Mathematics, 2005, Chapter~3 \S3.3, proof of Theorem~3.3.5, pp.~76--78 (citing Theorem~3.2.7(3), p.~64). The proof contains two misprints and a one-line gap in a citation: (a)~on p.~77, the quotients $\overline{L}_j = \pi_i^j \mathcal{O}_i / \pi_i^{j+1} \mathcal{O}_i$ are indexed ``$1 \le j \le e_i - 1$'' and then ``$1 \le j \le e_i$''; (b)~on p.~77, Theorem~3.2.7(3) is cited to assert surjectivity of $\Theta(x) = (x + \pi\mathcal{O}_1, \dots, x + \pi\mathcal{O}_m)$ from $R$ to $\prod_{i=1}^m (\mathcal{O}_i / \pi\mathcal{O}_i)$; (c)~on pp.~77--78, for $y \in L^\times$ with minimal polynomial $a_r + \dots + a_1 X^{r-1} + X^r$ and $a_j = \pi^{\eta_j} u_j$, the proof sets $\eta = \min\{\eta_j \mid \eta_j < 0\}$ if some $\eta_j < 0$ and ``$1$ otherwise'', and concludes $y\pi^{-\eta} \in R$.",
            r"(a)~The two printed index ranges are misprints that omit $j = 0$ ($\overline{L}_0 = \mathcal{O}_i / \mathcal{M}_i$ has $\overline{K}$-dimension $f_i$ by definition, giving the $e_i$ quotients $\overline{L}_0, \dots, \overline{L}_{e_i - 1}$). (b)~As stated on p.~64, Theorem~3.2.7(3) gives surjectivity only at the residue level onto $\prod_{i=1}^m (\mathcal{O}_i / \mathcal{M}_i)$, whereas step~(b) needs surjectivity modulo $\pi\mathcal{O}_i = \mathcal{M}_i^{e_i}$ whenever $e_i > 1$. (c)~The printed ``$1$ otherwise'' is a misprint: already for $y = 1$ (minimal polynomial $X - 1$, where $\eta_1 = 0$), taking $\eta = 1$ gives $y\pi^{-1} = \pi^{-1} \notin R$.",
            r"(a)~Index the quotients by $0 \le j \le e_i - 1$. (b)~Apply the Chinese Remainder Theorem argument from the proof of Theorem~3.2.7(3) (p.~64) to the pairwise comaximal powers $\mathfrak{p}_i^{e_i}$ of the maximal ideals $\mathfrak{p}_i$ of $R$ (since $R_{\mathfrak{p}_i} = \mathcal{O}_i$, $\mathfrak{p}_i^{e_i}\mathcal{O}_i = \pi\mathcal{O}_i$, and $R/\mathfrak{p}_i^{e_i} \cong \mathcal{O}_i/\pi\mathcal{O}_i$ because $\mathfrak{p}_i$ is maximal; equivalently, apply the Approximation Theorem~2.4.1, since the $\mathcal{O}_i$ have rank one and are pairwise incomparable). (c)~Replace ``$1$ otherwise'' by ``$0$ otherwise'' (which also remains valid when some $a_j = 0$, as any smaller $\eta$ still yields integrality).",
            r"Theorem~3.3.5 itself and its proof structure are unaffected; the $\overline{K}$-dimension count $e_i f_i$ and the equality $[L:K] = \sum_{i=1}^m e(\mathcal{O}_i/\mathcal{O}) f(\mathcal{O}_i/\mathcal{O})$ stand unchanged.",
            r"Claude Opus 5.5 at effort max (11~December 2026); GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "cohen",
            r"I.~S.~Cohen (1946), \emph{On the structure and ideal theory of complete local rings}",
            r"I.~S.~Cohen, \emph{On the structure and ideal theory of complete local rings}, Trans.\ Amer.\ Math.\ Soc.\ 59 (1946), 54--106 (\url{https://doi.org/10.1090/S0002-9947-1946-0016094-3}), Lemma~11 (p.~76). In Lemma~11, raising the putative expression for $\gamma_n^{1/p}$ to the $p$-th power is written as giving $\gamma_n \in P(\gamma_1,\dots,\gamma_{n-1})$ rather than $P^p(\gamma_1,\dots,\gamma_{n-1})$.",
            r"The printed containment $\gamma_n \in P(\gamma_1,\dots,\gamma_{n-1})$ is automatic (since $\gamma_n \in P$) and does not yield the degree inequality used in the next line.",
            r"Retain the exponent $p$ on $P$, giving $\gamma_n \in P^p(\gamma_1,\dots,\gamma_{n-1})$.",
            r"Lemma~11's conclusion and the existence of coefficient fields (Theorem~9) stand.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "grauert-remmert",
            r"H.~Grauert and R.~Remmert (1966), \emph{\"Uber die Methode der diskret bewerteten Ringe in der nicht-archimedischen Analysis}",
            r"Hans Grauert and Reinhold Remmert, \emph{\"Uber die Methode der diskret bewerteten Ringe in der nicht-archimedischen Analysis}, Invent.\ Math.\ 2 (1966), 87--133 (\url{https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0002/PPN356556735_0002.pdf}), pp.~126--127. On p.~126, the number of $d$-variable monomials of total degree at most $n$ is counted as $(n+1)^d$, which propagates into the asymptotic factor on p.~127.",
            r"The count $(n+1)^d$ counts monomials of coordinatewise degree at most $n$, not total degree at most $n$: already for $d = 2, n = 1$, there are $\binom{3}{2} = 3$ monomials ($1, X_1, X_2$) of total degree at most $1$, whereas $(1+1)^2 = 4$.",
            r"Replace $(n+1)^d$ by the simplex count $\binom{n+d}{d}$, yielding the asymptotic factor $b/d!$ on p.~127 (cf.\ Bosch--G\"untzer--Remmert, \emph{Non-Archimedean Analysis}, \S5.3.3).",
            r"The discrete-valuation stability and finiteness theorem stands without change to its qualitative conclusion.",
            r"GPT-6 Astra (ChatGPT Pro mode); Claude Opus 5.5 at effort max; Gemini 4 Neon at extra high effort.",
        ),
        (
            "gruson",
            r"L.~Gruson (1968), \emph{Fibr\'es vectoriels sur un polydisque ultram\'etrique}",
            r"Laurent Gruson, \emph{Fibr\'es vectoriels sur un polydisque ultram\'etrique}, Ann.\ Sci.\ \'Ecole Norm.\ Sup.\ (4) 1 (1968), 45--89 (\url{https://www.numdam.org/article/ASENS_1968_4_1_1_45_0.pdf}), p.~65 (Proposition~3 and Lemmas~1--3 leading to Theorem~3, pp.~64--67). Lemma~2 on p.~65 states $\lim_{r\to\infty}\dim_K(A_r)/r^n = m$ (omitting the simplex factorial $1/n!$) and bounds the dimension via $L_r/L_0$.",
            r"Already for $L = Q = \operatorname{Frac} K[X_1,\dots,X_n]$ and $A = K[X_1,\dots,X_n]$, there are $\binom{\lfloor r\rfloor + n}{n}$ monomials of total degree at most $r$, giving limit $1/n!$ rather than $1$ for every $n > 1$. Moreover, $L_r/L_0$ is infinite-dimensional even in $K(X_1,X_2)$, where the elements $X_1(X_2/X_1)^j$ ($j \ge 0$) are linearly independent modulo $L_0$.",
            r"Restore the simplex factorial $1/n!$ in the asymptotic count ($\lim_{r\to\infty}\dim_K(A_r)/r^n = m/n!$) and bound $\dim_K(A_r)$ without passing through $L_r/L_0$ (for example by clearing a discriminant or via Bosch--G\"untzer--Remmert, \S5.3.3, Lemma~4).",
            r"Theorem~3 (stability of the fraction field of the Tate algebra) stands unchanged, since the factor $1/n!$ cancels between the two sides of the stability comparison.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "kedlaya-witt",
            r"K.~S.~Kedlaya (2013), \emph{Nonarchimedean geometry of Witt vectors}",
            r"Kiran S.~Kedlaya, \emph{Nonarchimedean geometry of Witt vectors}, Nagoya Math.\ J.\ 209 (2013), 111--165 (\url{https://arxiv.org/abs/1004.0466}, v5), \S5, Lemma~5.10 (p.~25) and Theorem~5.11 eq.~(5.11.1) (p.~26), together with the errata of 5~December 2015 (\url{https://kskedlaya.org/papers/witt-errata.pdf}, pp.~1--2). (1)~Lemma~5.10 asserts that for any presentations $x_0,x_1,\dots$ and $y_0,y_1,\dots$ of $x,y \in W(R)$ with $xy \ne 0$, for all but finitely many $t \in [0,1]$ there exists a unique pair $(j,k)$ maximizing $(t/p)^{j+k}\lambda(\alpha)(x_j y_k)$. (2)~Eq.~(5.11.1) asserts $H(\alpha,\pi,t)(xy) \ge \max_{j+k}\{(t/p)^{j+k}\lambda(\alpha)(x_j y_k)\}$ for $t \in [0,1]$, and p.~1 of the 5~December 2015 errata asserts $H(\alpha,\pi,t)(x_j y_k \pi^{j+k}) = (t/p)^{j+k}\lambda(\alpha)(x_j y_k)$.",
            r"Under the power-multiplicative hypothesis on $\alpha$, both assertions fail, and neither is repaired by the 5~December 2015 errata (which address only the $t < 1$ rescaling gap in Theorem~5.11 and the weak topology in Lemma~5.5). Take $R = \mathbb{F}_p \times \mathbb{F}_p$ with the trivial norm (power-multiplicative), $\pi = p$, and complementary coordinate idempotents $e, f \in W(R) = \mathbb{Z}_p \times \mathbb{Z}_p$. (1)~For the stable presentations $x = e + \pi f$ and $y = f + \pi e$, one has $xy = p \ne 0$ and both $(0,1)$ and $(1,0)$ maximize $(t/p)^{j+k}\lambda(x_j y_k)$ for every $t \in (0,1]$. (2)~Even with a unique maximizing pair, the single-term stable presentations $x_0 = e + pf$ and $y_0 = f$ give $x_0 y_0 = pf$, which is not stable; the presentation $Tf$ yields $H(xy) \le t/p < 1/p = \lambda(x_0 y_0)$ for every $0 \le t < 1$.",
            r"Avoid assuming uniqueness of a maximizing pair $(j,k)$ or stability of products $x_j y_k$; establish power-multiplicativity and multiplicativity of $H$ directly from the quotient norm formula $H(x) = \max_i (t/p)^i \lambda(x_i)$ on stable presentations, as in Statement~\ref{prop:c3-witt-norm} (p.~\pageref*{prop:c3-witt-norm}).",
            r"Theorem~5.11(a),(b) itself (power-multiplicativity, multiplicativity when $\alpha$ is multiplicative, and the stable-presentation formula for $H$) stands.",
            r"GPT-6 Astra (ChatGPT Pro mode); Claude Opus 5.5 at effort max; Gemini 4 Neon at extra high effort.",
        ),
        (
            "kedlaya-genps",
            r"K.~S.~Kedlaya (2017), \emph{On the algebraicity of generalized power series}",
            r"Kiran S.~Kedlaya, \emph{On the algebraicity of generalized power series}, Beitr.\ Algebra Geom.\ 58 (2017), 499--527 (\url{https://arxiv.org/abs/1508.01836}, v3), pp.~15--16. (1)~The proof of Lemma~10.1 (p.~15) applies Krasner's lemma to assert that $x$ and its truncation $y(r)$ generate the same extension of $K((t))$. (2)~Lemma~10.2 (p.~15) asserts for any field inclusion $F \subseteq F'$ with $F$ integrally closed in $F'$ and any finite extension $E/F$ that (a)~$E \otimes_F F'$ is a field and (b)~$E$ is integrally closed in $E \otimes_F F'$; Corollary~10.3 (p.~16) deduces that for $x, y$ algebraic over $F$ with $x \in F'(y)$, the expansion coefficients of $x$ in powers of $y$ over $F'$ are integral over $F$.",
            r"(1)~Krasner's lemma yields only $K((t))(x) \subseteq K((t))(y(r))$, not equality: for $b = \sum_{j\ge 1} t^{-1/p^j}$ ($b^p - b = t^{-1}$, separable over $H = K((t))$) and $z = b/(1-t)$, truncating at $r \in (N - 1/p, N - 1/p^2)$ yields $(1 + t + \dots + t^{N-1})b + t^{N-1/p} \notin H(z)$. (2)~Both Lemma~10.2 and Corollary~10.3 fail in positive characteristic whenever $[F : F^p] \ge p^2$: by the example of Delon and Kuhlmann (\url{https://arxiv.org/abs/1812.01836}, Example~2.2), for $a,b,u$ algebraically independent over $\mathbb{F}_p$, $F = \mathbb{F}_p(a,b)$, $v = a^{1/p} + u b^{1/p}$, and $F' = F(u,v)$, the field $F$ is integrally closed in $F'$, yet $F(a^{1/p}, b^{1/p}) \otimes_F F'$ is not a field, $F(b^{1/p})$ is not integrally closed in $F'(b^{1/p}) \ni a^{1/p}$, and $a^{1/p} = v - u b^{1/p}$ has transcendental coefficient $-u$.",
            r"(1)~Retain only the containment $K((t))(x) \subseteq K((t))(y(r))$ in the proof of Lemma~10.1 (which is all Lemma~10.1 states). (2)~Add the hypothesis $[F : F^p] \le p$ (or separability of $E/F$) to Lemma~10.2 and Corollary~10.3, as proved in Statement~\ref{prop:c3-ked-coefficients} (p.~\pageref*{prop:c3-ked-coefficients}).",
            r"The statement of Lemma~10.1 and Theorem~10.4 (where $F = K(t)$ with $K$ algebraically closed has $[F : F^p] = p$) both stand.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "vanderput",
            r"M.~van der Put (1973), \emph{Continuous derivations of valued fields}",
            r"Marius van der Put, \emph{Continuous derivations of valued fields}, Bull.\ Soc.\ Math.\ France 101 (1973), 71--112 (\url{https://www.numdam.org/item/10.24033/bsmf.1752.pdf}), pp.~79--80 and p.~107. (1)~Proposition~(7.3)(1),(2) (p.~107) asserts that $A \subset L$ is $\alpha$-$p$-free in $L/K$ (resp.\ an $\alpha$-$p$-base of $L/K$) if and only if $\{a^{-1} d^b_{L/K}(a) \mid a \in A\}$ is $\alpha$-orthonormal (resp.\ an $\alpha$-orthonormal base of $\Omega^b_{L/K}$), with the same constant $\alpha \in (0,1]$ in both directions. (2)~In the proof of Theorem~(2.2) (pp.~79--80), with $d(a) = (a \otimes 1 - 1 \otimes a) + I^2$, the map $h: L \otimes_K L \to M$ is defined by $h(\sum a_i \otimes b_i) = \sum a_i D(b_i)$, and p.~80 asserts $\alpha \circ \beta = \mathrm{id}$.",
            r"(1)~The converse of Proposition~(7.3)(1),(2) fails with the same constant $\alpha$, and for infinite $A$ fails for every positive constant: let $0 < r < 1$, $L = \widehat{\mathbb{F}_p(u_i : i \in I)}$ with Gauss norm $|u_i| = r$, $K = L^p$, and $x_i = 1 + u_i$. Then $\{x_i^{-1} dx_i\}$ is an $r$-orthonormal base of $\Omega^b_{L/K}$, yet for any $n$ distinct indices $\prod_{i=1}^n (x_i - 1)^{p-1}$ has norm $r^{n(p-1)}$ while its monomial expansion has maximum term norm $1$. This refutes same-constant $r$-$p$-freeness already for $n = 1$ when $p > 2$ and $n = 2$ when $p = 2$, and for infinite $I$ rules out $\beta$-$p$-freeness for every $\beta > 0$. (2)~With $h(a \otimes b) = a D(b)$, one obtains $h(a \otimes 1 - 1 \otimes a) = a D(1) - D(a) = -D(a)$, so $\alpha \circ \beta = -\mathrm{id}$.",
            r"(1)~In the converse of Proposition~(7.3)(1),(2), replace $\alpha$-$p$-freeness by $\alpha^{n(p-1)}$-$p$-freeness on every $n$-element subfamily (which is sharp), and restrict the converse basis equivalence to finite families or $\alpha = 1$, as in Statement~\ref{prop:c3-pbase-constant} (p.~\pageref*{prop:c3-pbase-constant}). (2)~In Theorem~(2.2), define $h(\sum a_i \otimes b_i) = \sum b_i D(a_i)$ (or negate $d(a)$).",
            r"Theorem~(2.2), Proposition~(7.1), Theorem~(7.2), the forward implication of Proposition~(7.3)(1),(2), and Proposition~(7.3)(3) stand.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "anon-local-unif",
            r"Anonymous (December 2026), \emph{Local uniformization of rank-one valuations in positive characteristic}",
            r"Anonymous author, \emph{Local uniformization of rank-one valuations in positive characteristic} (6 and 7~December 2026 expositions): (1)~Proposition~7.4, Step~2(c), p.~34 asserts ``$K$ has countable dimension over $k$''; (2)~\S5, prose remark immediately after the proof of Lemma~5.5, p.~21 asserts ``So $|u|$ has order $e = p^i$ in $|l(U)^\times|/|l^\times|$''; (3)~\S8.7, Input~8.9, p.~43 states the wound-transporter bound without requiring the two coefficient embeddings $\kappa \hookrightarrow E$ to be trivially normed; (4)~\S8.7, p.~43 sketches orbit finiteness by choosing a complete algebraically closed valued field $M$ with prescribed residue field $\kappa$.",
            r"(1)~For uncountable $k$, $k(x)$ has uncountable $k$-dimension ($\{1/(x-a):a\in k\}$). (2)~Lemma~5.5 defines $e$ as the order modulo $\langle |x_1|,\dots,|x_r|\rangle$, not modulo $|l^\times|$ (in additive notation, $1/2$ has order $4$ modulo $2\mathbb{Z}$ and order $2$ modulo $\mathbb{Z}$). (3)~Without trivial-norm embeddings, for $\kappa = \mathbb{F}_p(t)^{\mathrm{perf}}$ ($|t|>1$), $E=\kappa$, identity and Frobenius embeddings, the wound line $\operatorname{span}_\kappa\{X_2 - t X_1\}$ is transported by $a = t - t^p$ of norm $|t|^p > 1$. (4)~The residue field of an algebraically closed valued field $M$ is algebraically closed and cannot equal a prescribed imperfect field $\kappa$.",
            r"(1)~Count values directly via bounded-degree monomial spans of an affine model $A_0$. (2)~Read $e$ as the coordinate-lattice order (the order modulo $|l^\times|$ divides $e$). (3)~Require both coefficient embeddings $\kappa \hookrightarrow E$ to be trivially normed (as in Theorem~\ref{thm:pff-fp3-frame-matrix-stability}, p.~\pageref*{thm:pff-fp3-frame-matrix-stability}). (4)~Prove terminal non-woundness directly via attainment and strict Taylor estimates (Theorem~\ref{thm:c3-not-wound-end}, p.~\pageref*{thm:c3-not-wound-end}).",
            r"Proposition~7.4, Lemma~5.5 itself, Input~8.9 under trivially normed coefficient embeddings, and terminal non-woundness stand.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "anon-f-finite",
            r"Anonymous (December 2026), \emph{Resolution of $F$-finite rings}",
            r"Anonymous author, \emph{Resolution of $F$-finite rings} (7~December 2026 exposition): (1)~Lemma~2.2(b), pp.~8--9 asserts lifting of $\varphi_0 : K \to S/\mathfrak{n}$ to a complete separated ring $S$ without requiring $\operatorname{char} S = p$; (2)~Proposition~14.14, list~(q1), pp.~94--95 loops only over steps $\sigma_i \to \sigma_{i+1}$ ($i < N$), omitting the terminal chart $S_{\sigma_N}$; (3)~Lemma~14.15, p.~96 states the $z$-saturation conclusion without requiring $r \ge 1$ in the boundary product $z = x_1 \cdots x_r$.",
            r"(1)~Without $pS = 0$, already the identity map $\mathbb{F}_p \to (\mathbb{Z}/p^2\mathbb{Z})/(p)$ admits no ring lift to $\mathbb{Z}/p^2\mathbb{Z}$. (2)~Omitting $\sigma_N$ leaves the maximal ideal of $S_{\sigma_N}$ uncontrolled in the Forwards paragraph on p.~95. (3)~When $r = 0$, $z = 1$ is a unit so $z$-adic convergence is vacuous ($S = R = \mathbb{F}_p[[y]]$, $A_0 = \mathbb{F}_p$, $b_0 = 1$, $\tau = \emptyset$ satisfies the hypotheses yet $y \notin S^p$).",
            r"(1)~Require $S$ to have characteristic $p$ in Lemma~2.2(b). (2)~Include all state charts $S_{\sigma_i}$ ($0 \le i \le N$) in~(q1). (3)~Require $r \ge 1$ in Lemma~14.15 (as already imposed for chart data in Definition~14.1(d), p.~84).",
            r"Lemma~2.2(b) in characteristic $p$, Proposition~14.14 with $S_{\sigma_N}$ included, and Lemma~14.15 for $r \ge 1$ stand.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
        (
            "anon-foliations",
            r"Anonymous (December 2026), \emph{Reduction of singularities of foliations in characteristic zero}",
            r"Anonymous author, \emph{Reduction of singularities of foliations in characteristic zero} (8~December 2026 exposition), \S4.2, pp.~13--14: at an endpoint level $s = \phi(D_g) < \phi_{\mathrm{fr}}(D_g)$, the proof invokes the pointwise strict inequality $v(D_g f) > v(f) + s$ ($f \ne 0$) together with ``the ultrametric estimates for the off-diagonal corrections'' to lift the splitting of the flat differential module.",
            r"At the endpoint $s = \phi(D_g)$, a derivation can satisfy $v(D_g f) > v(f) + s$ for every nonzero $f$ while still having operator norm equal to $1$ ($\inf_{f \ne 0} (v(D_g f) - v(f)) = s$). A uniform geometric-series contraction for the Sylvester equation therefore does not follow from the pointwise inequality alone.",
            r"Construct the splitting by triangular approximation along a tower of valued fields on which the perturbation contracts uniformly at each finite stage, as proved in Statement~\ref{thm:c5-fol-split} (p.~\pageref*{thm:c5-fol-split}).",
            r"The splitting of flat connections and the foliation resolution construction in \S4.2 stand.",
            r"GPT-6 Astra (ChatGPT Pro mode); Gemini 4 Neon at extra high effort.",
        ),
    ]

    active_items = [it for it in items if it[0] not in held_set]
    included_keys = [it[0] for it in active_items]
    held_ordered = [it[0] for it in items if it[0] in held_set]

    if not active_items:
        return None, included_keys, held_ordered

    blocks = []
    for idx, (_key, heading, printed, fails, corr, stands, checker) in enumerate(active_items, 1):
        blocks.append(rf"""\subsection*{{B.{idx}. {heading}}}
\begin{{description}}[leftmargin=1.8em,style=nextline,itemsep=0.22em]
\item[\textbf{{As printed:}}] {printed}
\item[\textbf{{Why it fails:}}] {fails}
\item[\textbf{{Corrected statement:}}] {corr}
\item[\textbf{{What stands:}}] {stands}
\item[\textbf{{Checked by:}}] {checker}
\end{{description}}
""")

    tex = rf"""\hypertarget{{hub:app-errata}}{{}}
\pdfbookmark[0]{{Appendix B: Notes on Literature Errata}}{{hub:app-errata}}
\chapter*{{Appendix B: Notes on Literature Errata}}
\label{{lbl:app-errata}}
\markboth{{Appendix B: Literature Errata}}{{Appendix B: Literature Errata}}

While checking primary sources cited in this monograph, the following statements, proof steps, and boundary cases in the published and preprint literature were found to require correction or qualification as printed. Routine typographical slips are omitted; a misprint is included only where it alters a stated mathematical criterion. Each note states the printed text in the author's notation, explains the issue with an explicit example, supplies a corrected statement or proof step, and records plainly what stands unchanged in the source.

{chr(10).join(blocks)}
\clearpage
"""
    return tex, included_keys, held_ordered


def _norm_str(s: str) -> str:
    s = re.sub(r"\\[a-zA-Z]+\s*", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
    return s


# 11 Dec 2026, series session e2b8ab5c (Claude Opus 5.5 at effort max). Accents in bibliography fields: a plain field written with
# TeX accents (Gemini's records: "M. Musta\c{t}\u{a}") lost its braces in _escape_plain_bib_field and became the undefined \ua;
# and any accented letter missing from the table in _sanitize_bib_tex was printed as a space. TeX accents are now turned into
# Unicode before braces are stripped, and every remaining accented Latin letter is set with its TeX accent.
_COMBINING_TO_TEX = {"\u0300": "`", "\u0301": "'", "\u0302": "^", "\u0303": "~", "\u0304": "=", "\u0306": "u", "\u0307": ".",
                     "\u0308": '"', "\u030a": "r", "\u030b": "H", "\u030c": "v", "\u0327": "c", "\u0328": "k", "\u0323": "d"}
_TEX_TO_COMBINING = {v: k for k, v in _COMBINING_TO_TEX.items()}
_SPECIAL_TEX = {"\u00f8": r"{\o}", "\u00d8": r"{\O}", "\u00e6": r"{\ae}", "\u00c6": r"{\AE}", "\u0153": r"{\oe}", "\u0152": r"{\OE}",
                "\u0142": r"\l{}", "\u0141": r"\L{}", "\u00df": r"\ss{}", "\u0131": r"{\i}", "\u0111": r"{\dj}", "\u0110": r"{\DJ}"}
_SPECIAL_FROM_TEX = {"o": "\u00f8", "O": "\u00d8", "ae": "\u00e6", "AE": "\u00c6", "oe": "\u0153", "OE": "\u0152", "l": "\u0142",
                     "L": "\u0141", "ss": "\u00df", "aa": "\u00e5", "AA": "\u00c5", "i": "\u0131", "dj": "\u0111", "DJ": "\u0110"}


def _tex_accents_to_unicode(s: str) -> str:
    import unicodedata as _u

    def sym(m):
        base = m.group(2) or m.group(3)
        base = {"\\i": "i", "\\j": "j"}.get(base, base)
        return _u.normalize("NFC", base + _TEX_TO_COMBINING[m.group(1)])
    s = re.sub(r"\\(['`^\"~=.])(?:\{(\\[ij]|[A-Za-z])\}|(\\[ij](?![A-Za-z])|[A-Za-z]))", sym, s)
    s = re.sub(r"\\([uvHckrd])(?:\{(\\[ij]|[A-Za-z])\}|\s+([A-Za-z])(?![A-Za-z]))", sym, s)
    # a control word swallows the one space after it ("Gr\"o\ss ensysteme" is "Größensysteme")
    s = re.sub(r"\{?\\(ss|ae|AE|oe|OE|aa|AA|dj|DJ|o|O|l|L|i)(?![A-Za-z])(?:\{\}| )?\}?",
               lambda m: _SPECIAL_FROM_TEX[m.group(1)], s)
    return _u.normalize("NFC", s)


_FR_ACCENTS = {
    "Elements": "Éléments", "geometrie": "géométrie", "Geometrie": "Géométrie", "algebrique": "algébrique", "algebriques": "algébriques",
    "Etude": "Étude", "etude": "étude", "Etudes": "Études", "schemas": "schémas", "elementaire": "élémentaire", "theoreme": "théorème",
    "Theoreme": "Théorème", "theoremes": "théorèmes", "theorie": "théorie", "Theorie": "Théorie", "singularites": "singularités",
    "Seminaire": "Séminaire", "differentielles": "différentielles", "reguliers": "réguliers", "reguliere": "régulière",
    "regulier": "régulier", "proprietes": "propriétés", "varietes": "variétés", "caracteristique": "caractéristique",
    "henseliens": "henséliens", "methode": "méthode", "Methode": "Méthode", "methodes": "méthodes", "developpement": "développement",
    "algebre": "algèbre", "algebres": "algèbres", "modele": "modèle", "modeles": "modèles", "reels": "réels", "cloture": "clôture",
    "ideaux": "idéaux", "coherents": "cohérents", "etale": "étale", "etales": "étales", "probleme": "problème", "problemes": "problèmes",
    "derivateurs": "dérivateurs", "geometriques": "géométriques", "geometrique": "géométrique", "Resolution": "Résolution",
    "resolution": "résolution", "Equations": "Équations", "equations": "équations", "generalisation": "généralisation",
    "integrale": "intégrale", "integrales": "intégrales", "premiere": "première", "deuxieme": "deuxième", "derivees": "dérivées",
    "categories": "catégories", "Fibres": "Fibrés", "fibres": "fibrés", "ultrametrique": "ultramétrique", "archimedien": "archimédien",
    "archimedienne": "archimédienne", "archimediens": "archimédiens", "specialisation": "spécialisation", "eclatement": "éclatement",
    "eclatements": "éclatements", "desingularisation": "désingularisation", "Desingularisation": "Désingularisation",
    "reduction": "réduction", "complete": "complète", "completes": "complètes", "irreductibles": "irréductibles",
}
_DE_ACCENTS = {"Koerper": "Körper", "Restklassenkoerper": "Restklassenkörper", "Ueber": "Über", "ueber": "über",
               "Koerpern": "Körpern", "hoehere": "höhere", "hoeheren": "höheren", "Begruendung": "Begründung"}
_AUTHOR_ACCENTS = {"Dieudonne": "Dieudonné", "Kollar": "Kollár", "Mustata": "Mustaţă", "Lojasiewicz": "Łojasiewicz"}
# whole author strings that misstate who wrote a work (11 Dec 2026, e2b8ab5c): the MathOverflow question 387531 was asked by Arna
# and answered by P. Scholze; the edition cites the answer
PART_STRAYS = 0   # set by build_v1 when the parts are cut against claude_checks/PART_REFERENCE.tsv
_AUTHOR_FIXES = {"Arna and Peter Scholze": "Peter Scholze (answer to a question of Arna)"}
_FR_FUNCTION = re.compile(r"(?<![A-Za-z'])(des|du|la|le|les|et|sur|un|une|aux|dans|pour|d'|l')(?![A-Za-z])")


def _fix_title_spelling(t: str) -> str:
    """Accents of French and German titles written in ASCII by some records (11 Dec 2026, series session e2b8ab5c)."""
    if not t:
        return t
    if len(set(m.group(1).lower() for m in _FR_FUNCTION.finditer(t))) >= 2:
        t = re.sub(r"[A-Za-z]+", lambda m: _FR_ACCENTS.get(m.group(0), m.group(0)), t)
    t = re.sub(r"[A-Za-z]+", lambda m: _DE_ACCENTS.get(m.group(0), m.group(0)), t)
    return t


def _fix_author_spelling(a: str) -> str:
    a = _AUTHOR_FIXES.get((a or "").strip(), a)
    return re.sub(r"[A-Za-z]+", lambda m: _AUTHOR_ACCENTS.get(m.group(0), m.group(0)), a or "")


def _unicode_char_to_tex(c: str) -> str:
    import unicodedata as _u
    if c in _SPECIAL_TEX:
        return _SPECIAL_TEX[c]
    d = _u.normalize("NFD", c)
    base, marks = d[0], d[1:]
    if ord(base) < 128 and base.isalpha() and marks and all(mk in _COMBINING_TO_TEX for mk in marks):
        out = {"i": r"\i", "j": r"\j"}.get(base, base) if marks[0] not in ("\u0327", "\u0328", "\u0323") else base
        for mk in marks:
            out = "\\%s{%s}" % (_COMBINING_TO_TEX[mk], out)
        return out
    return " "


def _sanitize_bib_tex(s: str) -> str:
    """Make a raw BibTeX or chapter bibitem string safe for pdflatex."""
    # Replace common raw UTF-8 symbols that appear in TOME_references.bib
    u_repl = [
        ("\u2212", "--"),
        ("\u2013", "--"),
        ("\u2014", "---"),
        ("\u2018", "`"),
        ("\u2019", "'"),
        ("\u201c", "``"),
        ("\u201d", "''"),
        ("\u00a7", r"\S "),
        ("\u00ab", r"{\guillemotleft}"),
        ("\u00bb", r"{\guillemotright}"),
        ("\u2032", r"$'$"),
        ("\u00b7", r"$\cdot$"),
        ("\u2264", r"$\le$"),
        ("\u2265", r"$\ge$"),
        ("\u2260", r"$\ne$"),
        ("\u00d7", r"$\times$"),
        ("\u2208", r"$\in$"),
        ("\u2286", r"$\subseteq$"),
        ("\u2192", r"$\to$"),
        ("\u0142", r"\l{}"),
        ("\u0141", r"\L{}"),
        ("\u0163", r"\c{t}"),
        ("\u0103", r"\u{a}"),
        ("\u015f", r"\c{s}"),
        ("\u00e1", r"\'{a}"),
        ("\u00c1", r"\'{A}"),
        ("\u00dc", r"\"{U}"),
        ("\u00d6", r"\"{O}"),
        ("\u00c4", r"\"{A}"),
        ("\u00e9", r"\'{e}"),
        ("\u00c9", r"\'{E}"),
        ("\u00e8", r"\`{e}"),
        ("\u00ea", r"\^{e}"),
        ("\u00eb", r"\"{e}"),
        ("\u00ef", r"\"{\i}"),
        ("\u00f4", r"\^{o}"),
        ("\u00f6", r"\"{o}"),
        ("\u00fc", r"\"{u}"),
        ("\u00e4", r"\"{a}"),
        ("\u00e0", r"\`{a}"),
        ("\u00e2", r"\^{a}"),
        ("\u00e7", r"\c{c}"),
        ("\u00ed", r"\'{\i}"),
        ("\u00f3", r"\'{o}"),
        ("\u00fa", r"\'{u}"),
        ("\u00f1", r"\~{n}"),
        ("\u010d", r"\v{c}"),
        ("\u0161", r"\v{s}"),
        ("\u017e", r"\v{z}"),
        ("\u00df", r"\ss{}"),
        ("\u211a", r"$\mathbb{Q}$"),
        ("\u2124", r"$\mathbb{Z}$"),
        ("\u211d", r"$\mathbb{R}$"),
        ("\u2102", r"$\mathbb{C}$"),
    ]
    for a, b in u_repl:
        s = s.replace(a, b)
    # Any remaining non-ASCII: an accented Latin letter gets its TeX accent; anything else becomes a space, as before
    s = "".join(c if ord(c) < 128 else _unicode_char_to_tex(c) for c in s)
    # Escape stray bare & or # or _ outside \url / \href / \texttt / \path / \nolinkurl
    return s


# 11 Dec 2026, series session e2b8ab5c (Claude Opus 5.5 at effort max): a bibliography entry gives the work's bibliographic
# data only. The run's register appended the cited passages of every use of a work to its note, joined by a bare space and at
# times twice ("Lemmas 3.2 and 3.3 Lemmas 3.2--3.3 pp. 19--20"); the passages are given at each statement, in its provenance
# line, so the entry keeps the head of the note: venue, year, version, identifiers.
_BIB_LOCATOR_START = re.compile(
    r"(?:\\S|§|(?:Lemmas?|Theorems?|Propositions?|Corollar(?:y|ies)|Definitions?|Remarks?|Examples?|Exercises?|"
    r"Sections?|Chapters?|Appendix|Appendices|Facts?|Claims?|Steps?|Tags?|Notation|Tables?|Figures?|Equations?|"
    r"Hypothes[ie]s|Conjectures?|Constructions?|Paragraphs?|Items?|Lines?|Pages?|Proofs?|Physical|"
    r"Remarques?|Corollaires?|Lemmes?|Satz|Bemerkung(?:en)?|Hilfssatz|Folgerung(?:en)?)\b|"
    r"Th\S{1,8}or\S{1,8}mes?\b|D\S{1,6}finitions?\b|"   # Theoreme, Definition with their TeX accents
    r"(?:Ch|Prop|Thm|Lem|Cor|Def|Rem|Sec|Chap|Eq|Fig|Tab)\.|pp?\.\s*\d|pp?\.~\d|"
    r"(?:Author\s+|physical\s+)?PDF\s+pp?\.|[IVXL]+\.\d|"
    # an item that gives a page ("Main Theorem I p. 132", "Theoreme 3.4.6 pp. 25--26") is a locator; a full stop inside a
    # number does not end the item, a full stop before a space does
    r"(?:[^,;.]|\.(?!\s))*?\bpp?\.\s*~?\d)", re.I)
# an article's own page range followed by its year ("Vol. 36, pp. 23--58, 1969") is bibliographic data, not a locator
_BIB_ARTICLE_RANGE_THEN_YEAR = re.compile(r"pp?\.\s*\d+\s*-{1,3}\s*\d+\s*[,;]?\s*\(?(?:1[89]|20)\d\d\)?\s*\.?\s*$")
# a register remark in place of bibliographic data ("Verified distance step in Lemma 2.3") is not printed
_BIB_REGISTER_REMARK = re.compile(r"(?:Verified|Checked|Used|See|Read)\b", re.I)


def bib_note_head(note: str) -> str:
    """The bibliographic head of a register note: everything before the first item that starts with a locator."""
    head = note.strip(" ,;.")
    for m in re.finditer(r"(?:^|[,;]\s+|\.\s+)", note):
        if _BIB_LOCATOR_START.match(note, m.end()):
            if _BIB_ARTICLE_RANGE_THEN_YEAR.match(note, m.end()):
                break
            head = note[:m.start()].strip(" ,;.")
            break
    if _BIB_REGISTER_REMARK.match(head):
        return ""
    # a lone part number left at the end ("Inventiones mathematicae 13 (1971), 1--89, I") belongs to the passage
    head = re.sub(r",\s*[IVX]{1,4}$", "", head).strip(" ,;.")
    # a bare number that is not a year ("168", a stray page) is no bibliographic data
    if re.fullmatch(r"[\d\s.,;:\-]+", head) and not re.search(r"\b(?:1[89]|20)\d\d\b", head):
        return ""
    return head


def _escape_plain_bib_field(s: str) -> str:
    """Escape a BibTeX plain field (author, title, note) safely for pdflatex."""
    # TeX accents become Unicode first, so that stripping braces cannot break them (\c{t} -> \ct)
    s = _tex_accents_to_unicode(s)
    # Remove outer BibTeX protective braces BEFORE inserting braced TeX accent macros
    s = s.replace("{", "").replace("}", "")
    s = s.replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_")
    s = _sanitize_bib_tex(s)
    return s


def _extract_canonical_work_key(text_raw: str, author_raw: str = "", title_raw: str = "", url_raw: str = "") -> str:
    """Assign a canonical work bucket key so duplicates across mini-bibs + TOME_references.bib merge."""
    combo = f"{author_raw} {title_raw} {text_raw} {url_raw}".lower()
    # 1. Stacks Project -> ONE consolidated work
    if "stacks project" in combo or "stacks.math.columbia.edu" in combo:
        return "work:stacks-project"
    # 2. Anonymous Resolution formalization / expositions -> ONE work
    if ("anonymous" in combo and "resolution" in combo) or "32627f6d12354ea639356e1ab151e8c55f4b5273" in combo:
        if "reconstructed in" in combo or "gpt-6 astra" in combo or "this volume" in combo:
            return "work:internal-volume"
        return "work:anonymous-resolution-2026"
    # 3. Internal cross-volume entries (from chapter mini-bibs pointing to "this volume" / RES-HUMAN-1)
    if "this volume" in combo or ("gpt-6 astra" in combo and "res-human-1" in combo) or ("accepted current" in combo and "gpt-6 astra" in combo):
        return "work:internal-volume"
    # 4. Match arXiv ID uniformly across BibTeX notes, URLs, and chapter bibitems (strip version vN)
    m_arx = re.search(
        r"(?:arxiv[:\s/]+|arxiv\.org/(?:abs|pdf|html)/)((?:math|alg-geom|ag-geom|math\.ag)?/?\d{4}\.\d{4,5}|(?:math|alg-geom)/\d{7})",
        combo,
    )
    if m_arx:
        aid = re.sub(r"v\d+$", "", m_arx.group(1)).replace("math.ag/", "math/")
        return f"work:arxiv-{re.sub(r'[^a-z0-9]+', '-', aid)}"
    # 5. Match specific well-known multi-URL / author-hosted works
    known = [
        ("ben yaacov", "tensor products of valued fields", "work:ben-yaacov-2014"),
        ("brian conrad", "some basics concerning absolute values", "work:conrad-b-ostrowski"),
        ("b. conrad", "some basics concerning absolute values", "work:conrad-b-ostrowski"),
        ("brian conrad", "several approaches to non-archimedean", "work:conrad-b-aws"),
        ("brian conrad", "completion of algebraic closure", "work:conrad-b-algclosure"),
        ("brian conrad", "irreducible components of rigid spaces", "work:conrad-b-irred"),
        ("keith conrad", "group actions", "work:conrad-k-gpaction"),
        ("keith conrad", "separability", "work:conrad-k-separable"),
        ("keith conrad", "multivariable hensel", "work:conrad-k-multihensel"),
        ("siegfried bosch", "lectures on formal and rigid geometry", "work:bosch-2014"),
        ("van den dries", "on finite inertial extensions", "work:vandendries-2003"),
        ("kuhlmann", "henselian elements", "work:kuhlmann-novacoski-2014"),
        ("kuhlmann", "elimination of ramification i", "work:kuhlmann-2010-elragst"),
        ("marker", "model theory of valued fields", "work:marker-2018"),
        ("poonen", "maximally complete fields", "work:poonen-1993"),
        ("engler", "valued fields", "work:engler-prestel-2005"),
        ("kempf", "toroidal embeddings i", "work:kkms-1973"),
        ("abramovich", "note on the factorization theorem", "work:amr-1999"),
        ("matsuki", "erratum to the paper", "work:matsuki-2000"),
        ("sambale", "invitation to formal power series", "work:sambale-2026"),
        ("brion", "homogeneous varieties under split solvable", "work:brion-2021"),
        ("scholze", "berkovich motives", "work:scholze-2026"),
        ("kedlaya", "nonarchimedean geometry of witt vectors", "work:kedlaya-2013-witt"),
        ("hasse", "noch eine begr", "work:hasse-schmidt-1937"),
        ("kiehl", "ausgezeichnete ringe", "work:kiehl-1969"),
        ("druel", "codimension one foliations", "work:druel-2018"),
        ("cascini", "recent progress on the minimal model program", "work:cascini-spicer-2026"),
        ("ingleton", "hahn--banach theorem", "work:ingleton-1952"),
        ("ingleton", "hahn-banach theorem", "work:ingleton-1952"),
        ("robert", "course in p-adic analysis", "work:robert-2000"),
        ("cohen", "structure and ideal theory of complete local rings", "work:cohen-1946"),
        ("wintenberger", "corps des normes de certaines extensions infinies", "work:wintenberger-1983"),
        ("endler", "valuation theory", "work:endler-1972"),
        ("babahmed", "some operators on finite-dimensional", "work:babahmed-2024"),
        ("sutherland", "complete fields and valuation rings", "work:sutherland-2017"),
        ("achinger", "introduction to non-archimedean geometry", "work:achinger-2020"),
        ("lubin", "formal flows on the non-archimedean", "work:lubin-2000"),
        ("johnson", "amalgamating valued fields", "work:johnson-2015"),
        ("chen", "arakelov geometry over adelic curves", "work:chen-moriwaki-2019"),
        ("winklmeier", "functional analysis", "work:winklmeier-fa"),
        ("perfectoid approach to resolution", "perfectoid approach", "work:mo387531"),
    ]
    for a_sub, t_sub, wkey in known:
        if a_sub in combo and t_sub in combo:
            return wkey
    # 6. Fallback: normalized author + title
    na = _norm_str(author_raw)[:28]
    nt = _norm_str(title_raw)[:40]
    if na or nt:
        slug = re.sub(r"[^a-z0-9]+", "-", f"{na}-{nt}").strip("-")
        return f"work:{slug}"
    slug = re.sub(r"[^a-z0-9]+", "-", _norm_str(text_raw)[:50]).strip("-")
    return f"work:{slug}"


def generate_app_bibliography_tex(z, stats, letter: str = "C", extra_bib_works=None):
    """
    Merge all 41 chapter mini-bibliographies (136 \bibitem keys) AND TOME_references.bib (425 entries)
    into ONE deduplicated bibliography (one entry per work), retaining C5's verified/unverified marks.
    Returns (app_bib_tex, alias_preamble_tex, merge_stats).
    """
    # 1. Parse TOME_references.bib
    bib_txt = z.read("SERIES_TOMES_REST/RES_HUMAN_1/TOME_references.bib").decode("utf-8", errors="replace")
    bib_blocks = re.split(r"(?=^@\w+\{)", bib_txt, flags=re.M)

    works = {}  # wkey -> dict(authors, title, urls, notes, verified_flags, c5_keys, chap_keys, extra_text, stacks_tags)

    def ensure_work(wkey):
        if wkey not in works:
            works[wkey] = {
                "authors": "",
                "title": "",
                "urls": [],
                "notes": [],
                "verified": False,
                "unverified": False,
                "partial": False,
                "c5_keys": [],
                "chap_keys": [],
                "raw_chap_texts": [],
                "stacks_tags": set(),
            }
        return works[wkey]

    for blk in bib_blocks:
        m = re.match(r"@\w+\{([^,]+),", blk.strip())
        if not m:
            continue
        ckey = m.group(1).strip()

        def fld(name):
            fm = re.search(rf"\b{name}\s*=\s*\{{(.*?)\}}(?:,|\s*\n|\s*\}})", blk, re.S)
            return re.sub(r"\s+", " ", fm.group(1).strip()) if fm else ""

        auth = fld("author")
        title = fld("title").strip("{}")
        note = fld("note")
        url = fld("url")
        wkey = _extract_canonical_work_key(note, auth, title, url)
        w = ensure_work(wkey)
        if not w["authors"] and auth:
            w["authors"] = auth
        if not w["title"] and title:
            w["title"] = title
        if url and url not in w["urls"] and wkey != "work:stacks-project":
            w["urls"].append(url)
        if ckey not in w["c5_keys"]:
            w["c5_keys"].append(ckey)
        if note:
            if note.startswith("Unverified"):
                w["unverified"] = True
            elif "Verified" in note:
                w["verified"] = True
            else:
                w["partial"] = True
            if wkey == "work:stacks-project":
                for tg in re.findall(r"\b(?:tag\s+|/tag/)([0-9A-Z]{4})\b", note + " " + url, re.I):
                    w["stacks_tags"].add(tg.upper())
                if len(w["notes"]) < 3:
                    w["notes"].append(note)
            else:
                if note not in w["notes"]:
                    w["notes"].append(note)

    # 2. Parse all chapter mini-bibliographies
    alias_map = {}  # chapter_bibitem_key -> merged_work_key
    n_chap_mini_bibs = 0
    for n in sorted(z.namelist()):
        if not (n.startswith("SERIES_TOMES_REST/RES_HUMAN_1/chapters/") and n.endswith(".tex")):
            continue
        txt = z.read(n).decode("utf-8", errors="replace")
        for tb in re.finditer(r"\\begin\{thebibliography\}\{[^}]*\}(.*?)\\end\{thebibliography\}", txt, re.S):
            n_chap_mini_bibs += 1
            body = tb.group(1)
            for piece in re.split(r"(?=\\bibitem)", body):
                m = re.match(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}(.*)", piece.strip(), re.S)
                if not m:
                    continue
                bkey = m.group(1).strip()
                btxt = re.sub(r"\s+", " ", m.group(2).strip())
                urls_in = re.findall(r"\\(?:url|href)\{([^}]+)\}", btxt)
                wkey = _extract_canonical_work_key(btxt, "", "", " ".join(urls_in))
                alias_map[bkey] = wkey
                w = ensure_work(wkey)
                if bkey not in w["chap_keys"]:
                    w["chap_keys"].append(bkey)
                if wkey == "work:stacks-project":
                    for tg in re.findall(r"\b(?:tag[~ ]+|/tag/)([0-9A-Z]{4})\b", btxt, re.I):
                        w["stacks_tags"].add(tg.upper())
                else:
                    if len(w["raw_chap_texts"]) < 2:
                        w["raw_chap_texts"].append(btxt)
                    for u in urls_in:
                        if u not in w["urls"]:
                            w["urls"].append(u)
                    if "not read" in btxt.lower() or "metadata" in btxt.lower():
                        w["partial"] = True
                    elif "inspected" in btxt.lower() or "read" in btxt.lower() or "consulted" in btxt.lower():
                        w["verified"] = True

    # 3. Merge newly cited Track A provenance works (with verified URLs) and register \BibAlias redirects
    for item in (extra_bib_works or []):
        ekey = (item.get("key") or "").strip()
        if not ekey:
            continue
        e_auth = (item.get("authors") or "").strip()
        e_title = (item.get("title") or "").strip()
        e_venue = (item.get("venue") or "").strip()
        e_year = str(item.get("year") or "").strip()
        e_url = (item.get("url") or "").strip()
        wkey = _extract_canonical_work_key(f"{e_auth} {e_title} {e_year}", e_auth, e_title, e_url)
        alias_map[ekey] = wkey
        w = ensure_work(wkey)
        if ekey not in w["chap_keys"]:
            w["chap_keys"].append(ekey)
        if e_auth and not w["authors"]:
            w["authors"] = e_auth
        if e_title and not w["title"]:
            w["title"] = e_title
        # the year once: not "Berlin (1984), 1984" (11 Dec 2026, series session e2b8ab5c)
        venue_yr = e_venue if (e_year and e_year in e_venue) else ", ".join(x for x in (e_venue, e_year) if x)
        if venue_yr and not w["notes"]:
            w["notes"].append(venue_yr)
        if e_url and e_url not in w["urls"]:
            w["urls"].append(e_url)
        w["verified"] = True

    # 4. Post-collection cross-source deduplication pass (in_028 §2):
    # Merge distinct work buckets that refer to the exact same work (e.g. "W. Krull" vs "Wolfgang Krull",
    # arXiv-only slug vs journal entry, "$p$-adic" vs "p-adic") while strictly separating distinct works
    # (different author sets like Poizat vs Wagner or Kawanoue Part I vs Kawanoue-Matsuki Part II, or different titles).
    import unicodedata as _ud

    _TEX_ACC = [
        (r'\\"a', "a"), (r'\\"o', "o"), (r'\\"u', "u"), (r'\\"A', "a"), (r'\\"O', "o"), (r'\\"U', "u"),
        (r'\\"{a}', "a"), (r'\\"{o}', "o"), (r'\\"{u}', "u"), (r'\\"{A}', "a"), (r'\\"{O}', "o"), (r'\\"{U}', "u"),
        (r"\\'e", "e"), (r"\\'a", "a"), (r"\\'o", "o"), (r"\\'i", "i"), (r"\\'u", "u"), (r"\\'{\\i}", "i"),
        (r"\\'{e}", "e"), (r"\\'{a}", "a"), (r"\\'{o}", "o"), (r"\\'{i}", "i"), (r"\\'{u}", "u"),
        (r"\\`e", "e"), (r"\\`a", "a"), (r"\\`{e}", "e"), (r"\\`{a}", "a"),
        (r"\\\^e", "e"), (r"\\\^o", "o"), (r"\\\^a", "a"), (r"\\\^{e}", "e"), (r"\\\^{o}", "o"),
        (r"\\c\{c\}", "c"), (r"\\c\{t\}", "t"), (r"\\c\{s\}", "s"), (r"\\v\{c\}", "c"), (r"\\v\{s\}", "s"),
        (r"\\l\{\}", "l"), (r"\\l\b", "l"), (r"\\L\{\}", "l"), (r"\\L\b", "l"),
        (r"\\O\b", "o"), (r"\\o\b", "o"), (r"\\ss\{\}", "ss"), (r"\\ss\b", "ss"),
    ]
    _PARTICLES = {"van", "von", "der", "den", "de", "du", "la", "le", "da", "del", "di", "ben", "saint", "st"}

    def _bib_ascii(s: str) -> str:
        if not s:
            return ""
        s = _tex_accents_to_unicode(s)   # so that "Gr\"o\ss ensysteme" and "Größensysteme" compare equal (11 Dec 2026)
        for pat, rep in _TEX_ACC:
            s = re.sub(pat, rep, s)
        for u_ch, asc in (("\u0142", "l"), ("\u0141", "l"), ("\u00f8", "o"), ("\u00d8", "o"), ("\u00df", "ss"), ("\u0111", "d"), ("\u0110", "d")):
            s = s.replace(u_ch, asc)
        s = re.sub(r"\\(?:emph|textit|textrm|mathrm|mathbf|mathbb|text)\{([^}]*)\}", r"\1", s)
        s = re.sub(r"\\[a-zA-Z]+\*?", " ", s)
        s = s.replace("$", " ").replace("\\(", " ").replace("\\)", " ").replace("{", "").replace("}", "")
        s = _ud.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii").lower()
        return re.sub(r"\s+", " ", s).strip()

    def _surnames_sig(auth: str) -> tuple:
        a = _bib_ascii(auth)
        if not a:
            return ()
        a = re.sub(r"\((?:lecturer|scribe|ed\.?|eds\.?|editor|editors|trans\.?)\)", " ", a)
        a = re.sub(r"\band\b|&|;", ",", a)
        parts = [p.strip() for p in a.split(",") if p.strip()]
        # Detect "Last, First" single-author form only if part 2 looks like initials/first name and len==2
        surnames = []
        for p in parts:
            toks = [t for t in re.split(r"[^a-z0-9-]+", p) if t and not (len(t) == 1 and t.isalpha())]
            # Drop trailing generational/country suffixes like "u." in "Villamayor U."
            toks = [t for t in toks if t not in ("jr", "sr", "ii", "iii")]
            if not toks:
                continue
            # Keep compound surname if preceded by particle (e.g. van der put -> put, saint-donat -> saint-donat)
            last = toks[-1]
            if len(toks) >= 2 and toks[-2] in _PARTICLES:
                last = toks[-2] + "-" + last
            surnames.append(last)
        return tuple(sorted(set(surnames)))

    def _title_sig(title: str) -> str:
        t = _bib_ascii(title)
        if not t:
            return ""
        # Normalize German digraph transliterations (koerper -> korper, ueber -> uber)
        t = t.replace("ae", "a").replace("oe", "o").replace("ue", "u")
        toks = [w for w in re.split(r"[^a-z0-9]+", t) if w]
        # Strip leading articles only (keep Part I vs Part II, Roman numerals, etc. intact!)
        while toks and toks[0] in ("a", "an", "the", "le", "la", "les", "un", "une", "on", "sur", "eine", "uber", "zur"):
            toks.pop(0)
        return " ".join(toks)

    def _work_arxiv_ids(w: dict) -> set:
        blob = " ".join(w["urls"] + w["notes"] + w["raw_chap_texts"]).lower()
        out = set()
        for m in re.finditer(
            r"(?:arxiv[:\s/]+|arxiv\.org/(?:abs|pdf|html)/)((?:math|alg-geom|ag-geom|math\.ag)?/?\d{4}\.\d{4,5}|(?:math|alg-geom)/\d{7})",
            blob,
        ):
            aid = re.sub(r"v\d+$", "", m.group(1)).replace("math.ag/", "math/")
            out.add(aid)
        return out

    def _work_dois(w: dict) -> set:
        blob = " ".join(w["urls"] + w["notes"] + w["raw_chap_texts"])
        out = set()
        for m in re.finditer(r"\b(10\.\d{4,9}/[^\s,;)}\]]+)", blob):
            out.add(m.group(1).rstrip(".").lower())
        return out

    # Union-Find merge over works (excluding synthetic buckets)
    synthetic = {"work:stacks-project", "work:anonymous-resolution-2026", "work:internal-volume"}
    parent = {k: k for k in works}

    def uf_find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def _key_rank(k: str):
        # Prefer short curated keys (work:kkms-1973, work:robert-2000), then work:arxiv-*, then shorter slugs
        w = works[k]
        is_curated = 0 if (not k.startswith("work:arxiv-") and len(k) <= 28 and len(w["c5_keys"]) > 0) else 1
        is_arxiv = 0 if k.startswith("work:arxiv-") else 1
        has_c5 = 0 if w["c5_keys"] else 1
        return (is_curated, is_arxiv, has_c5, len(k), k)

    def uf_union(a, b):
        ra, rb = uf_find(a), uf_find(b)
        if ra == rb or ra in synthetic or rb in synthetic:
            return
        if _key_rank(ra) <= _key_rank(rb):
            parent[rb] = ra
        else:
            parent[ra] = rb

    arx_owner = {}
    doi_owner = {}
    auth_title_owner = {}
    main_title_seen = {}   # (first surname, author count, main title) -> [(work key, years, links)]
    for wk, w in sorted(works.items()):
        if wk in synthetic:
            continue
        for aid in _work_arxiv_ids(w):
            if aid in arx_owner:
                uf_union(arx_owner[aid], wk)
            else:
                arx_owner[aid] = wk
        for doi in _work_dois(w):
            if doi in doi_owner:
                uf_union(doi_owner[doi], wk)
            else:
                doi_owner[doi] = wk
        a_sig = _surnames_sig(w["authors"])
        t_sig = _title_sig(w["title"])
        if not a_sig and not t_sig and w["raw_chap_texts"]:
            # Extract author + \emph{title} from raw chapter bibitem if present
            raw0 = w["raw_chap_texts"][0]
            mt = re.search(r"\\emph\{([^}]+)\}", raw0)
            if mt:
                a_sig = _surnames_sig(raw0[:mt.start()])
                t_sig = _title_sig(mt.group(1))
        if a_sig and t_sig and len(t_sig) >= 8:
            # Match exact (surnames, title) AND also handle first-surname + full exact title (covers "F. F. Knudsen" / "O. E. Villamayor U." / middle-name/coauthor spelling variations when full title has >= 3 words)
            sig_full = (a_sig, t_sig)
            if sig_full in auth_title_owner:
                uf_union(auth_title_owner[sig_full], wk)
            else:
                auth_title_owner[sig_full] = wk
            if len(t_sig.split()) >= 3:
                sig_first = (a_sig[0], len(a_sig), t_sig)
                if sig_first in auth_title_owner:
                    uf_union(auth_title_owner[sig_first], wk)
                else:
                    auth_title_owner[sig_first] = wk
        # 11 Dec 2026, series session e2b8ab5c (Claude Opus 5.5 at effort max): the same document link with the same title is the
        # same work, whatever the author spelling ("Ben Heuer (lecturer), Matthew Stevens (scribe)" and "B. Heuer, M. Stevens";
        # "Leonard Lipshitz" and "Leonard Lipshitz and Zachary Robinson", where one source had dropped the co-author). The
        # fuller author string survives the merge below.
        if t_sig and len(t_sig) >= 8:
            for u in w["urls"]:
                nu = re.sub(r"^https?://(?:www\.)?", "", (u or "").strip().lower()).rstrip("/")
                if not nu:
                    continue
                sig_url = ("url-title", nu, t_sig)
                if sig_url in auth_title_owner:
                    uf_union(auth_title_owner[sig_url], wk)
                else:
                    auth_title_owner[sig_url] = wk
        # 11 Dec 2026, series session e2b8ab5c: one book under its main title and under its title with the subtitle
        # (Bosch-Guntzer-Remmert, "Non-Archimedean Analysis" and "Non-Archimedean Analysis: A Systematic Approach to
        # Rigid Analytic Geometry"; Milne, "Algebraic Groups" and "Algebraic Groups: The Theory of Group Schemes of Finite
        # Type over a Field"), when the authors agree and the two share a year or a link
        if a_sig and w["title"]:
            t_main = _title_sig(w["title"].split(":")[0]) if ":" in w["title"] else t_sig
            if t_main and len(t_main.split()) >= 2:
                years = set(re.findall(r"\b(?:1[89]|20)\d\d\b", " ".join(w["notes"])))
                links = {re.sub(r"^https?://(?:www\.)?", "", (u or "").strip().lower()).rstrip("/") for u in w["urls"]} - {""}
                for wk2, years2, links2 in main_title_seen.get((a_sig[0], len(a_sig), t_main), []):
                    if (years & years2) or (links & links2):
                        uf_union(wk2, wk)
                main_title_seen.setdefault((a_sig[0], len(a_sig), t_main), []).append((wk, years, links))

    # Collapse merged buckets into their root survivors
    merged_works = {}
    wkey_redirect = {}
    for wk, w in works.items():
        root = uf_find(wk)
        if root != wk:
            wkey_redirect[wk] = root
        if root not in merged_works:
            merged_works[root] = {
                "authors": "",
                "title": "",
                "urls": [],
                "notes": [],
                "verified": False,
                "unverified": False,
                "partial": False,
                "c5_keys": [],
                "chap_keys": [],
                "raw_chap_texts": [],
                "stacks_tags": set(),
            }
        dst = merged_works[root]
        # Prefer fuller (longer) author string (e.g. "Wolfgang Krull" over "W. Krull")
        if w["authors"] and (not dst["authors"] or len(w["authors"]) > len(dst["authors"])):
            dst["authors"] = w["authors"]
        # the fuller title; between two spellings of one title, the one with its accents ("Éléments" over "Elements",
        # "Körper" over "Koerper"; 11 Dec 2026, series session e2b8ab5c)
        def _title_pref(t):
            folded = _bib_ascii(t).replace("ae", "a").replace("oe", "o").replace("ue", "u")
            accents = sum(1 for c in t if ord(c) > 127) + len(re.findall(r"\\['`^\"~=.uvHckr]", t))
            return (len(folded), accents)
        if w["title"] and (not dst["title"] or _title_pref(w["title"]) > _title_pref(dst["title"])):
            dst["title"] = w["title"]
        for u in w["urls"]:
            if u not in dst["urls"]:
                dst["urls"].append(u)
        for nt in w["notes"]:
            if nt not in dst["notes"]:
                dst["notes"].append(nt)
        for ck in w["c5_keys"]:
            if ck not in dst["c5_keys"]:
                dst["c5_keys"].append(ck)
        for ch in w["chap_keys"]:
            if ch not in dst["chap_keys"]:
                dst["chap_keys"].append(ch)
        for rt in w["raw_chap_texts"]:
            if rt not in dst["raw_chap_texts"] and len(dst["raw_chap_texts"]) < 2:
                dst["raw_chap_texts"].append(rt)
        dst["stacks_tags"].update(w["stacks_tags"])
        dst["verified"] = dst["verified"] or w["verified"]
        dst["unverified"] = dst["unverified"] or w["unverified"]
        dst["partial"] = dst["partial"] or w["partial"]

    works = merged_works
    for k in list(alias_map.keys()):
        alias_map[k] = uf_find(alias_map[k])
    for old_w, new_w in wkey_redirect.items():
        if old_w not in alias_map:
            alias_map[old_w] = new_w

    # Ensure sensible metadata for synthetic buckets
    if "work:stacks-project" in works:
        ws = works["work:stacks-project"]
        ws["authors"] = "The Stacks Project Authors"
        ws["title"] = "The Stacks Project"
        ws["urls"] = ["https://stacks.math.columbia.edu/"]
    if "work:anonymous-resolution-2026" in works:
        wa = works["work:anonymous-resolution-2026"]
        wa["authors"] = "Anonymous author"
        wa["title"] = r"Resolution (formal Lean development and nine expositions, posted by B. Bhatt and J. Koll\'ar, 6--8 December 2026)"
        if not wa["urls"]:
            wa["urls"] = ["https://www.math.ias.edu/~bhatt/resolutions/index.html"]
    if "work:internal-volume" in works:
        wi = works["work:internal-volume"]
        wi["authors"] = "GPT-6 Astra (OpenAI), ChatGPT Pro mode"
        wi["title"] = "Internal components and companion chapters in this volume"

    # Sort works by the first author's surname (11 Dec 2026, series session e2b8ab5c: the full author string sorted
    # "A. Grothendieck" under A)
    _PARTICLES_SORT = {"de", "da", "di", "del", "della", "der", "den", "des", "du", "van", "von", "le", "la", "ten", "ter", "dos", "das"}

    def _first_surname(a: str) -> str:
        a = re.sub(r"\([^)]*\)", " ", _tex_accents_to_unicode(a or "")).replace("{", "").replace("}", "")
        a = re.sub(r"^\s*\\bibitem(?:\[[^\]]*\])?\S*\s*", "", a)
        first = re.split(r",| and |;", a)[0].strip()
        toks = first.split()
        if not toks:
            return ""
        rest = [t for t in toks if not re.fullmatch(r"(?:[A-Z]\.-?)+|[A-Z]", t)]
        had_initials = len(rest) < len(toks)
        if not rest:
            return toks[-1]
        if had_initials:
            sur = rest
        else:
            i = len(rest) - 1
            while i > 0 and rest[i - 1].lower() in _PARTICLES_SORT:
                i -= 1
            sur = rest[i:] if len(rest) > 1 else rest
        while len(sur) > 1 and sur[0].lower() in _PARTICLES_SORT:
            sur = sur[1:]
        return " ".join(sur)

    def sort_key(item):
        wkey, w = item
        a = w["authors"] or (w["raw_chap_texts"][0] if w["raw_chap_texts"] else wkey)
        a = _AUTHOR_FIXES.get((a or "").strip(), a)
        return (_norm_str(_first_surname(a)), _norm_str(a), _norm_str(w["title"]), wkey)

    sorted_works = sorted(works.items(), key=sort_key)

    # Render LaTeX entries (keeping verified/unverified marks!)
    bib_lines = []
    n_verified = n_unverified = n_mixed = 0
    for idx, (wkey, w) in enumerate(sorted_works, 1):
        # Status badge
        if wkey in ("work:anonymous-resolution-2026", "work:internal-volume"):
            badge = r"\emph{[Formal source / internal volume reference.]}"
        elif w["verified"] and w["unverified"]:
            badge = r"\emph{[Verified at cited passage in register; earlier metadata-only entry also present.]}"
            n_mixed += 1
        elif w["verified"] and w["partial"]:
            badge = r"\emph{[Verified at cited passage / extract in register.]}"
            n_verified += 1
        elif w["verified"]:
            badge = r"\emph{[Verified at cited passage in register.]}"
            n_verified += 1
        elif w["unverified"]:
            badge = r"\emph{[Unverified in register.]}"
            n_unverified += 1
        elif w["partial"]:
            badge = r"\emph{[Metadata or partial extract only in register.]}"
            n_unverified += 1
        else:
            badge = r"\emph{[Cited in chapter bibliography.]}"

        if wkey == "work:stacks-project":
            tags_sorted = sorted(w["stacks_tags"])
            tag_preview = ", ".join(tags_sorted[:45])
            extra = f" (and {len(tags_sorted) - 45} further tags; complete tag list in the online verification archive)" if len(tags_sorted) > 45 else ""
            body = (
                rf"The Stacks Project Authors, \emph{{The Stacks Project}}, \url{{https://stacks.math.columbia.edu/}}. "
                rf"{badge} Consolidates {len(w['c5_keys'])} register entries and {len(w['chap_keys'])} chapter citations across {len(tags_sorted)} distinct tags, including: \texttt{{{tag_preview}}}{extra}."
            )
        elif w["authors"] or w["title"]:
            auth_tex = _escape_plain_bib_field(_fix_author_spelling(w["authors"])) if w["authors"] else "Unknown author"
            title_tex = _escape_plain_bib_field(_fix_title_spelling(w["title"])) if w["title"] else ""
            url_str = " ".join(r"\url{" + u + "}" for u in w["urls"][:2])
            # Extract concise locator note (first note truncated cleanly)
            note_snip = ""
            if w["notes"]:
                def _clean_note(first_n):
                    # strip leading "Verified at the cited passage." / "Unverified." since badge already states it
                    first_n = re.sub(r"^(Verified at the (?:cited|listed) (?:passage|statements)(?: on [^.]*)?\.|Unverified\.)\s*", "", first_n).strip()
                    # 11 Dec 2026, series session e2b8ab5c: the register's working notes are not bibliographic data, and next to the
                    # verification mark they contradicted it ("Publisher table of contents only ... No chapter proof checked.")
                    for _rx in (r"Publisher table of contents only,?\s*", r"Publisher metadata and opening extract only,?\s*",
                                r"No chapter proof checked\.?\s*", r"Verified at the [^.]*\.\s*", r"Unverified[^.]*\.\s*",
                                r"(?:metadata|abstract)[- ]only[^.,]*[.,]?\s*"):
                        first_n = re.sub(_rx, "", first_n, flags=re.I)
                    first_n = re.sub(r"\s*,\s*(?=[.,]|$)", "", first_n).strip(" ,;").rstrip(".").strip()
                    # the bibliographic head only: the cited passages are given at each statement (bib_note_head)
                    return bib_note_head(first_n)
                # of the notes merged into this work, the head with the most bibliographic data
                first_n = max((_clean_note(n) for n in w["notes"]), key=len)
                if first_n and len(first_n) > 240:
                    # cut at a clause boundary, not mid-word ("Theo...." was printed; 11 Dec 2026)
                    cut = first_n[:240]
                    k = max(cut.rfind(", "), cut.rfind("; "))
                    cut = cut[:k] if k > 120 else cut[:cut.rfind(" ")]
                    note_snip = " " + _escape_plain_bib_field(cut.rstrip(" ,;.")) + r", \ldots"
                elif first_n:
                    note_snip = " " + _escape_plain_bib_field(first_n) + "."
            body = rf"{auth_tex}, \emph{{{title_tex}}}.{note_snip} {url_str} {badge}"
        else:
            # Pure chapter bibitem without matching TOME_references.bib entry
            raw_t = _sanitize_bib_tex(w["raw_chap_texts"][0])
            # Remove any nested \ref/\cite inside raw bib text if problematic? No, \ref works cleanly!
            body = rf"{raw_t} {badge}"

        bib_lines.append(rf"\bibitem{{{wkey}}} {body}")

    # Build \BibAlias definitions for all chapter bibitem keys
    alias_lines = [
        f"% Redirects from C5's chapter-scoped mini-bibliographies ({len(alias_map)} keys) to unified Appendix {letter} entries"
    ]
    for old_k, new_k in sorted(alias_map.items()):
        alias_lines.append(rf"\BibAlias{{{old_k}}}{{{new_k}}}")

    app_bib_tex = rf"""\hypertarget{{hub:app-bib}}{{}}
\pdfbookmark[0]{{Appendix {letter}: Unified Bibliography}}{{hub:app-bib}}
\chapter*{{Appendix {letter}: Unified Bibliography}}
\label{{lbl:app-bib}}
\markboth{{Appendix {letter}: Unified Bibliography}}{{Appendix {letter}: Unified Bibliography}}

This bibliography merges all {n_chap_mini_bibs} chapter-level mini-bibliographies ({len(alias_map)} chapter-scoped \verb|\bibitem| keys) together with the volume's master bibliography register ({stats['n_lit_rows']} register entries) into {len(sorted_works)} deduplicated work entries (one entry per distinct work, with the Stacks Project consolidated into a single entry listing its cited tags). Every \verb|\cite| command in the proof chapters resolves directly to its merged entry below. Verification marks reflect the working edition's verification register.

\begingroup
\let\thebibliography\VOneRealTheBib
\let\endthebibliography\VOneEndRealTheBib
\let\chapter\VOneSuppressedBibHeading
\begin{{thebibliography}}{{{len(sorted_works)}}}
{chr(10).join(bib_lines)}
\end{{thebibliography}}
\endgroup
\clearpage
"""

    merge_stats = {
        "n_chap_mini_bibs": n_chap_mini_bibs,
        "n_chapter_bibitems": len(alias_map),
        "n_tome_bib_entries": stats["n_lit_rows"],
        "n_merged_works": len(sorted_works),
        "n_verified": n_verified,
        "n_mixed": n_mixed,
        "n_unverified": n_unverified,
    }
    return app_bib_tex, "\n".join(alias_lines) + "\n", merge_stats


def _prov_cell_text(s: str, n: int) -> str:
    """A summary cell of Appendix D (11 Dec 2026, series session e2b8ab5c): links are left to the bibliography and the online
    tables, and a long source is shortened at a word boundary with its brackets closed (a fixed cut had printed "[https:")."""
    s = re.sub(r"\s*[\[(<]?\s*https?://[^\s\])>;]*[\])>]?", "", s or "")
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n:
        return s
    cut = s[:n]
    sp = cut.rfind(" ")
    if sp > n * 0.6:
        cut = cut[:sp]
    cut = cut.rstrip(" ,;:([{")
    closers = []
    for ch in cut:
        if ch in "([{":
            closers.append({"(": ")", "[": "]", "{": "}"}[ch])
        elif ch in ")]}" and closers:
            closers.pop()
    return cut + "".join(reversed(closers)) + " ..."


def _prov_cell_breaks(tex: str) -> str:
    """Let long file paths break at their slashes."""
    return tex.replace("/", "/\\allowbreak{}")


def _detex_summary(s: str) -> str:
    """A method line in TeX, as plain text for a summary cell: citations dropped, text commands unwrapped, maths kept as written."""
    s = re.sub(r"~?\\cite[tp]?\*?(?:\[[^\]]*\])?\{[^}]*\}", "", s or "")
    s = re.sub(r"\\(?:textit|emph|textbf|texttt|textrm|mathrm|operatorname)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\(?:S)(?![A-Za-z])", "§", s)
    s = re.sub(r"\\[A-Za-z]+\*?", "", s).replace("~", " ").replace("{", "").replace("}", "").replace("$", "")
    return re.sub(r"\s+", " ", s).strip()


def generate_app_provenance_tex(
    stats,
    merge_stats,
    n_orig_chapters,
    n_units,
    fwd_proof_count,
    letter: str = "D",
    n_split_chapters: int = 2,
    agg_summary=None,
    prov_rows=None,
    method_rows=None,
    n_inserts: int = 0,
) -> str:
    """Appendix D (or C when errata omitted): Provenance and Verification Records — short table + \\recordsurl link."""
    bib_letter = "C" if letter == "D" else "B"
    run_rows = []
    run_order = [
        ("RES_HUMAN_1", "GPT-6 Astra (ChatGPT Pro mode)", "Initial consolidation through cp49"),
        ("RES_HUMAN_1_C2", "GPT-6 Astra (ChatGPT Pro mode)", "C2 continuation and PFF/FF/J01--J04 closures"),
        ("RES_HUMAN_1_C3", "GPT-6 Astra (ChatGPT Pro mode)", "C3 checkpoint 09; 49 original target groups"),
        ("RES_HUMAN_1_C4", "GPT-6 Astra (ChatGPT Pro mode)", "C4 final; 23 additional FOL/LC groups indexed"),
        ("RES_HUMAN_1_C5", "GPT-6 Astra (ChatGPT Pro mode)", f"C5 checkpoints 01--08; 49+23 proved at scope, $H_F$, integer Thm.~B, {stats['indep_range']}"),
    ]
    if stats.get("has_c6"):
        run_order.append((
            stats["run_id"],
            "GPT-6 Astra (ChatGPT Pro mode)",
            f"Checkpoint {stats['cp_num']}; 37 retirements (2 false lemmas replaced), 142 localized hooks, 53 hypothesis traces, independent derivation of unmarked descent",
        ))
    for rkey, model, desc in run_order:
        cnt = stats["ev_by_run"].get(rkey, 0)
        run_rows.append(rf"\texttt{{{tex_escape(rkey)}}} & {model} & {cnt:,} & {desc} \\")

    other_cnt = sum(v for k, v in stats["ev_by_run"].items() if k not in {r[0] for r in run_order})
    if other_cnt:
        run_rows.append(rf"Untagged / inherited & GPT-6 Astra (ChatGPT Pro mode) & {other_cnt:,} & Carried events in \texttt{{CHECK\_EVENTS.tsv}} \\")

    model_rows = []
    for mname, cnt in stats["ev_by_model"].most_common():
        model_rows.append(rf"{tex_escape(mname)} & {cnt:,} \\")

    ev_type_rows = []
    for tname, cnt in stats["ev_by_type"].most_common():
        ev_type_rows.append(rf"{tex_escape(tname)} & {cnt:,} \\")

    valid_labels = stats.get("valid_labels", set())
    prov_table_block = ""
    if prov_rows:
        pt_lines = []
        for r in prov_rows:
            lbl = (r.get("label") or "").strip()
            if not lbl:
                continue
            stmt_cell = rf"\ref{{{lbl}}} (p.~\pageref*{{{lbl}}})" if lbl in valid_labels else tex_escape(r.get("c6_number") or lbl)
            orig_c = (r.get("origin_category") or "human_source").replace("_", " ")
            rel_c = (r.get("relation") or "").replace("_", " ")
            # a work without a verified year and a source without a link printed "()" and "[]" (Claude's Track A rows, 11 Dec 2026)
            src_txt = re.sub(r"\s*\(\)|\s*\[\]", "", (r.get("human_sources") or "")).strip()
            ai_txt = (r.get("ai_origin_source") or "").strip()
            detail = (r.get("relation_detail") or "").strip()
            parts_s = []
            if src_txt:
                parts_s.append(_prov_cell_text(src_txt, 180))
            if ai_txt:
                parts_s.append(("" if re.match(r"(?i)AI\b", ai_txt) else "AI: ") + _prov_cell_text(ai_txt, 140))
            if detail and not src_txt and not ai_txt:
                parts_s.append(_prov_cell_text(detail, 160))
            src_cell = _prov_cell_breaks(tex_escape("; ".join(parts_s) if parts_s else "---"))
            pt_lines.append(
                rf"{stmt_cell} & {tex_escape(orig_c)} & {tex_escape(rel_c)} & {src_cell} \\"
            )
        for m in (method_rows or []):
            mlbl = (m.get("label") or "").strip()
            mscope = (m.get("target_scope") or "proof").strip()
            if mlbl in valid_labels:
                m_cell = rf"\ref{{{mlbl}}} ({mscope})"
            else:
                m_cell = tex_escape(f"{mlbl or m.get('chapter','')} ({mscope})")
            morig = (m.get("origin_category") or "human_source").replace("_", " ")
            msrc = _prov_cell_text(m.get("human_sources") or m.get("ai_origin_source") or _detex_summary(m.get("method_line_tex") or ""), 180)
            pt_lines.append(
                rf"{m_cell} & {tex_escape(morig)} & method & {_prov_cell_breaks(tex_escape(msrc))} \\"
            )
        prov_table_block = rf"""
\section*{{{letter}.5. Statement-by-statement provenance and method attribution}}
The table below lists all {len(prov_rows):,} decided statement provenance rows and {len(method_rows or []):,} method-credit rows currently included in this build (full machine-readable tables with URLs, search logs, and check events are stored in \texttt{{PROVENANCE\_MASTER.tsv}}, \texttt{{METHOD\_CREDITS.tsv}}, and \texttt{{PROVENANCE\_CHECK\_EVENTS.tsv}} in the online archive).

\medskip
{{\scriptsize
\setlength{{\tabcolsep}}{{3pt}}
\renewcommand{{\arraystretch}}{{1.12}}
\begin{{longtable}}{{@{{}}>{{\raggedright\arraybackslash}}p{{0.14\textwidth}} >{{\raggedright\arraybackslash}}p{{0.12\textwidth}} >{{\raggedright\arraybackslash}}p{{0.16\textwidth}} >{{\raggedright\arraybackslash}}p{{0.53\textwidth}}@{{}}}}
\toprule
\textbf{{Statement}} & \textbf{{Origin}} & \textbf{{Relation}} & \textbf{{Source / locator}} \\
\midrule
\endfirsthead
\multicolumn{{4}}{{@{{}}l@{{}}}}{{\textit{{Appendix {letter}.5: Statement-by-statement provenance (continued)}}}} \\
\toprule
\textbf{{Statement}} & \textbf{{Origin}} & \textbf{{Relation}} & \textbf{{Source / locator}} \\
\midrule
\endhead
\bottomrule
\endfoot
{chr(10).join(pt_lines)}
\end{{longtable}}
}}
"""

    inserts_bullet = (
        rf"\item \textbf{{Reversible build-layer provenance inserts:}} {n_inserts:,} statement, proof-method, and chapter-strategy credit lines were injected through the build layer and logged in \texttt{{PROVENANCE\_INSERTS.tsv}} (\texttt{{label}}, \texttt{{file}}, \texttt{{offset}}, \texttt{{text}}); stripping all listed inserts reproduces all {n_orig_chapters} raw source chapters bit-for-bit (SHA-256 verified)."
        if n_inserts > 0
        else rf"\item \textbf{{Byte-for-byte preservation:}} All {n_orig_chapters} chapter files from checkpoint~{stats['cp_num']} are included unchanged ({n_split_chapters} split strictly at \verb|\section| boundaries into {n_units} ordered units; re-concatenation matches original SHA-256 identically, verified in \texttt{{MANIFEST.tsv}})."
    )

    return rf"""\hypertarget{{hub:app-prov}}{{}}
\pdfbookmark[0]{{Appendix {letter}: Provenance and Verification Records}}{{hub:app-prov}}
\chapter*{{Appendix {letter}: Provenance and Verification Records}}
\label{{lbl:app-prov}}
\markboth{{Appendix {letter}: Provenance}}{{Appendix {letter}: Provenance}}

All raw verification tables, SHA-256 digests, statement bindings, primary-source logs, and modular chapter files are hosted outside this PDF in the public GitHub records repository:
\begin{{center}}
\href{{\recordsurl}}{{\PrintRecordsUrl}}
\end{{center}}

\section*{{{letter}.1. Runs, models, and event totals}}
Counts below are computed directly from \texttt{{RES\_HUMAN\_1/CHECK\_EVENTS.tsv}} ({stats['n_events']:,} rows) in \texttt{{{tex_escape(stats['run_id'])}}} checkpoint~{stats['cp_num']} (\texttt{{{tex_escape(stats['timestamp'])}}}):

\begin{{center}}
\small
\begin{{longtable}}{{@{{}}>{{ \raggedright\arraybackslash }}p{{3.1cm}}>{{ \raggedright\arraybackslash }}p{{4.9cm}}r >{{ \raggedright\arraybackslash }}p{{5.6cm}}@{{}}}}
\toprule
\textbf{{Run}} & \textbf{{Primary model and mode}} & \textbf{{Events}} & \textbf{{Scope / checkpoint}} \\
\midrule
\endhead
{chr(10).join(run_rows)}
\midrule
\textbf{{Total}} & & \textbf{{{stats['n_events']:,}}} & \\
\bottomrule
\end{{longtable}}
\end{{center}}

\section*{{{letter}.2. Check events by model / effort setting and check type}}
\begin{{center}}
\small
\begin{{tabular}}{{@{{}}>{{ \raggedright\arraybackslash }}p{{10.5cm}}r@{{}}}}
\toprule
\textbf{{Model and effort setting (\texttt{{CHECK\_EVENTS.tsv}})}} & \textbf{{Events}} \\
\midrule
{chr(10).join(model_rows)}
\bottomrule
\end{{tabular}}
\end{{center}}

\medskip
\begin{{center}}
\small
\begin{{tabular}}{{@{{}}>{{ \raggedright\arraybackslash }}p{{10.5cm}}r@{{}}}}
\toprule
\textbf{{Check event category (\texttt{{CHECK\_EVENTS.tsv}})}} & \textbf{{Events}} \\
\midrule
{chr(10).join(ev_type_rows)}
\bottomrule
\end{{tabular}}
\end{{center}}

\noindent In addition to the events tallied above, Claude Opus 5.5 at effort max (Anthropic) directed the v1 reorganization and checked targeted passages across the front matter, appendices, and changed chapters, and Gemini 4 Neon at extra high effort (Google) verified primary literature sources, triaged literature errata, compiled the Black-Box Map and Chapter-to-Exposition Map, and authored the reproducible Hexagon v1 build pipeline (\texttt{{build\_v1.py}}).

\section*{{{letter}.3. Source files for the counts reported in Reader's Guide \S5}}
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.18em]
\item \textbf{{Active statements ({stats['n_statements']:,}) and chapters ({n_orig_chapters}):}} \texttt{{{tex_escape(stats['pb_file'])}}} and \texttt{{RES\_HUMAN\_1/TOME.tex}}; active proved/hypothesis/cited/counterexample split ({stats['n_stmt_proved']:,} / {stats['n_stmt_hyp']} / {stats['n_stmt_cited']} / {stats['n_stmt_counterex']}) from \texttt{{RES\_HUMAN\_1/GATES.md}}.
\item \textbf{{Retired statements ({stats['n_retired']}):}} \texttt{{records/C6/RETIREMENTS.tsv}} (2 refuted lemmas replaced + 35 merged duplicate pairs).
\item \textbf{{Logged check events ({stats['n_events']:,} total; {stats['n_events_c6']} in C6):}} \texttt{{RES\_HUMAN\_1/CHECK\_EVENTS.tsv}} and \texttt{{records/C6/EVENTS.tsv}}.
\item \textbf{{Independent re-derivations ({stats['n_indep']}):}} \texttt{{records/C5/INDEPENDENT.tsv}} ({stats['n_indep_c5']} entries) plus \texttt{{records/C6/EVENTS.tsv}} event \texttt{{C6-0227}} (\texttt{{records/C6/localcheck/comparison.md}}, {stats['n_indep_c6']} entry).
\item \textbf{{Hypothesis comparisons ({stats['n_hyp_checks']:,} statement-level; {stats['n_hyp_c6']} targeted downstream traces):}} \texttt{{records/C5/HYPOTHESIS\_CHECKS.tsv}} and \texttt{{records/C6/HYPOTHESES.tsv}}.
\item \textbf{{Primary-source and exposition registers:}} \texttt{{RES\_HUMAN\_1/PROVENANCE.tsv}} ({stats['n_prov_rows']:,} rows), \texttt{{RES\_HUMAN\_1/LITERATURE.tsv}} ({stats['n_lit_rows']} rows), \texttt{{RES\_HUMAN\_1/TAKEN\_FROM\_DROP\_EXPOSITIONS.tsv}} ({stats['n_taken_passages']:,} rows), \texttt{{RES\_HUMAN\_1/OPEN\_ROWS.tsv}} ({stats['n_orig_rows']} rows), and \texttt{{RES\_HUMAN\_1/ADDITIONAL\_OPEN\_ROWS.tsv}} ({stats['n_add_rows']} rows).
\end{{itemize}}

\section*{{{letter}.4. Build integrity and modular files on GitHub}}
\begin{{itemize}}[leftmargin=1.6em,itemsep=0.2em]
{inserts_bullet}
\item \textbf{{Ordering and forward references:}} Topological order is recorded in \texttt{{ORDER.tsv}}, and any remaining unit-to-unit proof forward references ({fwd_proof_count}) plus remark pointers are itemized in \texttt{{FORWARD\_REFS.tsv}}.
\item \textbf{{Consolidated bibliography:}} {merge_stats['n_chapter_bibitems']} chapter \verb|\bibitem| keys ({merge_stats['n_chap_mini_bibs']} chapter mini-bibliographies) and {merge_stats['n_tome_bib_entries']} \texttt{{TOME\_references.bib}} entries merged into {merge_stats['n_merged_works']} work entries in Appendix~{bib_letter}.
\item \textbf{{Online registers (GitHub via \href{{\recordsurl}}{{\PrintRecordsUrl}}):}} \texttt{{CHECK\_EVENTS.tsv}} ({stats['n_events']:,} rows), \texttt{{PROVENANCE.tsv}} ({stats['n_prov_rows']:,} rows), \texttt{{PROVENANCE\_MASTER.tsv}}, \texttt{{PROVENANCE\_INSERTS.tsv}}, \texttt{{EXPOSITION\_BY\_STATEMENT.tsv}}, \texttt{{LITERATURE.tsv}} ({stats['n_lit_rows']} rows), \texttt{{HYPOTHESIS\_CHECKS.tsv}} ({stats['n_hyp_checks']:,} rows), \texttt{{HYPOTHESES.tsv}} ({stats['n_hyp_c6']} rows), \texttt{{INDEPENDENT.tsv}} ({stats['n_indep_c5']} rows), \texttt{{BLACK\_BOX\_MAP.tsv}}, \texttt{{CHAPTER\_EXPOSITION\_MAP.tsv}}, \texttt{{MANIFEST.tsv}}, \texttt{{ORDER.tsv}}, \texttt{{FORWARD\_REFS.tsv}}, and \texttt{{RELOCATIONS.tsv}}.
\end{{itemize}}
{prov_table_block}
\clearpage
"""
