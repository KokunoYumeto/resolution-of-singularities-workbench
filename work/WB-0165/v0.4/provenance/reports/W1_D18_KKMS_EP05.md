# Worker 1 Report — Closing Open Classical Gate `D18` (KKMS *Toroidal Embeddings I*, Ch. III) & Verifying `EP05` (*Valued Fields*, Ch. 3)

**Scope:** Human Provenance & Literature Grounding for `RES_HUMAN_1` / `WB-0165 v0.4`.
**Verification rule:** Every theorem number, section number, page number, Lean file/line anchor, and open-access URL below was directly verified from the local Lean 4 source (`Resolution/`), local monograph/C4 files, or downloaded open-access primary PDFs / HTML pages (and web catalog metadata where Springer monographs are paywalled). Unverified sub-locators inside paywalled books are explicitly marked rather than extrapolated.

---

## Executive Summary of Key Findings

1. **Major Lean Discovery for `D18` (`KnudsenMumfordWaterman`):**
   - The Lean codebase defines `KnudsenMumfordWaterman` in **two mathematically identical places**:
     1. `Desingularization/KnudsenMumfordWatermanTheorem.lean:41–53` (`Desingularization.ConeComplex.KnudsenMumfordWaterman`) — an abstract `Prop` interface consumed only by `NormalizationInGenericFiber.lean:74–75` and `SemistableReductionOfLogResolution.lean:168,170`.
     2. `Desingularization/SemistableReduction/StrictSemistability/KnudsenMumfordWaterman.lean:42–54` (`Desingularization.SemistableReduction.KnudsenMumfordWaterman.KnudsenMumfordWaterman`) — the live interface consumed across the entire semistable-reduction pipeline.
   - **Crucially, `KnudsenMumfordWaterman` is NOT an unproved Lean axiom on the public Theorem D chain:** it is **completely proved internally in Lean** at `Desingularization/SemistableReduction/KnudsenMumfordWaterman/KnudsenMumfordWaterman.lean:9` (`theorem knudsenMumfordWaterman`), across **67 Lean files (7,091 lines, 0 `sorry` / `axiom` / `admit`)**, implementing Knudsen's box-point / quadratic regular-triangulation / index-reduction proof (outlined in `exp_07_semistable.tex §8.1`, pp. 41–43).
   - **All three top-level public Theorem D theorems in `Resolution` pass the formally proved `knudsenMumfordWaterman`**: `Main.lean:126` (`semistableReductionResidueCharP` via `FormDescent/Toroidalization/EtaleLocallyStandardReduction.lean:8`), `SemistableReductionEveryDiscreteValuationRing.lean:9,12` (`semistableReductionResidueCharZero` / `semistableReductionTheorem` via `SemistableReductionOfLocalUniformization.lean:157`), and `Main.lean:141` (`semistableReductionFamilies` via `FamiliesOverCurves/SemistableFamilyOverCurve.lean:8–9`).
   - Thus `D18` is purely an **expositional / documentary gate**: the human expositions (`exp_07_semistable.tex` §8 Thm. 8.1, `ch6_13_d13_valuative_test_good_models.tex` Lem. `d13:lem:kmw-ramification`, `PART3A3.md` p. 2) invoke KKMS Ch. III externally, while C4 (`LITERATURE.tsv:134`, `KKMSD73`) only inspected the Springer TOC (omitting Ch. III pp. 109–164).

2. **Three Bibliographic / Citation Corrections Found in KKMS (*Toroidal Embeddings I*, Springer LNM 339, 1973):**
   - **`Theorem 11*` is in Chapter II §2 (p. 94)** (toroidal resolution of strict toroidal embeddings, verified verbatim in Abramovich–Wang `arXiv:alg-geom/9603018` p. 1), **NOT** in Chapter III.
   - **Chapter III's unimodular projective subdivision theorem is Chapter III §4, Theorem 4.1 ("Main Theorem", p. 161)**, with Knudsen's proof of projectivity/regularity at **Chapter III §2, Theorem 2.22 (pp. 147–151)** (verified verbatim in Haase–Paffenholz–Piechnik–Santos `arXiv:1405.1687v3` p. 64 fn. 4 and `exp_07_semistable.tex:1097,1108,1803`).
   - **The Semi-Stable Reduction Theorem is in Chapter II §3 (pp. 98–108)** (with Lemma 2 p. 103, verified verbatim in Abramovich–Karu `arXiv:alg-geom/9707012` p. 3 and Temkin `arXiv:1001.5433` §3.1.4 pp. 15–16), **NOT** "Ch. IV Theorem 21\*". Chapter IV (pp. 165–209) is *Further Applications* (whose §3 extends toroidal embeddings to schemes over a DVR $R$, e.g., `IV.3.II, p. 195` verified verbatim in Abramovich–Caporaso–Payne `arXiv:1212.0373` p. 21 Remark 5.1.1).
   - **Note on `back/appC_things_for_humans.tex:167`:** that appendix identifies `D18` with "KKMS 1973, Ch. II §1 Definitions 5–6" (pp. 69–71, which define conical polyhedral complexes with integral structure), whereas `CLASSICAL_INPUT_GATES.tsv:3` identifies `D18` with **Chapter III** (the subdivision theorem). Both should be cited distinctly: Ch. II §1 Defs. 5–6 for the *definition*, and Ch. III §4 Thm. 4.1 (with §2 Thm. 2.22) for the *theorem*.

3. **Critical Prose Slip Caught in `ch6_13_d13_valuative_test_good_models.tex:964`:**
   - Lemma `d13:lem:kmw-ramification`(1)(i) states that *"every simplex $s \in T_j$ is unimodular (its vertices form part of a $\mathbb{Z}$-basis of $\mathbb{Z}^{r_j}$) and satisfies $\ell_j(v) = c$ for all $v \in s$."*
   - For $c > 1$ and primitive $\ell_j$, vertices at height $c$ can **never** extend to a $\mathbb{Z}$-basis of $\mathbb{Z}^{r_j}$. Both Lean (`IsUnimodularAtHeight` at `StrictSemistability/KnudsenMumfordWaterman.lean:26–29`, `IsUnimodular` at `KnudsenMumfordWatermanTheorem.lean:25–28`), `exp_07_semistable.tex` Thm. 8.1 (L1100), and `PART3A3.md` (L60) state the **correct** condition: $s$ is a $\mathbb{Z}$-basis of $N_{j,c} \cap \operatorname{span}_{\mathbb{Q}}(s)$, where $N_{j,c} := \{x \in \mathbb{Z}^{r_j} \mid c \mid \ell_j(x)\}$.

4. **Complete Open-Access Closure of `D18`:**
   - **Adiprasito–Liu–Temkin (`arXiv:1810.03131v2`, Theorem 3.3, pp. 7–16)** proves projective (regular), face-compatible unimodular triangulation for any map $f : X \to B$ of finite lattice polytopal complexes. Specializing to $B = \{\mathrm{pt}\}$ (the height-$h_0$ slice of the base ray $\mathbb{R}_{\ge 0}$) makes Step 1 (which otherwise invokes `[KKMS73]` on $B$) **vacuous**, leaving Step 2 (`Lemmas 3.6, 3.8, 3.12`, pp. 8–16) as a **completely self-contained, open-access, peer-reviewed human proof** of the full complex + projectivity statement needed for `KnudsenMumfordWaterman` (after clearing ray heights by $h_0 = \operatorname{lcm}_{i, v \in V_i} \ell_i(v)$ as in `exp_07_semistable.tex:1108–1116`).
   - **Haase–Paffenholz–Piechnik–Santos (`arXiv:1405.1687v3`, Thms. 4.1, 4.5, §4.4 Cor. 4.18 & Thm. 4.19, pp. 63–64, 76–78)** gives an open-access, effective, regular (projective) proof for a **single** lattice polytope $P$ (not a complex).
   - **Gaku Liu (`arXiv:2112.04654v1`, Thms. 1.1–1.2, complex extension p. 3, §4.2 pp. 21–23)** proves face-compatible unimodular triangulation for complexes for **all sufficiently large** $c' \ge c$, but **explicitly omits regularity/projectivity** (p. 2), so it cannot alone discharge `IsStrictlyConcaveOn`.

5. **Verification & Open-Access Grounding of `EP05` (Engler–Prestel, *Valued Fields*, Springer, 2005, Ch. 3, pp. 57–84):**
   - Verified section structure and key theorem numbers via published Münster lecture notes (`Jahnke`, *An Introduction to Valued Fields*, pp. 12, 19, 25) and Marker's notes:
     - **§3.1 Chevalley's Extension Theorem:** Thm. 3.1.1 (Chevalley's Extension Theorem), Thm. 3.1.2 (valuation extension to field extensions), Thm. 3.1.3 (integral closure / valuation rings).
     - **§3.2 Algebraic Extensions:** Thm. 3.2.15 (Conjugation Theorem for arbitrary normal extensions — verified verbatim in Jahnke Fact 2.14, p. 12).
     - **§3.3 The Fundamental Inequality:** **Theorems 3.3.3 & 3.3.5** (Fundamental Inequality $\sum_{i=1}^r e_i f_i \le [L:K]$, with equality in residue char $0$ or finitely ramified mixed char — verified verbatim in Jahnke Fact 2.17, p. 12; Thm. 3.3.4 in the same sequence).
     - **§3.4 Transcendental Extensions** and **§3.5 Exercises** (Exercises 3.5.5–3.5.6 cited in Jahnke p. 19).
   - **Exact provenance role in `OV-D17` / `thm:c3-d17-gauss` (`ch6_16` Thm. B; Lean `GaussRingGalois.lean`, `GaussRingNoDefect.lean`):**
     - `d17:thm:B` does **not** invoke Engler–Prestel Ch. 3 §3.3 (or Ostrowski's theorem) as a dependency! It gives a self-contained character-determinant + $|G|$-term telescoping-sum + normalized-trace proof using only three elementary classical ingredients, all open-access verified:
       1. Valuation ring domination (`LocalSubring.exists_le_valuationSubring`, `GaussRingGalois.lean:79`) $\leftrightarrow$ **Stacks `00IA`** (Lem. 10.50.2), **Kuhlmann Ch. 4** Thm. 4.7 / Cor. 4.9, **Marker Ch. 3** Thm. 3.11, **EP05 §3.1** Thm. 3.1.1.
       2. Integral closure as intersection of dominating valuation rings (`IntegralityCriterion.lean:66`, `d17:lem:defect-prelims`(b)) $\leftrightarrow$ **Kuhlmann Ch. 4** Thm. 4.14 / Cor. 4.15, **Marker Ch. 3** Lem. 3.15, **EP05 §3.1** Thm. 3.1.3.
       3. Dedekind linear independence of monoid homomorphisms (`GaussRingGalois.lean:269`) $\leftrightarrow$ **Stacks `0CKK`** (Lem. 9.13.1).
     - **Open-access equivalents for EP05 Ch. 3 §3.3 (defectlessness in residue char $0$):** **Kuhlmann**, *Valuation Theory* (`bookch7.pdf` Thm. 7.49 pp. 28–29 Fundamental Inequality; `bookch11.pdf` Lem. 11.17 p. 7 Lemma of Ostrowski & **Thm. 11.23 p. 9** *"Every valued field of residue characteristic zero is a defectless field"*); **Marker** Ch. 3 Thm. 3.18 (p. 31), Thm. 3.24 (p. 34), Ch. 5 Thm. 5.14 (pp. 51–52); **Jahnke** Thms. 2.1, 2.8, 2.13, Facts 2.14 & 2.17 (pp. 5–12); **Chatzidakis** Thm. 3.25 (p. 33); **Bourbaki**, *Commutative Algebra* Ch. VI §8.

---

## Part 1: Complete Lean Inventory for `KnudsenMumfordWaterman` (`D18`)

### 1.1 Exact Declarations

| Item | File (under `Resolution/`) | Lines | Role |
|---|---|---|---|
| `ConeComplex.KnudsenMumfordWaterman` (with `ratCone`, `toRat`, `IsFace`, `IsCellComplex`, `IsUnimodular`, `IsUnimodularTriangulation`, `IsStrictlyConcave`) | `Desingularization/KnudsenMumfordWatermanTheorem.lean` | 5–53 (`def KnudsenMumfordWaterman` at L41–53) | Parallel abstract interface (`Prop`) |
| `KnudsenMumfordWaterman.KnudsenMumfordWaterman` (with `rationalCone`, `toRatVec`, `IsFaceOf`, `IsConicalPolyhedralComplex`, `IsUnimodularAtHeight`, `IsUnimodularTriangulation`, `IsStrictlyConcaveOn`) | `Desingularization/SemistableReduction/StrictSemistability/KnudsenMumfordWaterman.lean` | 5–54 (`def KnudsenMumfordWaterman` at L42–54) | Live `SemistableReduction` interface (`Prop`); mathematically identical to the above |
| **`theorem knudsenMumfordWaterman`** | `Desingularization/SemistableReduction/KnudsenMumfordWaterman/KnudsenMumfordWaterman.lean` | 9 | **Complete Lean 4 proof** of `Desingularization.SemistableReduction.KnudsenMumfordWaterman.KnudsenMumfordWaterman` |
| Supporting proof library | `Desingularization/SemistableReduction/KnudsenMumfordWaterman/*.lean` | **67 files, 7,091 lines, 0 `sorry`/`axiom`/`admit`** | `AdmissibleConeComplex.lean`, `ConeComplexes.lean`, `MidpointQuadraticDecrease.lean`, `BoxPointIndexDecrease.lean`, `IndexOneTriangulation.lean`, `IndexReduction.lean`, `TightSimplices.lean`, `IntegralTriangulation.lean`, etc. |

### 1.2 Every Consumer of `KnudsenMumfordWaterman` in `Resolution`

1. **Top-level public Theorem D theorems (ALL discharge `hK` with the proved `knudsenMumfordWaterman`):**
   - `Desingularization/SemistableReduction/FormDescent/Toroidalization/EtaleLocallyStandardReduction.lean:8` (`semistableReductionEtaleLocallyStandardOfResidueCharP` $\to$ `Desingularization/Main.lean:126` `semistableReductionResidueCharP`, and corollaries L129–139).
   - `Desingularization/SemistableReduction/SemistableReductionOfLocalUniformization.lean:152–157` (`strongSemistableReduction_residueCharZero_of_noDefect` $\to$ `SemistableReductionOfStrictLogResolution.lean:11,16` $\to$ `Desingularization/SemistableReductionEveryDiscreteValuationRing.lean:9,12` `semistableReductionResidueCharZero` & `semistableReductionTheorem`).
   - `Desingularization/SemistableReduction/FamiliesOverCurves/SemistableFamilyOverCurve.lean:8–9` (`semistableReduction_family` $\to$ `Desingularization/Main.lean:141` `semistableReductionFamilies`).
2. **Parameterized intermediate theorems (taking `hK : KnudsenMumfordWaterman` as an argument, later instantiated by the above):**
   - `SemistableReduction/FamilyLocalUniformization/FamiliesOverCurves/StrataComplexes/KnudsenMumfordWaterman.lean:57` (`knudsenMumfordWatermanFiniteFamily`: disjoint union of finitely many complexes).
   - `SemistableReduction/FamilyLocalUniformization/LevelModels/StableIdeals/RamifiedLevelTriangulation.lean:127` (`exists_isUnimodularConcaveTriangulation`).
   - `SemistableReduction/FamilyLocalUniformization/FamiliesOverCurves/FamilyOverCurveOfLocalUniformization.lean:30`.
   - `SemistableReduction/FamilyLocalUniformization/FamiliesOverCurves/SimultaneousSemistableReductionDefs.lean:26–27,67,71`.
   - `SemistableReduction/FamilyLocalUniformization/FamiliesOverCurves/PlacesAndEmbeddings/PlacesAtRamifiedLevels.lean:13`.
   - `SemistableReduction/FamilyLocalUniformization/FamiliesOverCurves/StrataComplexes/SimultaneousReductionOfPlaces.lean:8`.
   - `SemistableReduction/FamilyLocalUniformization/LevelModels/SemistableReductionCriteria/{ChartsAtValuationOfLocalUniformization.lean:17, HypothesesOfLocalUniformization.lean:68, SemistableReductionImplications.lean:17}`.
   - `SemistableReduction/FormDescent/Toroidalization/{ChartConstructionOfFormDescent.lean:87, SemistableReductionPropositions.lean:16, ToricResolution.lean:52,62}`.
   - `SemistableReduction/GroundFieldChange/SemistableRefinement/GoodModelRefinement.lean:8`.
   - `SemistableReduction/SemistableReductionOfLocalUniformization.lean:125,142`.
3. **Standalone abstract-interface files consuming `Desingularization.ConeComplex.KnudsenMumfordWaterman`:**
   - `Desingularization/NormalizationInGenericFiber.lean:74–75` (`toroidalRegularSemistable_of`).
   - `Desingularization/SemistableReductionOfLogResolution.lean:2,168,170` (`semistableReductionResidueCharZero_of`).

---

## Part 2: Verified Structure of KKMS (*Toroidal Embeddings I*, LNM 339, 1973)

**Citation:** G. Kempf, F. F. Knudsen, D. Mumford, and B. Saint-Donat, *Toroidal Embeddings I*, Lecture Notes in Mathematics **339**, Springer-Verlag, Berlin–Heidelberg–New York, 1973, viii+209 pp., DOI `10.1007/BFb0070318`.

Verified chapter/section layout (cross-checked across German library catalog TOC `hbz-nrw.de`, HPPS `arXiv:1405.1687v3`, ACP15 `arXiv:1212.0373`, AK00 `arXiv:alg-geom/9707012`, AW `arXiv:alg-geom/9603018`, Temkin `arXiv:1001.5433`):

- **Chapter I (pp. 1–52): Equivariant Embeddings of Tori**
  - §1 (B. Saint-Donat): *Affine Embeddings*
  - §2 (B. Saint-Donat): *General Embeddings* (incl. Lemma 1, p. 33 [AK00 p. 11]; Theorem 14, p. 52 [AK00 p. 17]; f.r.p.p. decompositions [ACP15 p. 5])
  - §3 (G. Kempf): *Cohomology and Convexity*
- **Chapter II (pp. 53–108): Semi-Stable Reduction** (D. Mumford)
  - §1: *Toroidal Embeddings. Definitions* — Lemma II.1.1 (p. 60 [ACP15 p. 32]), Definition 3 [AW p. 11], **Definitions 5–6 (pp. 69–71)** [AW p. 10; `appC` L167]: conical polyhedral complexes with integral structure.
  - §2: *Toroidal Embeddings. Theorems* — Definition 1 [AW p. 8], Theorem 1\* [AW p. 10], **Theorem 11\* (p. 94)** [AW p. 1]: canonical ideal sheaf / toroidal desingularization of strict toroidal embeddings.
  - §3: *Reduction of the Theorem to a Construction* (pp. 98–108) — states and reduces the characteristic-zero **Semi-Stable Reduction Theorem** over a curve to Chapter III's combinatorial subdivision theorem (incl. **Lemma 2, p. 103** [AK00 p. 3]; explicitly confirmed in Temkin `arXiv:1001.5433` §3.1.4 pp. 15–16 and `exp_07_semistable.tex:68`).
- **Chapter III (pp. 109–164): Construction of Nice Polyhedral Subdivisions** (F. Knudsen, with D. Mumford & A. Waterman; p. 109 credit verified verbatim in HPPS p. 63 fn. 3)
  - §1: *Definitions and Projective Subdivisions*
  - §2: *Some Examples of Projective Subdivisions* — **Example III.2.1** (barycentric subdivision [ACP15 p. 11]); **Theorem 2.22 (pp. 147–151)** (proof of projectivity/regularity [HPPS p. 64 fn. 4]).
  - §3: *Waterman Points* (box points [Liu21 p. 20]).
  - §4: *Statement and Proof of the Main Theorem* — **Main Theorem / Theorem 4.1 (p. 161)** (cited in `exp_07_semistable.tex:1097,1108,1803` and AK00 p. 21): existence of a positive integer $d$ and a projective (regular) simplicial subdivision of multiplicity $1$ (unimodular in the $\frac{1}{d}$-refined / $d$-dilated lattice) for any compact rational polyhedral complex with rational/integral structure.
- **Chapter IV (pp. 165–209): Further Applications** (D. Mumford)
  - §1: Torus actions / toroidal applications (note: library catalog OCR garbles the symbol in §1's title; omitted rather than guessed).
  - §2: *Tits' Buildings*
  - §3: *Extensions to Schemes over $R$* — incl. **`IV.3.II, p. 195`** (verified verbatim in ACP15 p. 21 Remark 5.1.1: equivalence of formal-completion and étale definitions for toroidal embeddings without self-intersection; extends toroidal embeddings to schemes over a DVR $R$).

---

## Part 3: Clause-by-Clause Match Table — Lean `KnudsenMumfordWaterman` vs. KKMS Ch. III Thm. 4.1 & Open-Access Proofs

All Lean line numbers refer to `Resolution/Desingularization\SemistableReduction\StrictSemistability\KnudsenMumfordWaterman.lean` (identical clauses in `Desingularization/KnudsenMumfordWatermanTheorem.lean` with line numbers shifted by $-1$).

| Clause | Lean Formal Statement (`StrictSemistability/KnudsenMumfordWaterman.lean`) | KKMS Ch. III §4 Thm. 4.1 (and §2 Thm. 2.22, Ch. II §1 Defs. 5–6) | ALT19 (`arXiv:1810.03131v2`, Thm. 3.3, $B=\{\mathrm{pt}\}$, pp. 7–16) | HPPS17 (`arXiv:1405.1687v3`, Thms. 4.1, 4.5, 4.19, pp. 63–78) | Liu21 (`arXiv:2112.04654v1`, Thms. 1.1–1.2, p. 1–3, §4.2) | Match / Subtle Discrepancies |
|---|---|---|---|---|---|---|
| **H0. Finiteness & disconnectedness** | `n : ℕ`, `r : Fin n → ℕ`, finite `V i : Finset (Fin (r i) → ℤ)`; no connectedness assumed (L13–15, 43–46) | Compact (hence finite) polyhedral complex (Ch. II §1 Def. 5, Ch. III §1, §4); disjoint unions of finite complexes are compact | Finite lattice polytopal / conical complex, explicitly allows disconnected complexes (§2.1, p. 3) | **Single** lattice polytope $P$ only (no multi-cell complex gluing) | Single integral polytope $P$ in Thms. 1.1–1.2; explicitly extends to finite polytopal complexes (p. 3) | **EXACT** for KKMS & ALT19 & Liu21 (complex version); **GAP** in HPPS17 (single polytope only) |
| **H1. Pointedness & positive height** | `∀ i, ∀ v ∈ V i, 0 < ℓ i v` (L16); `V i` integral vectors of varying heights `ℓ i v` | Compact rational polyhedral complex with integral affine structure (Ch. III §1, §4); obtained from a conical complex by slicing at a common multiple $h_0$ of ray heights (`exp_07` L1108–1114) | Lattice polytopal complex $X$ (slicing cones at common height $h_0$ as in §2.3.6 pp. 5–6 & `exp_07` L1108–1114) | Integral (lattice) polytope $P$ (requires clearing rational slice vertices by $h_0$) | Integral polytope / complex $X$ (requires clearing rational slice vertices by $h_0$) | **BRIDGE REQUIRED (verified):** Slicing at $h_0 = \operatorname{lcm}_{i,v} \ell_i(v)$ converts rational slices $\{\ell_i=1\}\cap\sigma_i$ into a lattice polytopal complex; proved cleanly in `exp_07_semistable.tex` pp. 40–41 |
| **H2–H3. Injective saturated face maps** | `Injective (g j i)` (L17) and `a ≠ 0 → (∃ y, g j i y = a • x) → ∃ y, g j i y = x` (L18) | Compatible integral structures: $N_\tau = N_\sigma \cap \operatorname{span}(\tau)$ (Ch. II §1 Def. 6, Ch. III §1) | $N_\tau = N_\sigma|_{\operatorname{Span}(\tau)}$ (§2.1.1 p. 3, §3 p. 6) | N/A (single polytope) | Compatible face lattices in polytopal complex (p. 3) | **EXACT.** Note: Lean does **not** require $\operatorname{span}_{\mathbb{Q}}(V_i) = \mathbb{Q}^{r_i}$ (full-dimensionality), unlike ALT19 §2.1.1; replacing $N_i$ by $N_i \cap \operatorname{span}_{\mathbb{Q}}(V_i)$ bridges this harmlessly (`exp_07` L1093) |
| **H4–H8. Strict complex / no monodromy** | Faces cut out by `u ≥ 0` (L10–11, 19), height compatibility on `V j` (L20), every nonempty face indexed (L21), unique face label (L22), transitive cocycle on `V k` (L23–24) | Strict (no self-intersection / no monodromy) compact Hausdorff polyhedral complex (Ch. II §1 Def. 5, Ch. III §1) | Usual (strict) conical / polytopal complex (§2.1.1 p. 3, §3 p. 6; cf. ALPT19 §5.2.7–5.2.8) | N/A | Usual polytopal complex (p. 3) | **EXACT.** Lean `AdmissibleConeComplex.lean:68–104` builds a global `home` quotient injecting every cone's nonzero lattice points |
| **C1. Dilation factor $c \ge 1$** | `∃ c : ℕ, 1 ≤ c` (L47–48) | `∃ d ≥ 1` (gives $c = h_0 d \ge 1$ on cones; closed under multiples) | `∃ c ≥ 1` (Thm. 3.3, p. 7) | `∃ c ≥ 1` (Thm. 4.1) with explicit doubly-exponential bound (Thm. 4.5, p. 64) | `∃ c ≥ 1` (Thm. 1.1) and **stronger** `∀ c' ≥ c` (Thm. 1.2, p. 2) | **EXACT** (Lean only needs existence of *some* $c \ge 1$, not all sufficiently large $c' \ge c$) |
| **C2. Simplicial complex covering `rationalCone (V i)`** | Downward-closed `T i` (L33), vertices in `rationalCone (V i)` at height `ℓ v = c` (L34, L27), covering (L35), proper intersections `cone s ∩ cone t = cone (s ∩ t)` (L36) | Simplicial subdivision of the $d$-dilated (or $\frac{1}{d}$-lattice) polyhedral complex (Ch. III §4 Thm. 4.1) | Simplicial subdivision $Y \to cX$ (Thm. 3.3, p. 7) | Simplicial triangulation of $cP$ (Thm. 4.1, §4.4) | Simplicial triangulation of $cP$ / $cX$ (Thms. 1.1–1.2) | **EXACT** (note Lean includes $\emptyset \in T_i$ by downward closure, with `rationalCone ∅ = {0}`) |
| **C3. Height-$c$ unimodularity** | `IsUnimodularAtHeight ℓ c s`: `ℓ v = c`, `LinearIndependent ℤ`, and `c ∣ ℓ x → a ≠ 0 → a • x ∈ span ℤ s → x ∈ span ℤ s` (L26–29) | Multiplicity $1$ in the affine lattice $\frac{1}{d} L_\sigma$, i.e., after dilation by $d$, vertices at height $c = h_0 d$ form a $\mathbb{Z}$-basis of $N_{\sigma,c} \cap \operatorname{span}_{\mathbb{Q}}(s)$ (`exp_07` L1100, 1116) | Index $1$: $[N_P \cap \operatorname{AffSpan}(P) : L_P] = 1$ (§3 p. 6) | Unimodular: lattice volume $1/d!$ (index $1$) | Unimodular: lattice volume $1/d!$ (index $1$) | **EXACT** — **WARNING:** fixes prose slip in `ch6_13_d13_valuative_test_good_models.tex:964` which loosely wrote "$\mathbb{Z}$-basis of $\mathbb{Z}^{r_j}$" instead of "$N_{j,c} = \{x \in \mathbb{Z}^{r_j} \mid c \mid \ell_j(x)\}$"! |
| **C4. Projectivity / Strict concavity (`IsStrictlyConcaveOn`)** | `∃ ω : (i : Fin n) → (Fin (r i) → ℤ) → ℤ`, for every **maximal** $s \in T_i$, `∃ m : (Fin (r i) → ℤ) →+ ℤ`, `∀ v ∈ s, m v = ω v` and `∀ t ∈ T i, ∀ v ∈ t, v ∉ s → ω v < m v` (L38–40, 50) | **Projective** subdivision (strictly concave/convex PL support function, Ch. III §1, §2 Thm. 2.22 pp. 147–151, §4 Thm. 4.1) | **Projective** subdivision via canonical projective subdivisions (Def. 2.3 p. 3, §3.2 pp. 7–8, Thm. 3.3 p. 7) | **Regular** (= projective) triangulation (Thm. 4.1, Cor. 4.18(3), Thm. 4.19, pp. 63, 77) | **OMITTED** (Liu21 p. 2 explicitly declines to prove regularity) | **SIGN + INTEGRALITY BRIDGE:** Concave ($\min m_s$) $\leftrightarrow$ convex ($\max m_s$) by $\omega \mapsto -\omega$; clearing common denominators of rational $m_s$ puts $m_s \in N_i^\vee$ and $\omega_i \in \mathbb{Z}$ (`IndexOneTriangulation.lean:61–132`, `exp_07` L1116). **Liu21 fails C4.** |
| **C5. Face compatibility of `T` and `ω`** | `le j i → s ∈ T j → s.image (g j i) ∈ T i` (L51); every `t ∈ T i` inside `faceCone j i` pulls back to `s ∈ T j` (L52–53); `ω i (g j i v) = ω j v` (L54) | Compatible projective subdivision + compatible support function on the compact polyhedral complex (Ch. III §1, §4 Thm. 4.1) | Canonical projective subdivisions restrict compatibly to faces and glue on complexes (§3.2 pp. 7–8, Thm. 3.3) | **Not stated** (single polytope; though canonical refinements on $\partial\operatorname{star}$ are used internally) | Face-compatible for `T` (p. 3), **no** `ω` | **EXACT** for KKMS Ch. III Thm. 4.1 and ALT19 Thm. 3.3 ($B=\{\mathrm{pt}\}$); **GAP** in HPPS17 (single polytope) and Liu21 (no $\omega$). |

### Verdict on Closing Gate `D18`
- **Primary classical match:** `KnudsenMumfordWaterman` matches **KKMS, *Toroidal Embeddings I*, Springer LNM 339 (1973), Chapter III, §4, Theorem 4.1 (Main Theorem, p. 161)** (with projectivity proved in **Ch. III §2, Theorem 2.22, pp. 147–151**, and conical complexes defined in **Ch. II §1, Definitions 5–6, pp. 69–71**), modulo the elementary height-$h_0$ slicing and denominator-clearing reductions explicitly proved in `exp_07_semistable.tex` pp. 40–41.
- **Complete open-access human proof:** **Adiprasito–Liu–Temkin, *Semistable reduction in characteristic 0*, `arXiv:1810.03131v2`, Theorem 3.3 (specialized to $B = \{\mathrm{pt}\}$, pp. 7–16, Lemmas 3.6, 3.8, 3.12)** proves the full face-compatible projective unimodular triangulation theorem for arbitrary finite lattice polytopal complexes without circularity (Step 1 is vacuous when $B = \{\mathrm{pt}\}$).
- **Complete formal proof inside `Resolution`:** `Desingularization/SemistableReduction/KnudsenMumfordWaterman/KnudsenMumfordWaterman.lean:9` (67 files, 7,091 lines, 0 `sorry`/`axiom`) proves the exact Lean statement directly and feeds all three top-level Theorem D proofs.

---

## Part 4: Verification of `EP05` (Engler–Prestel, *Valued Fields*, Springer, 2005, Ch. 3) & Open-Access Equivalents for `thm:c3-d17-gauss` / `OV-D17`

### 4.1 Verified Structure and Theorems of Engler–Prestel (`EP05`) Chapter 3

**Citation:** A. J. Engler and A. Prestel, *Valued Fields*, Springer Monographs in Mathematics, Springer-Verlag, Berlin, 2005, Chapter 3: *Extension of Valuations*, pp. 57–84, DOI `10.1007/3-540-30035-X`.

Because the Springer book PDF is paywalled, exact section titles and theorem numbers below were verified directly from open-access published lecture notes explicitly citing `[EP05]` (primarily **Franziska Jahnke**, *An Introduction to Valued Fields*, Münster Lectures in Mathematics notes, `https://wwwmath.uni-muenster.de/u/franziska.jahnke/franzi-notes.pdf`, pp. 1, 12, 19, 25; **David Marker**, *Model Theory of Valued Fields*, Fall 2018, Ch. 3, `valued_fields_3.pdf`, p. 2) plus bibliographic web verification:

| Section in EP05 Ch. 3 (pp. 57–84) | Verified Theorems / Results | Verification Basis |
|---|---|---|
| **§3.1 Chevalley's Extension Theorem** | **Theorem 3.1.1** (Chevalley's Extension Theorem: valuation ring dominating a subring at a proper prime ideal); **Theorem 3.1.2** (existence of valuation extension from $K$ to any field extension $L/K$); **Theorem 3.1.3** (integral closure / relative integral closedness via valuation rings) | Cross-checked via Marker Ch. 3 (following EP05, p. 2) and web literature citations (exact per-theorem page numbers within pp. 57–84 not independently opened) |
| **§3.2 Algebraic Extensions** | **Theorem 3.2.15 (Conjugation Theorem):** for any (possibly infinite) normal algebraic extension $L/K$, any two prolongations of a valuation $v$ on $K$ to $L$ are conjugate under $\operatorname{Aut}(L/K)$ | **Verified verbatim** in Jahnke (`franzi-notes.pdf`, Fact 2.14, p. 12: `[EP05, Theorem 3.2.15]`) |
| **§3.3 The Fundamental Inequality** | **Theorems 3.3.3 and 3.3.5 (Fundamental Inequality & Equality / Defectlessness):** for a finite extension $L/K$ of degree $n$ and prolongations $w_1, \dots, w_r$ of $v$ to $L$, $\sum_{i=1}^r e(w_i/v) f(w_i/v) \le n$, with **equality** whenever $\operatorname{char}(Kv) = 0$ or $(K, v)$ has mixed characteristic with $v(p)$ finite (finitely ramified) *(Theorem 3.3.4 lies in the same §3.3 sequence)* | **Verified verbatim** in Jahnke (`franzi-notes.pdf`, Fact 2.17, p. 12: `[EP05, Theorems 3.3.3 and 3.3.5]`) |
| **§3.4 Transcendental Extensions** & **§3.5 Exercises** | Extensions to transcendental extensions (incl. Gauss valuations) and Exercises 3.5.5–3.5.6 | **Verified** in Jahnke (`franzi-notes.pdf`, p. 19: `[EP05, Exercises 3.5.5 and 3.5.6]`) |

### 4.2 Exact Consumption Audit for `thm:c3-d17-gauss` / `OV-D17` (`ch6_16`, Theorem B)

We inspected `ch6_16_d17_residue_char_zero.tex` (lines 116–119, 217–221, 309–515, 1612) and the Lean formalization (`Desingularization/SemistableReduction/Defectless/GaussRingGalois.lean:1–337`, `GaussRingNoDefect.lean:1–11`, `FiniteIntegralClosureTransfer.lean`, and `ResidueCharP/IntegralClosureFiniteness/Defectless/{ValuationOfLinearRelation,IntegralityCriterion}.lean`).

**Key Finding:** `OV-D17` Theorem B (`thm:c3-d17-gauss` / `gaussRing_hasNoDefect`) proves module-finiteness of the integral closure of the Gauss valuation ring $\mathcal{O}_G(v_C, t)$ in any finitely generated extension $K/C$ (for $(C, v_C)$ algebraically closed rank-1 with $v_C(m) = 1$ for all $m \in \mathbb{N}_{>0}$) **completely self-containedly**, without invoking Ostrowski's theorem, the Fundamental Equality, or Dedekind discriminants:
- Because $C$ is algebraically closed, $v_C(C^\times)$ is divisible, forcing $v_V(M^\times) = v_V(C^\times)$ (hence $e = 1$) via unit linear relations (`d17:lem:defect-prelims`(a), `ValuationOfLinearRelation.lean:43`).
- Triviality of the inertia group at a dominating valuation ring $V$ is proved directly via a $|G|$-term telescoping sum and $v_V(|G|) = 1$ (`d17:lem:inertia-trivial`(c), `GaussRingGalois.lean:134–225`).
- The residue characters $\chi_\sigma : B \to V/\mathfrak{m}_V$ ($\sigma \in G$) are therefore pairwise distinct monoid homomorphisms; Dedekind's lemma + Cramer's rule + Galois invariance give $B = \sum_{\tau \in G} O \cdot y_\tau$ (`d17:prop:galois-fg`, `GaussRingGalois.lean:227–335`), and normalized trace $[M:K]^{-1}\operatorname{Tr}_{M/K}$ descends finite generation from the Galois closure $M$ to $K$ (`d17:prop:trace-descent`).

Consequently, the **actual human mathematical dependencies** inside the proof of `thm:c3-d17-gauss` vs. the **contextual comparison** (`EP05` §3.3) split cleanly into four verified open-access anchors:

| Mathematical Step in `OV-D17` / `thm:c3-d17-gauss` | Exact Lean / TeX Anchor | Verified Open-Access Human Sources (Direct PDF/HTML Read) | Relation to `EP05` Ch. 3 |
|---|---|---|---|
| **1. Domination of a local subring by a valuation ring** (`exists_valuationSubring_dominates`) | `GaussRingGalois.lean:76–91` (`LocalSubring.exists_le_valuationSubring`), `ch6_16` Lem. `d17:lem:inertia-trivial`(b) (L386) | **Stacks Project Tag `00IA`** (Lem. 10.50.2, `https://stacks.math.columbia.edu/tag/00IA`); **Kuhlmann** `bookch4.pdf` Thm. 4.7 & Cor. 4.9 (PDF pp. 18–19 / book pp. 115–116, `https://www.fvkuhlmann.de/bookch4.pdf`); **Marker** `valued_fields_3.pdf` Thm. 3.11 (PDF p. 3 / printed p. 29, `https://homepages.math.uic.edu/~marker/math512-f18/valued_fields_3.pdf`); **Jahnke** `franzi-notes.pdf` Thm. 2.1 (p. 5) | Equivalent to **EP05 §3.1, Thm. 3.1.1** (Chevalley's Extension Theorem) |
| **2. Integral closure = intersection of dominating valuation rings** (`exists_isIntegral_denominator_of_mem`) | `IntegralityCriterion.lean:66`, `ch6_16` Lem. `d17:lem:defect-prelims`(b) (L353) | **Kuhlmann** `bookch4.pdf` Thm. 4.14 & Cor. 4.15 (PDF p. 21, `https://www.fvkuhlmann.de/bookch4.pdf`); **Marker** `valued_fields_3.pdf` Lem. 3.15 (PDF p. 4 / printed p. 30); **Stacks `00IC`** (Lem. 10.50.3, normality of valuation rings) | Equivalent to **EP05 §3.1, Thm. 3.1.3** |
| **3. Linear independence of multiplicative monoid characters** | `GaussRingGalois.lean:268–269` (`linearIndependent_monoidHom`), `ch6_16` Prop. `d17:prop:galois-fg` (L464) | **Stacks Project Tag `0CKK`** (Lem. 9.13.1, `https://stacks.math.columbia.edu/tag/0CKK`) | Standard algebra (Dedekind) |
| **4. Classical contextual comparison: residue-char-$0$ valued fields are defectless (Ostrowski / Fundamental Equality)** | `ch6_16` §1.3(iv) (L116–119) & §7(a) (L1612); `LITERATURE.tsv:135` (`EP05`) | **Kuhlmann** `bookch7.pdf` Thm. 7.49 & Cor. 7.50 (pp. 28–29, Fundamental Inequality, `https://www.fvkuhlmann.de/bookch7.pdf`) and **`bookch11.pdf` Lem. 11.17 (p. 7, Lemma of Ostrowski) & Thm. 11.23 (p. 9 / book p. 271: *"Every valued field of residue characteristic zero is a defectless field"*)** (`https://www.fvkuhlmann.de/bookch11.pdf`); **Jahnke** `franzi-notes.pdf` Fact 2.17 (p. 12, `https://wwwmath.uni-muenster.de/u/franziska.jahnke/franzi-notes.pdf`); **Marker** `vf-5.pdf` Thm. 5.14 (PDF pp. 5–6 / printed pp. 51–52, `https://homepages.math.uic.edu/~marker/math512-f18/vf-5.pdf`); **Chatzidakis** `cours08.pdf` Thm. 3.25 (p. 33, `http://www.math.ens.fr/~zchatzid/papiers/cours08.pdf`); **Bourbaki**, *Commutative Algebra* Ch. VI §8 | **Contextual comparison only** with **EP05 §3.3, Thms. 3.3.3 & 3.3.5** (and §3.2 Thm. 3.2.15 Conjugation Theorem); `d17:thm:B` proves module-finiteness directly without invoking Ostrowski or discriminants |

---

## Summary of Verified Open-Access URLs

- **ALT19 (open-access complete complex + projective KMW proof for $B = \{\mathrm{pt}\}$):** `https://arxiv.org/pdf/1810.03131`
- **HPPS17 (open-access effective regular KMW for a single polytope + KKMS Ch. III p. 109 & Thm. 2.22 citations):** `https://arxiv.org/pdf/1405.1687`
- **Liu21 (open-access KMW for all sufficiently large dilations, regularity omitted):** `https://arxiv.org/pdf/2112.04654`
- **ALPT19 (polystable modification over height-1 valuation rings):** `https://arxiv.org/pdf/1806.09168`
- **AK00 (weak semistable reduction + KKMS Ch. II p. 103 & Ch. III citations):** `https://arxiv.org/pdf/alg-geom/9707012`
- **AW96 (KKMS Ch. II §1 Def. 5 p. 71 & §2 Thm. 11\* p. 94 citations):** `https://arxiv.org/pdf/alg-geom/9603018`
- **ACP15 (KKMS Ch. I.2, II.1 Lem. II.1.1 p. 60, III.2 Ex. III.2.1, IV.3.II p. 195 citations):** `https://arxiv.org/pdf/1212.0373`
- **Temkin10 (KKMS Ch. II §3 semistable reduction verification):** `https://arxiv.org/pdf/1001.5433`
- **Kuhlmann, *Valuation Theory* (open-access book chapters):** `https://www.fvkuhlmann.de/Fvkbook.htm` (`bookch4.pdf`, `bookch6.pdf`, `bookch7.pdf`, `bookch11.pdf`)
- **Jahnke, *An Introduction to Valued Fields* (verbatim EP05 Thms. 3.2.15, 3.3.3, 3.3.5 citations):** `https://wwwmath.uni-muenster.de/u/franziska.jahnke/franzi-notes.pdf`
- **Marker, *Model Theory of Valued Fields* Chs. 3 & 5:** `https://homepages.math.uic.edu/~marker/math512-f18/valued_fields_3.pdf`, `https://homepages.math.uic.edu/~marker/math512-f18/vf-5.pdf`
- **Chatzidakis, *Théorie des modèles des corps valués*:** `http://www.math.ens.fr/~zchatzid/papiers/cours08.pdf`
- **Stacks Project:** `https://stacks.math.columbia.edu/tag/00IA`, `https://stacks.math.columbia.edu/tag/00IC`, `https://stacks.math.columbia.edu/tag/0CKK`
