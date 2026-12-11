# -*- coding: utf-8 -*-
"""
prepare_all_tracks.py — Build clean, atomic, verified input packets for
Tracks A, B, C, D, and E of GEMINI_HUMAN_in_021.md + GEMINI_HUMAN_in_022.md
directly from RES_HUMAN_1_C6_checkpoint_01.zip.
"""

import csv
import hashlib
import json
import os
import re
import sys
import zipfile
from collections import defaultdict

BASE = r"<local>/Documents_bulk\res_human_1_hexagon_v1"
sys.path.insert(0, BASE)

import black_box_map
import build_v1

ZIP_PATH = r"<local>/Documents_bulk\TO_SEND\PRO\14_Hexagon_series_work\returns_20261203\RES_HUMAN_1_C6_checkpoint_01.zip"
C5_PROV_DIR = r"<local>/Documents\TO_SEND\PRO\TELEGRAMS\RES_HUMAN_1_C5\RES_HUMAN_1_C5_in_002"
WORK = os.path.join(BASE, "monograph_work")
C6_CHAP_DIR = os.path.join(BASE, "c6_cp01_work", "chapters")

for sub in [
    "track_a/batches", "track_a/results",
    "track_b/batches", "track_b/results",
    "track_c/batches", "track_c/results",
    "track_d/blind_packets", "track_d/printed_proofs", "track_d/blind_derivations", "track_d/comparisons",
    "track_e/packets", "track_e/results",
]:
    os.makedirs(os.path.join(WORK, sub), exist_ok=True)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_str(s: str) -> str:
    return sha256_bytes(s.encode("utf-8"))


def read_tsv_zip(zf, rel):
    if rel not in zf.namelist():
        return []
    text = zf.read(rel).decode("utf-8", errors="replace")
    return list(csv.DictReader(text.splitlines(), delimiter="\t"))


def read_tsv_file(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(f, delimiter="\t"))


# Known statement environments in RES_HUMAN_1
STMT_ENVS = (
    "theorem", "lemma", "proposition", "corollary", "definition", "remark",
    "example", "notation", "convention", "claim", "conjecture", "construction",
    "fact", "observation", "setup", "hypothesis", "standing", "criterion",
    "algorithm", "question", "problem", "sublemma", "addendum", "scholium",
)
STMT_ENV_RE = re.compile(
    r"\\begin\{(" + "|".join(STMT_ENVS) + r")\*?\}(?:\[(.*?)\])?(.*?)\\end\{\1\*?\}",
    re.S,
)
PROOF_RE = re.compile(r"\\begin\{proof\}(?:\[[^\]]*\])?(.*?)\\end\{proof\}", re.S)
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
REF_RE = re.compile(r"\\(?:eq|page|auto|name|c|C)?ref\*?\{([^}]+)\}")


def extract_statement_and_proof(chapter_text: str, first_line: int, last_line: int, target_label: str):
    """Extract statement text (proof-free!) and immediately following proof text for target_label."""
    lines = chapter_text.splitlines(keepends=True)
    # Build line start offsets
    offsets = [0]
    for ln in lines:
        offsets.append(offsets[-1] + len(ln))
    # Find the environment containing \label{target_label}
    lbl_pat = f"\\label{{{target_label}}}"
    pos = chapter_text.find(lbl_pat)
    if pos == -1:
        # fallback to line range
        s = "".join(lines[max(0, first_line - 1): min(len(lines), last_line)])
        return "unknown", "", s, ""

    # Search all statement environments in the chapter for the one containing pos
    best_m = None
    for m in STMT_ENV_RE.finditer(chapter_text):
        if m.start() <= pos <= m.end():
            best_m = m
            break
    if best_m is None:
        s = "".join(lines[max(0, first_line - 1): min(len(lines), last_line)])
        # Strip any proof block from s if present
        pm = PROOF_RE.search(s)
        if pm:
            return "unknown", "", s[:pm.start()].strip(), pm.group(0).strip()
        return "unknown", "", s.strip(), ""

    env_type = best_m.group(1)
    title = (best_m.group(2) or "").strip()
    stmt_tex = best_m.group(0).strip()

    # Look immediately after best_m.end() for a \begin{proof}...\end{proof}
    # before the next statement environment or \section/\chapter
    tail = chapter_text[best_m.end():]
    next_boundary = len(tail)
    for pat in [STMT_ENV_RE, re.compile(r"\\(?:sub)*section\*?\{"), re.compile(r"\\chapter\*?\{")]:
        nm = pat.search(tail)
        if nm and nm.start() < next_boundary:
            next_boundary = nm.start()
    segment = tail[:next_boundary]
    proof_chunks = [pm.group(0).strip() for pm in PROOF_RE.finditer(segment)]
    proof_tex = "\n\n".join(proof_chunks)
    return env_type, title, stmt_tex, proof_tex


def extract_all_definitions(chapter_text: str, chapter_file: str):
    """Extract all definition/notation/convention/construction/setup environments in a chapter."""
    def_envs = ("definition", "notation", "convention", "construction", "setup", "standing")
    pat = re.compile(
        r"\\begin\{(" + "|".join(def_envs) + r")\*?\}(?:\[(.*?)\])?(.*?)\\end\{\1\*?\}",
        re.S,
    )
    out = []
    for m in pat.finditer(chapter_text):
        start_line = chapter_text[:m.start()].count("\n") + 1
        labels = LABEL_RE.findall(m.group(0))
        out.append({
            "chapter": chapter_file,
            "line": start_line,
            "env": m.group(1),
            "title": (m.group(2) or "").strip(),
            "labels": labels,
            "text": m.group(0).strip(),
        })
    return out


def strip_all_proofs(tex: str) -> str:
    """Remove all \\begin{proof}...\\end{proof} blocks completely."""
    return PROOF_RE.sub("", tex)


def main():
    with zipfile.ZipFile(ZIP_PATH) as zf:
        # 1. Determine exact v1 Part & Unit ordering directly from out_c6_cp01_dry/ORDER.tsv
        order_tsv = os.path.join(BASE, "out_c6_cp01_dry", "ORDER.tsv")
        order_rows = read_tsv_file(order_tsv)
        assert len(order_rows) == 218, f"Expected 218 ordered units in {order_tsv}, got {len(order_rows)}"

        chap_texts = {}
        chap_to_v1 = {}
        ordered_chapters = []
        seen_ch = set()
        for row in order_rows:
            src_f = row["orig_file"].strip()
            rel = f"SERIES_TOMES_REST/RES_HUMAN_1/chapters/{src_f}"
            if src_f not in chap_texts:
                chap_texts[src_f] = zf.read(rel).decode("utf-8", errors="replace")
            if src_f not in seen_ch:
                seen_ch.add(src_f)
                ordered_chapters.append(src_f)
                chap_to_v1[src_f] = {
                    "v1_chap_order": len(ordered_chapters),
                    "v1_first_unit_num": int(row["new_pos"]),
                    "part_num": int(row["part_num"]),
                    "part_title": row["part_title"].strip(),
                    "chapter_title": row["chapter_title"].strip(),
                    "unit_ids": [row["unit"].strip()],
                }
            else:
                chap_to_v1[src_f]["unit_ids"].append(row["unit"].strip())

        print(f"Ordered chapters: {len(ordered_chapters)} (v1 units: {len(order_rows)})")

        # 2. Load C6 active statements, retirements, hypotheses, independent derivations
        bindings = read_tsv_zip(zf, "SERIES_TOMES_REST/records/C6/PRINT_BINDINGS.tsv")
        retirements = read_tsv_zip(zf, "SERIES_TOMES_REST/records/C6/RETIREMENTS.tsv")
        hypotheses_c6 = read_tsv_zip(zf, "SERIES_TOMES_REST/records/C6/HYPOTHESES.tsv")
        indep_c5 = read_tsv_zip(zf, "SERIES_TOMES_REST/records/C5/INDEPENDENT.tsv")
        exp_by_lbl_c5 = read_tsv_zip(zf, "SERIES_TOMES_REST/records/C5/EXPOSITION_BY_LABEL.tsv")
        exp_nolink_c5 = read_tsv_zip(zf, "SERIES_TOMES_REST/records/C5/EXPOSITION_WITHOUT_LINK.tsv")
        taken_exp = read_tsv_zip(zf, "SERIES_TOMES_REST/RES_HUMAN_1/TAKEN_FROM_DROP_EXPOSITIONS.tsv")
        source_queue = read_tsv_zip(zf, "SERIES_TOMES_REST/records/C5/SOURCE_QUEUE.tsv")
        c6_prov_tsv = read_tsv_zip(zf, "SERIES_TOMES_REST/RES_HUMAN_1/PROVENANCE.tsv")

        c5_prov_by_lbl = read_tsv_file(os.path.join(C5_PROV_DIR, "C5_PROVENANCE_BY_LABEL.tsv"))
        master_prov = read_tsv_file(os.path.join(C5_PROV_DIR, "MASTER_HUMAN_PROVENANCE.tsv"))

        retire_map = {}
        for r in retirements:
            old_l = r.get("retired", "").strip()
            new_l = r.get("current", "").strip()
            if old_l and new_l:
                retire_map[old_l] = new_l

        def map_label(lbl):
            lbl = (lbl or "").strip()
            seen = set()
            while lbl in retire_map and lbl not in seen:
                seen.add(lbl)
                lbl = retire_map[lbl]
            return lbl

        h53_map = {r["label"].strip(): r for r in hypotheses_c6 if r.get("label")}
        active_labels = {r["label"].strip() for r in bindings}
        print(f"Active C6 statements: {len(active_labels)}, Retirements: {len(retire_map)}, H-statements: {len(h53_map)}")

        # 3. Extract every active statement + proof + definitions across all 216 chapters
        statements = {}
        all_defs = []
        for fn in ordered_chapters:
            all_defs.extend(extract_all_definitions(chap_texts[fn], fn))

        for r in bindings:
            lbl = r["label"].strip()
            src_fn = os.path.basename(r["source"].strip())
            first_ln = int(r["first"])
            last_ln = int(r["last"])
            env_type, title, stmt_tex, proof_tex = extract_statement_and_proof(
                chap_texts[src_fn], first_ln, last_ln, lbl
            )
            refs_stmt = sorted(set(REF_RE.findall(stmt_tex)) - {lbl})
            refs_proof = sorted(set(REF_RE.findall(proof_tex)) - {lbl})
            refs_all = sorted(set(refs_stmt) | set(refs_proof))
            cites_H = [x for x in refs_all if x in h53_map]
            v1i = chap_to_v1.get(src_fn, {})
            statements[lbl] = {
                "label": lbl,
                "c6_number": r["number"].strip(),
                "c6_public_page": r["public"].strip(),
                "c6_reader_page": r["reader"].strip(),
                "chapter": src_fn,
                "v1_chap_order": v1i.get("v1_chap_order", 999),
                "part_num": v1i.get("part_num", 0),
                "part_title": v1i.get("part_title", ""),
                "first_line": first_ln,
                "last_line": last_ln,
                "sha256": r["sha256"].strip(),
                "env_type": env_type,
                "title": title,
                "statement_tex": stmt_tex,
                "proof_tex": proof_tex,
                "refs_in_stmt": refs_stmt,
                "refs_in_proof": refs_proof,
                "refs_all": refs_all,
                "is_H": lbl in h53_map,
                "cites_H": cites_H,
            }

        # Sort active statements in v1 reading order (v1_chap_order, first_line)
        ordered_stmts = sorted(
            statements.values(),
            key=lambda s: (s["v1_chap_order"], s["first_line"], s["label"]),
        )
        with open(os.path.join(WORK, "statements_2033.json"), "w", encoding="utf-8") as f:
            json.dump(ordered_stmts, f, indent=1, ensure_ascii=False)
        with open(os.path.join(WORK, "definitions_all.json"), "w", encoding="utf-8") as f:
            json.dump(all_defs, f, indent=1, ensure_ascii=False)
        print(f"Saved statements_2033.json ({len(ordered_stmts)}) and definitions_all.json ({len(all_defs)})")

        # 4. Merge all 4 provenance lead sources onto active C6 labels
        # Match ANY token directly against (active_labels | set(retire_map.keys())) — catches NO_COLON labels like PFF-*, ffb:*, bridge:*, etc.!
        known_labels = active_labels | set(retire_map.keys())
        TOKEN_RE = re.compile(r"[A-Za-z0-9_.:-]+")

        def extract_active_labels_from_text(txt: str):
            found = set()
            for tok in TOKEN_RE.findall(txt or ""):
                tok_c = tok.strip(".,;:")
                if tok_c in known_labels:
                    ml = map_label(tok_c)
                    if ml in active_labels:
                        found.add(ml)
            return found

        leads_by_label = defaultdict(list)

        for r in c5_prov_by_lbl:
            for ml in extract_active_labels_from_text(r.get("printed_label", "")):
                leads_by_label[ml].append({
                    "origin": "C5_PROVENANCE_BY_LABEL",
                    "role": r.get("provenance_role", ""),
                    "names": r.get("names", ""),
                    "sources": r.get("sources", ""),
                    "locators": r.get("locators", ""),
                    "url": r.get("where_read_url", ""),
                    "note": r.get("hypothesis_or_convention_difference", ""),
                    "track": r.get("audit_track", ""),
                })

        for r in master_prov:
            txt = r.get("statement_or_row", "") + " " + r.get("book_or_locator", "")
            for ml in extract_active_labels_from_text(txt):
                leads_by_label[ml].append({
                    "origin": "MASTER_HUMAN_PROVENANCE",
                    "role": r.get("role", ""),
                    "names": r.get("names", ""),
                    "sources": r.get("sources", ""),
                    "locators": r.get("locators", ""),
                    "url": r.get("open_access_url", ""),
                    "note": r.get("relation_and_nearest_work_note", ""),
                    "track": r.get("track", ""),
                })

        for r in source_queue:
            for ml in extract_active_labels_from_text(r.get("label_or_topic", "")):
                leads_by_label[ml].append({
                    "origin": "SOURCE_QUEUE",
                    "id": r.get("id", ""),
                    "role": r.get("proposed_role", ""),
                    "names": r.get("authors_to_check", ""),
                    "locators": r.get("locators_to_check", ""),
                    "warning": r.get("warning", ""),
                    "comparison": r.get("comparison", ""),
                })

        for r in c6_prov_tsv:
            for ml in extract_active_labels_from_text(r.get("statement", "")):
                leads_by_label[ml].append({
                    "origin": "RES_HUMAN_1_PROVENANCE",
                    "role": r.get("role", ""),
                    "names": r.get("names", ""),
                    "sources": r.get("sources", ""),
                    "locators": r.get("locators", ""),
                    "note": r.get("new_and_whose", ""),
                    "read": r.get("read", ""),
                })

        # Also extract chapter prose/notation/setup blocks (non-proof, non-thm/lem/prop/cor text) for in_022 §1
        def extract_chapter_prose_defs(ch_txt: str):
            # Remove proofs and main theorem/lemma/prop/cor environments; keep section titles, definitions, prose intros
            t = strip_all_proofs(ch_txt)
            t = re.sub(
                r"\\begin\{(theorem|lemma|proposition|corollary)\*?\}(?:\[[^\]]*\])?.*?\\end\{\1\*?\}",
                "",
                t,
                flags=re.S,
            )
            t = re.sub(r"\\begin\{thebibliography\}.*?\\end\{thebibliography\}", "", t, flags=re.S)
            t = re.sub(r"\n{3,}", "\n\n", t).strip()
            return t[:4500]

        n_with_lead = sum(1 for s in ordered_stmts if s["label"] in leads_by_label)
        n_no_lead = len(ordered_stmts) - n_with_lead
        print(f"Track A coverage: {n_with_lead} active with >=1 lead, {n_no_lead} active with NO lead")

        # 5. Build Track A: 24 chapter-grouped batches (keeping each chapter intact)
        stmts_by_ch = defaultdict(list)
        for s in ordered_stmts:
            stmts_by_ch[s["chapter"]].append(s)
        defs_by_ch = defaultdict(list)
        for d in all_defs:
            defs_by_ch[d["chapter"]].append(d)

        def partition_chapters_by_weight(ch_list, weight_fn, n_batches):
            total_w = sum(weight_fn(c) for c in ch_list)
            target = total_w / n_batches
            batches = []
            cur = []
            cur_w = 0
            for c in ch_list:
                w = weight_fn(c)
                if cur and len(batches) < n_batches - 1 and cur_w + w * 0.5 > target:
                    batches.append(cur)
                    cur = [c]
                    cur_w = w
                else:
                    cur.append(c)
                    cur_w += w
            if cur:
                batches.append(cur)
            return batches

        a_batches = partition_chapters_by_weight(
            ordered_chapters, lambda c: max(1, len(stmts_by_ch[c])), 24
        )
        a_index = []
        for idx, chs in enumerate(a_batches, 1):
            bid = f"A_{idx:02d}"
            batch_stmts = []
            batch_defs = []
            for c in chs:
                for s in stmts_by_ch[c]:
                    # Include compact proof summary (first 1500 chars) + full statement so workers see proof strategy!
                    batch_stmts.append({
                        "label": s["label"],
                        "c6_number": s["c6_number"],
                        "chapter": s["chapter"],
                        "part_num": s["part_num"],
                        "part_title": s["part_title"],
                        "env_type": s["env_type"],
                        "title": s["title"],
                        "statement_tex": s["statement_tex"],
                        "proof_preview": s["proof_tex"][:2200],
                        "existing_leads": leads_by_label.get(s["label"], []),
                    })
                batch_defs.extend(defs_by_ch[c])
            bobj = {
                "batch_id": bid,
                "chapters": chs,
                "n_statements": len(batch_stmts),
                "n_with_leads": sum(1 for x in batch_stmts if x["existing_leads"]),
                "n_definitions": len(batch_defs),
                "chapter_prose_defs": {c: extract_chapter_prose_defs(chap_texts[c]) for c in chs},
                "statements": batch_stmts,
                "definitions": batch_defs,
            }
            bpath = os.path.join(WORK, "track_a", "batches", f"{bid}.json")
            with open(bpath, "w", encoding="utf-8") as f:
                json.dump(bobj, f, indent=1, ensure_ascii=False)
            a_index.append({
                "batch_id": bid, "n_chapters": len(chs),
                "n_statements": len(batch_stmts), "n_with_leads": bobj["n_with_leads"],
                "n_definitions": len(batch_defs),
                "first_ch": chs[0], "last_ch": chs[-1],
            })
        with open(os.path.join(WORK, "track_a", "index.json"), "w", encoding="utf-8") as f:
            json.dump(a_index, f, indent=2)
        print(f"Track A: built {len(a_batches)} batches")

        # 6. Build Track B: 12 chapter-grouped batches (all 2,033 statements vs 9 expositions)
        exp_c5_map = {}
        for r in exp_by_lbl_c5:
            ml = map_label(r.get("label", ""))
            if ml in active_labels:
                exp_c5_map[ml] = r
        taken_by_lbl = defaultdict(list)
        for r in taken_exp:
            row_txt = " ".join(str(v) for v in r.values())
            for ml in extract_active_labels_from_text(row_txt):
                taken_by_lbl[ml].append(r)

        n_b_unlinked = sum(
            1 for s in ordered_stmts
            if (exp_c5_map.get(s["label"], {}).get("state", "") == "no direct link in source ledger")
            or (s["label"] not in exp_c5_map)
        )
        print(f"Track B: {len(ordered_stmts) - n_b_unlinked} C5-linked, {n_b_unlinked} unlinked active statements")

        b_batches = partition_chapters_by_weight(
            ordered_chapters, lambda c: max(1, len(stmts_by_ch[c])), 12
        )
        b_index = []
        for idx, chs in enumerate(b_batches, 1):
            bid = f"B_{idx:02d}"
            bstmts = []
            for c in chs:
                for s in stmts_by_ch[c]:
                    c5r = exp_c5_map.get(s["label"], {})
                    c5_exps = {
                        k: c5r.get(k, "")
                        for k in [
                            "F-finite", "foliations", "large-characteristic",
                            "local-uniformization", "mixed-characteristic",
                            "overview", "quasi-excellent", "semistable-reduction", "varieties",
                        ]
                        if c5r.get(k, "")
                    }
                    bstmts.append({
                        "label": s["label"],
                        "c6_number": s["c6_number"],
                        "chapter": s["chapter"],
                        "part_num": s["part_num"],
                        "part_title": s["part_title"],
                        "env_type": s["env_type"],
                        "title": s["title"],
                        "statement_preview": s["statement_tex"][:1200],
                        "c5_state": c5r.get("state", "unlisted"),
                        "c5_links": c5_exps,
                        "taken_from_drop_count": len(taken_by_lbl.get(s["label"], [])),
                    })
            bobj = {
                "batch_id": bid,
                "chapters": chs,
                "n_statements": len(bstmts),
                "statements": bstmts,
            }
            with open(os.path.join(WORK, "track_b", "batches", f"{bid}.json"), "w", encoding="utf-8") as f:
                json.dump(bobj, f, indent=1, ensure_ascii=False)
            b_index.append({
                "batch_id": bid, "n_chapters": len(chs), "n_statements": len(bstmts),
                "first_ch": chs[0], "last_ch": chs[-1],
            })
        with open(os.path.join(WORK, "track_b", "index.json"), "w", encoding="utf-8") as f:
            json.dump(b_index, f, indent=2)
        print(f"Track B: built {len(b_batches)} batches")

        # 7. Build Track C: 24 complete-referee batches covering ALL 216 chapters (weighted by chapter byte size)
        c_batches = partition_chapters_by_weight(
            ordered_chapters, lambda c: max(2000, len(chap_texts[c])), 24
        )
        c_index = []
        for idx, chs in enumerate(c_batches, 1):
            bid = f"C_{idx:02d}"
            # Collect all external labels cited by chapters in this batch so the referee can check hypotheses!
            batch_labels = set()
            cited_ext = set()
            h_calls = []
            for c in chs:
                for s in stmts_by_ch[c]:
                    batch_labels.add(s["label"])
                    for rlbl in s["refs_all"]:
                        cited_ext.add(rlbl)
                        if rlbl in h53_map:
                            h_calls.append({
                                "caller": s["label"],
                                "caller_ch": c,
                                "caller_num": s["c6_number"],
                                "cited_H": rlbl,
                                "H_hypotheses": h53_map[rlbl].get("hypotheses", ""),
                            })
            cited_ext -= batch_labels
            ext_defs = {}
            for rlbl in sorted(cited_ext):
                if rlbl in statements:
                    st = statements[rlbl]
                    ext_defs[rlbl] = {
                        "c6_number": st["c6_number"],
                        "chapter": st["chapter"],
                        "is_H": st["is_H"],
                        "statement_tex": st["statement_tex"][:1800],
                    }
            cobj = {
                "batch_id": bid,
                "chapters": [
                    {
                        "chapter": c,
                        "path": os.path.join(C6_CHAP_DIR, c),
                        "bytes": len(chap_texts[c]),
                        "n_statements": len(stmts_by_ch[c]),
                        "labels": [s["label"] for s in stmts_by_ch[c]],
                    }
                    for c in chs
                ],
                "total_bytes": sum(len(chap_texts[c]) for c in chs),
                "total_statements": sum(len(stmts_by_ch[c]) for c in chs),
                "h_call_sites": h_calls,
                "cited_external_statements": ext_defs,
            }
            with open(os.path.join(WORK, "track_c", "batches", f"{bid}.json"), "w", encoding="utf-8") as f:
                json.dump(cobj, f, indent=1, ensure_ascii=False)
            c_index.append({
                "batch_id": bid, "n_chapters": len(chs),
                "total_statements": cobj["total_statements"],
                "total_bytes": cobj["total_bytes"],
                "n_h_calls": len(h_calls),
                "first_ch": chs[0], "last_ch": chs[-1],
            })
        with open(os.path.join(WORK, "track_c", "index.json"), "w", encoding="utf-8") as f:
            json.dump(c_index, f, indent=2)
        print(f"Track C: built {len(c_batches)} batches")

        # 8. Build Track D: Blind Independent Derivations for ALL Guide main theorems + ALL 75 Black-Box rows
        already_indep = {map_label(r["label"]) for r in indep_c5 if r.get("label")}
        already_indep.add("cor:c5-log-ordinary")  # C6-0227

        # Guide main theorems (28) from v1_sections.py
        guide_main = [
            "thm:same-fibre-deck-full", "thm:c3-normal-form-perfect", "thm:c3-pff",
            "cor:c3-pf", "thm:c3-ordinary-axes", "cor:c3-all-ground-stabilization",
            "thm:c3-ffb-full", "thm:c5-hf-field", "thm:c5-hf-global",
            "thm:c3-window-join", "thm:c3-local-chart", "thm:c3-canonical-chain",
            "thm:c3-rule-tower", "cor:c3-rule-equivariant", "cor:c3-radicial",
            "thm:c5-int-rule", "thm:c3-d10-all", "cor:c5-ss-trait",
            "thm:c3-d17-good", "cor:c5-ep-basis", "thm:c5-fol-place",
            "thm:c5-fol-resolution", "cor:c5-lclf", "prop:c5-reduction-integral",
            "cor:c5-log-ordinary", "thm:c5-opt-all", "cor:c5-glue-end", "cor:c5-lc-end",
        ]
        target_reasons = defaultdict(list)
        for lbl in guide_main:
            ml = map_label(lbl)
            if ml in active_labels:
                target_reasons[ml].append("GUIDE_MAIN")
        for row in black_box_map.BLACK_BOX_ROWS:
            rid = row["row_id"]
            # Pick the primary (last/culminating, or first if only 1) statement of each black-box row,
            # PLUS if any row has multiple top-level theorems include all main labels?
            # Wait: check how many unique labels across primary vs all labels in BLACK_BOX_ROWS!
            lbls = [map_label(x) for x in row["labels"] if map_label(x) in active_labels]
            if lbls:
                # Use the culminating statement (last label in the row) as primary;
                # let's check both counts!
                primary = lbls[-1]
                target_reasons[primary].append(f"BB:{rid}")

        # Let's also check total unique labels across ALL labels in BLACK_BOX_ROWS
        all_bb_lbls = {map_label(x) for row in black_box_map.BLACK_BOX_ROWS for x in row["labels"] if map_label(x) in active_labels}
        new_targets = [lbl for lbl in target_reasons if lbl not in already_indep]
        # Order new targets in v1 reading order
        new_targets.sort(key=lambda l: (statements[l]["v1_chap_order"], statements[l]["first_line"]))
        print(f"Track D: already_indep={len(already_indep)}, union(Guide + primary BB)={len(target_reasons)}, NEW blind targets={len(new_targets)} (all BB labels union={len(all_bb_lbls)})")

        d_manifest = []
        for idx, lbl in enumerate(new_targets, 1):
            st = statements[lbl]
            slug = re.sub(r"[^a-zA-Z0-9]+", "_", lbl).strip("_")
            tid = f"D_{idx:02d}"
            ch_fn = st["chapter"]
            ch_txt = chap_texts[ch_fn]

            # Build 100%-BLIND packet:
            # (a) All definitions/notation/standing setups from the same chapter BEFORE target statement (proofs stripped!)
            ch_lines = ch_txt.splitlines(keepends=True)
            prefix_txt = "".join(ch_lines[: max(0, st["first_line"] - 1)])
            # Strip ALL proofs from prefix_txt so zero proof of anything in the chapter leaks!
            prefix_no_proof = strip_all_proofs(prefix_txt)
            # Keep only definitions/statements/section headers from prefix (cap at 18,000 chars, prioritizing last 18,000 chars right before target)
            if len(prefix_no_proof) > 18000:
                prefix_no_proof = "% [Earlier chapter context truncated; keeping final 18,000 chars before target]\n" + prefix_no_proof[-18000:]

            # (b) Exact statements (NO proofs!) of all labels referenced in the target statement OR its chapter's preceding results
            # Note: Do NOT peek at st["refs_in_proof"] so we do NOT leak which lemmas the printed proof used!
            # Instead include:
            #   - All labels referenced directly in the TARGET STATEMENT itself, AND
            #   - All earlier statements in the SAME chapter (already in prefix_no_proof!), AND
            #   - Any earlier statements in the SAME v1 Part whose titles/labels are standing inputs (NO proof hints!).
            stmt_refs = [x for x in st["refs_in_stmt"] if x in statements]
            cited_in_stmt_blocks = []
            for rl in stmt_refs:
                rs = statements[rl]
                cited_in_stmt_blocks.append(
                    f"% Statement cited in target statement: {rl} (C6 {rs['c6_number']}, {rs['chapter']})\n"
                    + strip_all_proofs(rs["statement_tex"])
                )

            packet_tex = (
                f"% BLIND INDEPENDENT DERIVATION PACKET {tid}\n"
                f"% Target label: {lbl} (C6 {st['c6_number']}, chapter {ch_fn}, Part {st['part_num']}: {st['part_title']})\n"
                f"% Reasons: {', '.join(target_reasons[lbl])}\n"
                f"% STRICT BLIND PROTOCOL: This packet contains ZERO proofs. Do NOT open chapters/, TOME.tex, or any proof file.\n\n"
                f"% === 1. STATEMENTS CITED DIRECTLY IN THE TARGET STATEMENT ===\n"
                + ("\n\n".join(cited_in_stmt_blocks) if cited_in_stmt_blocks else "% (None outside chapter prefix)")
                + "\n\n% === 2. SAME-CHAPTER PRECEDING DEFINITIONS & STATEMENTS (ALL PROOFS STRIPPED) ===\n"
                + prefix_no_proof
                + "\n\n% === 3. TARGET STATEMENT TO PROVE INDEPENDENTLY ===\n"
                + strip_all_proofs(st["statement_tex"])
                + "\n"
            )
            # Hard blind assertion!
            assert r"\begin{proof}" not in packet_tex, f"PROOF LEAK IN BLIND PACKET {tid} ({lbl})!"
            assert r"\end{proof}" not in packet_tex, f"PROOF END LEAK IN BLIND PACKET {tid} ({lbl})!"

            bp_path = os.path.join(WORK, "track_d", "blind_packets", f"{tid}_{slug}.tex")
            with open(bp_path, "w", encoding="utf-8") as f:
                f.write(packet_tex)

            pp_path = os.path.join(WORK, "track_d", "printed_proofs", f"{tid}_{slug}.tex")
            with open(pp_path, "w", encoding="utf-8") as f:
                f.write(
                    f"% PRINTED PROOF FOR STAGE-2 COMPARISON ONLY ({tid}: {lbl}, C6 {st['c6_number']}, {ch_fn})\n"
                    + st["statement_tex"] + "\n\n" + st["proof_tex"] + "\n"
                )

            d_manifest.append({
                "task_id": tid,
                "label": lbl,
                "c6_number": st["c6_number"],
                "chapter": ch_fn,
                "part_num": st["part_num"],
                "reasons": target_reasons[lbl],
                "blind_packet_path": bp_path,
                "blind_packet_sha256": sha256_str(packet_tex),
                "printed_proof_path": pp_path,
                "printed_stmt_sha256": st["sha256"],
            })
        with open(os.path.join(WORK, "track_d", "manifest.json"), "w", encoding="utf-8") as f:
            json.dump(d_manifest, f, indent=2)
        print(f"Track D: built {len(d_manifest)} verified-blind packets (0 proof leaks)")

        # 9. Build Track E: E_00 (3 LC gates) + E_01..E_06 (all 53 H-statements + every call site!)
        # Build full call-site map across all 216 chapters
        call_sites_by_label = defaultdict(list)
        for fn in ordered_chapters:
            txt = chap_texts[fn]
            lines = txt.splitlines()
            for i, ln in enumerate(lines, 1):
                for rlbl in REF_RE.findall(ln):
                    if rlbl in h53_map:
                        lo = max(0, i - 5)
                        hi = min(len(lines), i + 5)
                        call_sites_by_label[rlbl].append({
                            "chapter": fn,
                            "line": i,
                            "snippet": "\n".join(lines[lo:hi]),
                        })

        # E_00: Large-Characteristic 3 gates (old 50.17, 50.41, 50.34 + cor:c5-log-ordinary)
        e0_labels = [
            "prop:c4-lc-weight",
            "lem:c4-lc-zero-reduction",
            "prop:c4-lc-selected",
            "cor:c5-log-ordinary",
            "prop:c5-reduction-integral",
            "lem:c5-reduction-zero-limit",
            "cor:c5-lc-end",
        ]
        e0_obj = {
            "packet_id": "E_00",
            "title": "Large-Characteristic Gates (old C4 50.17, 50.41, 50.34) + C6 cp01 Discharge Audit",
            "statements": [statements[l] for l in e0_labels if l in statements],
            "c6_review_files": [
                os.path.join(BASE, "c6_cp01_work", f)
                for f in [
                    "SERIES_TOMES_REST__records__C6__origin__REVIEW.md",
                    "SERIES_TOMES_REST__records__C6__origin__nonwriter_review.md",
                    "SERIES_TOMES_REST__records__C6__gauge__check.md",
                    "SERIES_TOMES_REST__records__C6__gauge__review.md",
                    "SERIES_TOMES_REST__records__C6__constancy__CHECK.md",
                    "SERIES_TOMES_REST__records__C6__constancy__review.md",
                    "SERIES_TOMES_REST__records__C6__localcheck__comparison.md",
                ]
            ],
            "large_char_pdf_json": os.path.join(BASE, "exp_pdf_cache", "res-large-char-2026-12-08.json"),
        }
        with open(os.path.join(WORK, "track_e", "packets", "E_00.json"), "w", encoding="utf-8") as f:
            json.dump(e0_obj, f, indent=1, ensure_ascii=False)

        # E_01..E_06: 53 H-statements in v1 order, ~9 per packet
        h53_ordered = sorted(
            [lbl for lbl in h53_map if lbl in statements],
            key=lambda l: (statements[l]["v1_chap_order"], statements[l]["first_line"]),
        )
        e_index = [{"packet_id": "E_00", "kind": "lc_gates", "n_items": len(e0_labels)}]
        chunk_size = 9
        for idx in range(0, len(h53_ordered), chunk_size):
            pnum = idx // chunk_size + 1
            pid = f"E_{pnum:02d}"
            chunk = h53_ordered[idx: idx + chunk_size]
            items = []
            for lbl in chunk:
                st = statements[lbl]
                items.append({
                    "label": lbl,
                    "c6_number": st["c6_number"],
                    "chapter": st["chapter"],
                    "part_num": st["part_num"],
                    "title": st["title"],
                    "c6_hypotheses_record": h53_map[lbl],
                    "statement_tex": st["statement_tex"],
                    "proof_tex": st["proof_tex"],
                    "all_call_sites": call_sites_by_label.get(lbl, []),
                })
            with open(os.path.join(WORK, "track_e", "packets", f"{pid}.json"), "w", encoding="utf-8") as f:
                json.dump({"packet_id": pid, "items": items}, f, indent=1, ensure_ascii=False)
            e_index.append({
                "packet_id": pid, "kind": "H53", "n_items": len(items),
                "labels": chunk,
                "total_call_sites": sum(len(x["all_call_sites"]) for x in items),
            })
        with open(os.path.join(WORK, "track_e", "index.json"), "w", encoding="utf-8") as f:
            json.dump(e_index, f, indent=2)
        print(f"Track E: built E_00 + {len(e_index)-1} H53 packets covering {len(h53_ordered)} H-statements")


if __name__ == "__main__":
    main()
