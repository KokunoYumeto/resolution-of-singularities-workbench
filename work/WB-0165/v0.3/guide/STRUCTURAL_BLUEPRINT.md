# Structural and Editorial Reorganization Blueprint for `RES_HUMAN_1`

**Scope:** Editorial and structural blueprint for turning the 1,900-page, 225-chapter chronological working volume (`RES_HUMAN_1_C3` checkpoint 09, `TOME.pdf`, 10 December 2026) into a logically ordered, non-redundant, zero-information-loss **Six-Book Monograph** grounded in the human mathematical literature.

**Authorship & Epistemic Notice:** Written by **Gemini 4 Neon (Google) at extra high effort** (10 December 2026) from a machine-verified chapter-by-chapter audit of `RES_HUMAN_1_C3_checkpoint_09.zip` (produced by **GPT-6 Astra (OpenAI), ChatGPT Pro mode**). The underlying formal mathematics belongs solely to the **anonymous author** of the 6 December 2026 Lean 4 library `Resolution` (posted without claim by Bhargav Bhatt and János Kollár). **No human has checked this blueprint or the underlying working proof.** Dedicated to the public domain under **CC0 1.0 Universal**.

---

## 1. The Editorial Problem: Complete Proof, Reverse-Chronological Assembly

At `RES_HUMAN_1_C3` checkpoint 09 (10 December 2026, 19:31 UTC), the coarse mathematical reconstruction of all **49 omitted mechanisms** across the five initial expositions is complete at stated scope (49/49 proved with AI nonwriter checks, 0 open rows, 0 overfull boxes, 0 missing characters). The bound working volume `TOME.pdf` stands at **1,900 pages** (`TOME_WITH_HIS_TEXT.pdf`: 1,902 pages), **225 chapters**, and **1,913 registered statements** (1,007 lemmas, 633 theorems, 183 propositions, 64 corollaries, 33 definitions, 5 remarks across 7.14 MB of chapter LaTeX).

However, `TOME.tex` was assembled in **reverse chronological authoring order** across five disjoint strata, which makes linear reading needlessly difficult even for an expert mathematician:

| Current Location in `TOME.tex` | Pages | Ch. Count | File Prefix | Source Bytes | What Is Actually Inside |
|---|---:|---:|---|---:|---|
| *(Unlabelled opening block — no `\part`)* | 14–684 | 50 | `01_tangent`..`50_gaussring` | 2,911,703 | Newest C3 chapters (`PFF`/`PF`/`SC`/`SCF`, `MC-*`, `OV-I01..I08`, `OV-D01..D17`, `FF-14.14-B`, Packs 003–005 supplements) |
| **Parts I–IV** | 685–947 | 34 | `earlier_01`..`35` | 979,630 | C2 component chapters (`PFF`, `PF`, `SC`, `FF`, `OV-J01..J04`, embedding estimates) |
| **Parts V–XIV** | 948–1713 | 121 | `prior_000`..`156` | 3,248,243 | C1 chapters (substitution rings, ground frames/hulls, Taylor pairs, Henselian charts, moving ground, separation, word systems, descent, prescribed ground) |
| **Part XV** | 1714–1752 | 9 | `prior_026`..`045` | 141,761 | **Historical / superseded / comparison drafts** (`Comparison. ...`, 50 environments) embedded inside the main numbered chapter stream |
| **Part XVI** | 1753–1897 | 11 | `fields_01`..`11` | 475,009 | **Foundational early-field arguments** (91 recovered entries: large valued fields, nearly orthogonal bases, virtual coordinates, radicial towers) buried at the very end |

Four specific structural frictions follow directly from this authoring history (echoing `GATES.md` items 6–8):

1. **Inverted logical dependency:** A reader opening page 14 immediately hits advanced C3 closures (`Moving a point inside its fibre`, `Taylor layers and the normal form`), whose basic definitions and early-field lemmas sit **1,740 pages later** in Part XVI (Chapters 215–225) and Parts V–VII (Chapters 85–105).
2. **671-page unlabelled front block:** Chapters 1–50 span five completely different subfields (char-$p$ polynomial families, mixed-characteristic tilting, functorial jet resolution over $\mathbb{Z}$, semistable local uniformization, and global semistable reduction) with no `\part` dividers.
3. **Fragmented multi-chapter splits:** Single mathematical units are scattered across distant parts:
   - `PFF` / `PF` is split across **six** separated zones (Ch. 1–6, Ch. 8; Part I Ch. 51–69; Part IV Ch. 80–84; Parts VI–VII Ch. 87–105; Part XI Ch. 141–147; Part XVI Ch. 215–225).
   - `SC` / `SCF` is split across **five** separated zones (Ch. 7; Part II Ch. 70–73; Parts VIII–IX Ch. 106–137; Parts XII–XIV Ch. 148–205).
   - `FF-14.14-B` appears in Ch. 48 (p. 667), Ch. 74 (p. 807), and Ch. 139 (p. 1448).
   - `OV-D16` (scheme blowup) is split between Ch. 39 (p. 568) and Ch. 49 (p. 675); `OV-D17` (residue char 0) is split between Ch. 38 (p. 562) and Ch. 50 (p. 679).
   - `OV-D01`–`OV-D09` (Section 7) are ordered Ch. 27, 28, 29, 30, 31, 32, 33, 34 rather than dependency order (D09 differentials before D02 wild 1-variable step; D01 transfer at the end of Theorem F).
4. **Local definition/macro repetition & unisolated historical drafts:** Independent `earlier_*` and `prior_*` chapters repeatedly restate standing objects (frames, links, chains of formal flows, stable ideals, wound frames, log charts, form descent) and locally redefine macros (`\expandafter\def\csname R\endcsname...`). Meanwhile, Part XV (Ch. 206–214) houses explicitly superseded/comparison drafts and counterexamples to weakened formulations inside the main chapter numbering.

---

## 2. Guiding Editorial Principles (Zero Loss of Information, Zero Cliff Notes)

To make a 2,000-page proof genuinely readable without sacrificing completeness, reorganization must obey four non-negotiable rules:

1. **Zero proof deletion and zero "Cliff Notes" condensation.** Every proved lemma, proposition, theorem, and corollary in `TOME.tex` survives in full with its complete proof. Economy means *removing navigational friction, duplicated boilerplate definitions, and chronological fragmentation* — never summarizing proofs away.
2. **Strict bottom-up logical order across six modular Books.** Every chapter depends only on the Prologue and earlier Books/chapters (with explicit forward pointers only for motivation). A specialist in mixed characteristic or semistable reduction can open Book IV or Book VI directly using the Prologue's Standing-Definitions Registry as a black-box interface.
3. **One canonical Standing-Definitions & Notation Registry.** Every recurring mathematical structure is defined *once* in the Prologue with a fixed symbol and cross-reference tag. Individual chapters invoke those tags rather than repeating two-page setup blocks, while preserving any chapter-specific auxiliary notations locally.
4. **Strict separation of Canonical Spine vs. Archive Appendix vs. Provenance & Lean Concordance:**
   - **Main text (Books I–VI):** Clean mathematical prose grounded in human terminology and human citations, without raw Lean module paths cluttering theorem proofs.
   - **Appendix A (Historical, Superseded, and Negative-Control Archive):** Preserves Part XV (Ch. 206–214) and all counterexamples to weakened/failed formulations verbatim, clearly demarcated so a reader never mistakes a refuted/comparison draft for an active step.
   - **Appendix B (Human-Literature Grounding & Classical-Input Ledger):** Consolidates all 244 verified rows of `LITERATURE.tsv` and `CLASSICAL_INPUT_GATES.tsv`.
   - **Appendix C (*Things the AIs Noticed That May Be Worth a Human Look*):** Captures literature discrepancies, hidden proof techniques, and open interfaces without distracting from the main proof spine.
   - **Appendix D (Machine-Verified Lean 4 Concordance & AI Check Trail):** Maps every theorem label to exact `file:line` Lean declarations and audit events.

---

## 3. Master Six-Book Logical Architecture (Complete 225-Chapter Mapping)

Every single one of the 225 chapters in `checkpoint_09` `TOME.tex` maps unambiguously to an exact slot below (**225/225 accounted for, 0 dropped**):

### Prologue — Orientation, Headline Theorems, and Shared Infrastructure
- **P.1 Global Reader's Guide & Dependency DAG** (`READERS_GUIDE_V2.pdf`).
- **P.2 Adopted Headline Theorems A–M** (`paper/ADOPTED_HEADLINE_STATEMENTS.tex` + `paper/EXPOSITION_INTRO_SENTENCE.tex` + `paper/FINDINGS.tex`).
- **P.3 Master Standing-Definitions & Notation Registry:** Canonical definitions of (1) valuation conventions, real Hahn fields, defect, corank, and thickness; (2) frames, normalized links $\mathcal{L}$, chains of formal flows, stable ideals, and property **(R)**; (3) orthonormal flag frames, Taylor polydisc hulls, and wound/unwound states; (4) Cohen bases, toric adic charts, double charts, and tilt windows; (5) Frobenius-truncated jets, block frames, and labelled boundaries; (6) discrete forms over $\mathcal{O}_{\overline{F}}$, log charts, and semistable models.

### Book I — Equal-Characteristic-$p$ Valuation Theory & Approximate Additive Flows (`PF` and `PFF`)
*Total: 69 chapters (current ~615 pp.). Self-contained analytic engine over perfect and $F$-finite fields.*

- **Part I.1 — Large Valued Fields, Substitution Rings & Nearly Orthogonal Bases (14 ch. + `pff_implies_pf`):**
  - Current **Part XVI** (Ch. 215–225: `fields_01`..`fields_11`, pp. 1754–1897) — *moved from the very end to the very start!*
  - Current **Part V** (Ch. 85–86: `prior_000`, `prior_005`, pp. 949–961 — finite-parameter substitution rings & Weierstrass division).
  - Current **Ch. 51** (`earlier_01_pff_fibre_valued`, p. 686 — isometric amalgamation of valued fields, with `HISTORICAL_NOTES.tex` / `HISTORICAL_EXAMPLES.tex` on Ben Yaacov, Sambale, and Stacks `07P2`).
- **Part I.2 — Ground Frames, Polynomial Hulls & Pairs of Taylor Maps (24 ch.):**
  - Current **Part VI** (Ch. 87–95: `prior_064`..`prior_087`, pp. 963–1035 — orthonormal frames, Tate spanning, flag enlargement).
  - Current **Part VII** (Ch. 96–105: `prior_061`..`prior_097`, pp. 1037–1118 — deck transport, block norms, virtual coordinates, isometric Taylor realization).
  - Current **Part IV** (Ch. 80–84: `earlier_31_diagonal`..`earlier_35_relations`, pp. 910–947 — estimates for pairs of embeddings, ultralimits, matrix stability).
- **Part I.3 — Artin–Schreier Fibre Towers, Triangular Actions & Terminal Obstruction (31 ch.):**
  - Current **Part XI** (Ch. 141–147: `prior_115`..`prior_132`, pp. 1463–1491 — polynomial separation & compactness).
  - Current **Part I** (Ch. 52–69: `earlier_02`..`earlier_19_pf`, pp. 689–774 — Artin–Schreier towers, finite fibres, deck inputs, descent for polynomial families, `PFF` $\Rightarrow$ `PF`).
  - Current **Ch. 1–6 & Ch. 8** (`01_tangent`..`06_terminal`, `08_families`, pp. 14–171, 225–232 — unified simultaneous deck action, normal form, countable arc reduction, triangular action on bounded relations, terminal Gauss obstruction, final `thm:c3-pff` & `cor:c3-pf`, plus van der Put Prop. 7.3 & Kedlaya–Kuhlmann comparisons).

### Book II — Flow-Compatible Stable Charts & $F$-Finite One-Variable Resolution (`SC`, `SCF`, `FF-*`, Theorem M)
*Total: 80 chapters (current ~720 pp.). Supplies local patching axioms (P4)/(P8) and $F$-finite local uniformization.*

- **Part II.1 — Hahn Fields, Finite Word Systems & Henselian Stable Charts (34 ch.):**
  - Current **Part XII** (Ch. 148–166: `prior_040`..`prior_144`, pp. 1493–1562 — Hahn completeness, additive polynomials, absorbing/balanced words, global word action).
  - Current **Part VIII** (Ch. 106–120: `prior_048`..`prior_068`, pp. 1120–1197 — Henselian geometry of stable charts, flow letters, density of value group; *apply pending heading fix on Ch. 107 `lem:sc32-etale-presentation`*).
- **Part II.2 — Descent Through Finite Charts & Moving Ground Fields (41 ch.):**
  - Current **Part XIII** (Ch. 167–188: `prior_100`..`prior_156`, pp. 1564–1648 — descent through finite charts, stabilization at corank zero).
  - Current **Part XIV** (Ch. 189–205: `prior_102`..`prior_154`, pp. 1650–1713 — extensions with prescribed ground).
  - Current **Part IX** (Ch. 121–137: `prior_006`..`prior_099`, pp. 1199–1441 — moving the ground field, pushed valuation & Jacobian, uniform group laws).
  - Current **Part II** (Ch. 70–73: `earlier_21`..`24`, pp. 776–805 — unit-ball monomialization, stable toric refinement, invariant Henselizations).
  - Current **Ch. 7** (`07_charts`, pp. 172–224 — final `SC` & `SCF` theorems `thm:c3-ordinary-axes`, `cor:c3-all-ground-stabilization`).
- **Part II.3 — $F$-Finite One-Variable Step, Chart Steps & Forward Stability (5 ch. $\to$ 3 merged chapters):**
  - Current **Ch. 75** (`earlier_27_ff_chart_steps`, pp. 833–845 — `FF-14.5-CHART`).
  - Current **Ch. 74** + **Ch. 138** (`earlier_26_ff_closure_factorization`, `prior_025`, pp. 807–832, 1443–1447 — `FF-14.8-FACTORIZATION` & `FF-14.14-A`).
  - Current **Ch. 139** + **Ch. 48** (`prior_062` + `48_forward`, pp. 1448–1455, 667–674 — `FF-14.14-B` full unconditional forward stability & chain iteration; consolidate into one clean chapter!).

### Book III — Weak Factorization & Birational Cobordism in Characteristic $p$ (`OV-J01`–`OV-J04`, Theorem J)
*Total: 4 chapters (current 62 pp.). Clean, modular, almost publication-ready as-is; simply put the combinatorial base first!*

- **Ch. III.1:** Toric Weak Factorization via Projected Circuits (current **Ch. 79**, `earlier_31_ov_j04`, pp. 896–908 — `OV-J04`).
- **Ch. III.2:** Principalization & the Toroidalizing Tower (current **Ch. 76**, `earlier_28_ov_j01`, pp. 846–866 — `OV-J01`).
- **Ch. III.3:** Barycentric Towers & Wall Zigzags (current **Ch. 77**, `earlier_29_ov_j02`, pp. 867–882 — `OV-J02`).
- **Ch. III.4:** Ordinary Blowups Realizing Normalized Models (current **Ch. 78**, `earlier_30_ov_j03`, pp. 883–895 — `OV-J03`).

### Book IV — Mixed-Characteristic Local Log Principalization (`MC-*`, Theorems A–C, K–L)
*Total: 11 chapters (current 152 pp.). Already cleanly ordered inside Ch. 9–18; append the characteristic-zero Temkin bridge.*

- **Ch. IV.1–IV.2:** Toric Adic Charts & Simultaneous Divisor Induction (current **Ch. 9–10**, `09_adic`–`10_divisors`, pp. 233–265 — `MC-TORIC-ADIC`, `MC-COMPONENT-FRAMES`).
- **Ch. IV.3–IV.4:** Over-Base Tilting & the Window Dictionary (current **Ch. 11–12**, `11_mixed`–`12_window`, pp. 266–306 — `MC-OVERBASE-TILT`, `MC-WINDOW-DICTIONARY`).
- **Ch. IV.5–IV.6:** Polydisc Sections & Germ Dictionaries (current **Ch. 13–14**, `13_sections`–`14_gauss`, pp. 307–333 — `MC-POLYDISC-SECTIONS`, `MC-GERM-DICTIONARIES`).
- **Ch. IV.7–IV.8:** Torus-Quotient Descent & Contraction Towers (current **Ch. 15–16**, `15_torus`–`16_towers`, pp. 334–357 — `MC-TORUS-DESCENT`).
- **Ch. IV.9–IV.10:** Interpolating Ideals & Local Chart Towers (current **Ch. 17–18**, `17_interpolation`–`18_local`, pp. 358–378 — `MC-INTERPOLATING-IDEALS`, `MC-LOCAL-CHART-TOWER`).
- **Ch. IV.11:** Characteristic-Zero Classical Inputs & Global Assembly Bridge (current **Ch. 140**, `prior_070`, pp. 1456–1461 — `A-TEMKIN` / `I09` Temkin bridges feeding Theorems A, B, C, K, L).

### Book V — Functorial Resolution over Perfect Fields & over $\mathbb{Z}$ (`OV-I01`–`OV-I08`, Theorem I)
*Total: 8 chapters (current 115 pp.). Already in exact logical dependency order inside Ch. 19–26!*

- **Part V.1 — Perfect Fields of Characteristic $p$:** Noncommuting Block Frames (**Ch. 19**, `OV-I04`), Arcs, Smooth Maps & Frame Quotient (**Ch. 20**, `OV-I01`, plus Witt-norm supplement), Frobenius-Truncated Jets (**Ch. 21**, `OV-I02`), Canonical Local Centres (**Ch. 22**, `OV-I03`).
- **Part V.2 — Over $\operatorname{Spec} \mathbb{Z}$ & Corollaries:** Coloured Boundary Principalization, Smooth Equivariance & Grothendieck §9.5 Radicial Descent (**Ch. 23**, `OV-I05`), Integer Window Ideals (**Ch. 24**, `OV-I06`), First-Order Witt Lifts (**Ch. 25**, `OV-I07`), and 54-Step Logarithmic Descent (**Ch. 26**, `OV-I08`).

### Book VI — Semistable Reduction over Every Discrete Valuation Ring (`OV-D01`–`OV-D17`, Theorems D–G)
*Total: 23 chapters (current 146 pp. in `TOME.tex`, plus our 8 standalone human-readable Section 8 expositions totalling 310 pp.). Reordered strictly bottom-up along the S0 $\to$ S7 pipeline!*

- **Part VI.1 — Semistable Local Uniformization over Algebraically Closed Valued Fields (Theorem F, 8 ch.):**
  *Reordered from current Ch. 27–34 into strict mathematical dependency order:*
  1. Differentials of Valuation Rings & Cartier Smoothness (current **Ch. 32**, `32_differentials` — `OV-D09`).
  2. Approximate Flows, Overconvergence & Weierstrass Slices over Valued Grounds (current **Ch. 29–30 & Ch. 28**, `29_additive`, `28_models`, `30_slice` — `OV-D03`, `OV-D04`, `OV-D05`).
  3. Terminal Pairs in the Thin & Narrow Cases (current **Ch. 31**, `31_terminal` — `OV-D06`, `OV-D07`).
  4. Wild One-Variable Induction & Tilt Transfer (current **Ch. 33–34**, `33_wild`, `34_tilt` — `OV-D02`, `OV-D08`).
  5. Monomial-to-Étale Semistable Chart Transfer (current **Ch. 27**, `27_semistable` — `OV-D01`).
- **Part VI.2 — Residue-Characteristic-$p$ Global Pipeline over $\mathcal{O}_{\overline{F}}$ (13 ch. $\to$ 7 clean unified chapters):**
  *Strictly ordered S0 $\to$ S1 $\to$ S3/S4 $\to$ S2 $\to$ S5 $\to$ S6–S7, directly cross-linked to our standalone Track B human expositions `expositions/OV_D10..D16_HUMAN_EXPOSITION.pdf`:*
  1. **S1 — Finite Normalization & Gauss-Ring Finiteness over Non-Excellent Bases (`OV-D14`):** First half of current **Ch. 40** (`40_descent`, `thm:c3-d14-*`).
  2. **S3/S4 Foundation — Discrete Form Frames, Toroidalization & Gauss Charts (`OV-D10` + `OV-D12`):** Current **Ch. 35**, **Ch. 41**, **Ch. 45**, **Ch. 46**.
  3. **S3/S4 Vertical Step — Vertical Dilatations & Residue-Field Resolution (`OV-D11`):** Current **Ch. 36** (`36_vertical`).
  4. **S3/S4 Patching — Wall Slices, Radius Cubes & Sector Extension (`OV-D10`):** Current **Ch. 42**, **Ch. 43**, **Ch. 44**, **Ch. 47** (incorporating the rank-restricted slice-down theorem `thm:d10-rank-restricted-fill` from Pack 12 `in_010`!).
  5. **S3/S4 Global Output — Valuative Test & Good Normalized Blowups (`OV-D13`):** Current **Ch. 37** (`37_valuations`) + `thm:c3-d13-refine` from **Ch. 47**.
  6. **S2/S5 — KMW Subdivision (`D18`) & Directed Form Descent to Finite Extensions (`OV-D15`):** Second half of current **Ch. 40** (`40_descent`, `prop:c3-d15-compose`, `thm:c3-d15-small`, plus Pack 005 supplements).
  7. **S6–S7 — Componentwise Realization by One Ordinary Scheme Blowup (`OV-D16`):** Merge current **Ch. 39** (`39_scheme`) and **Ch. 49** (`49_forms`) into a single unified chapter (retaining the `overview.tex` §8.3.6(iv) reversed-inclusion correction).
- **Part VI.3 — Residue-Characteristic-$0$ Branch: Kummer Normalization & Gauss-Ring Defectlessness (`OV-D17`, 2 ch. $\to$ 1 unified chapter):**
  - Merge current **Ch. 38** (`38_kummer`) and **Ch. 50** (`50_gaussring`) into a single self-contained chapter paired with `expositions/OV_D17_HUMAN_EXPOSITION.pdf`.

### Appendices (Protecting the Main Spine While Preserving 100% of Information)
- **Appendix A — Historical Formulations, Comparisons & Negative Controls (9 ch.):** Current **Part XV** (Ch. 206–214: `prior_026`..`prior_045`, pp. 1715–1752) moved cleanly out of the main numbered chapter stream, together with `FINITE_CONTROLS.json` summary tables. Zero text deleted; every counterexample preserved.
- **Appendix B — Human-Literature Grounding & Classical-Input Ledger:** Complete 244-row bibliography from `LITERATURE.tsv` (103 non-Stacks human/project rows + 141 verified Stacks tags) and `CLASSICAL_INPUT_GATES.tsv` (`A-TEMKIN` closed, `I09` closed, `D18` KKMS Ch. II §1 Defs. 5–6 open primary-access check).
- **Appendix C — *Things the AIs Noticed That May Be Worth a Human Look*:** Companion document `THINGS_FOR_HUMANS_TO_LOOK_AT.pdf`.
- **Appendix D — Machine-Verified Lean 4 Concordance & Check Ledger:** Concordance mapping every theorem label to exact `file:line` Lean declarations and AI review receipts (`CHECK_EVENTS.tsv`, `PROVENANCE_PENDING.tsv`).

---

## 4. Concrete Deduplication & Merge Rules (What to Merge vs. What to Keep)

| Category | Concrete Chapters in `cp09` | Recommended Action | Why |
|---|---|---|---|
| **Safe structural merges (same proof split by intake timing)** | Ch. 38 + Ch. 50 (`OV-D17`); Ch. 39 + Ch. 49 (`OV-D16`); Ch. 40 split (`OV-D14` vs. `OV-D15`); Ch. 48 + Ch. 139 (`FF-14.14-B`) | **Merge / split cleanly** along mathematical boundaries | Ch. 49–50 were appended at the end of Ch. 1–50 solely because Packs 003–004 arrived late; merging restores mathematical unity without dropping a single lemma. |
| **Repeated local boilerplate** | Local `\def` blocks & restated definitions across `earlier_*` and `prior_*` (`GATES.md` item 7) | **Hoist to Prologue P.3** + single global preamble | Eliminates dozens of pages of repetitive setup while keeping every chapter's theorem statements self-contained via hyperlink. |
| **Historical / comparison / refuted drafts** | Part XV (Ch. 206–214, `prior_026`..`045`) | **Relocate to Appendix A** (do NOT delete) | Keeps the main spine strictly forward-logical while preserving full provenance and counterexamples to failed relaxations. |
| **Genuine parallel / alternative proofs** | (1) `OV-D14`: Temkin reduced-fibre normalization vs. Gauss-ring normalization; (2) `PFF`: elementary vs. Milne/Brion unipotent polynomiality; (3) Sec. 9 perfect-field vs. Sec. 5 $F$-finite engines | **KEEP BOTH** with explicit cross-references | Distinct mathematical proofs have independent value (e.g., Gauss-ring defectlessness in `OV-D14`/`OV-D17` avoids importing Temkin's relative curves theorem). |

---

## 5. Human-Literature Grounding Map Across All 49 Mechanisms

To situate the anonymous Lean proof firmly inside existing human mathematics (distinguishing direct citations, adapted methods, and genuinely new constructions), every major proof block maps onto the verified human literature (`LITERATURE.tsv`, 244 rows) as follows:

| Proof Block (Rows) | Direct Human Theorems Imported | Nearest Human Literature Compared / Generalized | Genuinely New / Reconstructed in the Anonymous Proof |
|---|---|---|---|
| **Book I: `PF` & `PFF`** (`WB-0165.001, 003, 047–051`) | Poonen (1993) maximally complete fields; Bosch (2014) §2.2 Tate algebras & maximum principle; Ben Yaacov (2014) Thm. 9 valued tensor norm (repaired for incomplete base); Boucksom–Eriksson (2021) Lem. 1.12; Conrad AV notes; Milne (2022) Thm. 17.64 & Brion (`splitsolvable`) unipotent orbits; Sambale (2026) Thm. 9.7 formal inverse; Stacks `07P2` (fixed), `090W`; Lipshitz (2000) context | Hasse & F. K. Schmidt (1937) higher derivations; Kiehl (1969) near-orthogonal $p$-bases; van der Put (1973) Prop. 7.3 (sharp $\alpha^{n(p-1)}$ bound proved); Matsumura (1982) & Hoffmann–Kowalski (2014) exact Hasse integration; Kuhlmann (2010, 2018); Kedlaya (2016); Poineau (2013); Scholze (2026); Crachiola–Makar-Limanov (2005); Ein–Lazarsfeld–Mustaţă (2004) arc order | Simultaneous universal deck transformation on Taylor fibres; 13-input descending induction on Taylor polydisc hulls; visible-line vs. formal-flow flat dichotomy; Artin–Schreier infinite-deck polynomial family; terminal Gauss obstruction excluding wound frames; finite-parameter substitution-ring Weierstrass division. |
| **Book II: `SC`, `SCF`, `FF-*`** (`WB-0165.002, 004–008`) | Abramovich–Temkin (2017) Thm. 4.5.1 torification; Artin approximation / G-ring algebraization (Stacks); Bosch–Güntzer–Remmert (1984) §5.3.3; Kuhlmann (2010) Generalized Stability Theorem | Knaf–Kuhlmann (2005) & Cutkosky (2022) Abhyankar local uniformization; Temkin (2013) inseparable local uniformization; Cutkosky (2015) counterexamples (scope control); Elliott (2012); Sharifi | Equivariant flow-letter absorption calculus over real Hahn fields $\kappa((t^\mathbb{R}))$; pushed valuation & Jacobian dropping corank; all-ground stabilization over moving $F$-finite grounds; forward-stable monomial-fraction closure transport (`FF-14.14-B`) & absolute Elkik–Tougeron algebraization. |
| **Book III: `OV-J01..J04`** (`WB-0165.026–029`) | Włodarczyk (2003, 2020) $\mathbb{G}_m$-cobordism & barycentric marking; Morelli-style $\pi$-desingularization (self-contained) | Abramovich–Karu–Matsuki–Włodarczyk (2002) char-$0$ weak factorization; Nizioł (2006) toroidal log blowups | Positive-characteristic toroidalizing towers using log-monomial principalization; `SncSimplicial` global orthant embedding avoiding non-embeddable conical gluing; full model-to-scheme realization of normalized Rees blowups; self-contained circuit-exchange toric weak factorization. |
| **Book IV: `MC-*`** (`WB-0165.009–017`) | Scholze (2011) Prop. 3.8 perfectoid tilt; Scholze–Weinstein (2020) Thm. 6.2.11 primitive ideals; Bhatt–Morrow–Scholze (2019) Lem. 3.2–3.3 Teichmüller lifts; Abramovich–Temkin (2017) Thm. 4.5.1; Hochster–Jeffries (2024) Lem. 4.6–4.7; Temkin (2012, 2017) `A-TEMKIN` (char-$0$ branch) | Dine–Ishizuka (2024) Thm. 3.5 ideal tilting; Saito (2022) & Takeuchi (2026) Frobenius–Witt differentials; Kollár (2019) toroidal hulls; Nizioł (2006); Fantini (2018); Temkin (2017) metric uniformization; Scholze MO 387531 | Zero-induction mixed-characteristic principalization importing all inductive strength from char $p$ via over-base tilt frames, double charts, window dictionary W1–W4, polydisc sections, Schwarz-contraction interpolating ideals, and $p$-derivation local chart towers. |
| **Book V: `OV-I01..I08`** (`WB-0165.018–025`) | Temkin (2017) Thm. 1.1.11 (`I09` char-$0$ functorial bridge); Temkin (2011) §5.1 smooth-atlas lifting; Abramovich–Temkin (2017) Thm. 4.5.1; Włodarczyk (2020) §§4.3–4.5; Bell–Ghioca–Reichstein (2014) Rosenlicht separation; Kedlaya (2013/2015) Witt quotient norms (repaired at Lem. 5.10); Grothendieck SGA 7 I §9.5 (`Grot34`) | Bierstone–Milman (2007); Cossart–Jannsen–Saito (2013); Cossart–Piltant–Schober (2026); Denef–Loeser (1998) & Ein–Mustaţă (2008) jet schemes; Brion (2026 `env.pdf`) non-smooth obstruction; Martínez-Núñez (2026) | Invariant-free strict-length ($\le \dim V$) functorial resolution via Frobenius-truncated jets, frame-groupoid orbit quotients, noncommuting block frames, coloured Laurent boundary principalization, ball-stable integer window ideals, first-order Witt lifts, and 54-step log descent over $\mathbb{Z}$. |
| **Book VI.1: `OV-D01..D09`** (`WB-0165.030–038`) | Scholze (2011) Lem. 3.4 & Thm. 3.7 tilting; BMS (2019) Lem. 3.2–3.3; Bouis (2023) Cartier smoothness of valuation rings; Kuhlmann (2010) Generalized Stability; Marker (2018) valued-field model theory (repaired at Lem. 3.22 for char $p$) | Temkin (2013) inseparable local uniformization; Temkin (2017) $p$-alterations | Semistable local uniformization (Theorem F) over algebraically closed countably valued fields of residue char $p$: thin/narrow vs. broad splitting, valued-ground additive flows, overconvergent models, Weierstrass slices, wild one-variable potential, and 5-stage untilting. |
| **Book VI.2–VI.3: `OV-D10..D17`** (`WB-0165.039–046`) | Temkin (2010) `arXiv:0707.3953v3` Thm. 3.5.5 reduced-fibre normalization (`OV-D14`); Abramovich–Temkin (2017) Thm. 4.5.1 torification; Nagata (1966) & Raynaud–Gruson (1971) finite presentation over valuation rings; Swanson–Huneke (2006) §§5.2, 6.8 Rees/valuative criteria; Ambro (2015) Prop. 3.7 & Thm. 3.8 tame Kummer covers (`OV-D17`); KKMS (1973) Ch. III (`D18`, open documentary check of Ch. II §1 Defs. 5–6); Stacks `02VL`, `02VN`, `03GE`, `054L`, `00NQ`, `025N` | Temkin (2011) `0804.2843v2` relative RZ spaces (Lem. 3.4.6 chart cover noted); Temkin (2016) `1503.05729` altered LU; ALPT (2019) `1806.09168v3` polystability (Thm. 5.2.11 chart map noted); ALT (2019) `1810.03131v2`; Ulirsch (2016) Lem. 4.2 Gauss retract; de Jong (1996) §6 alterations; HPPS (2017) & Liu (2021) unimodular triangulations; Qing Liu MO 83647 (non-excellent DVR control) | Non-excellent DVR avoidance via conductor descent from $\mathcal{O}_{\overline{F}}$; imperfect-base characteristic-free log-Hasse monomiality; rank-restricted high-rank open-tube strictness & maximal $\mathbb{Q}$-independent slice-down; weighted $(4e\ell_k,3e\ell_k,2e,L_c)$ vertical dilatations propagating equal-char resolution from $Y_\xi^\nu$; self-contained Gauss-ring defectlessness & direct étale Kummer models in res. char 0; componentwise ordinary blowup realization. |

---

## 6. Actionable Execution Roadmap for `RES_HUMAN_1_C3` (`GATES.md` Items 6–8)

1. **Immediate (No Re-proving Required):**
   - Add explicit `\part` headers around Chapters 1–50 (splitting them cleanly into Books I/II/IV/V/VI blocks) or reorder `\input{chapters/...}` directly in `TOME.tex` into the **Six-Book + Appendix A** sequence above. Because LaTeX cross-references use symbolic `\label`/`\ref`, reordering `\input` lines preserves **100% of cross-references** with zero proof edits!
   - Relocate Part XV (`prior_026`..`prior_045`) after `\appendix` as **Appendix A: Historical Formulations and Comparisons**, removing the illusion that superseded drafts sit on the proof spine.
   - Apply the three small pending textual fixes already logged in `cp09` `REPORT.md`: (a) Ch. 107 heading (`lem:sc32-etale-presentation`: *finite presentation*, not *finite étale*); (b) insert Rayner (1968) support-family repair in Ch. 8; (c) incorporate Pack 12 (`in_010`) Theorem `thm:d10-rank-restricted-fill` closing the `normal/D10_JOINS.md` rank-restricted caveat in Ch. 47.
2. **Medium-Term Editorial Consolidation:**
   - Merge Ch. 38 + Ch. 50 (`OV-D17`), Ch. 39 + Ch. 49 (`OV-D16`), and Ch. 48 + Ch. 139 (`FF-14.14-B`), and split Ch. 40 cleanly into `OV-D14` (normalization) and `OV-D15` (form descent).
   - Extract the Prologue Standing-Definitions Registry (P.3) and replace local macro redefinitions in `earlier_*`/`prior_*` with a unified preamble.
3. **Remaining Open Documentary & Human Gates:**
   - Close `D18` in `CLASSICAL_INPUT_GATES.tsv` once a primary scan of KKMS (1973) Ch. II §1 Definitions 5–6 is verified directly.
   - Continue whole-statement human provenance auditing (`PROVENANCE_PENDING.tsv`) and prepare the corpus for human mathematician refereeing.
