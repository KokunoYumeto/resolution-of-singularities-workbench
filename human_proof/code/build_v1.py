# -*- coding: utf-8 -*-
"""
build_v1.py — Reproducible Hexagon v1 builder for RES_HUMAN_1 C5 checkpoints.

Usage:
    python -I -B build_v1.py <checkpoint.zip> <out_dir> [--no-compile]

Invariants:
  1. Leaves <checkpoint.zip> untouched.
  2. Copies every C5 chapter byte-for-byte unchanged; splits only at exact
     \\section boundaries (concatenation equals original bytes identically,
     verified by SHA-256 and logged in MANIFEST.tsv).
  3. Orders chapters bottom-up (fields_* -> prior_* -> earlier_* -> 01..50)
     then topologically by proof dependencies, keeping ties in C5's order.
  4. Emits ORDER.tsv, FORWARD_REFS.tsv, MANIFEST.tsv, modular Hexagon source
     files (< 4 MiB each), multi-pass and one-pass builds, PDF compression
     benchmarks, pypdf Page-1 link checks, and preview PNGs.
"""

import argparse
import bisect
import csv
import hashlib
import heapq
import io
import os
import re
import shutil
import subprocess
import sys
import time
import zipfile
from collections import defaultdict

# Ensure local sibling module v1_sections can be imported even under python -I
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import v1_sections
import black_box_map
try:
    import chapter_exposition_map
except ImportError:
    chapter_exposition_map = None
_MONOWORK_DIR = os.path.join(SCRIPT_DIR, "monograph_work")
if _MONOWORK_DIR not in sys.path:
    sys.path.insert(0, _MONOWORK_DIR)
try:
    import provenance_injector
except ImportError:
    provenance_injector = None

# Content-anchored \section splits (robust across C5 cp06..cp08 and C6 cp01+)
# For each entry, if the split anchor is absent or is already the opening section
# of the chapter (as in C6 cp01 where 50_gaussring and 48_forward were already split upstream),
# the chapter is kept whole without error.
SECTION_SPLITS = {
    "39_scheme.tex": [
        (
            r"\\section\{Keeping the prescribed smooth open on a curve\}",
            "39_scheme__p2_curve.tex",
            "Smooth opens on curves in semistable reduction",
        ),
    ],
    "50_gaussring.tex": [
        (
            r"\\section\{The minimum degree of a projection\}",
            "50_gaussring__p2_weighted.tex",
            "Projections and weighted centres",
        ),
    ],
    "23_colours.tex": [
        (
            r"\\section\{Lifting vector fields through resolution\}",
            "23_colours__p2_foliations.tex",
            "Foliations and lifting vector fields",
        ),
    ],
    "48_forward.tex": [
        (
            r"\\section\{The field input to the mixed problem\}",
            "48_forward__p2_hf.tex",
            "The field input and global applications",
        ),
    ],
}

# Chapter-level untangling relocations for C6 cp01 (and fallback units for C5 cp08).
# Each dominated single-consumer cluster is placed immediately before its sole consuming
# chapter (preserving internal topological order), verified dynamically to keep
# forward proof edges <= pre_reloc_fwd (0/345 on C6 cp01!).
UNTANGLE_RELOCATIONS = [
    (
        "earlier_09_pff_perfect_finite_pairs.tex",
        [
            "prior_086.tex",
            "prior_119.tex",
            "prior_121.tex",
            "prior_122.tex",
            "prior_132.tex",
            "earlier_05_pff_fibre_lattice.tex",
            "earlier_06_pff_fibre_witness.tex",
            "earlier_07_pff_fibre_assembly.tex",
        ],
    ),
    (
        "29_additive.tex",
        ["prior_076.tex", "prior_082.tex", "prior_084.tex", "prior_094.tex"],
    ),
    (
        "41_gauss.tex",
        ["prior_098.tex", "prior_077.tex", "prior_081.tex", "prior_088.tex", "prior_114.tex"],
    ),
    (
        "03_transport.tex",
        ["fields_11.tex", "prior_061.tex", "fields_09.tex", "fields_10.tex"],
    ),
    (
        "13_sections.tex",
        [
            "prior_083.tex",
            "prior_025.tex",
            "prior_062.tex",
            "earlier_26_ff_closure_factorization.tex",
            "earlier_27_ff_chart_steps.tex",
        ],
    ),
    (
        "48_forward__p2_hf.tex",
        ["prior_083.tex", "earlier_27_ff_chart_steps.tex"],
    ),
    (
        "07_charts.tex",
        ["prior_090.tex", "prior_154.tex"],
    ),
    (
        "prior_150.tex",
        ["prior_054.tex", "prior_047.tex", "prior_144.tex"],
    ),
    (
        "fields_06.tex",
        ["fields_03.tex", "fields_04.tex"],
    ),
    (
        "prior_038.tex",
        ["prior_037.tex", "prior_036.tex"],
    ),
    ("earlier_35_relations.tex", ["prior_075.tex"]),
    ("48_forward__p1.tex", ["prior_062.tex"]),
    ("earlier_16_pff_concrete_flat.tex", ["prior_093.tex"]),
    ("earlier_23_sc_extension_joins.tex", ["prior_069.tex", "prior_102.tex"]),
    ("08_families.tex", ["earlier_18_pff_main_descent.tex"]),
    ("06_terminal.tex", ["earlier_17_pff_terminal_gauss.tex"]),
    ("prior_127.tex", ["prior_123.tex"]),
    ("33_wild.tex", ["28_models.tex"]),
    ("47_all.tex", ["34_tilt.tex"]),
    (
        "26_log.tex",
        ["21_jets.tex", "22_canonical.tex", "23_colours__p1.tex", "24_windows.tex", "25_lifts.tex"],
    ),
]

# Clean thematic Part assignments (12 Parts on C6 cp01; fallback anchor names for C5 cp08)
PART_ANCHORS_C6 = [
    ("fields_01.tex", "Valued fields, substitution rings, and ground frames"),
    ("prior_048.tex", "Henselian geometry and moving the ground field"),
    ("prior_115.tex", "Polynomial separation, Taylor towers, and finite word systems"),
    ("prior_100.tex", "Descent through finite charts and prescribed grounds"),
    ("earlier_23_sc_extension_joins.tex", "Polynomial families, stable charts, and birational models"),
    ("01_tangent.tex", "Deck actions, terminal frames, and translation in positive corank"),
    ("09_adic.tex", "Mixed-characteristic windows, frame quotients, and foliations"),
    ("27_semistable.tex", "Valued-ground flows and slicing"),
    ("13_sections.tex", "Forward stability, polydisc sections, and mixed-characteristic towers"),
    ("31_terminal.tex", "Semistable reduction: wild towers, Kummer models, frames, and curves"),
    ("26_log.tex", "Functorial principalization, resolution over the integers, and finite forms"),
    ("50_gaussring.tex", "Projections and weighted centres in large characteristic"),
]

PART_ANCHORS_C5 = [
    ("fields_01.tex", "Valued fields, substitution rings, and ground frames"),
    ("prior_048.tex", "Henselian geometry and moving the ground field"),
    ("prior_115.tex", "Polynomial separation, Taylor towers, and finite word systems"),
    ("prior_100.tex", "Descent through finite charts and prescribed grounds"),
    ("earlier_01_pff_fibre_valued.tex", "Polynomial families, stable charts, and birational models"),
    ("01_tangent.tex", "Deck actions, terminal frames, and translation in positive corank"),
    ("09_adic.tex", "Mixed-characteristic charts, canonical centres, and foliations"),
    ("27_semistable.tex", "Valued-ground models, Gauss rings, and finite descent"),
    ("48_forward__p1.tex", "Forward stability, mixed-characteristic towers, and global applications"),
    ("42_frames.tex", "Semistable reduction: frames, sectors, and curves"),
    ("23_colours__p1.tex", "Functorial principalization, resolution over the integers, and finite forms"),
    ("50_gaussring__p2_weighted.tex", "Projections and weighted centres in large characteristic"),
]

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV"]


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def split_chapter_bytes(fname: str, raw_bytes: bytes):
    """Split chapter strictly at \\section boundaries; verify byte-for-byte identity.
    If a split anchor is absent or is already the very first \\section of the file
    (e.g. C6 cp01 where 50_gaussring and 48_forward were already split upstream),
    keep the chapter intact.
    """
    if fname not in SECTION_SPLITS:
        return [(fname, raw_bytes, None)]
    txt = raw_bytes.decode("utf-8")
    specs = SECTION_SPLITS[fname]
    active_specs = []
    for pat, out_name, synth_ch_title in specs:
        m = re.search(r"(?m)^[ \t]*" + pat, txt)
        if not m:
            continue
        # Only split if there is already a prior \section before the split anchor
        if not re.search(r"(?m)^[ \t]*\\section\b", txt[:m.start()]):
            continue
        active_specs.append((pat, out_name, synth_ch_title))
    if not active_specs:
        return [(fname, raw_bytes, None)]
    pieces = []
    cur_pos = 0
    stem = fname[:-4]
    part_idx = 1
    prev_title = None
    prev_name = None
    for pat, out_name, synth_ch_title in active_specs:
        m = re.search(r"(?m)^[ \t]*" + pat, txt[cur_pos:])
        if not m:
            raise RuntimeError(f"Split anchor {pat} not found in {fname}")
        split_at = cur_pos + m.start()
        p_name = f"{stem}__p{part_idx}.tex" if part_idx == 1 else prev_name
        pieces.append((p_name, txt[cur_pos:split_at].encode("utf-8"), prev_title))
        cur_pos = split_at
        prev_name = out_name
        prev_title = synth_ch_title
        part_idx += 1
    pieces.append((prev_name, txt[cur_pos:].encode("utf-8"), prev_title))
    assert b"".join(p[1] for p in pieces) == raw_bytes, f"Byte conservation failed for {fname}"
    return pieces


def layer_rank(orig_fname: str) -> int:
    if orig_fname.startswith("fields_"):
        return 0
    if orig_fname.startswith("prior_"):
        return 1
    if orig_fname.startswith("earlier_"):
        return 2
    return 3


def compute_order_and_forward_refs(z, prov_bundle=None, inserts_out_tsv=None):
    """Extract all chapters, optionally apply reversible build-layer provenance inserts,
    perform section splits, compute topological order & forward refs."""
    tome_tex = z.read("SERIES_TOMES_REST/RES_HUMAN_1/TOME.tex").decode("utf-8")
    chap_order = [os.path.basename(m) for m in re.findall(r"\\input\{(chapters/[^}]+\.tex)\}", tome_tex)]

    stmt_by_ch = defaultdict(list)
    pmeth_by_ch = defaultdict(list)
    cstrat_by_ch = defaultdict(list)
    if prov_bundle:
        for r in prov_bundle.get("prov_rows", []):
            ch = os.path.basename((r.get("chapter") or "").strip())
            if ch and (r.get("credit_line_tex") or "").strip():
                stmt_by_ch[ch].append(r)
            if ch and (r.get("proof_method_line_tex") or "").strip():
                pmeth_by_ch[ch].append(r)
        for m in prov_bundle.get("method_rows", []):
            ch = os.path.basename((m.get("chapter") or "").strip())
            if not ch:
                continue
            scope = (m.get("target_scope") or "proof").strip()
            if scope == "chapter":
                cstrat_by_ch[ch].append(m)
            elif (m.get("label") or "").strip():
                # Avoid duplicate proof method if already populated from prov_rows
                existing_lbls = {x.get("label") for x in pmeth_by_ch[ch]}
                if m.get("label") not in existing_lbls:
                    pmeth_by_ch[ch].append(m)

    units = []
    orig_hashes = {}
    all_insert_records = []
    raw_by_chap = {}
    inj_by_chap = {}
    for orig_idx, c in enumerate(chap_order, 1):
        raw = z.read(f"SERIES_TOMES_REST/RES_HUMAN_1/chapters/{c}")
        orig_hashes[c] = (len(raw), sha256_bytes(raw))
        raw_by_chap[c] = raw
        if prov_bundle and provenance_injector is not None and (stmt_by_ch[c] or pmeth_by_ch[c] or cstrat_by_ch[c]):
            chap_bytes, recs = provenance_injector.inject_chapter_all(
                c, raw, stmt_by_ch[c], pmeth_by_ch[c], cstrat_by_ch[c]
            )
            all_insert_records.extend(recs)
        else:
            chap_bytes = raw
        inj_by_chap[c] = chap_bytes
        for u_name, u_bytes, synth_t in split_chapter_bytes(c, chap_bytes):
            txt = u_bytes.decode("utf-8", errors="replace")
            m_ch = re.search(r"\\chapter\*?(?:\[[^\]]*\])?\{([^}]+)\}", txt)
            ch_title = synth_t if synth_t else (m_ch.group(1).strip() if m_ch else u_name)
            units.append({
                "unit": u_name,
                "orig_file": c,
                "orig_pos": orig_idx,
                "bytes": u_bytes,
                "size": len(u_bytes),
                "sha256": sha256_bytes(u_bytes),
                "synth_chapter_title": synth_t,
                "chapter_title": ch_title,
                "text": txt,
            })

    if prov_bundle and provenance_injector is not None and inserts_out_tsv:
        provenance_injector.write_provenance_inserts_tsv(all_insert_records, inserts_out_tsv)
        vchk = provenance_injector.verify_chapter_dir_against_ledger(raw_by_chap, inj_by_chap, inserts_out_tsv)
        assert vchk["status"] == "PASS" and vchk["chapters_verified"] == len(chap_order), f"Insert byte-check failed: {vchk}"
        print(
            f"  Provenance build-layer inserts: {vchk['total_inserts_verified']:,} inserts across "
            f"{vchk['chapters_verified']} chapters -> bit-for-bit C6 byte-reversibility PASS ({os.path.basename(inserts_out_tsv)})"
        )

    unit_prio = {u["unit"]: (layer_rank(u["orig_file"]), u["orig_pos"], pos) for pos, u in enumerate(units)}
    unit_map = {u["unit"]: u for u in units}

    # Map every \label to (unit, line_no)
    label_to_unit = {}
    for u in units:
        for i, ln in enumerate(u["text"].splitlines(), 1):
            for lm in re.finditer(r"\\label\{([^}]+)\}", ln):
                label_to_unit[lm.group(1).strip()] = (u["unit"], i)

    # Extract proof-only dependencies (and remember each unit's proof spans)
    deps = defaultdict(set)
    rdeps = defaultdict(set)
    proof_spans_by_unit = {}
    for u in units:
        uname = u["unit"]
        txt = u["text"]
        spans = [(m.start(), m.end()) for m in re.finditer(r"\\begin\{proof\}.*?\\end\{proof\}", txt, re.S)]
        proof_spans_by_unit[uname] = spans
        for a, b in spans:
            body = txt[a:b]
            for rm in re.finditer(r"\\(?:c|C|eq|auto)?ref\{([^}]+)\}", body):
                for ref in rm.group(1).split(","):
                    ref = ref.strip()
                    if ref in label_to_unit:
                        tgt_u, _ = label_to_unit[ref]
                        if tgt_u != uname:
                            deps[uname].add(tgt_u)
                            rdeps[tgt_u].add(uname)

    # Kosaraju SCCs on proof-dependency graph
    all_u = [u["unit"] for u in units]
    visited, st = set(), []
    for n in all_u:
        if n in visited:
            continue
        stk = [(n, iter(rdeps[n]))]
        visited.add(n)
        while stk:
            v, it = stk[-1]
            try:
                w = next(it)
                if w not in visited:
                    visited.add(w)
                    stk.append((w, iter(rdeps[w])))
            except StopIteration:
                stk.pop()
                st.append(v)
    visited.clear()
    sccs = []
    for n in reversed(st):
        if n in visited:
            continue
        comp, q = [], [n]
        visited.add(n)
        while q:
            u = q.pop()
            comp.append(u)
            for w in deps[u]:
                if w not in visited:
                    visited.add(w)
                    q.append(w)
        sccs.append(comp)

    u_to_scc = {u: i for i, comp in enumerate(sccs) for u in comp}
    scc_adj = defaultdict(set)
    scc_indeg = {i: 0 for i in range(len(sccs))}
    for u in all_u:
        su = u_to_scc[u]
        for p in deps[u]:
            sp = u_to_scc[p]
            if sp != su and su not in scc_adj[sp]:
                scc_adj[sp].add(su)
                scc_indeg[su] += 1

    scc_prio = {i: min(unit_prio[u] for u in comp) for i, comp in enumerate(sccs)}
    heap = [(scc_prio[i], i) for i, d in scc_indeg.items() if d == 0]
    heapq.heapify(heap)
    ordered_names = []
    scc_reasons = {}
    while heap:
        _, si = heapq.heappop(heap)
        comp = sorted(sccs[si], key=lambda u: unit_prio[u])
        if set(comp) == {"38_kummer.tex", "50_gaussring__p1.tex"}:
            comp = ["50_gaussring__p1.tex", "38_kummer.tex"]
        for u in comp:
            if len(comp) > 1:
                scc_reasons[u] = f"SCC(size={len(comp)}) sorted by statement/C5 order; bottom-up layer {layer_rank(unit_map[u]['orig_file'])}"
            else:
                n_pr = len(deps[u])
                scc_reasons[u] = f"Topological sort (layer {layer_rank(unit_map[u]['orig_file'])}, {n_pr} proof prereqs, tie=C5 order)"
        ordered_names.extend(comp)
        for nxt in scc_adj[si]:
            scc_indeg[nxt] -= 1
            if scc_indeg[nxt] == 0:
                heapq.heappush(heap, (scc_prio[nxt], nxt))

    assert len(ordered_names) == len(all_u)

    # Apply UNTANGLE.md §2.2 late-binding chapter relocations (9 clusters + 8 single moves = 35 chapters)
    # Place each cluster immediately before its sole consumer, preserving relative topological order,
    # and verify that forward proof edges do not increase.
    def _count_fwd_edges(order_list):
        pm = {u: i for i, u in enumerate(order_list, 1)}
        cnt = 0
        for u in order_list:
            for p in deps[u]:
                if pm[p] > pm[u]:
                    cnt += 1
        return cnt

    pre_reloc_fwd = _count_fwd_edges(ordered_names)
    topo_index = {u: i for i, u in enumerate(ordered_names)}
    all_set = set(ordered_names)
    is_c6_layout = ("50_gaussring.tex" in all_set and "48_forward.tex" in all_set)
    reloc_cluster_by_consumer = {}
    relocated_units = {}  # unit -> consumer
    # Apply each relocation cluster incrementally ONLY if it does not increase forward proof edges
    cur_order = list(ordered_names)
    cur_fwd = pre_reloc_fwd
    for consumer, members in UNTANGLE_RELOCATIONS:
        if consumer not in all_set:
            continue
        if not is_c6_layout and consumer in ("13_sections.tex", "26_log.tex"):
            continue
        present = [m for m in members if m in all_set and m != consumer and m not in relocated_units]
        if not present:
            continue
        present.sort(key=lambda x: topo_index[x])
        p_set = set(present)
        trial_order = []
        for u in cur_order:
            if u in p_set:
                continue
            if u == consumer:
                trial_order.extend(present)
            trial_order.append(u)
        assert len(trial_order) == len(cur_order) and set(trial_order) == set(cur_order)
        trial_fwd = _count_fwd_edges(trial_order)
        if trial_fwd <= cur_fwd:
            cur_order = trial_order
            cur_fwd = trial_fwd
            reloc_cluster_by_consumer[consumer] = present
            for m in present:
                relocated_units[m] = consumer

    assert cur_fwd <= pre_reloc_fwd, f"Chapter relocation raised forward proof edges: {pre_reloc_fwd} -> {cur_fwd}"
    ordered_names = cur_order
    for m, cons in relocated_units.items():
        scc_reasons[m] = f"Relocated immediately before sole consumer {cons} ({len(deps[m])} proof prereqs)"

    pos_map = {u: i for i, u in enumerate(ordered_names, 1)}

    # Assign thematic Parts cleanly along ordered_names.
    # If a Part anchor has a relocated cluster inserted right before it, begin that Part at the
    # first chapter of the relocated cluster so each helper stays in its consumer's Part.
    part_anchors = PART_ANCHORS_C6 if is_c6_layout else PART_ANCHORS_C5
    anchor_dict = {}
    for k, t in part_anchors:
        if k in reloc_cluster_by_consumer:
            anchor_dict[reloc_cluster_by_consumer[k][0]] = t
        else:
            anchor_dict[k] = t
    part_of_unit = {}
    part_blocks = []  # list of (part_idx, part_title, [unit_names])
    cur_p_idx = 0
    for uname in ordered_names:
        if uname in anchor_dict:
            cur_p_idx += 1
            part_blocks.append([cur_p_idx, anchor_dict[uname], []])
        elif cur_p_idx == 0:
            cur_p_idx = 1
            part_blocks.append([1, "Foundations", []])
        part_blocks[-1][2].append(uname)
        part_of_unit[uname] = (part_blocks[-1][0], part_blocks[-1][1])

    # 11 Dec 2026 (series session e2b8ab5c, Claude Opus 5.5 at effort max): a later checkpoint's dependencies can move an
    # anchor chapter far from its theme (C6 checkpoint 05: the henselian anchor sorted after 23 henselian chapters, which then
    # stood in Part I). With claude_checks/PART_REFERENCE.tsv (the parts of the checkpoint 03 build, against which the guide's
    # history was checked) the parts are instead the contiguous cut of this same order, in the reference's part order, that
    # keeps the most chapters in their reference part. The chapter order is unchanged.
    part_strays = []
    ref_tsv = os.path.join(os.path.dirname(os.path.abspath(__file__)), "claude_checks", "PART_REFERENCE.tsv")
    if is_c6_layout and os.path.exists(ref_tsv):
        with open(ref_tsv, encoding="utf-8") as fh:
            ref_rows = list(csv.DictReader(fh, delimiter="\t"))
        ref_part = {r["unit"]: r["part_title"] for r in ref_rows}
        ref_order = []
        for r in sorted(ref_rows, key=lambda r: int(r["new_pos"])):
            if r["part_title"] not in ref_order:
                ref_order.append(r["part_title"])
        seq = [ref_part.get(u) for u in ordered_names]  # None: a chapter the reference lacks; it fits any part
        n_u, k_p = len(seq), len(ref_order)
        if n_u >= k_p:
            NEG = -10 ** 9
            pref = {t: [0] * (n_u + 1) for t in ref_order}
            for t in ref_order:
                for i, s in enumerate(seq):
                    pref[t][i + 1] = pref[t][i] + (1 if (s is None or s == t) else 0)
            dp = [[NEG] * (n_u + 1) for _ in range(k_p + 1)]
            back = [[0] * (n_u + 1) for _ in range(k_p + 1)]
            dp[0][0] = 0
            for j in range(1, k_p + 1):
                t = ref_order[j - 1]
                for e in range(j, n_u + 1):
                    best, arg = NEG, j - 1
                    for s0 in range(j - 1, e):
                        if dp[j - 1][s0] == NEG:
                            continue
                        v = dp[j - 1][s0] + pref[t][e] - pref[t][s0]
                        if v > best:
                            best, arg = v, s0
                    dp[j][e], back[j][e] = best, arg
            cuts, e = [], n_u
            for j in range(k_p, 0, -1):
                s0 = back[j][e]
                cuts.append((j, ref_order[j - 1], s0, e))
                e = s0
            cuts.reverse()
            part_blocks = [[j, t, list(ordered_names[a:b])] for j, t, a, b in cuts]
            part_of_unit = {u: (j, t) for j, t, ulist in part_blocks for u in ulist}
            part_strays = [(u, part_of_unit[u][1], ref_part[u]) for u in ordered_names
                           if ref_part.get(u) and ref_part[u] != part_of_unit[u][1]]
            print(f"  Parts cut against the reference parts (claude_checks/PART_REFERENCE.tsv): "
                  f"{n_u - len(part_strays)} of {n_u} chapters in their reference part, {len(part_strays)} in another part")
            v1_sections.PART_STRAYS = len(part_strays)

    # Compute ALL forward references (separating inside proofs vs remarks/prose)
    forward_refs = []
    total_proof_unit_edges = 0
    fwd_proof_unit_edges = set()
    for uname in ordered_names:
        u = unit_map[uname]
        txt = u["text"]
        spans = proof_spans_by_unit[uname]
        span_starts = [s[0] for s in spans]
        # Build offset -> line number and offset -> nearest preceding \label
        line_starts = [0]
        for ln in txt.splitlines(keepends=True):
            line_starts.append(line_starts[-1] + len(ln))
        lbl_positions = [(m.start(), m.group(1).strip()) for m in re.finditer(r"\\label\{([^}]+)\}", txt)]
        lbl_offs = [x[0] for x in lbl_positions]

        def in_proof(off):
            idx = bisect.bisect_right(span_starts, off) - 1
            return idx >= 0 and spans[idx][0] <= off < spans[idx][1]

        def nearest_label(off):
            idx = bisect.bisect_right(lbl_offs, off) - 1
            return lbl_positions[idx][1] if idx >= 0 else "(chapter-level)"

        seen_proof_targets = set()
        for rm in re.finditer(r"\\(?:c|C|eq|auto|page)?ref\{([^}]+)\}", txt):
            off = rm.start()
            is_pr = in_proof(off)
            lno = bisect.bisect_right(line_starts, off)
            clbl = nearest_label(off)
            is_pageref = rm.group(0).startswith(r"\pageref")
            for ref in rm.group(1).split(","):
                ref = ref.strip()
                if ref not in label_to_unit:
                    continue
                tgt_u, _ = label_to_unit[ref]
                if tgt_u == uname:
                    continue
                if is_pr and not is_pageref:
                    seen_proof_targets.add(tgt_u)
                if pos_map[tgt_u] > pos_map[uname]:
                    kind = "proof" if (is_pr and not is_pageref) else ("pageref" if is_pageref else "remark_or_prose")
                    if kind == "proof":
                        fwd_proof_unit_edges.add((uname, tgt_u))
                    forward_refs.append({
                        "kind": kind,
                        "citing_pos": pos_map[uname],
                        "citing_unit": uname,
                        "citing_label": clbl,
                        "cited_pos": pos_map[tgt_u],
                        "cited_unit": tgt_u,
                        "cited_label": ref,
                        "line_in_unit": lno,
                    })
        total_proof_unit_edges += len(seen_proof_targets)

    # Summarize Part dependencies
    part_deps = defaultdict(set)
    for uname in ordered_names:
        pu = part_of_unit[uname][0]
        for pr in deps[uname]:
            pp = part_of_unit[pr][0]
            if pp < pu:
                part_deps[pu].add(pp)
    part_summary = []
    for p_idx, p_title, ulist in part_blocks:
        s_ch = pos_map[ulist[0]]
        e_ch = pos_map[ulist[-1]]
        dlist = sorted(part_deps[p_idx])
        dstr = "None (base layer)" if not dlist else (("Part " if len(dlist) == 1 else "Parts ") + ", ".join(ROMAN[d - 1] for d in dlist))
        part_summary.append((ROMAN[p_idx - 1], p_title, s_ch, e_ch, len(ulist), dstr))

    # Compute original C5 order proof-only chapter-to-chapter forward edges (for Reader's Guide)
    orig_chap_pos = {c: i for i, c in enumerate(chap_order, 1)}
    orig_label_to_chap = {}
    orig_chap_texts = {}
    for c in chap_order:
        t = z.read(f"SERIES_TOMES_REST/RES_HUMAN_1/chapters/{c}").decode("utf-8", errors="replace")
        orig_chap_texts[c] = t
        for lm in re.finditer(r"\\label\{([^}]+)\}", t):
            orig_label_to_chap[lm.group(1).strip()] = c
    orig_proof_edges = set()
    orig_fwd_proof_edges = set()
    for c in chap_order:
        t = orig_chap_texts[c]
        for pm in re.finditer(r"\\begin\{proof\}.*?\\end\{proof\}", t, re.S):
            for rm in re.finditer(r"\\(?:c|C|eq|auto)?ref\{([^}]+)\}", pm.group(0)):
                for ref in rm.group(1).split(","):
                    ref = ref.strip()
                    if ref in orig_label_to_chap:
                        tc = orig_label_to_chap[ref]
                        if tc != c:
                            orig_proof_edges.add((c, tc))
                            if orig_chap_pos[tc] > orig_chap_pos[c]:
                                orig_fwd_proof_edges.add((c, tc))

    return {
        "chap_order": chap_order,
        "orig_hashes": orig_hashes,
        "units": units,
        "unit_map": unit_map,
        "ordered_names": ordered_names,
        "pos_map": pos_map,
        "scc_reasons": scc_reasons,
        "part_blocks": part_blocks,
        "part_of_unit": part_of_unit,
        "part_strays": part_strays,
        "part_summary": part_summary,
        "forward_refs": forward_refs,
        "total_proof_unit_edges": total_proof_unit_edges,
        "fwd_proof_unit_edges": fwd_proof_unit_edges,
        "orig_total_proof_edges": len(orig_proof_edges),
        "orig_fwd_proof_edges": len(orig_fwd_proof_edges),
        "relocated_units": relocated_units,
        "reloc_cluster_by_consumer": reloc_cluster_by_consumer,
        "n_split_chapters": len(units) - len(chap_order),
        "pre_reloc_order": [u for u in topo_index.keys()],
        "inj_hashes": {c: (len(b), sha256_bytes(b)) for c, b in inj_by_chap.items()},
        "n_provenance_inserts": len(all_insert_records),
    }


def write_tsvs(out_dir, ord_data, unit_to_srcpart):
    """Write MANIFEST.tsv, ORDER.tsv, FORWARD_REFS.tsv."""
    # 1. MANIFEST.tsv
    manifest_p = os.path.join(out_dir, "MANIFEST.tsv")
    units_by_orig = defaultdict(list)
    for u in ord_data["units"]:
        units_by_orig[u["orig_file"]].append(u)
    with open(manifest_p, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow([
            "orig_file", "orig_bytes", "orig_sha256", "build_unit", "unit_bytes",
            "unit_sha256", "is_split", "rejoined_sha256_match", "hexagon_part_file"
        ])
        for c in ord_data["chap_order"]:
            ob, osha = ord_data["orig_hashes"][c]
            ib, isha = ord_data.get("inj_hashes", {}).get(c, (ob, osha))
            ulist = units_by_orig[c]
            rejoined = b"".join(x["bytes"] for x in ulist)
            match_ok = (sha256_bytes(rejoined) == isha)
            assert match_ok, f"Manifest hash check failed for {c}"
            status_tag = "PASS" if isha == osha else "PASS_VIA_PROVENANCE_INSERTS"
            for x in ulist:
                w.writerow([
                    f"SERIES_TOMES_REST/RES_HUMAN_1/chapters/{c}",
                    ob,
                    osha,
                    x["unit"],
                    x["size"],
                    x["sha256"],
                    "yes" if len(ulist) > 1 else "no",
                    status_tag if match_ok else "FAIL",
                    unit_to_srcpart[x["unit"]],
                ])

    # 2. ORDER.tsv
    order_p = os.path.join(out_dir, "ORDER.tsv")
    with open(order_p, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["new_pos", "old_pos", "unit", "orig_file", "part_num", "part_title", "chapter_title", "bytes", "reason"])
        for new_pos, uname in enumerate(ord_data["ordered_names"], 1):
            u = ord_data["unit_map"][uname]
            p_num, p_title = ord_data["part_of_unit"][uname]
            w.writerow([
                new_pos, u["orig_pos"], uname, u["orig_file"], p_num, p_title,
                u["chapter_title"], u["size"], ord_data["scc_reasons"][uname]
            ])
    # chapters that the cut against the reference parts leaves in another part (11 Dec 2026, e2b8ab5c)
    with open(os.path.join(out_dir, "PART_STRAYS.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["unit", "chapter_title", "part_in_this_edition", "reference_part"])
        for uname, p_here, p_ref in ord_data.get("part_strays", []):
            w.writerow([uname, ord_data["unit_map"][uname]["chapter_title"], p_here, p_ref])

    # 3. FORWARD_REFS.tsv
    fwd_p = os.path.join(out_dir, "FORWARD_REFS.tsv")
    with open(fwd_p, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["kind", "citing_pos", "citing_unit", "citing_label", "cited_pos", "cited_unit", "cited_label", "line_in_unit"])
        for row in sorted(ord_data["forward_refs"], key=lambda r: (0 if r["kind"] == "proof" else 1, r["citing_pos"], r["cited_pos"])):
            w.writerow([
                row["kind"], row["citing_pos"], row["citing_unit"], row["citing_label"],
                row["cited_pos"], row["cited_unit"], row["cited_label"], row["line_in_unit"]
            ])


def build_master_tex(
    n_src_parts: int,
    alias_preamble: str,
    page1_hub: str,
    hexagon_mode: bool = True,
    include_errata: bool = True,
    include_chapmap: bool = True,
) -> str:
    """Build res_human_1_v1.tex (standard multi-pass pdflatex; hexagon_mode unlinks \\ref/\\pageref inside proof)."""
    part_inputs = "\n".join(rf"\input{{res_human_1_v1_part{i}}}" for i in range(1, n_src_parts + 1))

    if hexagon_mode:
        proof_enter = r"\VOneProofDisableRefLinks"
        # the appendices stay unlinked too (references and citations; URLs and \hyperlink keep their links): Hexagon's
        # link ceiling (11 Dec 2026, series session e2b8ab5c)
        proof_exit = r"\clearpage"
    else:
        proof_enter = "% Full-links mode: internal \\ref/\\pageref links kept active inside proof."
        proof_exit = r"\clearpage"

    app_inputs_list = [r"\input{app_exploring}"]
    if include_errata:
        app_inputs_list.append(r"\input{app_errata}")
    app_inputs_list.extend([r"\input{app_bibliography}", r"\input{app_provenance}"])
    if include_chapmap:
        app_inputs_list.append(r"\input{app_chapmap}")
    app_inputs = "\n".join(app_inputs_list)

    return rf"""\pdfcompresslevel=9
\pdfobjcompresslevel=3
\documentclass[11pt,oneside]{{report}}
\usepackage[T1]{{fontenc}}
\usepackage[utf8]{{inputenc}}
\usepackage{{lmodern}}
\usepackage[a4paper,left=20.5mm,right=20.5mm,top=22mm,bottom=22mm]{{geometry}}
\usepackage{{amsmath,amssymb,amsthm,mathtools,longtable,array,mathrsfs,enumitem,booktabs,seqsplit,etoolbox,xurl,xcolor,environ}}
\usepackage[unicode,bookmarksnumbered,hypertexnames=false]{{hyperref}}
\usepackage{{bookmark}}
\usepackage{{hislayer}}

% Unicode mappings for pdflatex compatibility across untouched C5 UTF-8 chapters
\DeclareUnicodeCharacter{{00AB}}{{\guillemotleft}}
\DeclareUnicodeCharacter{{00BB}}{{\guillemotright}}
\DeclareUnicodeCharacter{{0163}}{{\c{{t}}}}
\DeclareUnicodeCharacter{{0162}}{{\c{{T}}}}
\DeclareUnicodeCharacter{{0103}}{{\u{{a}}}}
\DeclareUnicodeCharacter{{0102}}{{\u{{A}}}}
\DeclareUnicodeCharacter{{0142}}{{\l{{}}}}
\DeclareUnicodeCharacter{{0141}}{{\L{{}}}}
\DeclareUnicodeCharacter{{015F}}{{\c{{s}}}}
\DeclareUnicodeCharacter{{015E}}{{\c{{S}}}}
\DeclareUnicodeCharacter{{2013}}{{--}}
\DeclareUnicodeCharacter{{2014}}{{---}}
\DeclareUnicodeCharacter{{2212}}{{$-$}}
\DeclareUnicodeCharacter{{00B7}}{{$\cdot$}}
\DeclareUnicodeCharacter{{2264}}{{$\le$}}
\DeclareUnicodeCharacter{{2265}}{{$\ge$}}
\DeclareUnicodeCharacter{{2260}}{{$\ne$}}
\DeclareUnicodeCharacter{{00D7}}{{$\times$}}
\DeclareUnicodeCharacter{{2208}}{{$\in$}}
\DeclareUnicodeCharacter{{2286}}{{$\subseteq$}}
\DeclareUnicodeCharacter{{2192}}{{$\to$}}

\definecolor{{hubblue}}{{HTML}}{{0B4F9C}}
\definecolor{{ink}}{{HTML}}{{0B4F9C}}
\hypersetup{{
  colorlinks=true,
  linkcolor=hubblue,
  citecolor=hubblue,
  urlcolor=hubblue,
  bookmarksdepth=0,
  pdftitle={{Reduced quasi-excellent schemes have strict embedded resolutions when their singular points of positive residue characteristic have F-finite residue fields}},
  pdfauthor={{GPT-6 Astra (ChatGPT Pro mode); Claude Opus 5.5 at effort max; Gemini 4 Neon at extra high effort}}
}}

% Public GitHub provenance/records archive URL
\newcommand{{\recordsurl}}{{https://github.com/KokunoYumeto/resolution-of-singularities-workbench/tree/main/human_proof}}
% Build-layer provenance, proof-method, and chapter-strategy macros (reversibly logged in PROVENANCE_INSERTS.tsv)
\newcommand{{\ProvenanceLine}}[1]{{{{\par\smallskip\noindent\footnotesize\textit{{Provenance.}} #1\par\smallskip}}}}
\newcommand{{\MethodCreditLine}}[1]{{{{\footnotesize\textit{{[Method: #1]}} }}}}
\newcommand{{\ChapterStrategyLine}}[1]{{{{\par\smallskip\noindent\footnotesize\textit{{Chapter strategy.}} #1\par\medskip}}}}

\setlength{{\emergencystretch}}{{8em}}
\NewCommandCopy{{\VOneOrigUnderscore}}{{\_}}
\DeclareRobustCommand{{\_}}{{\VOneOrigUnderscore\ifmmode\else\penalty0\hspace{{0pt}}\fi}}
\makeatletter
\patchcmd{{\l@chapter}}{{1.5em}}{{2.6em}}{{}}{{\errmessage{{Chapter number width}}}}
\renewcommand{{\@pnumwidth}}{{2.8em}}
\renewcommand{{\@tocrmarg}}{{3.6em}}
\makeatother
\setcounter{{tocdepth}}{{0}}
\raggedbottom

% Theorem environments matching C5's TOME.tex identically
\newtheorem{{theorem}}{{Theorem}}[chapter]
\newtheorem{{lemma}}[theorem]{{Lemma}}
\newtheorem{{proposition}}[theorem]{{Proposition}}
\newtheorem{{corollary}}[theorem]{{Corollary}}
\newtheorem{{setup}}[theorem]{{Standing setup}}
\newtheorem{{definition}}[theorem]{{Definition}}
\newtheorem{{remark}}[theorem]{{Remark}}
\newtheorem{{question}}[theorem]{{Open question}}

% Macros matching C5's TOME.tex identically
\newcommand{{\B}}{{\mathcal B}}
\newcommand{{\D}}{{\mathbb D}}
\newcommand{{\res}}{{\operatorname{{res}}}}
\newcommand{{\cl}}[1]{{\overline{{#1}}}}
\newcommand{{\abs}}[1]{{\left|#1\right|}}
\newcommand{{\norm}}[1]{{\left\lVert#1\right\rVert}}
\newcommand{{\Gauss}}{{\mathrm G}}

% Hexagon link budget control: Hexagon refuses a PDF with too many link annotations (6,551 passed
% on 1 Dec 2026; 9,088 were refused on 11 Dec). Keep links on Page 1, the Reader's Guide (including
% Part links), the Proof TOC, bookmarks and URLs; print \ref/\pageref/\eqref and citations in the
% proof and the appendices without link annotations (the GitHub PDF keeps every link).
\makeatletter
\AddToHook{{begindocument/end}}{{%
  \NewCommandCopy{{\VOneLinkedRef}}{{\ref}}%
  \NewCommandCopy{{\VOneLinkedPageref}}{{\pageref}}%
  \NewCommandCopy{{\VOneLinkedEqref}}{{\eqref}}%
  \let\VOneLinkedHyperLinkAt\hyper@link@
}}
\def\VOne@citetype{{cite}}
\def\VOneUnlinkedCiteHyperLinkAt[#1]#2#3#4{{%
  \def\VOne@linktype{{#1}}%
  \ifx\VOne@linktype\VOne@citetype #4\Hy@xspace@end\else\VOneLinkedHyperLinkAt[#1]{{#2}}{{#3}}{{#4}}\fi}}
\newcommand{{\VOneProofDisableRefLinks}}{{%
  \DeclareRobustCommand*{{\ref}}{{\@ifstar\@refstar\@refstar}}%
  \DeclareRobustCommand*{{\pageref}}{{\@ifstar\@pagerefstar\@pagerefstar}}%
  \renewcommand{{\eqref}}[1]{{\textup{{\tagform@{{\ref*{{##1}}}}}}}}%
  \let\hyper@link@\VOneUnlinkedCiteHyperLinkAt
}}
\newcommand{{\VOneRestoreRefLinks}}{{%
  \RenewCommandCopy{{\ref}}{{\VOneLinkedRef}}%
  \RenewCommandCopy{{\pageref}}{{\VOneLinkedPageref}}%
  \RenewCommandCopy{{\eqref}}{{\VOneLinkedEqref}}%
  \let\hyper@link@\VOneLinkedHyperLinkAt
}}
\makeatother

% Suppress the chapter-level mini-bibliographies without modifying chapter bytes,
% while redirecting every \cite key to the merged work entry in Appendix C.
\let\VOneRealTheBib\thebibliography
\let\VOneEndRealTheBib\endthebibliography
\NewDocumentCommand{{\VOneSuppressedBibHeading}}{{sO{{}}m}}{{}}
\RenewEnviron{{thebibliography}}[1]{{}}

\ExplSyntaxOn
\cs_new_protected:Npn \vone_bib_alias:nn #1#2
  {{ \tl_gset:cn {{ g_vone_bibalias_ #1 _tl }} {{ #2 }} }}
\NewDocumentCommand{{\BibAlias}}{{mm}}{{\vone_bib_alias:nn{{#1}}{{#2}}}}
\NewDocumentCommand{{\PrintRecordsUrl}}{{}}{{\exp_args:Nx\nolinkurl{{\recordsurl}}}}
\cs_new_protected:Npn \vone_remap_cite_list:nN #1#2
  {{
    \clist_clear:N \l_tmpa_clist
    \clist_map_inline:nn {{#1}}
      {{
        \tl_if_exist:cTF {{ g_vone_bibalias_ ##1 _tl }}
          {{ \clist_put_right:Nv \l_tmpa_clist {{ g_vone_bibalias_ ##1 _tl }} }}
          {{ \clist_put_right:Nn \l_tmpa_clist {{ ##1 }} }}
      }}
    \clist_remove_duplicates:N \l_tmpa_clist
    \tl_set:Nx #2 {{ \clist_use:Nn \l_tmpa_clist {{,}} }}
  }}
\cs_new_protected:Npn \vone_call_cite:n #1 {{ \VOneOrigCite{{#1}} }}
\cs_new_protected:Npn \vone_call_cite_opt:nn #1#2 {{ \VOneOrigCite[#1]{{#2}} }}
\AddToHook{{begindocument/end}}{{
  \NewCommandCopy{{\VOneOrigCite}}{{\cite}}
  \RenewDocumentCommand{{\cite}}{{om}}{{%
    \vone_remap_cite_list:nN {{#2}} \l_tmpa_tl
    \IfValueTF{{#1}}
      {{ \exp_args:Nnx \vone_call_cite_opt:nn {{#1}} {{\l_tmpa_tl}} }}
      {{ \exp_args:Nx \vone_call_cite:n {{\l_tmpa_tl}} }}
  }}
}}
\ExplSyntaxOff

% Scope chapter-local \AtBeginEnvironment{{theorem|tabular}}{{...}} to enclosing \begingroup...\endgroup
% so reordered chapters do not leak font sizes into subsequent chapters.
\makeatletter
\newcommand{{\@vone@envhook@theorem}}{{}}
\newcommand{{\@vone@envhook@tabular}}{{}}
\AtBeginEnvironment{{theorem}}{{\@vone@envhook@theorem}}
\AtBeginEnvironment{{tabular}}{{\@vone@envhook@tabular}}
\renewcommand{{\AtBeginEnvironment}}[2]{{%
  \@ifundefined{{@vone@envhook@#1}}%
    {{\AddToHook{{env/#1/begin}}{{#2}}}}%
    {{\expandafter\appto\csname @vone@envhook@#1\endcsname{{#2}}}}%
}}
% Automatic chapter hyperlink anchor on every numbered \chapter without modifying any chapter byte.
\apptocmd{{\@makechapterhead}}{{\hypertarget{{v1ch:\arabic{{chapter}}}}{{}}\label{{v1ch:\arabic{{chapter}}}}}}{{}}{{\errmessage{{Chapter anchor hook failed}}}}
\makeatother

{alias_preamble}

\begin{{document}}

% =====================================================================
% PAGE 1: NAVIGATION HUB
% =====================================================================
{page1_hub}

% =====================================================================
% READER'S GUIDE
% =====================================================================
\input{{guide}}

% =====================================================================
% THE PROOF (OPENS WITH ITS OWN TABLE OF CONTENTS)
% =====================================================================
\hypertarget{{hub:proof}}{{}}
\pdfbookmark[0]{{The Proof (Contents)}}{{hub:proof}}
\phantomsection
\label{{lbl:proof}}
\renewcommand{{\contentsname}}{{Table of Contents of the Proof}}
\tableofcontents
\clearpage

{proof_enter}
{part_inputs}
{proof_exit}

% =====================================================================
% MODULAR APPENDICES (EACH IN ITS OWN FILE)
% =====================================================================
{app_inputs}

\end{{document}}
"""


def run_pdflatex(tex_file: str, cwd: str, passes: int = 1):
    """Run pdflatex synchronously one pass at a time."""
    for p in range(1, passes + 1):
        t0 = time.time()
        proc = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex_file],
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        dt = time.time() - t0
        print(f"  pdflatex {tex_file} pass {p}/{passes}: rc={proc.returncode} ({dt:.1f}s)")
        if proc.returncode != 0:
            tail = "\n".join(proc.stdout.splitlines()[-40:])
            raise RuntimeError(f"pdflatex failed on {tex_file} pass {p}:\n{tail}")


def audit_log(log_path: str):
    """Parse LaTeX .log for undefined refs/cites, multiply-defined labels, and overfull > 2pt."""
    txt = open(log_path, encoding="utf-8", errors="replace").read()
    undef_refs = re.findall(r"LaTeX Warning: Reference `([^']+)' .* undefined", txt)
    undef_cites = re.findall(r"LaTeX Warning: Citation `([^']+)' .* undefined", txt)
    mult_labels = re.findall(r"LaTeX Warning: Label `([^']+)' multiply defined", txt)
    overfulls = []
    overfull_samples = []
    lines = txt.splitlines()
    for idx, ln in enumerate(lines):
        m = re.search(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", ln)
        if m:
            pt = float(m.group(1))
            if pt > 2.0:
                overfulls.append(pt)
                if len(overfull_samples) < 20:
                    nxt = lines[idx + 1] if idx + 1 < len(lines) else ""
                    overfull_samples.append((pt, ln.strip(), nxt.strip()[:120]))
    return {
        "undef_refs": sorted(set(undef_refs)),
        "undef_cites": sorted(set(undef_cites)),
        "mult_labels": sorted(set(mult_labels)),
        "overfull_gt_2pt_count": len(overfulls),
        "max_overfull_pt": max([0.0] + [float(m.group(1)) for m in re.finditer(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", txt)]),
        "overfull_samples": overfull_samples,
    }


def _count_outline_items(outline) -> int:
    cnt = 0
    for item in outline:
        if isinstance(item, list):
            cnt += _count_outline_items(item)
        else:
            cnt += 1
    return cnt


def verify_pdf_audit(pdf_hex: str, pdf_full: str):
    """Audit link annotation counts, bookmarks, Page-1 links, Guide Part links, and Hexagon vs full-links text match."""
    import pypdf

    r_hex = pypdf.PdfReader(pdf_hex)
    r_full = pypdf.PdfReader(pdf_full)
    n_hex = len(r_hex.pages)
    n_full = len(r_full.pages)
    assert n_hex == n_full, f"Page count mismatch: hexagon={n_hex} vs full={n_full}"

    # Verify text equivalence across sampled + boundary pages (and every 25th page)
    check_pages = sorted(set([0, 1, 2, 3, 4, 5, n_hex - 1] + list(range(0, n_hex, 25))))
    mismatches = []
    for p in check_pages:
        t1 = re.sub(r"\s+", " ", (r_hex.pages[p].extract_text() or "").strip())
        t2 = re.sub(r"\s+", " ", (r_full.pages[p].extract_text() or "").strip())
        if t1 != t2:
            mismatches.append((p + 1, t1[:80], t2[:80]))

    dests_norm = {str(k).lstrip("/"): v for k, v in r_hex.named_destinations.items()}

    def inspect_page_links(page_idx):
        res = []
        annots = r_hex.pages[page_idx].get("/Annots") or []
        for a_ref in annots:
            a = a_ref.get_object()
            if a.get("/Subtype") != "/Link":
                continue
            act = a.get("/A")
            dest_name = a.get("/Dest")
            if act is not None:
                act_obj = act.get_object()
                if act_obj.get("/S") == "/URI":
                    res.append(("URI", str(act_obj.get("/URI")), "OK", "external"))
                    continue
                elif act_obj.get("/S") == "/GoTo":
                    dest_name = act_obj.get("/D")
            if dest_name is not None:
                dkey = str(dest_name).lstrip("/")
                if dkey in dests_norm:
                    pg_i = r_hex.get_destination_page_number(dests_norm[dkey])
                    pg_head = re.sub(r"\s+", " ", (r_hex.pages[pg_i].extract_text() or "").strip())[:90]
                    res.append(("DEST", dkey, f"p.{pg_i+1}", pg_head))
                else:
                    res.append(("DEST", dkey, "MISSING", ""))
        return res

    page1_links = inspect_page_links(0)

    # Locate key structural start pages from Page 1 links
    pg_loc = {}
    for kind, target, loc, _ in page1_links:
        if kind == "DEST" and loc.startswith("p."):
            pg_loc[target] = int(loc[2:])
    guide_start = pg_loc.get("hub:guide", 2)
    proof_toc_start = pg_loc.get("hub:proof", 8)
    app_start = pg_loc.get("hub:app-exploring", n_hex - 25)

    # Verify Reader's Guide links to Parts I..XII
    guide_part_links = {}
    for pno in range(guide_start, proof_toc_start):
        for kind, target, loc, head in inspect_page_links(pno - 1):
            if kind == "DEST" and target.startswith("part"):
                guide_part_links[target] = (loc, head)

    # Count ALL link annotations across the entire Hexagon PDF and Full PDF
    def count_links(reader):
        tot = uri = internal = 0
        by_region = {"page1": 0, "guide": 0, "proof_toc": 0, "proof_body": 0, "appendices": 0}
        # Find where Part I actually begins (first proof body page)
        part1_p = proof_toc_start + 1
        dnorm = {str(k).lstrip("/"): v for k, v in reader.named_destinations.items()}
        part_pages = [
            reader.get_destination_page_number(v) + 1
            for k, v in dnorm.items()
            if k.startswith("part")
        ]
        if part_pages:
            part1_p = min(part_pages)
        for idx, pg in enumerate(reader.pages):
            pno = idx + 1
            annots = pg.get("/Annots") or []
            p_cnt = 0
            for a_ref in annots:
                a = a_ref.get_object()
                if a.get("/Subtype") != "/Link":
                    continue
                tot += 1
                p_cnt += 1
                act = a.get("/A")
                if act is not None and act.get_object().get("/S") == "/URI":
                    uri += 1
                else:
                    internal += 1
            if pno == 1:
                by_region["page1"] += p_cnt
            elif pno < proof_toc_start:
                by_region["guide"] += p_cnt
            elif pno < part1_p:
                by_region["proof_toc"] += p_cnt
            elif pno < app_start:
                by_region["proof_body"] += p_cnt
            else:
                by_region["appendices"] += p_cnt
        return {
            "total": tot,
            "internal": internal,
            "uri": uri,
            "by_region": by_region,
            "named_dests": len(reader.named_destinations),
            "bookmarks": _count_outline_items(reader.outline),
            "part1_page": part1_p,
        }

    hex_links = count_links(r_hex)
    full_links = count_links(r_full)

    return {
        "pages_hexagon": n_hex,
        "pages_full": n_full,
        "text_mismatches": mismatches,
        "page1_links": page1_links,
        "guide_part_links": guide_part_links,
        "hex_link_stats": hex_links,
        "full_link_stats": full_links,
        "key_pages": {
            "guide": guide_start,
            "blackbox": pg_loc.get("hub:blackbox"),
            "proof_toc": proof_toc_start,
            "part1": hex_links["part1_page"],
            "app_exploring": app_start,
            "app_errata": pg_loc.get("hub:app-errata"),
            "app_bib": pg_loc.get("hub:app-bib"),
            "app_prov": pg_loc.get("hub:app-prov"),
            "app_chapmap": pg_loc.get("hub:app-chapmap"),
        },
    }


def render_preview_pngs(pdf_path: str, key_pages, png_dir: str, total_pages: int):
    """Render Page 1, ALL Guide pages, Proof TOC p1, ALL Appendix A & B pages, Bib/Prov/ChapMap pages, and spread."""
    os.makedirs(png_dir, exist_ok=True)
    for old_f in os.listdir(png_dir):
        if old_f.endswith(".png"):
            os.remove(os.path.join(png_dir, old_f))
    guide_p = key_pages.get("guide", 2)
    proof_p = key_pages.get("proof_toc", 8)
    app_p = key_pages.get("app_exploring", max(1, total_pages - 25))
    err_p = key_pages.get("app_errata")
    bib_p = key_pages.get("app_bib")
    prov_p = key_pages.get("app_prov")
    cm_p = key_pages.get("app_chapmap")

    spread = [max(1, min(total_pages, int(round(1 + i * (total_pages - 1) / 11.0)))) for i in range(1, 11)]
    named = [("00_page1", 1)]
    for idx_g, pno in enumerate(range(guide_p, proof_p), 1):
        named.append((f"01_guide_p{idx_g:02d}", pno))
    named.append(("02_proof_toc_p1", proof_p))
    app_a_end = (err_p or bib_p or (app_p + 2))
    for idx_a, pno in enumerate(range(app_p, app_a_end), 1):
        named.append((f"03_app_exploring_p{idx_a}", pno))
    if err_p:
        err_end = bib_p or (err_p + 2)
        for idx_e, pno in enumerate(range(err_p, err_end), 1):
            named.append((f"04_app_errata_p{idx_e}", pno))
    if bib_p:
        named.append(("05_app_bib_p1", bib_p))
    if prov_p:
        named.append(("06_app_prov_p1", prov_p))
    if cm_p:
        named.append(("07_app_chapmap_p1", cm_p))
        if cm_p + 1 <= total_pages:
            named.append(("07_app_chapmap_p2", cm_p + 1))
        if total_pages > cm_p + 1:
            named.append(("07_app_chapmap_last", total_pages))

    pages_to_render = []
    seen = set()
    for tag, pno in named + [(f"spread_{i:02d}_p{pno}", pno) for i, pno in enumerate(spread, 1)]:
        if pno and pno not in seen:
            seen.add(pno)
            pages_to_render.append((tag, pno))

    rendered = []
    for tag, pno in pages_to_render:
        prefix = os.path.join(png_dir, tag)
        subprocess.run(
            ["pdftoppm", "-png", "-r", "125", "-f", str(pno), "-l", str(pno), "-singlefile", pdf_path, prefix],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        rendered.append((tag, pno, prefix + ".png"))
    return rendered


def run_leak_scan(page1_tex: str, guide_tex: str, app_exploring_tex: str, app_errata_tex, errata_held, app_chapmap_tex=None, app_bib_tex=None):
    """Verify zero internal-process leaks across Page 1, Guide, Appendix A, Appendix B, and Chapter Map."""
    leaks = []
    # Common forbidden patterns across Page 1, Guide, Appendix A, Appendix B, and Chapter Map
    common_pats = [
        (r"RES_HUMAN_1", "run_id"),
        (r"\bC[23456]\b", "run_code_CN"),
        (r"\.json\b", "json_filename"),
        (r"\.tsv\b", "tsv_filename"),
        (r"\.md\b", "md_filename"),
        (r"records/C\d", "records_path"),
        (r"\bGate\s*[0-8]\b", "gate_number"),
        (r"publication\s+gates?", "publication_gate"),
        (r"Editorial\s+verdict", "editorial_verdict"),
        (r"Hold\s+for\s+revision", "hold_for_revision"),
        (r"nonwriter", "nonwriter_jargon"),
        (r"tier\s*\([a-d]\)", "tier_letter"),
        (r"checkpoint", "checkpoint_jargon"),
        (r"\b(A01|A08b|A13|A14|D18|FOL-\d{2}|LC-\d{2}|OV-[DIJ]\d{2}|KeyConditionOfPresentationCenter)\b", "internal_code"),
        (r"UNICAMP|deceased|obituary|living\s+author|life\s+status|date\s+of\s+death", "life_status_leak"),
        (r"technical\s+qualifications", "deleted_errata_preface"),
        (r"effort\s+as\s+inherited|not\s+separately\s+logged", "unlogged_effort_disclaimer"),
    ]
    def _strip_tex_targets(s: str) -> str:
        # Remove invisible LaTeX cross-reference / label target tokens (which come from untouched chapter labels)
        s = re.sub(r"\\(?:ref|pageref|label|hypertarget|hyperlink)\*?\{[^}]*\}", "", s)
        s = re.sub(r"\\hyperref\[[^\]]*\]", "", s)
        return s

    scan_targets = [
        ("page1", page1_tex),
        ("guide.tex", guide_tex),
        ("app_exploring.tex", app_exploring_tex),
        ("app_errata.tex", app_errata_tex or ""),
    ]
    if app_chapmap_tex:
        scan_targets.append(("app_chapmap.tex", app_chapmap_tex))
    if app_bib_tex:
        scan_targets.append(("app_bibliography.tex", app_bib_tex))

    for label, txt in scan_targets:
        visible = _strip_tex_targets(txt)
        for pat, tag in common_pats:
            m = re.search(pat, visible, re.I)
            if m:
                leaks.append((label, tag, m.group(0)))

    # Page-1 specific: no 'sabrebooth'
    if re.search(r"sabrebooth", page1_tex, re.I):
        leaks.append(("page1", "sabrebooth_on_page1", "sabrebooth"))

    # Appendix A specific: no .tex filenames or failed-fetch / hash bookkeeping
    for pat, tag in [
        (r"\.tex\b", "tex_filename"),
        (r"HTTP\s*\d{3}|403|404|sha-?256|web-passage\s+hash|failed\s+.*fetch", "fetch_or_hash_bookkeeping"),
    ]:
        m = re.search(pat, app_exploring_tex, re.I)
        if m:
            leaks.append(("app_exploring.tex", tag, m.group(0)))

    # Appendix B specific: zero held errata entries present
    held_markers = {
        "babahmed": r"Babahmed",
        "poonen": r"Poonen",
        "kconrad": r"Keith\s+Conrad|multivarhensel",
        "stacks": r"07P2|00UE",
        "benyaacov": r"Lemma~8",
        "benyaacov-thm9": r"Theorem~9\s+proof|1\s*<\s*\\gamma\s*\\in\s*\\Gamma_k",
        "cvv": r"Caruso",
        "hils-ludwig": r"Hils",
        "marker": r"David\s+Marker",
        "amr": r"Abramovich",
        "engler-prestel": r"Engler|Prestel",
        "cohen": r"I\.~S\.~Cohen",
        "grauert-remmert": r"Grauert",
        "gruson": r"Gruson",
        "kedlaya-witt": r"Nonarchimedean\s+geometry\s+of\s+Witt|5\.10|5\.11\.1",
        "kedlaya-genps": r"algebraicity\s+of\s+generalized\s+power\s+series|1508\.01836",
        "vanderput": r"van\s+der\s+Put",
        "anon-local-unif": r"Local\s+uniformization\s+of\s+rank-one",
        "anon-f-finite": r"Proposition~14\.14",
        "anon-foliations": r"Reduction\s+of\s+singularities\s+of\s+foliations",
    }
    if app_errata_tex:
        for hk in errata_held:
            mp = held_markers.get(hk)
            if mp and re.search(mp, app_errata_tex, re.I):
                leaks.append(("app_errata.tex", f"held_key_leak:{hk}", hk))
        # Also verify removed entries (ax-1970, grothendieck-cote34) do not appear in Appendix B
        for rm_tag, rm_pat in [
            ("removed_ax_1970", r"James\s+Ax|Khanduja"),
            ("removed_grothendieck_cote34", r"Grothendieck|cote~34"),
        ]:
            if re.search(rm_pat, app_errata_tex, re.I):
                leaks.append(("app_errata.tex", rm_tag, rm_tag))

    return leaks


def write_relocations_tsv(out_dir: str, ord_data, toc_path: str, pre_pages_json: str):
    """Write RELOCATIONS.tsv comparing pre-untangle vs post-untangle chapter & page distances."""
    import json

    if not os.path.exists(toc_path) or not os.path.exists(pre_pages_json):
        return None
    pre_pages = json.load(open(pre_pages_json, encoding="utf-8"))
    toc_txt = open(toc_path, encoding="utf-8", errors="replace").read()
    ch_pages = {}
    for m in re.finditer(r"\\contentsline \{chapter\}\{\\numberline \{(\d+)\}.*?\}\{(\d+)\}", toc_txt):
        ch_pages[int(m.group(1))] = int(m.group(2))
    pos_map = ord_data["pos_map"]
    new_pages = {u: ch_pages.get(pos_map[u]) for u in ord_data["ordered_names"]}

    rows = []
    tot_pages_saved = 0
    tot_ch_saved = 0
    for consumer, members in UNTANGLE_RELOCATIONS:
        if consumer not in ord_data["reloc_cluster_by_consumer"]:
            continue
        for u in ord_data["reloc_cluster_by_consumer"][consumer]:
            if u not in pre_pages or consumer not in pre_pages:
                continue
            old_u_ch, old_u_pg = pre_pages[u]["pos"], pre_pages[u]["page"]
            old_c_ch, old_c_pg = pre_pages[consumer]["pos"], pre_pages[consumer]["page"]
            new_u_ch, new_u_pg = pos_map[u], new_pages[u]
            new_c_ch, new_c_pg = pos_map[consumer], new_pages[consumer]
            old_ch_dist = old_c_ch - old_u_ch
            new_ch_dist = new_c_ch - new_u_ch
            old_pg_dist = old_c_pg - old_u_pg
            new_pg_dist = new_c_pg - new_u_pg
            ch_saved = old_ch_dist - new_ch_dist
            pg_saved = old_pg_dist - new_pg_dist
            tot_ch_saved += ch_saved
            tot_pages_saved += pg_saved
            rows.append({
                "cluster_size": len(ord_data["reloc_cluster_by_consumer"][consumer]),
                "moved_unit": u,
                "consumer_unit": consumer,
                "old_moved_ch": old_u_ch,
                "old_consumer_ch": old_c_ch,
                "old_ch_gap": old_ch_dist,
                "new_moved_ch": new_u_ch,
                "new_consumer_ch": new_c_ch,
                "new_ch_gap": new_ch_dist,
                "ch_saved": ch_saved,
                "old_moved_page": old_u_pg,
                "old_consumer_page": old_c_pg,
                "old_page_gap": old_pg_dist,
                "new_moved_page": new_u_pg,
                "new_consumer_page": new_c_pg,
                "new_page_gap": new_pg_dist,
                "pages_saved": pg_saved,
            })

    tsv_p = os.path.join(out_dir, "RELOCATIONS.tsv")
    if rows:
        with open(tsv_p, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
            w.writeheader()
            w.writerows(rows)
    return {"count": len(rows), "total_ch_saved": tot_ch_saved, "total_pages_saved": tot_pages_saved, "rows": rows}


def load_errata_hold(hold_arg: str):
    """Read per-entry errata hold keys (one key per line, # comments ignored).
    Passing 'none' holds no entries; missing default file also holds none.
    """
    if not hold_arg or hold_arg.strip().lower() == "none":
        return None, []
    path = os.path.abspath(hold_arg)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Errata hold file not found: {path}")
    keys = []
    seen = set()
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.split("#", 1)[0].strip()
            if not line:
                continue
            if line not in v1_sections.ERRATA_KEYS:
                raise ValueError(
                    f"Unknown errata hold key {line!r} in {path}. "
                    f"Valid keys: {', '.join(v1_sections.ERRATA_KEYS)}"
                )
            if line not in seen:
                seen.add(line)
                keys.append(line)
    return path, keys


def main():
    default_hold = os.path.join(SCRIPT_DIR, "errata_hold.txt")
    parser = argparse.ArgumentParser(description="Build Hexagon v1 PDF from a C5 checkpoint ZIP.")
    parser.add_argument("checkpoint_zip", help="Path to RES_HUMAN_1_C5_checkpoint_NN.zip")
    parser.add_argument("out_dir", help="Output directory")
    parser.add_argument(
        "--errata-hold",
        default=default_hold if os.path.exists(default_hold) else "none",
        help="Path to errata_hold.txt (one key per line), or 'none' to include all errata entries",
    )
    parser.add_argument("--no-compile", action="store_true", help="Generate sources and TSVs only")
    parser.add_argument("--max-part-bytes", type=int, default=3_200_000, help="Max bytes per Hexagon source part (< 4 MiB)")
    parser.add_argument("--provenance-dir", default="", help="Optional aggregated Track A-E directory for build-layer provenance inserts")
    parser.add_argument("--provisional", action="store_true", help="Mark edition as provisional working edition with live completion counts (in_026)")
    args = parser.parse_args()
    hold_path, hold_keys = load_errata_hold(args.errata_hold)

    # Load optional aggregated provenance/verification bundle (Tracks A-E)
    prov_bundle = None
    if args.provenance_dir and os.path.isdir(args.provenance_dir):
        import json as _json
        pdir = os.path.abspath(args.provenance_dir)
        prov_bundle = {"prov_rows": [], "method_rows": [], "extra_bib_works": [], "agg_summary": None, "history_tex": ""}
        pm_tsv = os.path.join(pdir, "PROVENANCE_MASTER.tsv")
        if os.path.exists(pm_tsv):
            with open(pm_tsv, encoding="utf-8") as _f:
                prov_bundle["prov_rows"] = list(csv.DictReader(_f, delimiter="\t"))
        mc_tsv = os.path.join(pdir, "METHOD_CREDITS.tsv")
        if os.path.exists(mc_tsv):
            with open(mc_tsv, encoding="utf-8") as _f:
                prov_bundle["method_rows"] = list(csv.DictReader(_f, delimiter="\t"))
        nb_json = os.path.join(pdir, "NEW_BIBLIOGRAPHY.json")
        if os.path.exists(nb_json):
            with open(nb_json, encoding="utf-8") as _f:
                prov_bundle["extra_bib_works"] = _json.load(_f)
        as_json = os.path.join(pdir, "AGGREGATE_SUMMARY.json")
        if os.path.exists(as_json):
            with open(as_json, encoding="utf-8") as _f:
                prov_bundle["agg_summary"] = _json.load(_f)
        hist_p = os.path.join(os.path.dirname(pdir), "track_a", "results", "A_00_history_of_problem.tex")
        if os.path.exists(hist_p):
            with open(hist_p, encoding="utf-8") as _f:
                prov_bundle["history_tex"] = _f.read()

    zpath = os.path.abspath(args.checkpoint_zip)
    out_dir = os.path.abspath(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    chap_dir = os.path.join(out_dir, "chapters")
    deposit_dir = os.path.join(out_dir, "deposit")
    build_hex_dir = os.path.join(out_dir, "build_hexagon")
    build_full_dir = os.path.join(out_dir, "build_full")
    for d in [chap_dir, deposit_dir]:
        if os.path.exists(d):
            shutil.rmtree(d)
        os.makedirs(d, exist_ok=True)

    print(f"[1/6] Reading checkpoint: {zpath}")
    with zipfile.ZipFile(zpath) as z:
        stats = v1_sections.extract_checkpoint_stats(z)
        ord_data = compute_order_and_forward_refs(
            z,
            prov_bundle=prov_bundle,
            inserts_out_tsv=os.path.join(out_dir, "PROVENANCE_INSERTS.tsv") if prov_bundle else None,
        )

        # Write untouched chapter/split unit files to chapters/
        for u in ord_data["units"]:
            up = os.path.join(chap_dir, u["unit"])
            with open(up, "wb") as f:
                f.write(u["bytes"])

        # Copy hislayer.sty and resolutionmarks.sty verbatim into flat deposit/
        for sty in ["hislayer.sty", "resolutionmarks.sty"]:
            rel = f"SERIES_TOMES_REST/RES_HUMAN_1/{sty}"
            if rel in z.namelist():
                with open(os.path.join(deposit_dir, sty), "wb") as f:
                    f.write(z.read(rel))

        # Pack ordered units into Hexagon source parts strictly < max_part_bytes (< 4 MiB!)
        print(f"[2/6] Packing {len(ord_data['ordered_names'])} ordered units into < 4 MiB source parts...")
        src_parts = []
        cur_chunks = []
        cur_bytes = 0
        unit_to_srcpart = {}
        part_idx_num = 1
        seen_part_num = set()

        def flush_part():
            nonlocal part_idx_num, cur_chunks, cur_bytes
            if not cur_chunks:
                return
            pfname = f"res_human_1_v1_part{part_idx_num}.tex"
            data = b"".join(cur_chunks)
            assert len(data) < 4 * 1024 * 1024, f"{pfname} exceeds 4 MiB ({len(data)} B)"
            with open(os.path.join(deposit_dir, pfname), "wb") as f:
                f.write(data)
            src_parts.append((pfname, len(data)))
            part_idx_num += 1
            cur_chunks = []
            cur_bytes = 0

        for uname in ord_data["ordered_names"]:
            u = ord_data["unit_map"][uname]
            p_num, p_title = ord_data["part_of_unit"][uname]
            header_pieces = []
            if p_num not in seen_part_num:
                seen_part_num.add(p_num)
                header_pieces.append(f"\n\\part{{{p_title}}}\\label{{hub:part-{p_num}}}\n".encode("utf-8"))
            if u["synth_chapter_title"]:
                header_pieces.append(f"\n\\chapter{{{u['synth_chapter_title']}}}\n".encode("utf-8"))
            marker_start = f"\n% === V1_UNIT_BEGIN: {uname} (sha256={u['sha256']}) ===\n".encode("utf-8")
            marker_end = f"\n% === V1_UNIT_END: {uname} ===\n".encode("utf-8")
            block = b"".join(header_pieces) + marker_start + u["bytes"] + marker_end

            if cur_bytes > 0 and cur_bytes + len(block) > args.max_part_bytes:
                flush_part()
            cur_chunks.append(block)
            cur_bytes += len(block)
            unit_to_srcpart[uname] = f"res_human_1_v1_part{part_idx_num}.tex"
        flush_part()

        for pfname, sz in src_parts:
            print(f"  deposit/{pfname}: {sz:,} B ({sz/1048576:.2f} MiB)")

        # Write MANIFEST.tsv, ORDER.tsv, FORWARD_REFS.tsv
        write_tsvs(out_dir, ord_data, unit_to_srcpart)
        fwd_proof_cnt = len(ord_data["fwd_proof_unit_edges"])
        tot_proof_cnt = ord_data["total_proof_unit_edges"]
        print(
            f"[3/6] Wrote MANIFEST.tsv, ORDER.tsv, FORWARD_REFS.tsv "
            f"(proof unit edges: {tot_proof_cnt}, forward: {fwd_proof_cnt}; total fwd refs incl. remarks: {len(ord_data['forward_refs'])})"
        )

        # Generate modular guide and appendices directly into flat deposit/
        app_errata_tex, errata_included, errata_held = v1_sections.generate_app_errata_tex(stats, held_keys=hold_keys)
        include_errata = app_errata_tex is not None
        print(
            f"  Errata hold list ({hold_path or 'none'}): "
            f"held={len(errata_held)} {errata_held}; included={len(errata_included)} {errata_included}"
        )

        # Build verified Black-Box Map (for Guide §2 + BLACK_BOX_MAP.tsv)
        blackbox_tex, blackbox_rows = black_box_map.generate_black_box_section_tex(
            ord_data, out_tsv_path=os.path.join(out_dir, "BLACK_BOX_MAP.tsv")
        )
        print(f"  Black-box map: {len(blackbox_rows)} rows written to BLACK_BOX_MAP.tsv")

        # Build Chapter-to-Exposition Map appendix (Appendix E when errata included, D when held)
        chapmap_letter = "E" if include_errata else "D"
        app_chapmap_tex = None
        chapmap_summary = None
        if chapter_exposition_map is not None:
            app_chapmap_tex, chapmap_summary = chapter_exposition_map.generate_app_chapmap_tex(
                ord_data,
                letter=chapmap_letter,
                out_tsv_path=os.path.join(out_dir, "CHAPTER_EXPOSITION_MAP.tsv"),
            )
            print(
                f"  Chapter-to-exposition map (Appendix {chapmap_letter}): "
                f"{chapmap_summary['n_units']} units ({chapmap_summary['n_orig_chapters']} chapters), "
                f"follows={chapmap_summary['n_follows']}, written_here={chapmap_summary['n_written_here']}, "
                f"classified_by_reading={chapmap_summary['n_by_reading']}"
            )
        include_chapmap = app_chapmap_tex is not None

        page1_hub = v1_sections.generate_page1_hub(
            stats,
            include_errata=include_errata,
            include_chapmap=include_chapmap,
            provisional=args.provisional,
        )
        guide_tex = v1_sections.generate_guide_tex(
            z,
            stats,
            ord_data["part_summary"],
            fwd_proof_cnt,
            tot_proof_cnt,
            len(ord_data["chap_order"]),
            len(ord_data["units"]),
            ord_data["orig_fwd_proof_edges"],
            ord_data["orig_total_proof_edges"],
            include_errata=include_errata,
            n_relocated=len(ord_data["relocated_units"]),
            n_reloc_clusters=len(ord_data["reloc_cluster_by_consumer"]),
            n_split_chapters=ord_data["n_split_chapters"],
            blackbox_tex=blackbox_tex,
            chapmap_summary=chapmap_summary,
            chapmap_letter=chapmap_letter if include_chapmap else None,
            provisional=args.provisional,
            agg_summary=(prov_bundle or {}).get("agg_summary"),
            history_tex=(prov_bundle or {}).get("history_tex", ""),
        )
        app_exploring_tex = v1_sections.generate_app_exploring_tex(z, stats)
        app_bib_tex, alias_preamble, merge_stats = v1_sections.generate_app_bibliography_tex(
            z,
            stats,
            letter=("C" if include_errata else "B"),
            extra_bib_works=(prov_bundle or {}).get("extra_bib_works"),
        )

        # Automated leak scan across Page 1, Guide, Appendix A, Appendix B, Appendix C, and Chapter Map
        leaks = run_leak_scan(
            page1_hub, guide_tex, app_exploring_tex, app_errata_tex, errata_held,
            app_chapmap_tex=app_chapmap_tex,
            app_bib_tex=app_bib_tex,
        )
        if leaks:
            raise RuntimeError(f"Leak scan failed with {len(leaks)} finding(s): {leaks}")
        print("  Leak scan (Page 1, guide.tex, app_exploring.tex, app_errata.tex, app_bibliography.tex, app_chapmap.tex): 0 leaks (PASS)")
        app_prov_tex = v1_sections.generate_app_provenance_tex(
            stats, merge_stats, len(ord_data["chap_order"]), len(ord_data["units"]), fwd_proof_cnt,
            letter=("D" if include_errata else "C"),
            n_split_chapters=ord_data["n_split_chapters"],
            agg_summary=(prov_bundle or {}).get("agg_summary"),
            prov_rows=(prov_bundle or {}).get("prov_rows"),
            method_rows=(prov_bundle or {}).get("method_rows"),
            n_inserts=ord_data.get("n_provenance_inserts", 0),
        )

        to_write = [
            ("guide.tex", guide_tex),
            ("app_exploring.tex", app_exploring_tex),
            ("app_bibliography.tex", app_bib_tex),
            ("app_provenance.tex", app_prov_tex),
        ]
        if include_errata:
            to_write.insert(2, ("app_errata.tex", app_errata_tex))
        if include_chapmap:
            to_write.append(("app_chapmap.tex", app_chapmap_tex))

        for fname, content in to_write:
            with open(os.path.join(deposit_dir, fname), "w", encoding="utf-8", newline="\n") as f:
                f.write(content)

        # Hexagon main file inside flat deposit/ (NO extra files inside deposit/)
        hex_tex = build_master_tex(
            len(src_parts), alias_preamble, page1_hub,
            hexagon_mode=True, include_errata=include_errata, include_chapmap=include_chapmap,
        )
        with open(os.path.join(deposit_dir, "res_human_1_v1.tex"), "w", encoding="utf-8", newline="\n") as f:
            f.write(hex_tex)

        # Full-links GitHub master text (built separately in build_full/)
        full_tex = build_master_tex(
            len(src_parts), alias_preamble, page1_hub,
            hexagon_mode=False, include_errata=include_errata, include_chapmap=include_chapmap,
        )

        deposit_files = sorted(
            (fn, os.path.getsize(os.path.join(deposit_dir, fn)))
            for fn in os.listdir(deposit_dir)
        )
        assert all(sz < 4 * 1024 * 1024 for _, sz in deposit_files), "Deposit file exceeds 4 MiB"
        print(f"[4/6] Flat deposit/ ready ({len(deposit_files)} files, all < 4 MiB; merged bib: {merge_stats['n_merged_works']} works).")

    if args.no_compile:
        print("Done (--no-compile).")
        return

    # Compile Hexagon deposit cleanly in build_hexagon/ (leaving deposit/ spotless)
    print("[5/6] Compiling Hexagon deposit (3 passes of pdflatex) and GitHub full-links build...")
    for bdir in [build_hex_dir, build_full_dir]:
        if os.path.exists(bdir):
            shutil.rmtree(bdir)
        shutil.copytree(deposit_dir, bdir)

    run_pdflatex("res_human_1_v1.tex", build_hex_dir, passes=3)
    hex_log = audit_log(os.path.join(build_hex_dir, "res_human_1_v1.log"))
    hex_pdf_src = os.path.join(build_hex_dir, "res_human_1_v1.pdf")
    hex_pdf = os.path.join(out_dir, "res_human_1_v1_hexagon.pdf")
    shutil.copyfile(hex_pdf_src, hex_pdf)
    hex_size = os.path.getsize(hex_pdf)
    print(f"  Hexagon v1 PDF: {hex_size:,} B ({hex_size/1048576:.2f} MiB) | audit={hex_log}")

    with open(os.path.join(build_full_dir, "res_human_1_v1_full.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write(full_tex)
    run_pdflatex("res_human_1_v1_full.tex", build_full_dir, passes=3)
    full_log = audit_log(os.path.join(build_full_dir, "res_human_1_v1_full.log"))
    full_pdf_src = os.path.join(build_full_dir, "res_human_1_v1_full.pdf")
    full_pdf = os.path.join(out_dir, "res_human_1_v1_github_full.pdf")
    shutil.copyfile(full_pdf_src, full_pdf)
    full_size = os.path.getsize(full_pdf)
    print(f"  GitHub full PDF: {full_size:,} B ({full_size/1048576:.2f} MiB) | audit={full_log}")

    # Verify links, bookmarks, Page 1 targets, Part targets, and render preview PNGs
    print("[6/6] Running pypdf link/bookmark audit and rendering preview PNGs...")
    ver = verify_pdf_audit(hex_pdf, full_pdf)
    hs = ver["hex_link_stats"]
    fs = ver["full_link_stats"]
    print(
        f"  Hexagon PDF: pages={ver['pages_hexagon']}, links={hs['total']} "
        f"(internal={hs['internal']}, uri={hs['uri']}), bookmarks={hs['bookmarks']}, "
        f"regions={hs['by_region']}"
    )
    print(
        f"  Full PDF:    pages={ver['pages_full']}, links={fs['total']} "
        f"(internal={fs['internal']}, uri={fs['uri']}), bookmarks={fs['bookmarks']}"
    )
    print(f"  Text match (Hexagon vs Full): mismatches={len(ver['text_mismatches'])}")
    print("  Page 1 link verification:")
    for item in ver["page1_links"]:
        print("   ", item)
    print(f"  Reader's Guide Part links verified: {len(ver['guide_part_links'])}/12")

    # Write SIZE_REPORT.tsv
    size_rows = [
        ("C5 checkpoint TOME.pdf (LuaLaTeX baseline)", stats["c5_tome_pdf_bytes"], 0, "n/a", "n/a", "n/a"),
        ("v1 pdflatex GitHub full-links (no microtype, objcompress=3)", full_size, stats["c5_tome_pdf_bytes"] - full_size, ver["pages_full"], fs["total"], fs["bookmarks"]),
        ("v1 pdflatex Hexagon deposit (proof \\ref/\\pageref unlinked)", hex_size, full_size - hex_size, ver["pages_hexagon"], hs["total"], hs["bookmarks"]),
    ]
    with open(os.path.join(out_dir, "SIZE_REPORT.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["variant", "bytes", "delta_bytes", "MiB", "pages", "link_annotations", "bookmarks"])
        for name, b, d, pg, lnk, bm in size_rows:
            w.writerow([name, b, d, f"{b/1048576:.2f}", pg, lnk, bm])

    png_dir = os.path.join(out_dir, "preview_pngs")
    rendered = render_preview_pngs(hex_pdf, ver["key_pages"], png_dir, ver["pages_hexagon"])
    print(f"  Rendered {len(rendered)} preview PNGs to {png_dir}")

    reloc_report = write_relocations_tsv(
        out_dir,
        ord_data,
        os.path.join(build_hex_dir, "res_human_1_v1.toc"),
        os.path.join(SCRIPT_DIR, "pre_untangle_cp07_pages.json"),
    )
    if reloc_report:
        print(
            f"  RELOCATIONS.tsv: {reloc_report['count']} moved chapters, "
            f"total chapters saved={reloc_report['total_ch_saved']:,}, "
            f"total pages saved={reloc_report['total_pages_saved']:,}"
        )

    # Save machine-readable build report
    with open(os.path.join(out_dir, "BUILD_AUDIT.json"), "w", encoding="utf-8") as f:
        import json
        json.dump({
            "checkpoint_zip": zpath,
            "checkpoint_sha256": sha256_file(zpath),
            "include_errata": include_errata,
            "errata_hold_file": hold_path,
            "errata_held_keys": errata_held,
            "errata_included_keys": errata_included,
            "leak_scan_leaks": leaks,
            "relocations_summary": (
                {k: v for k, v in reloc_report.items() if k != "rows"} if reloc_report else None
            ),
            "deposit_dir": deposit_dir,
            "deposit_files": deposit_files,
            "stats": {k: v for k, v in stats.items() if k not in ("valid_labels", "ev_by_type", "ev_by_run", "ev_by_model", "gates")},
            "merge_stats": merge_stats,
            "logs": {"hexagon": hex_log, "full": full_log},
            "sizes": {"c5_tome_pdf": stats["c5_tome_pdf_bytes"], "github_full": full_size, "hexagon": hex_size},
            "verify": ver,
            "rendered_pngs": rendered,
        }, f, indent=2)
    print("ALL DONE.")


if __name__ == "__main__":
    main()
