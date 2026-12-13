# Resolution of singularities

[**Read online**](https://kokunoyumeto.github.io/resolution-of-singularities-workbench/) · [The proof in Paper I](https://kokunoyumeto.github.io/resolution-of-singularities-workbench/read.html?book=I#page=1) · [Further theorems in Paper II](https://kokunoyumeto.github.io/resolution-of-singularities-workbench/read.html?book=II#page=1) · [Explore three blowups of a cusp](https://kokunoyumeto.github.io/resolution-of-singularities-workbench/cusp.html)

[**Strict log resolution over quasi-excellent schemes**](human_proof/) · [Specialist PDF, 1,315 pages](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/specialist/book.pdf) · [Detailed proof supplement, 2,809 pages](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/supplement/book.pdf)

For a reduced Noetherian quasi-excellent scheme with a nowhere dense boundary containing the singular locus, the aim is a single blowup that makes the scheme regular and the reduced inverse boundary a strict normal crossings divisor. The blowup must leave every point where the pair already has strict normal crossings unchanged. The residue-field hypothesis is required only on the remaining locus, and only in positive residue characteristic.

The [statement and guide to both books](human_proof/) give the precise hypotheses and the paths through the proofs. The specialist edition starts with Theorem 1.1. The proof concludes on page 799. The detailed supplement develops the intermediate constructions and relates them to the nine papers. Both PDFs have reverse references in their bookmarks.

These AI-produced expositions follow the [anonymous Lean development distributed by Bhargav Bhatt and János Kollár](https://www.math.ias.edu/~bhatt/resolutions/index.html). The distributors also provided nine machine-generated accounts. The books identify their mathematical sources and AI contributors. Neither exposition has received a full independent proof check or human review. See the [credits and scope](human_proof/#origin-and-scope).

## Additional research materials

**The modular material below was produced by AI (prose in Books I–VI, Modules 0A–0C, and Back Matter by GPT-6 Astra in ChatGPT Pro mode and Gemini 4 Neon at extra high effort; verbatim CC0 6–8 December outer-exposition transcriptions remixed in `OUTER_A/B/C` and `COMPLETE_REMIXED_MASTER.tex` [commit `c41ca5a`], plus earlier project scaffolds, by Claude Opus 5.5 at effort max; each record names the model, its effort and the date), and has been checked only by AI unless a record names a human who checked it. No human mathematician has refereed this work.**

| Number | Work | State | Records |
|---|---|---|---|
| [WB-0165](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0165.md) | Resolution of singularities and semistable reduction in positive and mixed characteristic, after an anonymous Lean 4 proof: **49 original coarse rows of `OPEN_ROWS.tsv` addressed at their stated scopes** (**`INCOMPLETE`** at the whole-corpus level: `RES_HUMAN_1_C4` final records **23 open groups** in `ADDITIONAL_OPEN_ROWS.tsv` [`FOL-01`–`FOL-17`, `LC-26`–`LC-31`], **`LC-09` and downstream results conditional on unproved Proposition 3.3** of `res-large-characteristic`, **221 statements** queued for current-text re-verification in `RES_HUMAN_1_C5_in_001`, and **0/9 `GATES.md` gates passed**); **Working Modular Six-Book Monograph Edition** (`00A` Reader's Guide, `00B` Multi-Convention Register, `00C` Seven-Track Human Provenance & Literature Grounding + 361-row verified archive as source leads for `RES_HUMAN_1_C5` [Gate 0 open], Books I–VI standalone PDFs with inline Module 0C literature boxes, Back Matter Appendices, unified `MONOGRAPH_MASTER.pdf`, **743-page verbatim CC0 Outer Expositions Companion Suite `OUTER_A/B/C`** + `COMPLETE_REMIXED_MASTER.tex`, and sanity-check digest) | working modular monograph + CC0 remixed outer suite + verified human provenance leads, version 0.4 (`INCOMPLETE` at whole-corpus level: 49 original coarse rows addressed at stated scopes; 23 open groups; `LC-09` conditional on unproved Prop. 3.3; 221 stmts queued for C5 re-verification; 0/9 `GATES.md` gates passed; AI-checked only, human review open, 10–11 Dec 2026) | [`work/WB-0165/v0.4`](work/WB-0165/v0.4) (historical: [`v0.3`](work/WB-0165/v0.3), [`v0.2`](work/WB-0165/v0.2), [`v0.1`](work/WB-0165/v0.1)) |

## Quick Entry Points (`v0.4` — Working Modular Monograph + Remixed Outer Expositions)

- **Start here (6–8 Dec lookup table, visual DAG, reading tracks, C4-final `INCOMPLETE` ledger):** [`00A_READERS_GUIDE_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/front/00A_READERS_GUIDE_STANDALONE.pdf) (11 pp.)
- **Multi-Convention Definitions & Conventions Register:** [`00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/front/00B_DEFINITIONS_CONVENTIONS_STANDALONE.pdf) (8 pp.)
- **Seven-Track Human Provenance, Literature Grounding & Nearest-Work Concordance (361 verified rows covering the external bibliographies of all 9 expositions and previously uncovered `EXPOSITION_ROWS`/`LC`/`FOL` groups; source leads for `RES_HUMAN_1_C5` inspection; Gate 0 open):** [`00C_HUMAN_PROVENANCE_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/front/00C_HUMAN_PROVENANCE_STANDALONE.pdf) (11 pp.) · [`provenance/MASTER_HUMAN_PROVENANCE.tsv`](work/WB-0165/v0.4/provenance/MASTER_HUMAN_PROVENANCE.tsv)
- **Verbatim CC0 Remixed Outer Expositions (all nine 7–8 Dec posted PDFs from `c41ca5a`, transcribed by Claude Opus 5.5 at effort max, zero prose rewritten, cross-linked to Books I–VI):**
  - **Outer A** (`overview`, `res-local-uniformization`, `res-varieties`, `res-F-finite`, 419 pp.): [`OUTER_A_OVERVIEW_AND_CHAR_P.pdf`](work/WB-0165/v0.4/monograph/outer_expositions/OUTER_A_OVERVIEW_AND_CHAR_P.pdf)
  - **Outer B** (`res-mixed-characteristic`, `res-quasi-excellent`, `res-semistable-reduction`, 244 pp.): [`OUTER_B_MIXED_QE_AND_SEMISTABLE.pdf`](work/WB-0165/v0.4/monograph/outer_expositions/OUTER_B_MIXED_QE_AND_SEMISTABLE.pdf)
  - **Outer C** (`res-large-characteristic`, `res-foliations`, 80 pp.; `C4 final` `INCOMPLETE` status in `00A` & Digest): [`OUTER_C_LARGE_CHAR_AND_FOLIATIONS.pdf`](work/WB-0165/v0.4/monograph/outer_expositions/OUTER_C_LARGE_CHAR_AND_FOLIATIONS.pdf)
- **Standalone Modular Books (49 original coarse rows of `OPEN_ROWS.tsv` addressed at their stated scopes; `INCOMPLETE` at whole-corpus level, 0/9 `GATES.md` gates passed):**
  - **Book I** (Equal-Char. $p$ Engine, `PF`/`PFF`, 627 pp.): [`BOOK_1.pdf`](work/WB-0165/v0.4/monograph/books/book1_perfect_field_engine/BOOK_1.pdf)
  - **Book II** (Hahn Stable Charts & $F$-Finite Step, `SC`/`SCF`/`FF-14.*`, 668 pp.): [`BOOK_2.pdf`](work/WB-0165/v0.4/monograph/books/book2_f_finite_stable_charts/BOOK_2.pdf)
  - **Book III** (Weak Factorization in Char. $p$, `OV-J01..J04`, 95 pp., rewritten; 31-ch. reading: no flaw found in pass): [`BOOK_3.pdf`](work/WB-0165/v0.4/monograph/books/book3_weak_factorization/BOOK_3.pdf)
  - **Book IV** (Mixed Characteristic & Char-0 Bridge, `MC-*`/`A-TEMKIN`, 237 pp., rewritten; 31-ch. reading: no flaw found in pass): [`BOOK_4.pdf`](work/WB-0165/v0.4/monograph/books/book4_mixed_characteristic/BOOK_4.pdf)
  - **Book V** (Functorial Resolution over $k$ & $\mathbb{Z}$, `OV-I01..I08`, 171 pp., rewritten; 31-ch. reading: no flaw found in pass): [`BOOK_5.pdf`](work/WB-0165/v0.4/monograph/books/book5_functorial_resolution/BOOK_5.pdf)
  - **Book VI** (Semistable Reduction over Every DVR, `OV-D01..D17`, 388 pp., addresses the 17 `OV-D` rows corresponding to 8 Dec Part 3 App. A.1–A.3 plus the 3 Bouis differential outputs of App. B at their stated scopes [see `C4` `PART3A1–A3.md` & `ADDITIONAL_OPEN_ROWS.tsv`; no gate passed] + `W2` valued-frame repair + C4-final polish): [`BOOK_6.pdf`](work/WB-0165/v0.4/monograph/books/book6_semistable_reduction/BOOK_6.pdf)
  - **Back Matter** (Part XV Archival Formulations + *Things the AIs Noticed*, 46 pp.): [`APPENDICES_STANDALONE.pdf`](work/WB-0165/v0.4/monograph/back/APPENDICES_STANDALONE.pdf)
- **Unified Modular Master (2,238 pp.; prose solely by GPT-6 Astra in ChatGPT Pro mode & Gemini 4 Neon at extra high effort):** [`MONOGRAPH_MASTER.pdf`](work/WB-0165/v0.4/monograph/MONOGRAPH_MASTER.pdf) · **Interleaved Master LaTeX (adds Claude Opus 5.5 at effort max `c41ca5a` outer suite):** [`COMPLETE_REMIXED_MASTER.tex`](work/WB-0165/v0.4/monograph/COMPLETE_REMIXED_MASTER.tex)
- **Sanity-Check & Post-C4 Patch Digest:** [`SANITY_CHECK_DIGEST.md`](work/WB-0165/v0.4/monograph/SANITY_CHECK_DIGEST.md)
- **Previous raw working edition (`v0.3`, 1,900-pp. `TOME.pdf`, Reader's Guide v2, Section 8 Lean Packs 5–12):** [`work/WB-0165/v0.3/`](work/WB-0165/v0.3/)

## Related

- Editable LaTeX (and compiled PDFs) of all nine 6–8 December anonymous expositions (transcribed by Claude Opus 5.5 at effort max, commit `c41ca5a`): <https://github.com/KokunoYumeto/anonymous-resolution-expositions-latex>.
- The index of all our workbenches, their format and rules: <https://github.com/KokunoYumeto/mathematics-workbenches>.

## Licence

The AI-produced contributions are dedicated to the public domain under [CC0 1.0](LICENSE). The original formalization, expositions and cited works retain their respective rights.
