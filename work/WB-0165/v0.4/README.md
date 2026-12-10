# WB-0165, version 0.4: Modular Six-Book Monograph Edition, Multi-Convention Register, Independent Sanity Checks, and 6–8 December Reconciliation (10 December 2026)

Working modular monograph edition, 10 December 2026 (built from `RES_HUMAN_1_C3` checkpoint 09 + Track B Section 8 expositions + independent line-by-line sanity checks across Books III, IV, V, and VI.1 + full reconciliation with all nine 6–8 December 2026 anonymous expositions). Permanent page: <https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0165.md>.

On 6 December 2026 Bhargav Bhatt and János Kollár posted an anonymous Lean 4 proof of resolution of singularities and semistable reduction in positive and mixed characteristic (<https://www.math.ias.edu/~bhatt/resolutions/index.html>), accompanied by five initial LLM-written PDF expositions (revised 7 December) and four newly posted LLM-written expositions on 8 December (editable LaTeX maintained in <https://github.com/KokunoYumeto/anonymous-resolution-expositions-latex>). All nine posted PDFs are anonymous AI project expositions, not peer-reviewed human literature.

**What `v0.4` adds over the chronological 1,900-page working draft [`v0.3`](../v0.3):**
- **Strict bottom-up logical dependency order across all 225/225 chapters of `TOME.tex` (zero theorems dropped, zero cliff-notes condensation):** every standalone module compiles independently as its own PDF (`00A`, `00B`, `BOOK_1.pdf` through `BOOK_6.pdf`, `APPENDICES_STANDALONE.pdf`), AND all modules compile together into a single unified **`MONOGRAPH_MASTER.pdf` (2,207 pages, 20.65 MB; 0 errors, 0 undefined references across 2,904 labels, 0 undefined citations across 179 bibliography keys, 0 multiply-defined labels)**.
- **Multi-Convention Definitions & Conventions Register ([`00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf`](monograph/front/00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf)):** preserves each subfield's natural notation (multiplicative norms V1 vs. additive valuations V2; local-subalgebra models M1 vs. Grothendieck schemes M2; $p$-basis vs. Witt-vector completions C1/C2; frames F1–F3) with exact interface dictionaries rather than forcing one artificial convention.
- **Explicit signposting for readers who already read the 6–8 December posted PDFs:** every Book opens with a Scope Box and Active Conventions Box showing exactly what is already in the posted PDFs vs. what is proved **only** here (including 1-to-1 cross-references to 8 December Part 2c §§2–17 in Book IV and Part 3 Appendix A.1–A.3 in Book VI, plus the 7 December `res-quasi-excellent` §5 update).
- **Human-grade monograph rewrites & independent line-by-line mathematical sanity checks across 31 chapters (Books III, IV, V, and VI.1):** **PASS — zero fatal mathematical errors**; 13 concrete `TOME.tex` cp09 typos/slips/omissions patched cleanly in `v0.4` and documented with 2 minor Lean-source watchlist items in [`monograph/SANITY_CHECK_DIGEST.md`](monograph/SANITY_CHECK_DIGEST.md) (backed by 25 detailed chapter referee logs totaling 579 KB).

---

## Modular Volumes — Download Only What You Need ([`monograph/`](monograph/))

| Module | Standalone PDF | LaTeX Source | Ch. | Pages | Editorial Tier & Relationship to 6–8 Dec Posted PDFs |
|---|---|---|---:|---:|---|
| **Module 0A: Modular Reader's Guide** | [`00A_READERS_GUIDE_STANDALONE.pdf`](monograph/front/00A_READERS_GUIDE_STANDALONE.pdf) | [`.tex`](monograph/front/00A_READERS_GUIDE.tex) | 1 | 10 | Quick-lookup map vs. all 9 posted PDFs, 2 TikZ architecture/reorganization diagrams, 6 reading tracks (**0 log issues**) |
| **Module 0B: Definitions & Conventions** | [`00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf`](monograph/front/00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf) | [`.tex`](monograph/front/00B_DEFINITIONS_CONVENTIONS.tex) | 1 | 8 | Multi-convention register (V1/V2, M1/M2, C1/C2, F1–F3) & bridge dictionaries (**0 log issues**) |
| **Book I: Equal-Char. $p$ Engine** | [`BOOK_1.pdf`](monograph/books/book1_perfect_field_engine/BOOK_1.pdf) | [`BOOK_1.tex`](monograph/books/book1_perfect_field_engine/BOOK_1.tex) | 71 | 626 | **100% new vs. all 9 posted PDFs** (`PF`, `PFF`; Part XVI moved to Part I.1); zero-loss dependency-ordered assembly (**0 log issues**) |
| **Book II: Stable Charts & $F$-Finite** | [`BOOK_2.pdf`](monograph/books/book2_f_finite_stable_charts/BOOK_2.pdf) | [`BOOK_2.tex`](monograph/books/book2_f_finite_stable_charts/BOOK_2.tex) | 99 | 667 | **100% new vs. all 9 posted PDFs** (`SC`, `SCF`, `FF-14.5/8/14A/14B`, unconditional `FF-14.14-B`, Thm. M); zero-loss assembly (**0 log issues**) |
| **Book III: Weak Factorization (Char. $p$)** | [`BOOK_3.pdf`](monograph/books/book3_weak_factorization/BOOK_3.pdf) | [`BOOK_3.tex`](monograph/books/book3_weak_factorization/BOOK_3.tex) | 4 | 96 | **100% new vs. all 9 posted PDFs** (`OV-J04 -> J01 -> J02 -> J03`, Thm. J); **full monograph rewrite + sanity check** (4 logs, 10,560-tuple check; **0 log issues**) |
| **Book IV: Mixed Characteristic & Char. 0** | [`BOOK_4.pdf`](monograph/books/book4_mixed_characteristic/BOOK_4.pdf) | [`BOOK_4.tex`](monograph/books/book4_mixed_characteristic/BOOK_4.tex) | 11 | 236 | Independent Lean proof of `MC-*` reordered to 8 Dec Part 2c §§2–17 + Ch. 11 `A-TEMKIN` (reconciled w/ 7 Dec Part 2a §5); **full rewrite + sanity check** (10 logs; **0 log issues**) |
| **Book V: Functorial Resolution ($k$ & $\mathbb{Z}$)** | [`BOOK_5.pdf`](monograph/books/book5_functorial_resolution/BOOK_5.pdf) | [`BOOK_5.tex`](monograph/books/book5_functorial_resolution/BOOK_5.tex) | 8 | 170 | **100% new vs. all 9 posted PDFs** (`OV-I04, I01..I03, I05..I08`, Thm. I); **full monograph rewrite + sanity check** (8 logs; **0 log issues**) |
| **Book VI: Semistable Reduction (Every DVR)** | [`BOOK_6.pdf`](monograph/books/book6_semistable_reduction/BOOK_6.pdf) | [`BOOK_6.tex`](monograph/books/book6_semistable_reduction/BOOK_6.tex) | 16 | 373 | **100% discharges 8 Dec Part 3 App. A.1–A.3** (Part VI.1 `OV-D01..D09` rewritten & checked + Parts VI.2–VI.3 Track B expositions `OV-D10..D17`, 1,267 Lean anchors; **0 errors/overfulls**) |
| **Back Matter Appendices** | [`APPENDICES_STANDALONE.pdf`](monograph/back/APPENDICES_STANDALONE.pdf) | [`APPENDICES_STANDALONE.tex`](monograph/back/APPENDICES_STANDALONE.tex) | 10 | 45 | Part XV archival formulations (9 chapters verbatim) + *Things the AIs Noticed* (updated for 7–8 Dec PDFs; **0 log issues**) |
| **Unified Master Monograph** | [`MONOGRAPH_MASTER.pdf`](monograph/MONOGRAPH_MASTER.pdf) | [`MONOGRAPH_MASTER.tex`](monograph/MONOGRAPH_MASTER.tex) | 221 | 2,207 | Single coherent compilation of all modules (`00A` -> `00B` -> Books I–VI -> Back Matter -> Master Bib; 20.65 MB, **0 undefined refs/cites, 0 duplicate labels**) |

---

## Independent Sanity-Check Referee Report & Reproducible Builds

- **Executive Referee Digest:** [`monograph/SANITY_CHECK_DIGEST.md`](monograph/SANITY_CHECK_DIGEST.md) — summarizes our 31-chapter line-by-line audit (Books III, IV, V, and VI.1), the **13 concrete cp09 slips** patched in `v0.4`, the **2 minor Lean-source watchlist items** handed back to `RES_HUMAN_1_C3`, and links all 25 detailed chapter logs (`books/book*/sanity_*.md`).
- **Recompiling any standalone Book or the Unified Master locally (requires LuaLaTeX):**
  ```bash
  # From work/WB-0165/v0.4/monograph/
  TEXINPUTS="$(pwd)/common:.:$TEXINPUTS" lualatex MONOGRAPH_MASTER.tex
  # Or for any individual Book (e.g. Book V):
  (cd books/book5_functorial_resolution && TEXINPUTS="../../common:.:$TEXINPUTS" lualatex BOOK_5.tex)
  ```
  Run 3 passes to settle all cross-references and tables of contents.

---

## Status Ledgers & Provenance Records

| File | Description |
|---|---|
| [`STATEMENTS.tsv`](STATEMENTS.tsv) | All 51 permanent tags `WB-0165.001`–`WB-0165.051` (`v0.4`, all `proved`, pointing directly into `monograph/books/book1..6/` alongside archived `v0.3` pointers) |
| [`CHECK_EVENTS.tsv`](CHECK_EVENTS.tsv) | Complete check ledger (53 historical `v0.3` rows + 30 new `v0.4` independent sanity-check events by Gemini 4 Neon across Books III, IV, V, and VI.1) |
| [`GAPS.tsv`](GAPS.tsv) | 49-row coarse census (**49/49 proved**, 0 open) |
| [`LITERATURE.tsv`](LITERATURE.tsv) | Complete 244-row verified bibliography from `RES_HUMAN_1_C3` cp09 (103 non-Stacks rows + 141 Stacks tags with SHA-256 digests) |
| [`CLASSICAL_INPUT_GATES.tsv`](CLASSICAL_INPUT_GATES.tsv) | Classical-input coverage gates: `A-TEMKIN` (closed), `I09` (closed), `D18` (KKMS Ch. II §1 Defs. 5–6 — sole open primary-access documentary gate) |
| [`SOURCES.tsv`](SOURCES.tsv) | Curated workbench source index updated for 7–8 Dec `anonymous-resolution-expositions-latex` reconciliation |
| [`REPORT.md`](REPORT.md) · [`GATES.md`](GATES.md) · [`DECISIVE_STEPS.md`](DECISIVE_STEPS.md) · [`OPEN_DECISIONS.md`](OPEN_DECISIONS.md) | Carried-forward `RES_HUMAN_1_C3` cp09 report and gate logs (raw 1,900-page `TOME.pdf` and Packs 5–12 remain archived unmodified in [`../v0.3/`](../v0.3/)) |
| `MANIFEST.sha256` | SHA-256 digest of every file in `v0.4` |

**Epistemic Disclaimer & Licence:** Every document in this workbench was produced by AI (**GPT-6 Astra in ChatGPT Pro mode**, **Gemini 4 Neon at extra high effort**, and **Claude Opus 5.5**) and checked only by AI. **No human mathematician has yet refereed this monograph, and no Lean kernel replay was performed by us.** Dedicated to the public domain under **CC0 1.0 Universal**. The underlying Lean 4 proof and posted expositions belong solely to their anonymous author.
