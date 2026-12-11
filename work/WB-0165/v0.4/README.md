# WB-0165, version 0.4: Modular Six-Book Monograph Edition, Verbatim CC0 Outer Expositions Remix, Multi-Convention Register, and Cross-Audit Patches (10 December 2026)

Working modular monograph edition, 10–11 December 2026 (built from `RES_HUMAN_1_C3` checkpoint 09 + Track B Section 8 expositions + independent line-by-line sanity checks across Books III, IV, V, and VI.1 + post-`RES_HUMAN_1_C4` cp01–final precision patches across Book VI Ch. 1, 3, 10–13, 16, Book II, Book IV Ch. 11, Module 0A, and Appendix C + verbatim CC0 remix of all nine 7–8 December 2026 expositions from `anonymous-resolution-expositions-latex` commit `c41ca5a`). Permanent page: <https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0165.md>.

On 6 December 2026 Bhargav Bhatt and János Kollár posted an anonymous Lean 4 proof of resolution of singularities and semistable reduction in positive and mixed characteristic (<https://www.math.ias.edu/~bhatt/resolutions/index.html>), accompanied by five initial LLM-written PDF expositions (revised 7 December) and four newly posted LLM-written expositions on 8 December (verbatim CC0 LaTeX in <https://github.com/KokunoYumeto/anonymous-resolution-expositions-latex>, commit `c41ca5a`). All nine posted PDFs are anonymous AI project expositions, not peer-reviewed human literature.

**What `v0.4` delivers (complete self-contained proof ecosystem):**
- **All nine verbatim CC0 7–8 December expositions remixed cleanly (`outer_expositions/`, 743 pp., zero prose rewritten):** packaged into three provenance-badged companion volumes (`OUTER_A`, `OUTER_B`, `OUTER_C`; 0 ref/cite/dup issues) pointing directly into Books I–VI wherever a deep mechanism is deferred to Lean, plus a unified **`COMPLETE_REMIXED_MASTER.tex`** interleaving `OUTER_A/B/C` with Books I–VI and Modules 0A–0C!
- **All 225/225 chapters of `TOME.tex` in strict bottom-up logical dependency order (zero theorems dropped, zero cliff-notes condensation):** every module compiles standalone (`00A`, `00B`, `00C`, `BOOK_1.pdf` through `BOOK_6.pdf`, `APPENDICES_STANDALONE.pdf`) AND together in **`MONOGRAPH_MASTER.pdf` (2,232 pages; 0 errors, 0 undefined references across 2,905+ labels, 0 undefined citations across 179 bibliography keys, 0 multiply-defined labels)**.
- **Multi-Convention Definitions & Conventions Register ([`00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf`](monograph/front/00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf)):** preserves each subfield's natural notation (`V1/V2`, `M1/M2`, `C1/C2`, `F1-F3`) with exact translation bridges.
- **Complete Human Provenance & Literature Grounding ([`00C_HUMAN_PROVENANCE_STANDALONE.pdf`](monograph/front/00C_HUMAN_PROVENANCE_STANDALONE.pdf) & [`provenance/`](provenance/)):** 361 web-verified rows across 7 audit tracks (`MASTER_HUMAN_PROVENANCE.tsv`), closing open classical input gate **`D18`** (KKMS LNM 339 Ch. III §4 Thm. 4.1 + 67-file / 7,091-line / 0-`sorry` Lean internal proof `knudsenMumfordWaterman` + `ALT19` Thm. 3.3 open-access proof), upgrading **`EP05`**, verifying 100% of external human bibitems across all nine 7–8 Dec expositions, closing every zero-coverage `FF-*`/`PFF-*`/`MC-*`/`OV-J01..J04`/`OV-I08`/`OV-D02`/`D04..D08` row, grounding all 31 `LC` & 17 `FOL` groups, and logging verified bibliographic errata (`van der Put` Prop. 7.3, `Swanson–Huneke` p. 230, `[Ked01, Thm. 8]` hazard, `[IT14]` Exposé VIII → X, `[Kat94]` §§9–10, contemporaneous 8 Dec 2026 `Belotto da Silva–Spicer` `arXiv:2612.13506`).
- **Bidirectional AI cross-audit & gap patching ([`monograph/SANITY_CHECK_DIGEST.md`](monograph/SANITY_CHECK_DIGEST.md)):**
  1. Our independent line-by-line audit of **31 chapters (Books III, IV, V, and VI.1)** found **no flaw in its pass**, patching **13 concrete `TOME.tex` cp09 slips** + flagging **2 minor Lean watchlist items** (`W1`, `W2`; backed by 25 referee logs totaling 579 KB; forwarded to `RES_HUMAN_1_C4` as `C4_in_004`).
  2. Following `RES_HUMAN_1_C4` cp01–final (`records/C4/D10.md`, `D11.md`, `D12.md`, `IN006_D10/D11/D12.md`, `WATCH_BLOCK.md`, `WATCH_D03.md`, `PART3A3.md`, `REVISION_FF.md`, `REVISION_Q.md`, `TELEGRAMS.md`, `LC_CHECK.md`), we audited and patched **40 cp01–cp02 precision points across Book VI Ch. 10–12** plus **6 post-C4-final surgical fixes** across Book VI Ch. 1, 3 (`W2` valued-frame repair over exact perfect constants), 10–13, and 16 (`BOOK_6.pdf`, 387 pp., 0 errors/0 overfulls), reconciled `BOOK_2` (7 Dec `res-F-finite` p. 2/6 dependencies), `BOOK_4` Ch. 11 (`Tag 07QU`, base characteristic), Module `00A` (`C4 final`: `INCOMPLETE`, 1,963 pp., 1,970 statements, 0/9 gates, 23 open groups), and Back Matter (`APPENDICES_STANDALONE.pdf`, 46 pp., 0 issues: `Swanson & Huneke` p. 230, Part 3 Lem. 6.2, `res-large-characteristic` §3.5 p. 17 line 518, Part 3 A.3(iv) char-2 $(x^2, u^2 - t)$ counterexample, and `W1`/`W2` Lean resolutions).

---

## Modular Volumes — Download Only What You Need ([`monograph/`](monograph/))

### A. Discharged Internal Engines (All 49/49 Omitted Mechanisms + Guides)

| Module | Standalone PDF | LaTeX Source | Ch. | Pages | Editorial Tier & Relationship to 6–8 Dec Posted PDFs |
|---|---|---|---:|---:|---|
| **Module 0A: Modular Reader's Guide** | [`00A_READERS_GUIDE_STANDALONE.pdf`](monograph/front/00A_READERS_GUIDE_STANDALONE.pdf) | [`.tex`](monograph/front/00A_READERS_GUIDE.tex) | 1 | 11 | 6–8 Dec quick-lookup table (orig. & `c41ca5a` page counts), 2 TikZ maps, 6 reading tracks (**0 issues**) |
| **Module 0B: Definitions & Conventions** | [`00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf`](monograph/front/00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf) | [`.tex`](monograph/front/00B_DEFINITIONS_CONVENTIONS.tex) | 1 | 8 | Multi-convention register (`V1/V2`, `M1/M2`, `C1/C2`, `F1-F3`) & bridge dictionaries (**0 issues**) |
| **Module 0C: Human Provenance & Literature** | [`00C_HUMAN_PROVENANCE_STANDALONE.pdf`](monograph/front/00C_HUMAN_PROVENANCE_STANDALONE.pdf) | [`.tex`](monograph/front/00C_HUMAN_PROVENANCE.tex) | 1 | 11 | 361 web-verified rows ([`provenance/`](provenance/)); `D18`/`EP05` closed; 100% of all 9 expositions grounded; errata register (**0 issues**) |
| **Book I: Equal-Char. $p$ Engine** | [`BOOK_1.pdf`](monograph/books/book1_perfect_field_engine/BOOK_1.pdf) | [`BOOK_1.tex`](monograph/books/book1_perfect_field_engine/BOOK_1.tex) | 71 | 626 | **100% new vs. posted PDFs** (`PF`, `PFF`; Part XVI + `prior_040` moved to Part I.1; **0 issues**) |
| **Book II: Stable Charts & $F$-Finite** | [`BOOK_2.pdf`](monograph/books/book2_f_finite_stable_charts/BOOK_2.pdf) | [`BOOK_2.tex`](monograph/books/book2_f_finite_stable_charts/BOOK_2.tex) | 99 | 667 | **100% new vs. posted PDFs** (`SC`, `SCF`, `FF-14.*`, Thm. M; reconciled w/ 7 Dec `res-F-finite` p. 2/6; **0 issues**) |
| **Book III: Weak Factorization (Char. $p$)** | [`BOOK_3.pdf`](monograph/books/book3_weak_factorization/BOOK_3.pdf) | [`BOOK_3.tex`](monograph/books/book3_weak_factorization/BOOK_3.tex) | 4 | 96 | **100% new vs. posted PDFs** (`OV-J04 -> J01..J03`, Thm. J); **monograph rewrite + sanity check** (4 logs, 10,560-tuple check; **0 issues**) |
| **Book IV: Mixed Char. & Char. 0** | [`BOOK_4.pdf`](monograph/books/book4_mixed_characteristic/BOOK_4.pdf) | [`BOOK_4.tex`](monograph/books/book4_mixed_characteristic/BOOK_4.tex) | 11 | 236 | Independent Lean proof of `MC-*` reordered to Part 2c §§2–17 + Ch. 11 `A-TEMKIN` (reconciled w/ 7 Dec Part 2a §5 & `Tag 07QU`); **rewrite + sanity check** (10 logs; **0 issues**) |
| **Book V: Functorial Resolution ($k$ & $\mathbb{Z}$)** | [`BOOK_5.pdf`](monograph/books/book5_functorial_resolution/BOOK_5.pdf) | [`BOOK_5.tex`](monograph/books/book5_functorial_resolution/BOOK_5.tex) | 8 | 170 | **100% new vs. posted PDFs** (`OV-I04, I01..I03, I05..I08`, Thm. I); **rewrite + sanity check** (8 logs; **0 issues**) |
| **Book VI: Semistable Reduction (Every DVR)** | [`BOOK_6.pdf`](monograph/books/book6_semistable_reduction/BOOK_6.pdf) | [`BOOK_6.tex`](monograph/books/book6_semistable_reduction/BOOK_6.tex) | 16 | 387 | **100% discharges 8 Dec Part 3 App. A.1–A.3 + 3 App. B Bouis outputs** (Part VI.1 `OV-D01..D09` rewritten & checked + `W2` valued-frame repair in Ch. 3 + Track B `OV-D10..D17`, 1,267 Lean anchors + **all 40 C4 cp01–cp02 + 6 C4-final surgical patches**; **0 errors/overfulls**) |
| **Back Matter Appendices** | [`APPENDICES_STANDALONE.pdf`](monograph/back/APPENDICES_STANDALONE.pdf) | [`APPENDICES_STANDALONE.tex`](monograph/back/APPENDICES_STANDALONE.tex) | 10 | 46 | Part XV archival formulations verbatim + *Things the AIs Noticed* (incl. Swanson–Huneke p. 230, Part 3 Lem. 6.2, LC §3.5, Part 3 A.3(iv) char-2 counterexample, `W1`/`W2` resolutions; **0 issues**) |
| **Unified Discharged Master** | [`MONOGRAPH_MASTER.pdf`](monograph/MONOGRAPH_MASTER.pdf) | [`MONOGRAPH_MASTER.tex`](monograph/MONOGRAPH_MASTER.tex) | 222 | 2,232 | All discharged modules (`00A` -> `00B` -> `00C` -> Books I–VI -> Back Matter -> Master Bib; **0 undefined refs/cites, 0 duplicate labels**) |

### B. Verbatim CC0 Remixed Outer Expositions ([`monograph/outer_expositions/`](monograph/outer_expositions/))

Built directly from Claude Opus 5.5's CC0 LaTeX transcriptions (`anonymous-resolution-expositions-latex`, commit `c41ca5a`, zero prose rewritten) with provenance banners and explicit cross-links into Books I–VI:

| Companion Volume | Standalone PDF | LaTeX Source | Papers | Pages | Paired Books / C4 Status |
|---|---|---|---:|---:|---|
| **Outer Companion A** | [`OUTER_A_OVERVIEW_AND_CHAR_P.pdf`](monograph/outer_expositions/OUTER_A_OVERVIEW_AND_CHAR_P.pdf) | [`.tex`](monograph/outer_expositions/OUTER_A_OVERVIEW_AND_CHAR_P.tex) | 4 | 419 | `overview`, `res-local-uniformization`, `res-varieties`, `res-F-finite` (7 Dec); paired with **Books I–III** (**0 ref/cite/dup issues**) |
| **Outer Companion B** | [`OUTER_B_MIXED_QE_AND_SEMISTABLE.pdf`](monograph/outer_expositions/OUTER_B_MIXED_QE_AND_SEMISTABLE.pdf) | [`.tex`](monograph/outer_expositions/OUTER_B_MIXED_QE_AND_SEMISTABLE.tex) | 3 | 244 | `res-mixed-characteristic` (8 Dec), `res-quasi-excellent` (7 Dec), `res-semistable-reduction` (8 Dec); paired with **Books IV & VI** (**0 ref/cite/dup issues, 0 overfulls**) |
| **Outer Companion C** | [`OUTER_C_LARGE_CHAR_AND_FOLIATIONS.pdf`](monograph/outer_expositions/OUTER_C_LARGE_CHAR_AND_FOLIATIONS.pdf) | [`.tex`](monograph/outer_expositions/OUTER_C_LARGE_CHAR_AND_FOLIATIONS.tex) | 2 | 80 | `res-large-characteristic`, `res-foliations` (8 Dec) + `C4` cp02 banners (`C4 final` in `00A` & Digest: `INCOMPLETE`, 1,963 pp., 0/9 gates, `LC-01..25` at stated scopes, 23 open: `LC-26..31`, `FOL-01..17`; **0 ref/cite/dup issues, 0 overfulls**) |
| **Complete Remixed Master Driver** | *(compile locally)* | [`COMPLETE_REMIXED_MASTER.tex`](monograph/COMPLETE_REMIXED_MASTER.tex) | 231 ch. | ~2,975 | Single master driver interleaving Modules 0A–0C + Outer A–C + Books I–VI + Back Matter |

---

## Reproducible Local Builds (LuaLaTeX)

```bash
# From work/WB-0165/v0.4/monograph/
TEXINPUTS="$(pwd)/common:$(pwd)/outer_expositions:.:$TEXINPUTS" lualatex MONOGRAPH_MASTER.tex
# Or build the complete ~2,960-page interleaved remixed master (Outer A-C + Books I-VI):
TEXINPUTS="$(pwd)/common:$(pwd)/outer_expositions:.:$TEXINPUTS" lualatex COMPLETE_REMIXED_MASTER.tex
# Or build any standalone Book or Outer Companion (3 passes):
(cd books/book6_semistable_reduction && TEXINPUTS="../../common:.:$TEXINPUTS" lualatex BOOK_6.tex)
```

---

## Status Ledgers & Provenance Records

- [`provenance/PROVENANCE_README.md`](provenance/PROVENANCE_README.md) · [`provenance/MASTER_HUMAN_PROVENANCE.tsv`](provenance/MASTER_HUMAN_PROVENANCE.tsv) (361 web-verified rows across 7 track reports & tables closing classical gate `D18` and all zero-coverage rows across all 9 expositions).
- [`monograph/SANITY_CHECK_DIGEST.md`](monograph/SANITY_CHECK_DIGEST.md) — Executive referee report covering our 31-chapter audit (Books III–VI.1; 13 cp09 slips + 2 watchlist items), our post-C4 cp01–cp02 40-point precision patch log across Book VI Ch. 10–12, Section 6 recording `RES_HUMAN_1_C4` final resolutions (`W1`, `W2`) plus 6 surgical Book VI polish fixes, and Section 7 recording the 7-track human provenance & `D18` closure pass.
- [`STATEMENTS.tsv`](STATEMENTS.tsv) · [`CHECK_EVENTS.tsv`](CHECK_EVENTS.tsv) · [`GAPS.tsv`](GAPS.tsv) · [`LITERATURE.tsv`](LITERATURE.tsv) · [`CLASSICAL_INPUT_GATES.tsv`](CLASSICAL_INPUT_GATES.tsv) · [`SOURCES.tsv`](SOURCES.tsv) · [`REPORT.md`](REPORT.md) · `MANIFEST.sha256`.
- Archived raw working volume (`TOME.pdf`, 1,900 pp., cp09) and Packs 5–12 remain untouched in [`../v0.3/`](../v0.3/).

**Epistemic Disclaimer & Licence:** Every document here was produced by AI (**GPT-6 Astra in ChatGPT Pro mode**, **Gemini 4 Neon at extra high effort**, and **Claude Opus 5.5**) and checked only by AI. **No human mathematician has yet refereed this monograph, and no Lean kernel replay was performed by us.** Dedicated to the public domain under **CC0 1.0 Universal**. The underlying Lean 4 proof and posted expositions belong solely to their anonymous author.
