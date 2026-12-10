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
| [WB-0165](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0165.md) | Resolution of singularities and semistable reduction in positive and mixed characteristic, after an anonymous Lean 4 proof: **49/49 coarse omitted mechanisms proved** at stated scope; **Modular Six-Book Monograph Edition** (`00A` Reader's Guide, `00B` Multi-Convention Register, Books I–VI standalone PDFs, Back Matter Appendices, unified 2,207-page `MONOGRAPH_MASTER.pdf`, and 31-chapter independent sanity-check digest) | modular monograph edition, version 0.4 (49/49 closed, Books III–VI.1 independently sanity-checked, reconciled with 6–8 Dec PDFs; AI-checked only, human review open, 10 Dec 2026) | [`work/WB-0165/v0.4`](work/WB-0165/v0.4) (historical: [`v0.3`](work/WB-0165/v0.3), [`v0.2`](work/WB-0165/v0.2), [`v0.1`](work/WB-0165/v0.1)) |

## Quick Entry Points (`v0.4` — Modular Monograph Edition)

- **Start here (6–8 Dec lookup table, visual DAG, reading tracks):** [`work/WB-0165/v0.4/monograph/front/00A_READERS_GUIDE_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/front/00A_READERS_GUIDE_STANDALONE.pdf) (10 pp.)
- **Multi-Convention Definitions & Conventions Register:** [`work/WB-0165/v0.4/monograph/front/00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/front/00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf) (8 pp.)
- **Standalone Modular Books (download only what you need):**
  - **Book I** (Equal-Char. $p$ Engine, `PF`/`PFF`, 626 pp.): [`BOOK_1.pdf`](work/WB-0165/v0.4/monograph/books/book1_perfect_field_engine/BOOK_1.pdf)
  - **Book II** (Hahn Stable Charts & $F$-Finite Step, `SC`/`SCF`/`FF-14.*`, 667 pp.): [`BOOK_2.pdf`](work/WB-0165/v0.4/monograph/books/book2_f_finite_stable_charts/BOOK_2.pdf)
  - **Book III** (Weak Factorization in Char. $p$, `OV-J01..J04`, 96 pp., rewritten & checked): [`BOOK_3.pdf`](work/WB-0165/v0.4/monograph/books/book3_weak_factorization/BOOK_3.pdf)
  - **Book IV** (Mixed Characteristic & Char-0 Bridge, `MC-*`/`A-TEMKIN`, 236 pp., rewritten & checked): [`BOOK_4.pdf`](work/WB-0165/v0.4/monograph/books/book4_mixed_characteristic/BOOK_4.pdf)
  - **Book V** (Functorial Resolution over $k$ & $\mathbb{Z}$, `OV-I01..I08`, 170 pp., rewritten & checked): [`BOOK_5.pdf`](work/WB-0165/v0.4/monograph/books/book5_functorial_resolution/BOOK_5.pdf)
  - **Book VI** (Semistable Reduction over Every DVR, `OV-D01..D17`, 373 pp., Part 3 App. A discharged): [`BOOK_6.pdf`](work/WB-0165/v0.4/monograph/books/book6_semistable_reduction/BOOK_6.pdf)
  - **Back Matter** (Part XV Archival Formulations + *Things the AIs Noticed*, 45 pp.): [`APPENDICES_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/back/APPENDICES_STANDALONE.pdf)
- **Unified Master Volume (all modules linked live, 2,207 pp., 20.65 MB):** [`work/WB-0165/v0.4/monograph/MONOGRAPH_MASTER.pdf`](work/WB-0165/v0.4/monograph/MONOGRAPH_MASTER.pdf)
- **Independent Sanity-Check Digest (31 chapters audited, 13 cp09 slips patched):** [`work/WB-0165/v0.4/monograph/SANITY_CHECK_DIGEST.md`](work/WB-0165/v0.4/monograph/SANITY_CHECK_DIGEST.md)
- **Previous raw working edition (`v0.3`, 1,900-pp. `TOME.pdf`, Reader's Guide v2, Section 8 Lean Packs 5–12):** [`work/WB-0165/v0.3/`](work/WB-0165/v0.3/)

## Related

- Editable LaTeX (and compiled PDFs) of the 6–8 December anonymous expositions (transcribed by Claude Opus 5.5): <https://github.com/KokunoYumeto/anonymous-resolution-expositions-latex>.
- The index of all our workbenches, their format and rules: <https://github.com/KokunoYumeto/mathematics-workbenches>.

## Licence

What we wrote here is dedicated to the public domain under CC0 1.0 ([`LICENSE`](LICENSE)). The Lean proof and its expositions are
the anonymous author's.
