# Worker 5 Report: Human Provenance & Literature Grounding for Book VI (`res-semistable-reduction-2026-12-08.tex`, `OV-D01`–`OV-D17` & Part 3 Appendix B)

**Team:** Human Provenance & Literature Grounding (`RES_HUMAN_1` / `WB-0165 v0.4`)  
**Scope:**
1. Full verification of all **15 bibitems** (11 external human works + 4 anonymous series companions) in `res-semistable-reduction-2026-12-08.tex` (Part 3).
2. Complete human provenance & nearest-work grounding for all **17 exposition rows (`OV-D01`–`OV-D17`)** across all **16 chapters** of Book VI (`books/book6_semistable_reduction/chapters/ch6_01`–`ch6_16`), closing all **6 zero-coverage Book VI.1 rows (`OV-D02`, `OV-D04`, `OV-D05`, `OV-D06`, `OV-D07`, `OV-D08`)** and sharpening `OV-D01`, `OV-D03`, `OV-D09`, `OV-D10`–`OV-D17`.
3. Dual-route provenance audit of **`OV-D09` + Part 3 Appendix B** (`ch6_01_d09_differentials.tex` via Bouis 2023 vs. `RES_HUMAN_1_C4` Chapter 32 Lemmas 32.4–32.6 via Kuhlmann / Gabber–Ramero).

**Verification Discipline:** Every bibliographic metadata field (author, title, journal/volume/year/pages, DOI, arXiv ID, open-access URL) and theorem/section locator below is either (a) directly preserved from the audited `RES_HUMAN_1_C4` ledger (`c4_non_stacks_lit.txt`) or (b) freshly verified via web search on 2026-12-11. No locator is extrapolated or fabricated.

---

## Executive Summary & Coverage Scorecard

| Category | Before W5 (in `RES_PROVENANCE.tsv` / `EXPOSITION_ROWS.tsv`) | After W5 | Notes |
|---|---:|---:|---|
| Part 3 (`res-semistable-reduction-2026-12-08.tex`) bibitems verified | 8/15 in `c4_non_stacks_lit.txt` (some missing cited theorems/DOIs) | **15/15 (100%)** | 11 external human works fully verified (incl. `AK`, `Lyu`, `Tem24`, `ALT Thm 4.7`, `KK05 Thm 1.2`, `Tem10 Thm 1.5`, `dJ Thm 8.2`, `KKMS` TOC) + 4 series companions classified |
| Book VI.1 rows (`OV-D01`–`OV-D09`) | 3/9 covered (`D01` Stacks-only, `D03`, `D09`); **6/9 ZERO coverage on main targets** (`D02`, `D04`, `D05`, `D06`, `D07`, `D08`) | **9/9 (100%)** | All 6 zero-coverage rows closed with verified human dependencies, classical methods, and nearest-work comparisons |
| Part 3 Appendix B (`C4` Ch. 32 `Lem. 32.4–32.6`) | Kuhlmann Ch. 9 + Stacks Project | **Verified & cross-linked** | Linked to Gabber–Ramero (2003) §6.5, Epp (1973) + Kuhlmann (2003), Bouis (2023), Kelly–Morrow (2021) |
| Book VI.2 & VI.3 rows (`OV-D10`–`OV-D17`) | 8/8 partial coverage (29 uncovered main statements in Chs. 35–41) | **8/8 (100%) sharpened** | Added Lyu (2025), BL (1993 I–II), BLR (1990, 1995 III–IV), Berkovich (1999), Raynaud (1974), Epp (1973), Deligne–Mumford (1969), Artin–Winters (1971), Karu (2000), de Jong (1997), Temkin (2024) |
| **Total `OV-D` Exposition Rows** | **11/17 partial (6 zero-coverage)** | **17/17 (100%) grounded** | Structured in `W5_BOOK6_rows.tsv` (44 verified rows: 33 `OV-D`/Appendix B entries + 11 external Part 3 bibitems) |

### Key Bibliographic & Locator Catches Verified by W5
1. **Bouis (2023) arXiv ID:** Tess Vincent Bouis, *Cartier smoothness in prismatic cohomology*, published in *J. Reine Angew. Math.* (Crelle) **805** (2023), 241–282, doi:`10.1515/crelle-2023-0074`, author PDF `https://tessbouis.com/cartier_smoothness.pdf`. Its true arXiv ID is **`arXiv:2211.16371`** (not `2206.06090`).
2. **Karu (2000) journal disambiguation:** Kalle Karu's semistable reduction paper is *Semistable reduction in characteristic zero for families of surfaces and threefolds*, **Discrete Comput. Geom. 23 (2000), no. 1, 111–120**, doi:`10.1007/PL00009484`, **`arXiv:alg-geom/9711020`** (whereas his *J. Algebraic Geom.* **9** (2000) paper is *Minimal models and boundedness of stable varieties*, `arXiv:math/9804049`).
3. **KKMS (1973, LNM 339) exact chapter structure reconciled:** *Toroidal Embeddings I* has **Ch. I** *Equivariant Embeddings of Tori* (pp. 1–52), **Ch. II** *Semi-Stable Reduction* by D. Mumford (pp. 53–108: §1 Toroidal Embeddings: Definitions, §2 Theorems, §3 Reduction of the Theorem to a Construction), **Ch. III** *Construction of Nice Polyhedral Subdivisions* by F. Knudsen (pp. 109–164: §4 Statement and Proof of the Main Theorem, Thm. 4.1), and **Ch. IV** *Further Applications* by D. Mumford (pp. 165–209: §1 Actions of $T^{-1}$, §2 Tits' Buildings on $X_\infty$, **§3 Extensions to Schemes over $R$**, p. 190). This reconciles Part 3's citations `[KKMS, Ch. II]` and `[KKMS, Ch. III, §4, Thm. 4.1]` with Book VI Ch. 16's citation of Chs. I, II, and IV (via Ch. IV §3 for base rings $R$).
4. **Epp (1973) + Kuhlmann (2003) correction:** H. P. Epp, *Eliminating wild ramification*, *Invent. Math.* **19** (1973), 235–249 (EuDML `142195`), has a published gap-fill/correction by F.-V. Kuhlmann, *A correction to H. P. Epp's paper "Eliminating wild ramification"*, *Invent. Math.* **153** (2003), 679–681, doi:`10.1007/s00222-003-0297-4`. Both should be cited together whenever Epp's theorem is invoked as a benchmark.
5. **Shiji Lyu (2025) exact locator (`arXiv:2502.12357v3`):** Theorem 7 proves universally Japanese for (i) absolutely integrally closed valuation rings (parallel to `OV-D14` / Part 3 Thm. 3.1) AND (ii) valuation rings of residue characteristic zero with divisible value group (parallel to `OV-D17` / Book VI Ch. 16 Thm. B!).

---

## Section 1: Audit of All 15 Bibitems in `res-semistable-reduction-2026-12-08.tex`

### 1.1 External Human Literature (11/11 Verified)

| Key | Authors & Title | Published Venue & DOI | arXiv / Open-Access URL | Locators Cited in Part 3 | Verification Status & Notes |
|---|---|---|---|---|---|
| `AK` | D. Abramovich, K. Karu, *Weak semistable reduction in characteristic 0* | *Invent. Math.* **139** (2000), 241–273; doi:`10.1007/s002229900024` | `https://arxiv.org/abs/alg-geom/9707012` | `[AK, Thm. 0.3]` (p. 3: weak semistable reduction over char 0; total space may have toroidal quotient singularities) | **VERIFIED (new in W5).** Thm. 0.3 confirmed: alteration $B_1 \to B$ + modification $Y \to X \times_B B_1$ making $Y \to B_1$ weakly semistable (toroidal/saturated). |
| `ALT` | K. Adiprasito, G. Liu, M. Temkin, *Semistable reduction in characteristic 0* | *Sémin. Lothar. Combin.* **82B** (2019), Art. 25, 10 pp. (announcement); expanded preprint | `https://arxiv.org/abs/1810.03131` (`v2`, 17 June 2019) | `[ALT, Thm. 4.7]` (p. 3: dominant finite-type morphisms of qe integral char-0 schemes with stack-theoretic base modification and projective modification) | **VERIFIED (extended from C4).** C4 checked §2.1.1, Def. 2.3, §3, Thm. 3.3 Step 1; W5 verified both SLC 82B Art. 25 (2019) and `Thm. 4.7` in `arXiv:1810.03131v2`. |
| `dJ` | A. J. de Jong, *Smoothness, semi-stability and alterations* | *Publ. Math. IHÉS* **83** (1996), 51–93; doi:`10.1007/BF02698644` | `https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf` | `[dJ, §2.12, Thm. 6.5]` (complete DVR alteration) & `[dJ, §8.1, Thm. 8.2]` (arithmetic Dedekind/global-field alteration) | **VERIFIED (extended from C4).** C4 verified §2.12, Thm. 6.5, §§6.6–6.16; W5 verified §8 ("Arithmetic case") and Thm. 8.2 (Dedekind base, global fraction field, regular projective semistable alteration). |
| `HPPS` | C. Haase, A. Paffenholz, L. C. Piechnik, F. Santos, *Existence of unimodular triangulations — positive results* | *Mem. Amer. Math. Soc.* **270** (2021), no. 1321; doi:`10.1090/memo/1321` | `https://arxiv.org/abs/1405.1687` (`v3`, 11 Dec 2017) | `[HPPS, Thm. 4.1]` (p. 63: naming Knudsen–Mumford–Waterman coherent unimodular subdivision theorem) | **VERIFIED (metadata completed in W5).** Published Mem. AMS 270 no. 1321 (2021) + DOI `10.1090/memo/1321` verified; C4 verified Thm. 4.1, fn. 3, §4.4, Cor. 4.18, Thm. 4.19 in `v3`. |
| `KK05` | H. Knaf, F.-V. Kuhlmann, *Abhyankar places admit local uniformization in any characteristic* | *Ann. Sci. Éc. Norm. Supér.* (4) **38** (2005), 833–846; doi:`10.1016/j.ansens.2005.09.001` | `https://arxiv.org/abs/math/0304159` (also Numdam) | `[KK05, Thm. 1.2]` (Abhyankar places nontrivial on ground field; assumes Noetherian regular local Nagata ground ring of dim $\le 2$) | **VERIFIED (Thm. 1.2 newly checked in W5).** Confirmed exact hypotheses of Thm. 1.2: defectless $(K,P)$, separable $F_P/K_P$, torsion-free $v_P F / v_P K$, Noetherian regular local Nagata base $R$ with $\dim R \le 2$; explains why it does not apply over non-Noetherian $V_C$. |
| `KKMS` | G. Kempf, F. F. Knudsen, D. Mumford, B. Saint-Donat, *Toroidal Embeddings I* | *Lecture Notes in Math.* **339**, Springer-Verlag, Berlin–New York, 1973; doi:`10.1007/BFb0070318` | `https://link.springer.com/book/10.1007/BFb0070318` | `[KKMS, Ch. II]` (semistable reduction over a char-0 curve) & `[KKMS, Ch. III, §4, Thm. 4.1]` (projective unimodular subdivision after dilation) | **VERIFIED (full TOC checked in W5).** Ch. I (pp. 1–52), Ch. II *Semi-Stable Reduction* (pp. 53–108), Ch. III *Construction of Nice Polyhedral Subdivisions* (pp. 109–164, §4 Main Thm. 4.1), Ch. IV *Further Applications* (pp. 165–209, §3 *Extensions to Schemes over $R$*, p. 190). |
| `Lyu` | S. Lyu, *The Japanese and universally Japanese properties for valuation rings and Prüfer domains* | Preprint, 2025 | `https://arxiv.org/abs/2502.12357` (`v3`) | `[Lyu, Thm. 7(i)]` (absolutely integrally closed valuation rings are universally Japanese; independent proof of Part 3 Thm. 3.1) | **VERIFIED (new in W5).** Confirmed Thm. 7 lists 8 classes of universally Japanese rings: (1) absolutely integrally closed valuation rings, (2) valuation rings of residue char 0 with divisible value group, (3)–(8) Prüfer / absolute integral closures. |
| `Tem10` | M. Temkin, *Stable modification of relative curves* | *J. Algebraic Geom.* **19** (2010), 603–677; doi:`10.1090/S1056-3911-2010-00560-7` | `https://arxiv.org/abs/0707.3953` (`v3`, 14 Apr 2010) | `[Tem10, Thm. 1.5]` (existence of stable modification of multipointed curves after generically étale base alteration) | **VERIFIED (Thm. 1.5 newly checked in W5).** C4 verified Lem. 3.5.1, Prop. 3.5.2, Thm. 3.5.5; W5 verified JAG 19 (2010), 603–677 and Thm. 1.5 (*Stable Modification Theorem: existence*). |
| `Tem17` | M. Temkin, *Altered local uniformization of Berkovich spaces* | *Israel J. Math.* **221** (2017), 585–603; doi:`10.1007/s11856-017-1557-0` | `https://arxiv.org/abs/1503.05729` (`v2`, 6 Oct 2016) | `[Tem17, §2.3.2, Thm. 2.5.2]` (strictly semistable covering in generically étale admissible topology over height-1 valuation ring) | **VERIFIED (published DOI/vol/pages confirmed in W5).** C4 already verified §2.3.2 p. 5 & Thm. 2.5.2 pp. 9–10 in `arXiv:1503.05729v2`. |
| `Tem18` | M. Temkin, *Functorial desingularization over $\mathbb{Q}$: boundaries and the embedded case* | *Israel J. Math.* **224** (2018), 455–504; doi:`10.1007/s11856-018-1656-6` | `https://arxiv.org/abs/0912.2570` (`v3`, 21 Feb 2017) | `[Tem18, Thm. 1.1.11]` (characteristic-zero embedded resolution / strict monomialization with support control) | **VERIFIED.** Published venue/pages/DOI confirmed; C4 already verified Thms. 1.1.6, 1.1.11, 1.1.13(iii) pp. 3–4 in `arXiv:0912.2570v3`. |
| `Tem24` | M. Temkin, *Height reduction for local uniformization of varieties and non-archimedean spaces* | *J. Algebra* **646** (2024), 205–235; doi:`10.1016/j.jalgebra.2024.02.011` | `https://arxiv.org/abs/2301.09160` | `[Tem24, §1.1.1]` (semistable modification conjecture) & `[Tem24, Rem. 3.2.12(ii)]` (discrete char-0 attribution to KKMS & log-smooth modification) | **VERIFIED (new in W5).** Confirmed `arXiv:2301.09160` -> *J. Algebra* 646 (2024), 205–235; §3 / Rem. 3.2.12 contrasts the semistable reduction conjecture with the cofinality / semistable modification conjecture. |

### 1.2 Internal Series Companions (4/15 — Anonymous December 2026 Distribution, Not Human Prior Art)
- `P1a`: *Resolution of singularities over perfect fields of positive characteristic: frames, patching, and log resolution*, Part 1a, 7 Dec 2026 (`res-varieties-2026-12-07.tex`; cited at Thm. 1.6, Thm. 3.4, Def. 5.21, §§12–14).
- `P1b`: *Local uniformization of rank-one valuations in positive characteristic*, Part 1b, 7 Dec 2026 (`res-local-uniformization-2026-12-07.tex`; cited at Thm. A, Thm. 3.3, Prop. 3.4).
- `P2a`: *Resolution of singularities of quasi-excellent schemes with $F$-finite residue fields: from local to global*, Part 2a, 7 Dec 2026 (`res-quasi-excellent-2026-12-07.tex`; cited at Thm. A, §3, §5).
- `Res`: *Resolution*, anonymous Lean 4 source library, 6 Dec 2026 (discharges Part 3 Appendix A and supplies the formal target for Book VI).

---

## Section 2: Complete Grounding of Book VI.1 (`OV-D01`–`OV-D09`) & Part 3 Appendix B

### 2.1 `OV-D09` (Book VI Ch. 1, `ch6_01_d09_differentials.tex`) & Part 3 Appendix B (`C4` Ch. 32, `Lem. 32.4–32.6`)

- **Mathematical content in Book VI Ch. 1 (`lem:c3-d09-integral`, `lem:c3-d09-frob`, `thm:c3-d09-package`):**
  For characteristic-$0$ fields $C \subset K$ with real-valued nonarchimedean $|\cdot|$, $C$ algebraically closed, $|p|<1$, $A = C^\circ$, $B = K^\circ$: (i) $\Omega^1_{B/A}$ is torsion-free and $H_i(L_{B/A}) = 0$ for all $i > 0$; (ii) if $a \in B$, $\pi \in A$, $|p| \le |\pi| < 1$, and $da \in \pi \Omega^1_{B/A}$, then $a \in B^p + \pi B$; (iii) $H_1(L_{B/A[\tau]}) = 0$ for any $C$-algebraically independent tuple $\tau \subset B$.
- **Direct human dependencies (`uses`):**
  - **Tess Vincent Bouis**, *Cartier smoothness in prismatic cohomology*, *J. Reine Angew. Math.* **805** (2023), 241–282, doi:`10.1515/crelle-2023-0074`, **`arXiv:2211.16371`**, author PDF `https://tessbouis.com/cartier_smoothness.pdf` — **Def. 2.5, Thm. 3.1, Rem. 3.3, Lem. 3.5** (author PDF pp. 6, 18–19): $p$-Cartier smoothness of valuation rings over a perfectoid-completion base, giving flatness/concentration of $L_{B_0/A_0}$ and the degree-0 inverse Cartier isomorphism without requiring completeness of $C$ or $K$.
  - **Stacks Project:** Tags `08RB` (Lem. 92.11.3), `08QQ` (Lem. 92.6.2, cotangent base change), `08R5` (Lem. 92.9.1), `08QY` (Lem. 92.8.4–92.8.6), `08S9` (Lem. 92.3.4, filtered colimits), `08QR` (Prop. 92.7.4, transitivity triangle).
- **Direct prior art & nearest-work comparison (`parallel` / `antecedent`):**
  - **Ofer Gabber and Lorenzo Ramero**, *Almost Ring Theory*, *Lecture Notes in Math.* **1800**, Springer (2003), `https://arxiv.org/abs/math/0201175` — **Ch. 6, §6.5 ("Transcendental extensions"), Thm. 6.5.8(ii), Thm. 6.5.12, Prop./Lem. 6.5.20**: foundational results showing that for valuation ring extensions, the cotangent complex $L_{B/A}$ is concentrated in degree $0$ (isomorphic to flat/torsion-free $\Omega^1_{B/A}$). Bouis (2023) builds directly on Gabber–Ramero §6.5 (and Kelly–Morrow 2021) to establish the inverse Cartier isomorphism modulo $p$.
  - **Shane Kelly and Matthew Morrow**, *K-theory of valuation rings*, *Compositio Math.* **157** (2021), no. 6, 1121–1142, `https://arxiv.org/abs/1810.12203` — proves Cartier smoothness / Geisser–Levine properties for valuation rings containing a field, inspiring Bouis's mixed-characteristic generalization.
- **Part 3 Appendix B second route (`RES_HUMAN_1_C4` Ch. 32, `32_differentials.tex`, `lem:c4-b-kummer`, `prop:c4-b-towers`, `lem:c4-b-line`):**
  - **What it proves:** Rather than invoking Bouis (2023), Part 3 Appendix B and the Lean formalization deduce the three differential outputs from two intermediate assertions proved in `C4` Ch. 32:
    1. *Exhaustion by simple normalized Kummer / monogenic steps* (`lem:c4-b-kummer`, `prop:c4-b-towers`): every finite subset of $B_{\overline{M}}$ is reached by a finite tower of localizations of monogenic extensions $B_E[z]_\fp$ (first $M \subset M^h$, then unramified inertia $N^I/F$, then prime-degree cyclic Kummer steps $l \neq p$ and $l = p$ using $d^{-p}((h+dZ)^p - b^p)$).
    2. *Valued-line vanishing* (`lem:c4-b-line`): $H_1(L_{B_{E(t)}/B_E}) = 0$ for any algebraically closed $E \subset \Omega$ and $t \in \Omega$, proved by covering $B_{E(t)}$ by directed localizations of either $B_E[z]$ (when distances lie in $|E^\times|$) or semistable binomial charts $B_E[U,V]/(UV - d_-/d_+)$ (when $|t-h| \notin |E^\times|$).
  - **Human grounding of Appendix B:**
    - Direct `uses`: **F.-V. Kuhlmann**, *Hensel's Lemma* (Ch. 9 of *Valuation Theory*, `https://fvkuhlmann.de/bookch9.pdf`, Thms. 9.1, 9.6, 9.9 — uniqueness of valuation on algebraic extensions of henselian fields and equality of conjugate norms); **Stacks Project** Tags `08S9`, `08R5`, `08RB`.
    - `nearest_work`: **Gabber–Ramero (2003)** §6.5 (which proves $L_{B/A} \simeq \Omega^1_{B/A}[0]$ by a closely analogous decomposition into transcendental line extensions of type $B_E[U,V]/(UV-\pi)$ and algebraic monogenic/Kummer towers!); **H. P. Epp (1973)** (*Eliminating wild ramification*, *Invent. Math.* **19**, 235–249) + **F.-V. Kuhlmann (2003)** (correction, *Invent. Math.* **153**, 679–681) for decomposing wild extensions over valuation rings via translated Kummer generators.

---

### 2.2 `OV-D01` (Book VI Ch. 2, `ch6_02_d01_semistable_charts.tex`)

- **Mathematical content (`lem:c3-d01-normal`, `thm:c3-d01-chart`, `thm:c3-d01-transfer`):**
  1. Normality of the standard semistable ring $A = O[X_0,\dots,X_r,Y_1,\dots,Y_c,W_1,\dots,W_s]/(X_0\cdots X_r - \pi)$ over an arbitrary (possibly non-Noetherian) rank-1 valuation ring $O = k^\circ$ via intersection of $k[X_1^{\pm 1},\dots,X_r^{\pm 1},Y,W]$ with $r+1$ Gauss valuation rings; finite-product domain decomposition of square-system étale $A$-algebras via filtered colimits of finite-type normal $\ZZ$-subalgebras.
  2. Upgrading any monomial chart at a centre ring $R$ to an injective étale map $A \to E \subseteq R$ preserving $R$ (using $\operatorname{Der}_A(B,\ell)=0$ to carve out a square Jacobian system without finite generation of the full relation ideal).
  3. Transfer of monomial-chart existence into étale semistable charts of canonical ranks $(r, s, c)$ with all prescribed monomial denominators.
- **Direct human dependencies (`uses`):**
  - **Stacks Project:** Tags `07QS` (Lem. 15.53.2, 15.53.5, Prop. 15.53.3 — Nagata/excellence of finite-type $\ZZ$-algebras), `035E` (Lem. 29.55.11), `034F` (smooth ascent of normality), `00U1` (Def. 10.143.1, Lem. 10.143.3–10.143.5 — standard étale algebras & generic-fibre separability).
- **Nearest-work human literature (`nearest_work` / `antecedent`):**
  - **A. J. de Jong (1996)**, *Smoothness, semi-stability and alterations*, *Publ. Math. IHÉS* **83**, 51–93 (`https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf`, §2.12–2.16) — classical definition of strictly semistable models over a discrete valuation ring (étale over $O[X_0,\dots,X_r,Y]/(X_0\cdots X_r - \pi)$).
  - **V. G. Berkovich (1999)**, *Smooth $p$-adic analytic spaces are locally contractible*, *Invent. Math.* **137**, 1–84, doi:`10.1007/s002220050323` — introduces strictly semistable / polystable formal models over arbitrary rank-1 valuation rings $k^\circ$.
  - **M. Temkin (2017)**, *Altered local uniformization of Berkovich spaces*, *Israel J. Math.* **221**, 585–603, `arXiv:1503.05729v2`, §2.3.2 & Thm. 2.5.2 — strictly semistable model charts over height-1 valuation rings with arbitrary nonzero $\pi \in O$.
  - **K. Adiprasito, G. Liu, I. Pak, M. Temkin (2019)**, *Log smoothness and polystability over valuation rings*, `arXiv:1806.09168v3` — log-smooth and polystable charts over valuation rings.
  - **H. Knaf, F.-V. Kuhlmann (2005)** (`arXiv:math/0304159`, Thms. 1.1–1.2) & **S. S. Abhyankar (1956)** (*Amer. J. Math.* **78**, 321–348) — monomial local uniformization of Abhyankar places and Abhyankar's inequality $r + s \le \trdeg_k K$.
- **Distinction / Originality:** Eliminating Noetherianity of $O$ in the étale-chart upgrade (avoiding finite generation of the full defining ideal of $B$ over $A$, using instead $\operatorname{Der}_A(B,\ell)=0$ and the clopen-component argument via filtered colimits of finite-type normal $\ZZ$-algebras) is tailored specifically to the non-Noetherian rank-1 valuation base $V = \mathcal{O}_{\overline{F}}$.

---

### 2.3 `OV-D03` (Book VI Ch. 3, `ch6_03_d03_additive_flows.tex`)

- **Mathematical content (`lem:c3-d03-degree`, `lem:c3-d03-min`, `thm:c3-d03-add`, `lem:c3-d03-frame`, `lem:c3-d03-layout`, `lem:c3-d03-terminal`, `thm:c3-d03-block`):**
  Adapts the Book I polynomial-family (`PF`/`PFF`) approximate additive-flow engine from a trivially valued perfect field to a nontrivially valued algebraically closed field $C$ of characteristic $p > 0$ with countable value group. Overcomes the obstruction that error sequences can take infinitely many values on a single constant coefficient by combining: (1) a Frobenius coordinate degree bound (`lem:c3-d03-degree`), (2) minimum attainment on finite-dimensional weighted $k$-spaces via Kaplansky-style nested-ball transcendental extensions preserving $|k^\times|$ + ACVF model completeness (`lem:c3-d03-min`), and (3) Kuhlmann's Generalized Stability Theorem to construct a relative coefficient-field layout (`lem:c3-d03-layout`) and an approximate additive flow $\theta\colon K \to K[[T]]$ (`thm:c3-d03-block`).
- **Direct human dependencies (`uses`):**
  - **F.-V. Kuhlmann (2010)**, *Elimination of Ramification I: The Generalized Stability Theorem*, *Trans. Amer. Math. Soc.* **362** (2010), 5697–5727, `https://arxiv.org/pdf/1003.5678` — **Thm. 1.1 (p. 2), Lem. 2.3–2.5 (p. 5), Thm. 2.14 & Cor. 2.15 (p. 9)** (already audited in C4 for `lem:c3-d03-layout` and `thm:c3-d03-block`).
  - **D. Marker (2018)**, *Model Theory of Valued Fields* (Fall 2018 notes), `https://homepages.math.uic.edu/~marker/valued_fields.pdf` — **Thm. 4.4 & fn. 5 (p. 37)**: model completeness of nontrivially valued algebraically closed fields (ACVF), originally due to **Abraham Robinson (1956)**, *Complete Theories*, North-Holland, Amsterdam, 1956.
- **Additional human grounding (`uses_method` / `nearest_work`):**
  - **I. Kaplansky (1942)**, *Maximal fields with valuations*, *Duke Math. J.* **9** (1942), 303–321 — pseudo-Cauchy / nested-ball transcendental extensions preserving the value group (used directly in the proof of `lem:c3-d03-min`).
  - **F.-V. Kuhlmann (2010)**, *Additive polynomials and their role in the model theory of valued fields*, `https://arxiv.org/abs/1003.5683`, and *A classification of Artin–Schreier defect extensions and a characterization of defectless fields*, *Illinois J. Math.* **54** (2010), no. 2, 397–448, `https://arxiv.org/abs/1003.5639` — foundational theory of additive/$p$-polynomials over valued fields in characteristic $p$ (nearest work to `thm:c3-d03-add`).
  - **H. Hasse & F. K. Schmidt (1937)** (*J. Reine Angew. Math.* **177**, 215–237) and **H. Matsumura (1982)** (*Integrable derivations*, *Nagoya Math. J.* **87**, 227–245) — formal higher derivations / iterative Taylor maps underlying the flow $\theta\colon K \to K[[T]]$.

---

### 2.4 `OV-D04` (Book VI Ch. 4, `ch6_04_d04_overconvergent_models.tex`) — **ZERO-COVERAGE ROW CLOSED**

- **Mathematical content (`lem:c3-d04-root`, `lem:c3-d04-double`, `thm:c3-d04-model`):**
  1. `lem:c3-d04-root`: If $P \in B_R[Z]$ has coefficients overconverging past $R$ (lying in a Tate-style restricted series ring $B_S$ for $S > R$) and $z \in B_R$ is a simple analytic root ($P(z)=0$, $\|P'(z) - d\|_R < |d|$ for $0 \neq d \in K$), then $z$ overconverges to some $S > R$, proved via a characteristic-free Newton Banach contraction $\Phi(H) = H - d^{-1}P(b+H)$ on a closed $\epsilon$-ball in $B_S$.
  2. `lem:c3-d04-double`: Applying `lem:c3-d04-root` first in $t$ and then in $(t, u)$ shows that for a separating-basis polynomial approximate flow $\theta\colon K \to K[[t]]$ restricted at $\Lambda$, both $\theta(g)$ and the double-iteration series $\Theta(g) = \sum_{l,m \ge 0} \theta_m(\theta_l(g)) t^l u^m$ overconverge past $\Lambda$ for every $g \in K$.
  3. `thm:c3-d04-model`: By the primitive element theorem $K = k(\tau, z)$ and inverting $h = d \cdot \prod(\text{denominators})$, produces a single finitely generated $k$-subalgebra $A = k[\tau, z, 1/h] \subseteq K$ preserved by all $\theta_l$ and a single strictly larger radius $\Lambda' > \Lambda$ on which $\Theta(g)$ stays uniformly bounded for all $g \in A$.
- **Human literature & nearest-work grounding:**
  - **P. Monsky and G. Washnitzer (1968)**, *Formal cohomology I*, *Ann. of Math.* (2) **88** (1968), no. 2, 181–217 — introduced weakly complete finitely generated (w.c.f.g. / overconvergent) algebras $A^\dagger$ and established overconvergent lifting/Henselization of étale equations.
  - **M. van der Put (1986)**, *The cohomology of Monsky and Washnitzer*, *Mém. Soc. Math. France* (N.S.) **23** (1986), 33–59, `https://www.numdam.org/item?id=MSMF_1986_2_23__33_0` — modern rigid-analytic treatment showing that the overconvergent subalgebra $T_n^\dagger \subset T_n$ is algebraically closed (Henselian) for simple/étale roots.
  - **E. Grosse-Klönne (2000)**, *Rigid analytic spaces with overconvergent structure sheaf*, *J. Reine Angew. Math.* **519** (2000), 73–95, `https://doi.org/10.1515/crll.2000.018` (also `arXiv:1408.3329`) — systematic theory of dagger algebras $W_n$ (unions of Tate rings $B_S$ over $S > R$), proving the overconvergent implicit function / Hensel property analogous to `lem:c3-d04-root`.
  - **S. Bosch, U. Güntzer, R. Remmert (1984)**, *Non-Archimedean Analysis*, Grundlehren **261**, Springer, `https://archive.math.arizona.edu/cais/scans/BGR-Non_Archimedean_Analysis.pdf`, §5.1–5.2, and **S. Bosch (2014)**, *Lectures on Formal and Rigid Geometry*, LNM **2105**, Springer, §2.2 — foundational properties of Tate algebras $B_R$ and Gauss norms $\|\cdot\|_R$.
- **Distinction / Originality:** `lem:c3-d04-root` gives a clean, characteristic-free, elementary Banach-contraction proof of overconvergence of simple analytic roots without invoking Monsky–Washnitzer or Artin–Elkik approximation; `thm:c3-d04-model` applies it specifically to the two-variable double-iteration series $\Theta$ of an approximate additive flow to construct one stable finite-type $k$-model $A$ and one uniform radius $\Lambda' > \Lambda$.

---

### 2.5 `OV-D05` (Book VI Ch. 5, `ch6_05_d05_flow_disc_slice.tex`) — **ZERO-COVERAGE ROW CLOSED**

- **Mathematical content (`lem:c3-d05-pbasis`, `prop:c3-d05-radius`, `lem:c3-d05-divide`, `prop:c3-d05-res`, `lem:c3-d05-lift`, `thm:c3-d05-slice`):**
  Given a broad finitely generated char-$p$ extension $L/k$ (nontrivially valued algebraically closed $k$ with countable value group) and an overconvergent approximate additive flow $\theta$ on $A_0 \subset L$ with double-iteration error $\Delta_{ij}$:
  1. `lem:c3-d05-pbasis`: Builds a nearly orthogonal separating $p$-basis $z$ via Newton's identities on $s < p$ conjugates, yielding the Taylor norm bound $|T_I(g)||z^I| \le b^{2|I|}|g|$.
  2. `prop:c3-d05-radius`: Perturbs past $\Lambda$ to an irrational radius $\rho \in (\Lambda, R)$ with $\rho^{\mathbb{N}_{>0}} \cap |L^\times| = \varnothing$ (possible by countability of $|L^\times|$), localizes $A_0$ at index-zero elements, bounds the normalized Jacobian $J_{ij} = (z_j/z_i)\partial_j \theta(z_i)$, and yields a uniform iterativity error bound $|\Delta_{ij} g|\rho^{i+j} \le c N_\rho(g)$ ($c < 1$) on $A$.
  3. `lem:c3-d05-divide`: Selects $W \in A$ of minimal positive dominant index $q$ at $\rho$, proves $q = p^e$, and executes block-by-block Weierstrass division by $W$ using Lucas's theorem $\binom{qM+r}{qM} \equiv 1 \pmod p$.
  4. `prop:c3-d05-res` & `lem:c3-d05-lift`: Shows $F = A/\overline{WA}$ is a finitely generated broad valued field extending $k$ with contraction $N_r(h) \le \eta N_\rho(h)$ on $I = \overline{WA}$, and lifts $F$ isometrically into $L^h$ via the quadratically/Frobenius-accelerated $p$-basis recursion $f_{m+1}(y) = \sum_{I < p} v^I f_m(e_I y)^p$.
  5. `thm:c3-d05-slice`: Concludes $(l, W)$ with $l = j(F) \subset L^h$ is a terminal pair ($\trdeg_k l + 1 = \trdeg_k L$, $l(W)^h = L^h$, same $r$ and $s$).
- **Human literature & nearest-work grounding:**
  - **S. Bosch, U. Güntzer, R. Remmert (1984)**, *Non-Archimedean Analysis*, **§5.2.1 Theorem 1 & §5.2.2** (Weierstrass division and preparation in Tate algebras for $s$-distinguished elements / dominant index), and **S. Bosch (2014)**, §2.2 Prop. 5 (`https://www.math.purdue.edu/~tongliu/seminar/rigid/Bosch.pdf`, p. 15) — classical template for `lem:c3-d05-divide`.
  - **V. G. Berkovich (1990)**, *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*, Math. Surveys Monogr. **33**, AMS, **§2.1–2.4** — type-3 (irrational-radius) points on Berkovich discs where $\rho^{\mathbb{N}_{>0}} \cap |L^\times| = \varnothing$ enforces a unique dominant term with no ties (used directly in `prop:c3-d05-radius` and `lem:c3-d05-divide`).
  - **M. van der Put (1973)**, *Continuous derivations of valued fields*, *Bull. Soc. Math. France* **101** (1973), 71–112, `https://www.numdam.org/item/10.24033/bsmf.1752.pdf`, **§7 (Prop. 7.1–7.3, Thm. 7.2)** — nearly orthogonal $p$-bases and continuous derivations in char $p$ (direct antecedent of `lem:c3-d05-pbasis`).
  - **I. S. Cohen (1946)**, *On the structure and ideal theory of complete local rings*, *Trans. Amer. Math. Soc.* **59** (1946), 54–106 — classical $p$-power iteration to lift a residue coefficient field in positive characteristic (structural prototype for the $p$-basis recursion in `lem:c3-d05-lift`).
  - **É. Lucas (1878)**, *Théorie des fonctions numériques simplement périodiques*, *Amer. J. Math.* **1** (1878), 184–240 — Lucas's congruence for binomial coefficients mod $p$ in `lem:c3-d05-divide`.
- **Distinction / Originality:** Performing Weierstrass division along an *approximate* additive flow (whose iterativity defect $\Delta_{ij}$ only obeys $|\Delta_{ij} g|\rho^{i+j} \le c N(g)$ rather than vanishing) and lifting the slice field $F = A/\overline{WA}$ isometrically back into $L^h$ over a *nontrivially valued* constant field $k$ (extending Part 1b §§6.2, 7.3–7.6) is an original engine of the anonymous 2026 formalization.

---

### 2.6 `OV-D06` & `OV-D07` (Book VI Ch. 6, `ch6_06_d06_d07_terminal_pairs.tex`) — **BOTH ZERO-COVERAGE ROWS CLOSED**

- **Mathematical content:**
  - **`OV-D06` (`lem:c3-d06-finite`, `thm:c3-d06-terminal`, `cor:c3-d06-thin`):** If $M \subset F \subset \overline{D}$ ($D = M^{\mathrm{alg}}$, $M$ nontrivially valued), any finite separable $L/F$ descends to a finite separable $l/M$ inside $D$ with $\widehat{L} = \widehat{F}l$ and $L^h = (Fl)^h$, using density of $M^{\mathrm{sep}}$ in $M^{\mathrm{alg}}$ (via $Z^q + tZ - \alpha^q = 0$) and Krasner's lemma + Galois restriction. Consequently, if a finitely generated $L/k$ with separating transcendence basis has an unbounded $k$-derivation, some basis element $s_i$ lies at distance $0$ from $\overline{M_i}$, producing a terminal pair $(l, s_i)$ with $(l(s_i))^h = L^h$ and unchanged $r, s$.
  - **`OV-D07` (`thm:c3-d07-narrow`, `lem:c3-d07-sandwich`):** Specializes `cor:c3-d06-thin` to characteristic $0$ (mixed-characteristic residue char $p$): every non-broad ("narrow") $K/k$ admits a terminal pair $(\ell, T)$ AND satisfies the strict corank inequality $r(K) + s(K) < \trdeg_k K$ via Abhyankar's inequality on $\ell$. Moreover, `lem:c3-d07-sandwich` proves $A \subset B \subset A^h \implies B^h = A^h$ and transfers logarithmic derivation norm bounds across fields sharing a henselization.
- **Human literature & nearest-work grounding:**
  - **M. Krasner (1946)**, *Théorie non abélienne des corps de classes pour les extensions finies et séparables des corps valués complets : principes fondamentaux; espaces de polynômes et transformation T; lois d'unicité, d'ordination et d'existence*, *C. R. Acad. Sci. Paris* **222** (1946), 626–628 — Krasner's lemma (core of `lem:c3-d06-finite`).
  - **S. Bosch, U. Güntzer, R. Remmert (1984)**, *Non-Archimedean Analysis*, **§3.4.1–3.4.2** — Krasner's lemma, continuity of roots, and density of $M^{\mathrm{sep}}$ in $M^{\mathrm{alg}}$ (in char $p$ via separable perturbations $Z^q + tZ - \alpha^q$).
  - **A. J. Engler and A. Prestel (2005)**, *Valued Fields*, Springer, §4.1 & Ch. 5, and **F.-V. Kuhlmann**, *Hensel's Lemma* (`https://fvkuhlmann.de/bookch9.pdf`) — rank-one henselization $E^h = \widehat{E} \cap E^{\mathrm{sep}}$ and Krasner's lemma.
  - **M. van der Put (1973)**, *Continuous derivations of valued fields*, *Bull. Soc. Math. France* **101** (1973), 71–112 (`https://www.numdam.org/item/10.24033/bsmf.1752.pdf`) — characterization of continuous/bounded derivations on valued fields in terms of positive distance to subfields/algebraic closures (`cor:c3-d06-thin`).
  - **M. Temkin (2016)**, *Metrization of differential pluriforms on Berkovich analytic spaces*, in *Nonarchimedean and Tropical Geometry*, Simons Symposia, Springer, 2016, pp. 195–285, doi:`10.1007/978-3-319-30945-3_8`, `https://arxiv.org/abs/1410.3079`, and **M. Temkin (2016)**, *Topological transcendence degree*, `https://arxiv.org/abs/1610.09162` (`v2`, Thm. 3.1.9) — Kähler seminorm $\|\cdot\|_\Omega$ on $\Omega^1_{K/k}$ whose degeneracy is equivalent to unboundedness of a $k$-derivation (the geometric origin of the broad vs. thin/narrow dichotomy in `OV-D06`/`OV-D07`!).
  - **S. S. Abhyankar (1956)**, *On the valuations centered in a local domain*, *Amer. J. Math.* **78** (1956), 321–348 — Abhyankar's inequality $r(\ell) + s(\ell) \le \trdeg_k \ell$ (directly driving the strict corank drop $r(K) + s(K) < \trdeg_k K$ in `thm:c3-d07-narrow`).

---

### 2.7 `OV-D02` (Book VI Ch. 7, `ch6_07_d02_wild_one_variable.tex`) — **ZERO-COVERAGE ROW CLOSED**

- **Mathematical content (`lem:c3-wild-scale` through `thm:c3-wild-terminal` and `cor:c3-r8`):**
  Establishes wild one-variable local uniformization over a nontrivially valued algebraically closed ground field $k$ of residue characteristic $p > 0$ (both equal char $p$ and mixed char $(0,p)$):
  - Toric coordinate adjustment on $\ZZ^{r+1} \to |F(u)^\times|/|k^\times|$ (`lem:c3-wild-torus`), standard étale presentation & scale refinement (`lem:c3-wild-scale`).
  - Ascent & Newton descent of centre rings at Hensel roots (`lem:c3-wild-newton`), Hasse-derivative descent at isolated roots (`lem:c3-wild-down`), and **henselization invariance** of local uniformization (`thm:c3-wild-hensel`).
  - Wild reduction via minimal translated-power approximations $(c, a, j)$ with $q = p^j$ (`lem:c3-wild-orbit`), splitting into: (a) distance outside the lower value group (`thm:c3-wild-out`), and (b) distance inside the lower value group via failure-of-Frobenius derivative detection (`lem:c3-wild-deriv`, invoking `OV-D09` in mixed char) and two-line coordinate exchange (`lem:c3-wild-exchange`, `lem:c3-wild-count`, `thm:c3-wild-in`).
  - Lexicographic induction closing one-variable uniformization (`thm:c3-wild-state`, `thm:c3-wild-terminal`) and, by combining with `OV-D03`–`D06` and the Abhyankar base case $r+s=n$, full semistable local uniformization in equal positive characteristic (`cor:c3-r8`).
- **Direct human dependencies (`uses`):**
  - **F.-V. Kuhlmann**, *Hensel's Lemma* (Ch. 9 of *Valuation Theory*, `https://fvkuhlmann.de/bookch9.pdf`, **Thms. 9.1, 9.6, 9.9**) — cited explicitly in `ch6_07` §1.1 (p. 93) for rank-one henselization $E^h = \widehat{E} \cap E^{\mathrm{sep}}$, norm equality of conjugates, and persistence of henselianity in algebraic extensions.
  - **Stacks Project:** Tags `0G1A` (§10.144) & `00UE` (Prop. 10.144.4, local structure of étale ring maps, used in `lem:c3-wild-scale`).
- **Nearest-work human literature (`nearest_work` / `antecedent`):**
  - **H. P. Epp (1973)**, *Eliminating wild ramification*, *Invent. Math.* **19** (1973), 235–249, `http://eudml.org/doc/142195`, together with **F.-V. Kuhlmann (2003)**, *A correction to H. P. Epp's paper "Eliminating wild ramification"*, *Invent. Math.* **153** (2003), 679–681, doi:`10.1007/s00222-003-0297-4` — classical elimination of wild ramification for a DVR extension after finite base change; here working over algebraically closed $k$ already kills base ramification, while `ch6_07` eliminates wild defect/inseparable obstructions in relative dimension $1$ over a higher-dimensional base $l/k$.
  - **P. Deligne and D. Mumford (1969)**, *The irreducibility of the space of curves of given genus*, *Publ. Math. IHÉS* **36** (1969), 75–109, `https://www.numdam.org/item/PMIHES_1969__36__75_0.pdf` (§2.7, Stable Reduction Theorem); **M. Artin and G. Winters (1971)**, *Degenerate fibres and stable reduction of curves*, *Topology* **10** (1971), 373–383, doi:`10.1016/0040-9383(71)90028-0`; **S. Bosch and W. Lütkebohmert (1985)**, *Stable reduction and uniformization of abelian varieties I*, *Math. Ann.* **270** (1985), 349–379, doi:`10.1007/BF01473432` — classical semistable reduction of curves over a DVR / nonarchimedean field (1-dimensional special case of `thm:c3-wild-terminal`).
  - **M. Temkin (2010, 2013, 2017a, 2017b):**
    - *Stable modification of relative curves*, *J. Algebraic Geom.* **19** (2010), 603–677, `arXiv:0707.3953` (Thm. 1.5 — relative curve semistable modification).
    - *Inseparable local uniformization*, *J. Algebra* **373** (2013), 65–119, `arXiv:0804.1554v3` (Thm. 4.1.1 — henselization invariance & local uniformization up to purely inseparable alterations).
    - *Metric uniformization of morphisms of Berkovich curves*, *Adv. Math.* **317** (2017), 438–472, `arXiv:1410.6892v2` (Thms. 3.4.7, 3.5.5 — wild ramification / different / radius of convergence on Berkovich curves).
    - *Tame distillation and desingularization by $p$-alterations*, *Ann. of Math.* (2) **186** (2017), 97–126, `arXiv:1508.06255v2`.
  - **H. Knaf and F.-V. Kuhlmann (2005, 2009):** `KK05` (*Ann. Sci. ÉNS* **38**, 833–846, `arXiv:math/0304159`, Thms. 1.1–1.2 — Abhyankar base case $r+s=n$) and `KK09` (*Every place admits local uniformization in a finite extension of the function field*, *Adv. Math.* **221** (2009), 428–453 — altered local uniformization via valuation-theoretic ramification elimination).
  - **S. S. Abhyankar (1956)** (*Ann. of Math.* **63**, 491–526), **V. Cossart and O. Piltant (2008, 2009, 2019)** (*J. Algebra* **320**, **321**, **529**), **S. MacLane (1936)** (*Trans. AMS* **40**, 363–395), and **M. Vaquié (2007)** (*Trans. AMS* **359**, 3439–3481) — key-polynomial / minimal translated-power approximation techniques for wild extensions (compare `lem:c3-wild-orbit` and `thm:c3-wild-in`).
- **Distinction / Originality:** Unlike `dJ96`, `KK09`, and `Tem13`/`Tem17`, which pass to finite alterations of the function field $K$, `thm:c3-wild-terminal` and `cor:c3-r8` achieve **birational** semistable local uniformization (preserving $K$ identically, with explicit monomial denominators over any bounded affine model, and valid simultaneously in equal char $p$ and mixed char $(0,p)$ over non-Noetherian $O = k^\circ$).

---

### 2.8 `OV-D08` (Book VI Ch. 8, `ch6_08_d08_tilted_fields.tex`) — **ZERO-COVERAGE ROW CLOSED**

- **Mathematical content (`lem:c3-d08-near` through `thm:c3-d08-transfer`):**
  Executes the 5-stage mixed-characteristic tilting transfer for a broad finitely generated field $K/k$ ($\operatorname{char} k = 0$, $|p| < 1$):
  1. $E$-good logarithmic transcendence basis, Taylor bound via `OV-D09` torsion-freeness, and Lagrange-projector $p$-th root extraction shrinking $E \mapsto E^{1/p}$ (`lem:c3-d08-near`, `lem:c3-d08-taylor`, `prop:c3-d08-step`).
  2. Construction of the closed tilted subfield $L \subset \Omega^\flat$ from approximate $p$-power sequences (`lem:c3-d08-sequences`, `thm:c3-d08-hausdorff`).
  3. Extraction of a dense finitely generated broad subfield $L_f \subset L$ over $k^\flat$ with the same $(n, r, s)$ via Witt-vector approximation and iterated $p$-box projections (`lem:c3-d08-rational`, `lem:c3-d08-finite`, `thm:c3-d08-model`).
  4. Application of equal-characteristic uniformization (`cor:c3-r8`) to $L_f$ to get an $\varepsilon$-optimal chart, sharp-lifting coordinates to an $H^4$-good basis $u$ of $K$, and producing a mixed-characteristic monomial chart on $K' = k(u, \theta) \subseteq K^h$ (`lem:c3-d08-epsilon`, `prop:c3-d08-coord`, `prop:c3-d08-chart`).
  5. Isometric substitution $\iota\colon L \hookrightarrow \Omega^\flat$ identifying $L' = L_1$ via Frobenius/Newton descent, yielding $(K')^h = K^h$ (`lem:c3-d08-sub`, `thm:c3-d08-compare`, `lem:c3-d08-dense`, `thm:c3-d08-transfer`).
- **Direct human dependencies (`uses`):**
  - **P. Scholze (2012)**, *Perfectoid spaces*, *Publ. Math. IHÉS* **116** (2012), 245–313, doi:`10.1007/s10240-012-0042-x`, `https://arxiv.org/pdf/1111.4914` — **Lem. 3.4(i)–(iii), Thm. 3.7 (tilting equivalence), Prop. 3.8, Thm. 6.3(i)** (used in `lem:c3-d08-sequences`, `thm:c3-d08-hausdorff`, `thm:c3-d08-model`).
  - **B. Bhatt, M. Morrow, P. Scholze (2018)**, *Integral $p$-adic Hodge theory*, *Publ. Math. IHÉS* **128** (2018), 219–397, doi:`10.1007/s10240-019-00102-z`, `https://arxiv.org/pdf/1602.03148` (`v3`) — **Lem. 3.2–3.3 (pp. 19–20)** (used in `lem:c3-d08-sequences`, `thm:c3-d08-hausdorff`).
  - **T. V. Bouis (2023)** (via Ch. 1 `OV-D09`, Lemmas `c3-d09-integral` and `c3-d09-frob`, powering `lem:c3-d08-taylor` and `prop:c3-d08-step`).
- **Additional human grounding & nearest-work (`antecedent` / `nearest_work`):**
  - **J.-M. Fontaine and J.-P. Wintenberger (1979)**, *Le « corps des normes » de certaines extensions algébriques de corps locaux*, *C. R. Acad. Sci. Paris Sér. A* **288** (1979), 367–370 & 441–444 — classical field-of-norms precursor to constructing characteristic-$p$ fields from $p$-power root towers in mixed characteristic.
  - **P. Scholze and J. Weinstein (2020)**, *Berkeley Lectures on $p$-adic Geometry*, *Ann. of Math. Stud.* **207**, Princeton Univ. Press, `https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf`, **Ch. 6, Thm. 6.2.11** (Witt vectors & sharp map $(\cdot)^\sharp$).
  - **K. S. Kedlaya (2013)**, *Nonarchimedean geometry of Witt vectors*, *Nagoya Math. J.* **209** (2013), 111–165, `https://arxiv.org/pdf/1004.0466v5` (and errata `https://kskedlaya.org/papers/witt-errata.pdf`) — Witt-vector valuation/norm control.
  - **D. Dine and R. Ishizuka (2024)**, *Tilting and untilting for ideals in perfectoid rings*, *Math. Z.* **307** (2024), no. 4, art. 66, `https://arxiv.org/pdf/2308.09600` (Thm. 3.5), and **P. Scholze (2021)**, MathOverflow 387531 (`https://mathoverflow.net/questions/387531/perfectoid-approach-to-resolution-of-singularities-in-char-p`) — explains the classical obstruction (naive tilting destroys finite generation / Noetherianity), directly highlighting the novelty of `thm:c3-d08-model` and `thm:c3-d08-transfer` (extracting a dense finitely generated tilted model $L_f$ with matching $(n, r, s)$ and comparing tilted subfields to preserve $K^h$ birationally!).

---

## Section 3: Sharpened Grounding of Book VI.2 & VI.3 (`OV-D10`–`OV-D17`)

### 3.1 `OV-D14` (Book VI Ch. 9, `ch6_09_d14_normalization.tex`) — Finite Normalization & Conductor Descent
- **Direct human dependencies (`uses`):**
  - **M. Nagata (1966)**, *Finitely generated rings over a valuation ring*, *J. Math. Kyoto Univ.* **5** (1966), 163–169, doi:`10.1215/kjm/1250524533` — **Thm. 3 (p. 164, §3 pp. 168–169)** (finite presentation of flat finitely generated algebras over valuation rings).
  - **M. Raynaud and L. Gruson (1971)**, *Critères de platitude et de projectivité. Techniques de « platification » d'un module*, *Invent. Math.* **13** (1971), 1–89, doi:`10.1007/BF01390094` — **Part I, Thm. 3.4.6 (pp. 25–26)** (flattening and finite presentation over valuation rings).
  - **M. Temkin (2010)**, *Stable modification of relative curves*, *J. Algebraic Geom.* **19** (2010), 603–677, `https://arxiv.org/pdf/0707.3953` (`v3`) — **Lem. 3.5.1, Prop. 3.5.2, Thm. 3.5.5 (pp. 20–25)** (finiteness of integral closure over algebraically closed rank-1 valuation rings via Gauss valuations).
  - **Stacks Project:** Tags `053E` (Lem. 15.26.6), `00PI`/`00Q9` (Zariski's Main Theorem), `032L` (Lem. 10.161.8), `035E`/`035I`/`035K` (relative normalization), `03GC` (smooth base change of integral closure), `090P`, `031S`.
  - **Q. Liu (2011)**, MathOverflow 83647 (`https://mathoverflow.net/questions/83626/.../83647`) — non-excellent 1-dimensional Noetherian normalization failure, motivating conductor descent without excellence.
- **Nearest-work & independent parallel (`parallel` / `nearest_work`):**
  - **S. Lyu (2025)**, *The Japanese and universally Japanese properties for valuation rings and Prüfer domains*, `https://arxiv.org/abs/2502.12357` (`v3`) — **Thm. 7(i)**: proves independently that every absolutely integrally closed valuation ring is universally Japanese (explicitly compared in Part 3 §3).
  - **S. Bosch and W. Lütkebohmert (1993)**, *Formal and rigid geometry. I. Rigid spaces*, *Math. Ann.* **295** (1993), 291–317, and *II. Flattening techniques*, *Math. Ann.* **296** (1993), 403–429; **S. Bosch, W. Lütkebohmert, M. Raynaud (1995)**, *III. The relative maximum principle*, *Math. Ann.* **302** (1995), 1–29, and *IV. The Reduced Fibre Theorem*, *Invent. Math.* **119** (1995), 361–398 — classical rigid/formal framework for finite presentation, flattening, and finite normalization over rank-1 valuation rings.

### 3.2 `OV-D12` (Book VI Ch. 10, `ch6_10_d12_toroidalization_gauss_charts.tex`) — Toroidalization, Ambient Hahn Fields, Gauss Charts
- **Direct human dependencies (`uses`):**
  - **M. Ulirsch (2016)**, *Tropicalization is a non-Archimedean analytic stack quotient*, `https://arxiv.org/pdf/1410.2216` (`v3`) — **Lem. 4.2 & proof of Thm. 1.1 (pp. 17–18)** (toroidalization / tropicalization Gauss-chart interface).
  - **B. Poonen (1993)**, *Maximally complete fields*, *Enseign. Math.* (2) **39** (1993), 87–106, `https://math.mit.edu/~poonen/papers/amsval.pdf` — **Lem. 3–4, Thm. 1–2, Cor. 4–5** (ambient Hahn / Mal'cev–Neumann fields in equal and mixed characteristic).
  - **K. S. Kedlaya**, *Notes on prismatic cohomology* (`https://kskedlaya.org/prismatic/sec_Witt.html`, §3.3 Lem. 3.3.2); **D. Marker (2018)** (`valued_fields.pdf`, Thm. 3.18, Def. 3.20, Lem. 3.22–3.23, Thm. 3.24); **H. Hahn (1907)** (*Sitzungsber. Akad. Wiss. Wien* **116**, 601–655); **I. Kaplansky (1942)**; **I. S. Cohen (1946)**; **S. S. Abhyankar (1956)**; **KKMS (1973)**; **Stacks Project**.
- **Nearest-work (`nearest_work`):**
  - **S. Bosch, U. Güntzer, R. Remmert (1984)** (§2.3–2.4, §5.3); **V. G. Berkovich (1990)** & **L. Fantini (2018)** (*Normalized Berkovich spaces and surface singularities*, *Trans. AMS* **370**, 7815–7859, `arXiv:1412.4676v2`); **M. Temkin (2017, 2024)** (`arXiv:1503.05729`, `arXiv:2301.09160`).

### 3.3 `OV-D11` (Book VI Ch. 11, `ch6_11_d11_vertical_dilatations.tex`) — Vertical Dilatations & Open-Tube Strictness
- **Direct human dependencies (`uses`):**
  - **K. Adiprasito, G. Liu, I. Pak, M. Temkin (2019)**, *Log smoothness and polystability over valuation rings*, `https://arxiv.org/pdf/1806.09168` (`v3`) — **Thms. 5.2.11, 5.2.13, 5.2.16, 5.2.19 (pp. 37–39)** (log-smooth / polystable refinement and vertical strata).
  - **P. Gordan (1873)** (*Math. Ann.* **6**, 23–28), **W. Fulton (1993)** (*Introduction to Toric Varieties*), **I. Swanson & C. Huneke (2006)**, **Stacks Project** Tag `00Q9`.
- **Nearest-work (`nearest_work`):**
  - **S. Bosch, W. Lütkebohmert, M. Raynaud (1990)**, *Néron Models*, Ergebnisse **21**, Springer, doi:`10.1007/978-3-642-51438-8` — **Ch. 3, §3.2 ("Dilatations")**: classical prototype for vertical dilatations (blowing up a vertical closed subscheme inside the special fibre to improve smoothness/strictness without disturbing the generic fibre).
  - **W. Nizioł (2006)** (*Toric singularities: log-blow-ups and global resolutions*, *J. Algebraic Geom.* **15**, 1–29, `https://webusers.imj-prg.fr/~wieslawa.niziol/resol7.pdf`).
  - *Audit note:* Book VI preserves C4's catch that Part 3 Lemma 6.2 attributes strictness to fan subdivision whereas `ToricRefinementStrictness.lean` achieves strictness directly via the weighted $(4e\ell_k, 3e\ell_k, 2e, L_c)$ vertical dilatations on strata stars.

### 3.4 `OV-D10` (Book VI Ch. 12, `ch6_12_d10_form_descent_relative_resolution.tex`) — Form Descent & Master Relative-Resolution Induction
- **Direct human dependencies (`uses`):**
  - **D. Abramovich and M. Temkin (2017)**, *Torification of diagonalizable group actions on toroidal schemes*, *J. Algebra* **472** (2017), 279–338, `https://arxiv.org/pdf/1407.2629` (`v4`) — **§2.2.1, Thm. 3.3.12(i), §4.2.1, Lem. 4.2.6, §§4.2.7–4.2.8, Cor. 4.4.7, Thm. 4.5.1**.
  - **M. Temkin (2017)**, *Altered local uniformization of Berkovich spaces*, *Israel J. Math.* **221**, 585–603, `arXiv:1503.05729v2` — **§2.3.2, Thm. 2.5.2**.
  - **K. Adiprasito, G. Liu, M. Temkin (2019)**, *Semistable reduction in characteristic 0*, *Sémin. Lothar. Combin.* **82B** (2019), Art. 25 & `https://arxiv.org/pdf/1810.03131` (`v2`) — **§2.1.1, Def. 2.3, §3, Thm. 3.3 Step 1, Thm. 4.7**.
  - **C. Haase, A. Paffenholz, L. C. Piechnik, F. Santos (2021)**, *Mem. AMS* **270** no. 1321, doi:`10.1090/memo/1321`, `arXiv:1405.1687v3` — **Thm. 4.1, §4.4, Cor. 4.18, Thm. 4.19**.
  - **G. Liu (2021)**, *Unimodular triangulations of sufficiently large dilations*, `https://arxiv.org/pdf/2112.04654` (`v1`) — **Thms. 1.1–1.2, §4.2**.
  - **O. Zariski (1944)**, *The compactness of the Riemann manifold of an abstract field of algebraic functions*, *Bull. Amer. Math. Soc.* **50** (1944), 683–691 (Zariski–Riemann compactness of normalized tubes); **S. S. Abhyankar (1956)**; **Stacks Project**.
- **Nearest-work (`nearest_work`):**
  - **D. Abramovich and K. Karu (2000)** (*Invent. Math.* **139**, 241–273, Thm. 0.3, `arXiv:alg-geom/9707012`) & **K. Karu (2000)** (*Discrete Comput. Geom.* **23**, 111–120, `arXiv:alg-geom/9711020`, semistable reduction in char 0 for relative dimension $\le 3$); **M. Temkin (2024)** (*J. Algebra* **646**, 205–235, `arXiv:2301.09160`, §1.1.1 & Rem. 3.2.12(ii)); **KKMS (1973)** (Ch. II–III).

### 3.5 `OV-D13` (Book VI Ch. 13, `ch6_13_d13_valuative_test_good_models.tex`) — Rank-One Valuative Test & Good Normalized Blowups
- **Direct human dependencies (`uses`):**
  - **I. Swanson and C. Huneke (2006)**, *Integral Closure of Ideals, Rings, and Modules*, LMS LNS **336**, Cambridge, `https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf` — **Ch. 5 §5.2 Props. 5.2.1, 5.2.4 (pp. 101–102); Ch. 6 §6.8 Props. 6.8.2, 6.8.4 & Thm. 6.8.3 (pp. 139–140)** (valuative criterion for integral closure of ideals).
  - **KKMS (1973)** (*Toroidal Embeddings I*, Ch. II & Ch. III §4 Thm. 4.1 — KMW coherent unimodular subdivision); **D. Marker (2018)**; **L. E. Dickson (1913)** (*Amer. J. Math.* **35**, 413–422); **G. Farkas (1902)** (*Crelle* **124**, 1–27); **Stacks Project** Tags `00I8`, `00I9`, `01OF`, `090P`.
- **Nearest-work (`nearest_work`):**
  - **HPPS (2021)** (Thm. 4.1) & **G. Liu (2021)** (`arXiv:2112.04654v1`) — modern exposition and extensions of Knudsen–Mumford–Waterman coherent unimodular subdivision; **V. G. Berkovich (1999)** (*Invent. Math.* **137**, 1–84) — polyhedral cone complexes of polystable models.

### 3.6 `OV-D15` (Book VI Ch. 14, `ch6_14_d15_directed_form_descent.tex`) — Directed Form Descent & Uniformizer Synchronization
- **Direct human dependencies (`uses`):**
  - **M. Temkin (2017)** (`arXiv:1503.05729v2`, §2.3.2 & Thm. 2.5.2); **ALPT (2019)** (`arXiv:1806.09168v3`, Thms. 5.2.11, 5.2.13, 5.2.16, 5.2.19); **H. Matsumura (1989)** (*Commutative Ring Theory*); **Stacks Project** Tags `00KW`, `00NQ`, `00NU`, `024M`, `0258`, `025N`, `02VL`, `02VN`, `054L`.
- **Nearest-work (`nearest_work`):**
  - **S. Bosch, W. Lütkebohmert, M. Raynaud (1995)**, *Formal and rigid geometry. IV. The Reduced Fibre Theorem*, *Invent. Math.* **119** (1995), 361–398 — classical theorem achieving a flat formal model with reduced special fibre after a finite separable base extension over a rank-1 valuation base, directly comparable to descending coherent KMW-subdivided models with synchronized uniformizer to a finite extension $E/F$.
  - **A. J. de Jong (1996, 1997)** (*Publ. Math. IHÉS* **83**, §2.12, Thm. 6.5, §8.1, Thm. 8.2; *Families of curves and alterations*, *Ann. Inst. Fourier* **47** (1997), 599–621, `https://www.numdam.org/articles/10.5802/aif.1575/`).
  - **A. Grothendieck & J. Dieudonné (EGA IV$_3$, 1966)**, *Publ. Math. IHÉS* **28**, §8 (standard limit-descent apparatus for descending finite-presentation schemes, morphisms, and étaleness from a colimit base $\mathcal{O}_{\overline{F}}$ to a finite discrete subextension $O_E$).

### 3.7 `OV-D16` (Book VI Ch. 15, `ch6_15_d16_ordinary_scheme_blowup.tex`) — Ordinary Scheme Blowup Realization & Curve Application
- **Direct human dependencies (`uses`):**
  - **A. J. de Jong (1996)**, *Publ. Math. IHÉS* **83**, 51–93 (`https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf`) — **§2.12 (pp. 56–57), Thm. 6.5 & §§6.6–6.16 (pp. 83–87), §8.1 & Thm. 8.2** (strictly semistable pairs over DVRs and Dedekind bases; contrasted with Theorem B's generic-fibre preservation over a chosen smooth open).
  - **I. Swanson and C. Huneke (2006)** (`SwansonHuneke.pdf`, Propositions 5.2.1, 5.2.4, 6.8.2–6.8.4, conductor / integral closure of powers $c^s \overline{S^d}$ realizing a normalized blowup as a single ordinary scheme blowup).
  - **D. Marker (2018)** (`valued_fields.pdf`, `lem:c3-d16-level`); **Stacks Project**.
- **Nearest-work (`nearest_work`):**
  - **M. Raynaud (1974)**, *Géométrie analytique rigide d'après Tate, Kiehl...*, *Mém. Soc. Math. France* **39–40** (1974), 319–327 (`https://www.numdam.org/articles/10.24033/msmf.170/`) and **S. Bosch & W. Lütkebohmert (1993)**, *Formal and Rigid Geometry I–II*, *Math. Ann.* **295**, 291–317 & **296**, 403–429 — admissible formal blowups realizing rigid/formal modifications by a single blowup.
  - **M. Temkin (2010, 2017, 2024)** (*Stable modification of relative curves*, *JAG* **19**, Thm. 1.5; *Altered local uniformization*, *Israel J. Math.* **221**, Thm. 2.5.2; *Height reduction*, *J. Algebra* **646**, §1.1.1 — semistable modification conjecture).
  - **P. Deligne & D. Mumford (1969)** (*IHÉS* **36**, §2.7), **M. Artin & G. Winters (1971)** (*Topology* **10**, 373–383), **H. P. Epp (1973)** + **F.-V. Kuhlmann (2003)** — classical 1-dimensional / curve-base benchmarks for Part 3 §13 / Theorem B.
  - *Audit note:* Book VI Ch. 15 explicitly implements the corrected ideal-inclusion direction ($\mathcal{J}_j \subseteq \mathcal{I}_j$) fixing the reversed inclusion printed in `overview.pdf` p. 68, §8.3.6(iv).

### 3.8 `OV-D17` (Book VI Ch. 16, `ch6_16_d17_residue_char_zero.tex`) — Residue Characteristic Zero: Gauss-Ring Defectlessness & Tame Kummer Models
- **Direct human dependencies (`uses`):**
  - **F. Ambro (2015)**, *Cyclic covers and toroidal embeddings*, `https://arxiv.org/pdf/1310.3951` (`v2`, 9 Oct 2015) — **pp. 2, 24–25, Prop. 3.7 & Thm. 3.8** (tame cyclic Kummer covers of toroidal embeddings and congruence-lattice toric normalization).
  - **KKMS (1973)**, *Toroidal Embeddings I*, LNM **339**, Springer, doi:`10.1007/BFb0070318` — **Ch. I** (toric embeddings & Gordan's lemma), **Ch. II** (*Semi-Stable Reduction*), **Ch. III §4 Thm. 4.1** (KMW subdivision), and **Ch. IV §3** (*Extensions to Schemes over $R$*, p. 190).
  - **M. Temkin (2018)**, *Functorial desingularization over $\mathbb{Q}$: boundaries and the embedded case*, *Israel J. Math.* **224** (2018), 455–504, `arXiv:0912.2570v3` — **Thm. 1.1.11** (strict log resolution / monomialization of the special fibre with support control in residue char 0).
  - **A. J. Engler and A. Prestel (2005)**, *Valued Fields*, Ch. 3 (pp. 57–84, Ostrowski's theorem / defectlessness in residue char 0; Book VI Ch. 16 Thm. B gives a self-contained trace-descent proof of Gauss-ring finite normalization without invoking Ostrowski's theorem).
  - **Stacks Project:** Tags `00NN`, `00UE`, `0395`, `033B`, `033C`, `0805`, `025G`.
- **Nearest-work (`nearest_work` / `parallel`):**
  - **S. Lyu (2025)** (`arXiv:2502.12357v3`, **Thm. 7(ii)**: valuation rings of residue char 0 with divisible value group are universally Japanese — exact parallel to Ch. 16 Thm. B!).
  - **D. Abramovich & K. Karu (2000)** (*Invent. Math.* **139**, Thm. 0.3), **K. Adiprasito, G. Liu, M. Temkin (2019)** (`arXiv:1810.03131v2`, Thm. 4.7), **K. Kato (1994)** (*Toric singularities*, *Amer. J. Math.* **116**, 1073–1099), **W. Nizioł (2006)** (*JAG* **15**, 1–29).

---

## Section 4: Master Summary of Uncovered Statements Closed

All **6 previously zero-coverage Book VI.1 exposition rows** (`OV-D02`, `OV-D04`, `OV-D05`, `OV-D06`, `OV-D07`, `OV-D08`) and all **39 uncovered main statements** across `RES_HUMAN_1` Chapters 27–41 (corresponding to Book VI Chapters 1–16) now have verified human dependency links, classical method attributions, and nearest-work comparisons recorded in `W5_BOOK6_rows.tsv`, cleanly separating:
- **Direct mathematical inputs (`uses`)** actually invoked in proofs (e.g., Bouis 2023, Scholze 2012, BMS 2018, Kuhlmann 2010 & Ch. 9, Marker 2018 / Robinson 1956, Nagata 1966, Raynaud–Gruson 1971, Temkin 2010/2017/2018, ALPT 2019, ALT 2019, HPPS 2021, Liu 2021, Ambro 2015, Ulirsch 2016, Poonen 1993, KKMS 1973, de Jong 1996, Swanson–Huneke 2006, Abramovich–Temkin 2017, Stacks Project);
- **Classical methods & historical antecedents (`uses_method` / `antecedent`)** instantiated self-containedly inside Book VI's proofs (e.g., Kaplansky 1942, Krasner 1946, BGR 1984, Cohen 1946, Lucas 1878, Monsky–Washnitzer 1968, van der Put 1973/1986, Grosse-Klönne 2000, Berkovich 1990/1999, Fontaine–Wintenberger 1979, Abhyankar 1956, MacLane 1936, Vaquié 2007, Gabber–Ramero 2003);
- **Nearest-work benchmarks (`nearest_work` / `parallel`)** contextualizing the novelty of the anonymous 2026 semistable-reduction proof (e.g., Epp 1973 + Kuhlmann 2003, Deligne–Mumford 1969, Artin–Winters 1971, Bosch–Lütkebohmert 1985/1993 I–II, BLR 1990/1995 III–IV, Raynaud 1974, Knaf–Kuhlmann 2005/2009, Abramovich–Karu 2000, Karu 2000, de Jong 1997, Kelly–Morrow 2021, Dine–Ishizuka 2024, Temkin 2013/2016/2017/2024, Lyu 2025).
