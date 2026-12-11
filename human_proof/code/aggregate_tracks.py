# -*- coding: utf-8 -*-
"""
aggregate_tracks.py — Aggregate all completed Track A, B, C (proof + visual), D, and E results
(plus C6 cp02 delta outputs) into canonical TSVs, check-event logs, unified new bibliography,
and build-layer injection inputs for build_v1.py (works for BOTH provisional snapshots and
final 100%-complete v1 builds).
"""

import csv
import glob
import json
import os
import re
from collections import Counter, defaultdict

BASE = r"<local>/Documents_bulk\res_human_1_hexagon_v1"
WORK = os.path.join(BASE, "monograph_work")
OUT_AGG = os.path.join(WORK, "aggregated")
os.makedirs(OUT_AGG, exist_ok=True)

FORBIDDEN_RE = re.compile(r"\b(?:Hua|Alpöge|Alpoege|UNICAMP)\b|date\s+of\s+death|deceased|obituary", re.I)


def load_json_safe(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def write_tsv(path, fieldnames, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def aggregate_all():
    summary = {"generated_at_utc": None}
    import datetime
    summary["generated_at_utc"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # ---------------- TRACK A: Provenance, Methods, Definitions, History, Bib ----------------
    # Run clean_track_a.py automatically when raw batches exist so aggregated outputs pass check_track_a.py (0 issues)
    raw_a = sorted(glob.glob(os.path.join(WORK, "track_a", "results", "A_[0-9][0-9].json")))
    if raw_a:
        import sys as _sys
        if WORK not in _sys.path:
            _sys.path.insert(0, WORK)
        import clean_track_a
        clean_track_a.clean_all()
        # 11 Dec 2026, series session e2b8ab5c (Claude Opus 5.5 at effort max): the cleaned rows still name our own runs
        # ("RES\_HUMAN\_1 C3", "Ch.~153", chapter file names), which a reader cannot resolve; claude_checks/clean_run_names.py
        # replaces them by "this article". It must run here, after every clean_all(), which rewrites track_a/cleaned/ from raw.
        _crn = os.path.join(BASE, "claude_checks", "clean_run_names.py")
        if os.path.exists(_crn):
            import subprocess as _sp
            _sp.run([_sys.executable, "-I", "-B", _crn, os.path.join(WORK, "track_a", "cleaned"), "--write"], check=True)
        a_files = sorted(glob.glob(os.path.join(WORK, "track_a", "cleaned", "A_[0-9][0-9].json")))
    else:
        a_files = []
    stmt_prov = {}        # label -> dict
    method_rows = []      # proof & chapter method credits
    def_rows = []         # definition / named construction credits
    bib_by_key = {}       # bibkey -> {key, authors, title, venue, year, url}
    forbidden_hits = []

    for p in a_files:
        d = load_json_safe(p)
        if not d:
            continue
        for b in d.get("bibliography", []):
            k = (b.get("key") or "").strip()
            if k and k not in bib_by_key:
                bib_by_key[k] = b
        for s in d.get("statements", []):
            lbl = (s.get("label") or "").strip()
            if not lbl:
                continue
            stmt_prov[lbl] = s
            # Hygiene check
            txt = json.dumps(s, ensure_ascii=False)
            m = FORBIDDEN_RE.search(txt)
            if m:
                forbidden_hits.append((os.path.basename(p), lbl, m.group(0)))
        for mc in d.get("method_credits", []):
            method_rows.append(mc)
        for dc in d.get("definition_credits", []):
            def_rows.append(dc)

    # Also merge A_00_first_use_constructions.json and c6_cp02_delta/priority_human_locators.json if present
    a00_cons = load_json_safe(os.path.join(WORK, "track_a", "results", "A_00_first_use_constructions.json"))
    a00_hist_path = os.path.join(WORK, "track_a", "results", "A_00_history_of_problem.tex")
    part_strategy_credits = []
    if a00_cons:
        for b in a00_cons.get("bibliography", []):
            k = (b.get("key") or "").strip()
            if k and k not in bib_by_key:
                bib_by_key[k] = b
        for c in a00_cons.get("constructions", []):
            def_rows.append(c)
        part_strategy_credits = a00_cons.get("part_strategy_credits", [])

    cp02_prio = load_json_safe(os.path.join(BASE, "c6_cp02_delta", "priority_human_locators.json"))
    if cp02_prio:
        for b in cp02_prio.get("bibliography", []):
            k = (b.get("key") or "").strip()
            if k and k not in bib_by_key:
                bib_by_key[k] = b
        for s in cp02_prio.get("statements", []):
            lbl = (s.get("label") or "").strip()
            if lbl:
                stmt_prov[lbl] = s

    # Count Track A relations & origins
    rel_counts = Counter()
    origin_counts = Counter()
    prov_master_tsv_rows = []
    prov_events_tsv_rows = []

    for lbl in sorted(stmt_prov.keys()):
        s = stmt_prov[lbl]
        rel = (s.get("relation") or "unknown").strip()
        orig = (s.get("origin_category") or "human_source").strip()
        rel_counts[rel] += 1
        origin_counts[orig] += 1
        hs_str = "; ".join(
            f"{h.get('authors','')} ({h.get('year','')}), {h.get('title','')}, {h.get('locator','')} [{h.get('url','')}]"
            for h in (s.get("human_sources") or [])
        )
        prov_master_tsv_rows.append({
            "label": lbl,
            "c6_number": s.get("c6_number", ""),
            "chapter": s.get("chapter", ""),
            "origin_category": orig,
            "relation": rel,
            "human_sources": hs_str,
            "ai_origin_source": s.get("ai_origin_source", ""),
            "relation_detail": s.get("relation_detail", ""),
            "proof_strategy_credit": s.get("proof_strategy_credit", ""),
            "searched_sources": s.get("searched_sources", ""),
            "credit_line_tex": s.get("credit_line_tex", ""),
            "proof_method_line_tex": s.get("proof_method_line_tex", ""),
            "checked_by": "Gemini 4 Neon at extra high effort",
            "date": "2026-12-11",
            "check_type": "primary-source comparison",
        })
        prov_events_tsv_rows.append({
            "statement": lbl,
            "date": "2026-12-11",
            "worker": "Gemini 4 Neon at extra high effort",
            "type": "primary-source comparison",
            "outcome": f"{orig} | {rel} | {(s.get('relation_detail') or '')[:180]}",
        })

    # Add method rows (`in_024` §5: each method credit is a row with relation="method" and a check event)
    method_tsv_rows = []
    for mc in method_rows:
        orig = (mc.get("origin_category") or "human_source").strip()
        hs_str = "; ".join(
            f"{h.get('authors','')} ({h.get('year','')}), {h.get('title','')}, {h.get('locator','')} [{h.get('url','')}]"
            for h in (mc.get("human_sources") or [])
        )
        method_tsv_rows.append({
            "target_scope": mc.get("target_scope", "proof"),
            "chapter": mc.get("chapter", ""),
            "label": mc.get("label", ""),
            "relation": "method",
            "origin_category": orig,
            "human_sources": hs_str,
            "ai_origin_source": mc.get("ai_origin_source", ""),
            "combination_breakdown": mc.get("combination_breakdown", ""),
            "method_line_tex": mc.get("method_line_tex", ""),
            "checked_by": "Gemini 4 Neon at extra high effort",
            "date": "2026-12-11",
        })
        prov_events_tsv_rows.append({
            "statement": f"method:{mc.get('label', mc.get('chapter', ''))}",
            "date": "2026-12-11",
            "worker": "Gemini 4 Neon at extra high effort",
            "type": "primary-source comparison",
            "outcome": f"{orig} | method | {(mc.get('method_line_tex') or '')[:180]}",
        })

    write_tsv(
        os.path.join(OUT_AGG, "PROVENANCE_MASTER.tsv"),
        [
            "label", "c6_number", "chapter", "origin_category", "relation",
            "human_sources", "ai_origin_source", "relation_detail",
            "proof_strategy_credit", "searched_sources", "credit_line_tex",
            "proof_method_line_tex", "checked_by", "date", "check_type",
        ],
        prov_master_tsv_rows,
    )
    write_tsv(
        os.path.join(OUT_AGG, "METHOD_CREDITS.tsv"),
        [
            "target_scope", "chapter", "label", "relation", "origin_category",
            "human_sources", "ai_origin_source", "combination_breakdown",
            "method_line_tex", "checked_by", "date",
        ],
        method_tsv_rows,
    )
    write_tsv(
        os.path.join(OUT_AGG, "PROVENANCE_CHECK_EVENTS.tsv"),
        ["statement", "date", "worker", "type", "outcome"],
        prov_events_tsv_rows,
    )
    with open(os.path.join(OUT_AGG, "NEW_BIBLIOGRAPHY.json"), "w", encoding="utf-8") as f:
        json.dump(list(bib_by_key.values()), f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUT_AGG, "DEFINITION_CREDITS.json"), "w", encoding="utf-8") as f:
        json.dump({"definitions": def_rows, "part_strategy_credits": part_strategy_credits}, f, indent=2, ensure_ascii=False)

    # ---------------- TRACK B: Statement-by-Statement Expositions ----------------
    exp_rows = {}
    b_counts = Counter()
    for p in sorted(glob.glob(os.path.join(WORK, "track_b", "results", "B_*.json"))):
        d = load_json_safe(p)
        if not d:
            continue
        for s in d.get("statements", []):
            lbl = (s.get("label") or "").strip()
            if lbl:
                exp_rows[lbl] = s
                b_counts[s.get("status", "unknown")] += 1
    write_tsv(
        os.path.join(OUT_AGG, "EXPOSITION_BY_STATEMENT.tsv"),
        [
            "label", "c6_number", "chapter", "status", "exposition",
            "passage_locator", "exposition_proves_it", "c5_link_verified", "notes",
        ],
        [exp_rows[k] for k in sorted(exp_rows.keys())],
    )

    # ---------------- TRACK C: Complete Referee + Visual Pass ----------------
    ref_rows = {}
    ref_outcomes = Counter()
    ref_errors = []
    ref_hygiene = []
    for p in sorted(glob.glob(os.path.join(WORK, "track_c", "results", "C_*.json"))):
        d = load_json_safe(p)
        if not d:
            continue
        for s in d.get("statements", []):
            lbl = (s.get("label") or "").strip()
            if lbl:
                ref_rows[lbl] = s
                ref_outcomes[s.get("outcome", "unknown")] += 1
        ref_errors.extend(d.get("mathematical_errors", []))
        ref_hygiene.extend(d.get("text_hygiene_findings", []))
    write_tsv(
        os.path.join(OUT_AGG, "REFEREE_CHECK_EVENTS.tsv"),
        [
            "label", "c6_number", "chapter", "check_type", "outcome",
            "computations_redone", "cited_hypotheses_checked", "finding",
        ],
        [ref_rows[k] for k in sorted(ref_rows.keys())],
    )

    vis_pages = 0
    vis_defects = []
    vis_batches = 0
    for p in sorted(glob.glob(os.path.join(WORK, "visual_pass", "results", "V_*.json"))):
        d = load_json_safe(p)
        if not d:
            continue
        vis_batches += 1
        vis_pages += int(d.get("pages_inspected", 0))
        vis_defects.extend(d.get("defects", []))

    # ---------------- TRACK D: Blind Independent Derivations ----------------
    d_comps = []
    d_verdicts = Counter()
    for p in sorted(glob.glob(os.path.join(WORK, "track_d", "comparisons", "D_*.json"))):
        d = load_json_safe(p)
        if not d:
            continue
        d_comps.append(d)
        d_verdicts[d.get("comparison_verdict", "unknown")] += 1
    d_blind_count = len(glob.glob(os.path.join(WORK, "track_d", "blind_derivations", "D_*.md")))
    write_tsv(
        os.path.join(OUT_AGG, "INDEPENDENT_GEMINI.tsv"),
        [
            "task_id", "label", "c6_number", "chapter", "blind_packet_sha256",
            "blind_proof_sha256", "blind_verdict", "comparison_verdict",
            "printed_has_error", "summary",
        ],
        d_comps,
    )

    # ---------------- TRACK E: Open Math (LC Gates + 53 H-Statements) ----------------
    e0 = load_json_safe(os.path.join(WORK, "track_e", "results", "E_00.json"))
    h53_rows = []
    h53_verdicts = Counter()
    h53_call_failures = 0
    for p in sorted(glob.glob(os.path.join(WORK, "track_e", "results", "E_0[1-9].json"))):
        d = load_json_safe(p)
        if not d:
            continue
        for item in d.get("items", []):
            h53_verdicts[item.get("verdict", "unknown")] += 1
            fails = item.get("call_site_failures") or []
            h53_call_failures += len(fails)
            h53_rows.append({
                "label": item.get("label", ""),
                "c6_number": item.get("c6_number", ""),
                "chapter": item.get("chapter", ""),
                "verdict": item.get("verdict", ""),
                "n_call_sites": len(item.get("call_sites_checked") or []),
                "n_call_site_failures": len(fails),
                "H_statement": item.get("H_statement", ""),
            })
    write_tsv(
        os.path.join(OUT_AGG, "H53_AUDIT.tsv"),
        ["label", "c6_number", "chapter", "verdict", "n_call_sites", "n_call_site_failures", "H_statement"],
        h53_rows,
    )

    urgent_files = sorted(glob.glob(os.path.join(WORK, "URGENT_ERRORS", "*.json")))

    summary.update({
        "track_a": {
            "batches_done": len(a_files),
            "batches_total": 24,
            "history_tex_ready": os.path.exists(a00_hist_path),
            "statements_decided": len(stmt_prov),
            "relation_counts": dict(rel_counts),
            "origin_counts": dict(origin_counts),
            "method_credits_count": len(method_rows),
            "definition_credits_count": len(def_rows),
            "new_bib_works": len(bib_by_key),
            "forbidden_hits": forbidden_hits,
        },
        "track_b": {
            "batches_done": len(glob.glob(os.path.join(WORK, "track_b", "results", "B_*.json"))),
            "batches_total": 12,
            "statements_mapped": len(exp_rows),
            "status_counts": dict(b_counts),
        },
        "track_c": {
            "batches_done": len(glob.glob(os.path.join(WORK, "track_c", "results", "C_*.json"))),
            "batches_total": 23,
            "statements_read": len(ref_rows),
            "outcome_counts": dict(ref_outcomes),
            "math_errors_count": len(ref_errors),
            "hygiene_findings_count": len(ref_hygiene),
            "visual_batches_done": vis_batches,
            "visual_batches_total": 12,
            "visual_pages_inspected": vis_pages,
            "visual_defects_count": len(vis_defects),
        },
        "track_d": {
            "blind_frozen": d_blind_count,
            "comparisons_done": len(d_comps),
            "total_new_targets": 78,
            "existing_c5_c6": 35,
            "verdict_counts": dict(d_verdicts),
        },
        "track_e": {
            "e0_done": e0 is not None,
            "h53_audited": len(h53_rows),
            "h53_total": 53,
            "h53_verdicts": dict(h53_verdicts),
            "h53_call_site_failures": h53_call_failures,
        },
        "urgent_errors_count": len(urgent_files),
        "urgent_error_files": [os.path.basename(u) for u in urgent_files],
    })
    with open(os.path.join(OUT_AGG, "AGGREGATE_SUMMARY.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    print(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    aggregate_all()
