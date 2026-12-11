# Resolution of singularities

A research workbench on resolution of singularities, local uniformization, weak factorization and semistable reduction in every
characteristic. It starts from the anonymous Lean 4 proof of resolution and semistable reduction in positive and mixed characteristic
that Bhargav Bhatt and János Kollár posted on 6 December 2026 (<https://www.math.ias.edu/~bhatt/resolutions/index.html>). Its aim
is a human-readable proof of the parts that the accompanying expositions leave to the Lean.

**Every result here was produced by AI (GPT-6 Astra in ChatGPT Pro mode, Gemini 4 Neon at extra high effort, and Claude Opus 5.5;
each record names the model, its effort and the date), and has been checked only by AI unless a record names a human who checked it.**

## Work here

| Number | Work | State | Records |
|---|---|---|---|
| [WB-0165](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0165.md) | Resolution of singularities and semistable reduction in positive and mixed characteristic, after an anonymous Lean 4 proof: **49/49 coarse omitted mechanisms proved** at stated scope; **Modular Six-Book Monograph Edition** (`00A` Reader's Guide, `00B` Multi-Convention Register, `00C` Human Provenance & Literature Grounding + 361-row verified archive closing `D18`/`EP05`, Books I–VI standalone PDFs, Back Matter Appendices, unified 2,232-page `MONOGRAPH_MASTER.pdf`, **743-page verbatim CC0 Outer Expositions Companion Suite `OUTER_A/B/C`** + `COMPLETE_REMIXED_MASTER.tex`, and bidirectional sanity-check digest) | modular monograph + CC0 remixed outer suite + verified human provenance, version 0.4 (49/49 closed, 3/3 classical gates closed, Books III–VI audited & C4-final polished, reconciled w/ all 9 posted 7–8 Dec PDFs `c41ca5a`; AI-checked only, human review open, 10–11 Dec 2026) | [`work/WB-0165/v0.4`](work/WB-0165/v0.4) (historical: [`v0.3`](work/WB-0165/v0.3), [`v0.2`](work/WB-0165/v0.2), [`v0.1`](work/WB-0165/v0.1)) |

## Quick Entry Points (`v0.4` — Modular Monograph + Remixed Outer Expositions)

- **Start here (6–8 Dec lookup table, visual DAG, reading tracks):** [`00A_READERS_GUIDE_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/front/00A_READERS_GUIDE_STANDALONE.pdf) (11 pp.)
- **Multi-Convention Definitions & Conventions Register:** [`00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/front/00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf) (8 pp.)
- **Human Provenance, Literature Grounding & Nearest-Work Concordance (361 verified rows, `D18`/`EP05` closed, all 9 expositions):** [`00C_HUMAN_PROVENANCE_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/front/00C_HUMAN_PROVENANCE_STANDALONE.pdf) (11 pp.) · [`provenance/MASTER_HUMAN_PROVENANCE.tsv`](work/WB-0165/v0.4/provenance/MASTER_HUMAN_PROVENANCE.tsv)
- **Verbatim CC0 Remixed Outer Expositions (all nine 7–8 Dec posted PDFs from `c41ca5a`, zero prose rewritten, cross-linked to Books I–VI):**
  - **Outer A** (`overview`, `res-local-uniformization`, `res-varieties`, `res-F-finite`, 419 pp.): [`OUTER_A_OVERVIEW_AND_CHAR_P.pdf`](work/WB-0165/v0.4/monograph/outer_expositions/OUTER_A_OVERVIEW_AND_CHAR_P.pdf)
  - **Outer B** (`res-mixed-characteristic`, `res-quasi-excellent`, `res-semistable-reduction`, 244 pp.): [`OUTER_B_MIXED_QE_AND_SEMISTABLE.pdf`](work/WB-0165/v0.4/monograph/outer_expositions/OUTER_B_MIXED_QE_AND_SEMISTABLE.pdf)
  - **Outer C** (`res-large-characteristic`, `res-foliations`, 80 pp.; `C4 final` status in `00A` & Digest): [`OUTER_C_LARGE_CHAR_AND_FOLIATIONS.pdf`](work/WB-0165/v0.4/monograph/outer_expositions/OUTER_C_LARGE_CHAR_AND_FOLIATIONS.pdf)
- **Standalone Modular Books (all 49/49 omitted mechanisms discharged):**
  - **Book I** (Equal-Char. $p$ Engine, `PF`/`PFF`, 626 pp.): [`BOOK_1.pdf`](work/WB-0165/v0.4/monograph/books/book1_perfect_field_engine/BOOK_1.pdf)
  - **Book II** (Hahn Stable Charts & $F$-Finite Step, `SC`/`SCF`/`FF-14.*`, 667 pp.): [`BOOK_2.pdf`](work/WB-0165/v0.4/monograph/books/book2_f_finite_stable_charts/BOOK_2.pdf)
  - **Book III** (Weak Factorization in Char. $p$, `OV-J01..J04`, 96 pp., rewritten & checked): [`BOOK_3.pdf`](work/WB-0165/v0.4/monograph/books/book3_weak_factorization/BOOK_3.pdf)
  - **Book IV** (Mixed Characteristic & Char-0 Bridge, `MC-*`/`A-TEMKIN`, 236 pp., rewritten & checked): [`BOOK_4.pdf`](work/WB-0165/v0.4/monograph/books/book4_mixed_characteristic/BOOK_4.pdf)
  - **Book V** (Functorial Resolution over $k$ & $\mathbb{Z}$, `OV-I01..I08`, 170 pp., rewritten & checked): [`BOOK_5.pdf`](work/WB-0165/v0.4/monograph/books/book5_functorial_resolution/BOOK_5.pdf)
  - **Book VI** (Semistable Reduction over Every DVR, `OV-D01..D17`, 387 pp., Part 3 App. A discharged + `W2` valued-frame repair + C4-final polished): [`BOOK_6.pdf`](work/WB-0165/v0.4/monograph/books/book6_semistable_reduction/BOOK_6.pdf)
  - **Back Matter** (Part XV Archival Formulations + *Things the AIs Noticed*, 46 pp.): [`APPENDICES_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/back/APPENDICES_STANDALONE.pdf)
- **Unified Discharged Master (2,232 pp.):** [`MONOGRAPH_MASTER.pdf`](work/WB-0165/v0.4/monograph/MONOGRAPH_MASTER.pdf) · **Complete Interleaved Master LaTeX:** [`COMPLETE_REMIXED_MASTER.tex`](work/WB-0165/v0.4/monograph/COMPLETE_REMIXED_MASTER.tex)
- **Sanity-Check & Post-C4 Patch Digest:** [`SANITY_CHECK_DIGEST.md`](work/WB-0165/v0.4/monograph/SANITY_CHECK_DIGEST.md)
- **Previous raw working edition (`v0.3`, 1,900-pp. `TOME.pdf`, Reader's Guide v2, Section 8 Lean Packs 5–12):** [`work/WB-0165/v0.3/`](work/WB-0165/v0.3/)

## Related

- Editable LaTeX (and compiled PDFs) of all nine 6–8 December anonymous expositions (transcribed by Claude Opus 5.5, commit `c41ca5a`): <https://github.com/KokunoYumeto/anonymous-resolution-expositions-latex>.
- The index of all our workbenches, their format and rules: <https://github.com/KokunoYumeto/mathematics-workbenches>.

## Licence

What we wrote here is dedicated to the public domain under CC0 1.0 ([`LICENSE`](LICENSE)). The Lean proof and its expositions are
the anonymous author's.
