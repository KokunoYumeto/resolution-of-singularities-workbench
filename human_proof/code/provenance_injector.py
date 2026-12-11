# -*- coding: utf-8 -*-
"""
provenance_injector.py — Build-layer credit-line, method-credit, and correction injector
for RES_HUMAN_1 Hexagon v1.

Implements GEMINI_HUMAN_in_021.md §A.3, GEMINI_HUMAN_in_022.md §§1-3,
GEMINI_HUMAN_in_023.md §4, and GEMINI_HUMAN_in_024.md §§1-5:
  - Never modifies C6's raw source files on disk.
  - Supports three clean insertion anchor kinds, ALL logged in PROVENANCE_INSERTS.tsv:
      1. statement credit (`\\ProvenanceLine{...}` immediately after `\\end{theorem|lemma|...}`),
      2. proof method credit (`\\MethodCreditLine{...}` immediately after `\\begin{proof}` / `\\begin{proof}[...]`),
      3. chapter-opening strategy credit (`\\ChapterStrategyLine{...}` immediately after `\\chapter{...}` + any `\\label{...}`).
  - Logs EVERY single insert into PROVENANCE_INSERTS.tsv with exact columns:
        label   file    offset  text
    where `offset` is the exact UTF-8 byte offset in the raw C6 chapter file and `text` is
    JSON-escaped exact inserted UTF-8 string (lossless across newlines/tabs).
  - Verifies mathematically for EVERY SINGLE CHAPTER (216/216) that stripping all listed inserts
    from the assembled chapter bytes reproduces the raw C6 chapter bytes BIT-FOR-BIT
    (identical SHA-256).
"""

import csv
import hashlib
import json
import os
import re
from collections import defaultdict

STMT_ENVS = (
    "theorem", "lemma", "proposition", "corollary", "definition", "remark",
    "example", "notation", "convention", "claim", "conjecture", "construction",
    "fact", "observation", "setup", "hypothesis", "standing", "criterion",
    "algorithm", "question", "problem", "sublemma", "addendum", "scholium",
)
STMT_ENV_RE = re.compile(
    r"\\begin\{(" + "|".join(STMT_ENVS) + r")\*?\}(?:\[[^\]]*\])?.*?\\end\{\1\*?\}",
    re.S,
)
PROOF_OPEN_RE = re.compile(r"\\begin\{proof\}(?:\[[^\]]*\])?")
CHAPTER_OPEN_RE = re.compile(r"\\chapter\*?(?:\[[^\]]*\])?\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}(?:\s*\\label\{[^}]+\})*")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _char_to_byte_offset(text: str, char_idx: int) -> int:
    return len(text[:char_idx].encode("utf-8"))


def find_statement_insert_byte_offset(raw_bytes: bytes, label: str) -> int:
    """UTF-8 byte offset immediately after \\end{<env>} for the statement containing \\label{label}."""
    raw_text = raw_bytes.decode("utf-8")
    needle = f"\\label{{{label}}}"
    pos = raw_text.find(needle)
    if pos == -1:
        return -1

    end_char = -1
    for m in STMT_ENV_RE.finditer(raw_text):
        if m.start() <= pos <= m.end():
            end_char = m.end()
            break
    if end_char == -1:
        nl = raw_text.find("\n", pos)
        end_char = nl if nl != -1 else len(raw_text)
    return _char_to_byte_offset(raw_text, end_char)


def find_proof_start_insert_byte_offset(raw_bytes: bytes, label: str) -> int:
    """UTF-8 byte offset immediately after \\begin{proof}[...] following \\label{label} (before next statement/section)."""
    raw_text = raw_bytes.decode("utf-8")
    needle = f"\\label{{{label}}}"
    pos = raw_text.find(needle)
    if pos == -1:
        return -1

    stmt_end = -1
    for m in STMT_ENV_RE.finditer(raw_text):
        if m.start() <= pos <= m.end():
            stmt_end = m.end()
            break
    if stmt_end == -1:
        return -1

    tail = raw_text[stmt_end:]
    bound = len(tail)
    for pat in [STMT_ENV_RE, re.compile(r"\\(?:sub)*section\*?\{"), re.compile(r"\\chapter\*?\{")]:
        nm = pat.search(tail)
        if nm and nm.start() < bound:
            bound = nm.start()
    pm = PROOF_OPEN_RE.search(tail[:bound])
    if not pm:
        return -1
    return _char_to_byte_offset(raw_text, stmt_end + pm.end())


def find_chapter_opening_insert_byte_offset(raw_bytes: bytes) -> int:
    """UTF-8 byte offset immediately after \\chapter{...} (and optional \\label{...})."""
    raw_text = raw_bytes.decode("utf-8")
    m = CHAPTER_OPEN_RE.search(raw_text)
    if m:
        return _char_to_byte_offset(raw_text, m.end())
    return 0


def _clean_tex_line(s: str, strip_prefix_re: str = None) -> str:
    s = (s or "").strip()
    if not s:
        return ""
    if strip_prefix_re:
        s = re.sub(strip_prefix_re, "", s)
    s = re.sub(r"\s+", " ", s).strip()
    # 11 Dec 2026, series session e2b8ab5c: Lean paths in \texttt{...} (HahnFieldEmbeddings/LiftedPointSameBall.lean) could not
    # break and ran up to 60pt off the page; they may now break after a slash or a dot.
    s = re.sub(r"\\texttt\{([^{}]*)\}",
               lambda m: "\\texttt{" + re.sub(r"([a-z])(?=[A-Z])", r"\1\\allowbreak{}",
                                              re.sub(r"([/.])(?=[A-Za-z])", r"\1\\allowbreak{}", m.group(1))) + "}", s)
    return s


def normalize_statement_credit_tex(credit_line_tex: str) -> str:
    s = _clean_tex_line(
        credit_line_tex,
        r"^(?:\\noindent\s*)?\\(?:textit|textbf|emph)\{Provenance\.?\}\s*",
    )
    return f"\n\\ProvenanceLine{{{s}}}\n" if s else ""


def normalize_proof_method_tex(method_line_tex: str) -> str:
    s = _clean_tex_line(
        method_line_tex,
        r"^(?:\\noindent\s*)?\\(?:textit|textbf|emph)\{(?:Method|Proof\s+strategy|Strategy)\.?\}\s*",
    )
    return f" \\MethodCreditLine{{{s}}} " if s else ""


def normalize_chapter_strategy_tex(opening_tex: str) -> str:
    s = _clean_tex_line(
        opening_tex,
        r"^(?:\\noindent\s*)?\\(?:textit|textbf|emph)\{(?:Chapter\s+strategy|Method|Strategy)\.?\}\s*",
    )
    return f"\n\\ChapterStrategyLine{{{s}}}\n" if s else ""


def inject_chapter_all(
    chapter_filename: str,
    raw_bytes: bytes,
    statement_credits: list,
    proof_method_credits: list = None,
    chapter_strategy_credits: list = None,
):
    """
    Inject statement credits, proof-start method credits, and chapter-opening strategy credits
    for a single chapter. Returns (injected_bytes, insert_records).
    """
    planned = []  # list of (raw_byte_offset, order_tie, record_label, insert_str)

    # 1. Chapter-opening strategy credits (in_024 §1)
    for idx, item in enumerate(chapter_strategy_credits or []):
        ins = normalize_chapter_strategy_tex(item.get("method_line_tex") or item.get("chapter_opening_tex", ""))
        if not ins:
            continue
        off = find_chapter_opening_insert_byte_offset(raw_bytes)
        planned.append((off, (0, idx, chapter_filename), f"chapter_strategy:{chapter_filename}", ins))

    # 2. Statement provenance credits (in_021 §A.3, in_022, in_023)
    for idx, item in enumerate(statement_credits or []):
        lbl = item["label"]
        ins = normalize_statement_credit_tex(item.get("credit_line_tex", ""))
        if not ins:
            continue
        off = find_statement_insert_byte_offset(raw_bytes, lbl)
        if off < 0:
            raise ValueError(f"Could not find \\label{{{lbl}}} in {chapter_filename}")
        planned.append((off, (1, idx, lbl), lbl, ins))

    # 3. Proof-start method credits (in_024 §1)
    for idx, item in enumerate(proof_method_credits or []):
        lbl = item["label"]
        ins = normalize_proof_method_tex(item.get("method_line_tex") or item.get("proof_method_line_tex", ""))
        if not ins:
            continue
        off = find_proof_start_insert_byte_offset(raw_bytes, lbl)
        if off < 0:
            # Statement has no separate \begin{proof} block (e.g. definition/cited/remark); fallback to statement end
            off = find_statement_insert_byte_offset(raw_bytes, lbl)
            if off < 0:
                continue
            ins = f"\n\\MethodCreditLine{{{_clean_tex_line(item.get('method_line_tex') or item.get('proof_method_line_tex', ''))}}}\n"
        planned.append((off, (2, idx, lbl), f"method:{lbl}", ins))

    # Sort ascending by (raw_byte_offset, order_tie)
    planned.sort(key=lambda x: (x[0], x[1]))

    out_parts = []
    prev = 0
    records = []
    for off, _tie, rec_lbl, ins_str in planned:
        out_parts.append(raw_bytes[prev:off])
        out_parts.append(ins_str.encode("utf-8"))
        prev = off
        records.append({
            "label": rec_lbl,
            "file": chapter_filename,
            "offset": off,
            "text": ins_str,
        })
    out_parts.append(raw_bytes[prev:])
    injected_bytes = b"".join(out_parts)

    # Mandatory mathematical self-check: strip every listed insert and verify bit-for-bit equality!
    restored = strip_inserts_and_verify(injected_bytes, records, raw_bytes, chapter_filename)
    assert restored == raw_bytes
    return injected_bytes, records


def strip_inserts_and_verify(
    injected_bytes: bytes,
    records: list,
    expected_raw_bytes: bytes,
    chapter_filename: str,
) -> bytes:
    """Strip all listed inserts in order and assert bit-for-bit SHA-256 identity with raw C6 bytes."""
    out = []
    raw_cursor = 0
    inj_cursor = 0
    for rec in records:
        raw_off = int(rec["offset"])
        ins_bytes = rec["text"].encode("utf-8")
        chunk_len = raw_off - raw_cursor
        assert chunk_len >= 0, f"Negative chunk_len in {chapter_filename} at {rec['label']}"
        out.append(injected_bytes[inj_cursor: inj_cursor + chunk_len])
        inj_cursor += chunk_len
        actual_ins = injected_bytes[inj_cursor: inj_cursor + len(ins_bytes)]
        assert actual_ins == ins_bytes, (
            f"Insert mismatch in {chapter_filename} at {rec['label']} (raw offset {raw_off})"
        )
        inj_cursor += len(ins_bytes)
        raw_cursor = raw_off
    out.append(injected_bytes[inj_cursor:])
    stripped = b"".join(out)
    if sha256_bytes(stripped) != sha256_bytes(expected_raw_bytes):
        raise AssertionError(
            f"BYTE-CHECK FAILED for {chapter_filename}: "
            f"stripped sha256={sha256_bytes(stripped)} != raw sha256={sha256_bytes(expected_raw_bytes)}"
        )
    return stripped


def write_provenance_inserts_tsv(records: list, out_tsv_path: str):
    """Write PROVENANCE_INSERTS.tsv with exact columns (label, file, offset, text)."""
    os.makedirs(os.path.dirname(out_tsv_path), exist_ok=True)
    with open(out_tsv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["label", "file", "offset", "text"])
        for r in records:
            w.writerow([r["label"], r["file"], r["offset"], json.dumps(r["text"], ensure_ascii=False)])


def verify_chapter_dir_against_ledger(
    raw_chapters_by_name: dict,
    injected_chapters_by_name: dict,
    ledger_tsv_path: str,
) -> dict:
    """Standalone verifier reading PROVENANCE_INSERTS.tsv and proving 216/216 byte-identity."""
    by_file = defaultdict(list)
    with open(ledger_tsv_path, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            by_file[row["file"]].append({
                "label": row["label"],
                "file": row["file"],
                "offset": int(row["offset"]),
                "text": json.loads(row["text"]),
            })

    n_ok = 0
    n_inserts = 0
    for fname, raw_b in sorted(raw_chapters_by_name.items()):
        inj_b = injected_chapters_by_name[fname]
        recs = by_file.get(fname, [])
        strip_inserts_and_verify(inj_b, recs, raw_b, fname)
        n_ok += 1
        n_inserts += len(recs)
    return {"chapters_verified": n_ok, "total_inserts_verified": n_inserts, "status": "PASS"}


if __name__ == "__main__":
    sample_path = r"<local>/Documents_bulk\res_human_1_hexagon_v1\c6_cp01_work\chapters\fields_01.tex"
    with open(sample_path, "rb") as f:
        raw_b = f.read()
    labels = re.findall(r"\\label\{([^}]+)\}", raw_b.decode("utf-8"))[:3]
    stmt_c = [{"label": l, "credit_line_tex": r"Engler--Prestel, \textit{Valued Fields} (2005), Thm.~2.1, \cite{EP05} (standard)."} for l in labels]
    meth_c = [{"label": labels[0], "method_line_tex": r"An argument of this kind goes back to Kaplansky (1942), \S3, \cite{Kap42}."}]
    chap_c = [{"chapter_opening_tex": r"This chapter combines the strategy of Hahn (1907) with the orthobasis construction of Bosch--G\"untzer--Remmert (1984), \S2.4."}]
    inj_b, recs = inject_chapter_all("fields_01.tex", raw_b, stmt_c, meth_c, chap_c)
    tmp_tsv = r"<local>/Documents_bulk\res_human_1_hexagon_v1\monograph_work\_test_inserts.tsv"
    write_provenance_inserts_tsv(recs, tmp_tsv)
    res = verify_chapter_dir_against_ledger({"fields_01.tex": raw_b}, {"fields_01.tex": inj_b}, tmp_tsv)
    os.remove(tmp_tsv)
    print("SELF-TEST PASSED:", res)
