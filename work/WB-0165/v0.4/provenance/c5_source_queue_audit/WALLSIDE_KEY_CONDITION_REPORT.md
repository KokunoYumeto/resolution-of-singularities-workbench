# Primary-Literature Audit: `KeyConditionOfPresentationCenter`, `KeyConditionOfPresentation`, and `KeyCondition` in `WallSideData.lean`

## 1. Executive Verdict

A first-hand inspection of 37 primary papers and preprints (all verified directly from local PDF text with 64-hex SHA-256 digests in Section 5) across weak factorization, torification, stratified toroidal geometry, logarithmic/toroidal principalization, and monomial/binomial desingularization yields the following exact findings:

1. **`KeyConditionOfPresentationCenter` (`WallSideData.lean` lines 247–255; lines 242–251 in the pre-supplement numbering cited by C5 — arbitrary nonempty boundary-exponent set `G`):**
   **No printed original source exists.** None of the 37 inspected primary texts states `KeyConditionOfPresentationCenter`, nor any equivalent theorem deducing a coordinate-blowup dual-functional inequality from a non-principal hull presentation $I_{S,w} \subseteq C \cdot (x^a : a \in G)$ with an arbitrary nonempty set $G$ of boundary-coordinate exponent vectors. In the Lean formalization (`KeyLemmaAtPoints.lean` lines 77–197; `KeyLemma/PerfectField.lean` lines 153–307), the arbitrary-set `G` statement is a formal interface generalization allowing `KeyConditionAtPoint` to consume `MonomialTowers.CoordinatesFor` (which omits `IsPrincipalAt (monomialHull π II) R`) rather than `MonomialTowers.CoordinatesFor'`; its proof in `PerfectField.lean` (lines 179–187) selects a vector $a \in G$ minimizing the optional boundary coordinate $a_i$ via `Nat.find_spec`. This matches the scope note already recorded in the C5 tome (`earlier_28_ov_j01.tex` lines 423–428; `components/ov_j01/ARTICLE_C2.tex` lines 1933–1941; `records/C5/g4qe.md` line 317).

2. **`KeyConditionOfPresentation` (`WallSideData.lean` lines 192–200 — single marked monomial $\chi^h \cdot I'$) and `KeyCondition` (`WallSideData.lean` lines 102–104 — $0 \le \sum_{t \in T_c} \lambda_t(m - e_j)$):**
   **No printed original source states either result.** None of the 37 inspected texts formulates the level-by-level inductive toric-tower scheme (`LevelCondition T Λ r` over subsets $S \subseteq \Lambda$ of weights, `coefficientIdeal X cf.coefficient S w` / `gradedIdealSum`, `IsLogMonomialWrtBasis`, `KeyCondition`, or `KeyConditionOfPresentation`) for bridging a smooth chamber resolution $W^{\mathrm{res}}_{i\pm}$ to the torification $W^{\mathrm{tor}}_i$ over an arbitrary perfect field $k$.

3. **Why the printed literature differs structurally:**
   - Every published torification-based proof of weak factorization — Abramovich–Karu–Matsuki–Włodarczyk (`AKMW02`), Matsuki (`Matsuki00`), and Abramovich–Temkin (`AT19`) — bridges $W^{\mathrm{res}}_{i\pm}$ to $W^{\mathrm{can}}_{i\pm} \to W^{\mathrm{tor}}_i$ by applying **black-box functorial principalization** to the balanced torific ideal $I^{\mathrm{res}}_{i\pm}$ (resp. $J^{\mathrm{res}}_{i\pm}$) and proving toroidality of $W^{\mathrm{can}}_{i\pm} \to W^{\mathrm{tor}}_i$ via **equivariance under an additive group action $\mathbb{G}_a^k$** ($\theta_y(z_i) = z_i + y_i z^{m_i}$). In `AT19` (`arXiv:1606.08414v1`, pp. 11–12, 26, 28), this step in positive/mixed characteristic is explicitly left conditional on **Hypothetical Statement 2.3.6** (existence of functorial, $\mathbb{G}_a^d$-equivariant principalization of locally monoidal ideals).
   - Włodarczyk's alternative proofs (`Wlo03`, `Wlo06`) avoid principalizing torific ideals on $W^{\mathrm{res}}_{i\pm}$ altogether, working instead on the cobordism via **stratified toroidal varieties**, **$G_\sigma$-invariant (stable) valuations**, and **Morelli's $\pi$-desingularization**.

4. **Closest printed antecedents (not originals of the Lean lemmas):**
   - **(a) Closest antecedents to the toric-tower `second_condition` / `KeyCondition` / toroidal-lifting step:**
     - `Wlo03` (`arXiv:math/9904076v5`), **Lemma 5.1.4** (p. 29) and **Proposition 13.2.7** (pp. 67–68): characterization of $G_\sigma$-invariant (stable) monomial valuations by the inequality $\nu(g^*(u_i)) \ge \nu(u_i)$ for all $g \in G_\sigma$. Under the unipotent automorphisms $g(z_j) = z_j + c \cdot z^m$ of the same $\mathbb{G}_m$-weight $w(m) = w(e_j)$, this stability condition is $\nu(m - e_j) \ge 0$ — the valuation-theoretic counterpart of `ToricPoint.valuation_condition`, `ToricChartData.second_condition`, and (for the exceptional valuation $\nu_E = \sum_{t \in T_c} \lambda_t$ of a coordinate blowup) `KeyCondition`.
     - `AKMW02` (`arXiv:math/9904135v4`), **Lemma 3.2.1** (pp. 17–18), **Proposition 3.2.3 & Lemma 3.2.5** (pp. 19–20), **Corollary 3.2.8** (pp. 20–21), and **Proposition 4.2.1 & Lemma 4.2.2** (pp. 23–24); expanded in `Matsuki00` (`arXiv:math/0002084v1`), **Proposition 4-1-3 & Proposition 4-1-4** (pp. 71–78), where Matsuki writes the toroidal-lifting condition for each exceptional divisor $E_w$ of $h_{i-} : W^{\mathrm{can}}_{i-} \to W^{\mathrm{tor}}_{i-}$ as $(v_j^* - m_1, w) = \mathrm{ord}_{E_w}(z_j \cdot z^{-m_1}) \le 0$.
     - `AT17` (`arXiv:1407.2629v4`), **Theorem 4.5.1 & Lemma 4.5.4** (pp. 37–38), **Theorem 4.6.3** (p. 39): characteristic-free torification over $\mathbb{Z}$ producing the toroidal quotient `weightedSpace` ($W^{\mathrm{tor}}_i$), but not the smooth blowup tower from $W^{\mathrm{res}}_{i\pm}$.
     - `AT19` (`arXiv:1606.08414v1`), **Hypothetical Statement 2.3.6** (pp. 11–12), **Lemma 5.3.7** (p. 25), **Lemma 5.4.2** (p. 26), and **§5.5** (p. 28): explicitly formulates the exact positive-characteristic lifting gap that `WallSideData.lean` bypasses.
   - **(b) Closest antecedents to the monomial-hull / log-monomial center reduction (`KeyConditionOfPresentation`, `KeyConditionOfPresentationCenter`, `MonomialTowers`):**
     - `ATW20_princ` (`arXiv:1709.03185v1`), **Definition 3.4.1, Theorem 3.4.2, Definition 3.5.1** (pp. 23–24) and **Proposition 2.2.1 / 4.4.2** (pp. 10, 35): defines the *monomial saturation* $\mathcal{M}(\mathcal{I}) = \bigcap_{\mathcal{N} \supseteq \mathcal{I} \text{ monomial}} \mathcal{N}$ (identical in set-theoretic definition to `MonomialTowers.monomialHull`) and the balanced factorization $\mathcal{I} = \mathcal{M}(\mathcal{I}) \cdot \mathcal{I}^{\mathrm{cln}}$ when $\mathcal{M}(\mathcal{I})$ is invertible (in characteristic 0, via $\mathcal{D}^\infty_X \mathcal{I}$ and Kummer blowups).
     - `Wlo05` (`arXiv:math/0401401v1`, Step 2, pp. 20–21), `BM06` (`arXiv:math/0411340v1`, §8, pp. 31–37), `Villamayor92` (§7.2, p. 36), `Kollar05` (`arXiv:math/0508332v3`, pp. 65–66): factorization $I = M(I) N(I)$ into boundary-monomial and non-monomial parts and resolution of marked monomial ideals (in `BM06`, over a perfect field for toric/binomial varieties).
     - Goward (2005, *Trans. Amer. Math. Soc.* 357, 4805–4812, DOI `10.1090/S0002-9947-05-03866-3`), as presented and generalized in `Harris13` (`arXiv:1310.1261v3`, **Propositions 5–6 & Theorem 1**, pp. 6–7): principalization of monomial ideals by codimension-2 boundary-intersection blowups $(x_i, x_{i'})$ — the antecedent only of the pure-boundary branch (`BoundaryCenter`) of `MonomialTowers.CoordinatesFor`, where `KeyCondition` is vacuous.

---

## 2. Exact Lean Definitions and Structure Checked

Files inspected directly (from the posted Lean resolution archive and `RES_HUMAN_1_C5_checkpoint_03.zip`):
- `Resolution/Desingularization/WeakFactorization/ToricTowers/WallSideData.lean` (268 lines; note that the 4 extra `*Supplement` import lines at lines 4–7 shift the pre-supplement line range 242–251 to lines 247–255),
- `Resolution/Desingularization/WeakFactorization/ToricTowers/TowerHypotheses.lean` (134 lines),
- `Resolution/Desingularization/WeakFactorization/Wall/GradedExtensionsAndWalls.lean` (255 lines),
- `Resolution/Desingularization/WeakFactorization/KeyLemma/PerfectField.lean` (308 lines) and `KeyLemma/CoordinateSet.lean` (79 lines),
- `Resolution/Desingularization/WeakFactorization/ToricTowers/KeyLemmaAtPoints.lean` (198 lines) and `KeyStage.lean` (191 lines),
- `Resolution/Desingularization/WeakFactorization/ToricBasisUpdate/InvariantStep.lean` (141 lines),
- `Resolution/Desingularization/WeakFactorization/MonomialTowers/BlowupTowers.lean` (198 lines),
- `RES_HUMAN_1_C5_checkpoint_03.zip`: `chapters/earlier_28_ov_j01.tex`, `components/ov_j01/ARTICLE_C2.tex`, `records/C4/J01_NW.md`, `records/C5/g4qe.md`, `RES_HUMAN_1/PROVENANCE.tsv`, `RES_HUMAN_1/LITERATURE.tsv`, `RES_HUMAN_1/REPORT.md`.

### Summary of the Three Predicates in `WallSideData.lean`

Given a `ToricChart X` (with cone `X.exponentCone` $= P$, weights `X.weight` $= w$, variable coordinates `IsVariableCoordinate X j` for `numBoundaryCoords ≤ j < numPolynomialCoords`, and unit vectors `variableExponent X j` $= e_j$), a `ToricBasis T` on $\ker w$ splits dual basis indices into boundary coordinates `.inl i` ($x_i$), active free/variable coordinates `.inr (.inl j)` ($y_j$, $j \in U = T.\mathrm{UnitIndex}$), and extra units `.inr (.inr e)`. A `ToricChartData X N sg R D` satisfies in particular:
- **`second_condition`** (line 64): $\forall i,\; \forall j \text{ variable},\; \forall m \in P,\; w(m) = w(e_j) \implies 0 \le \lambda_i(m - e_j)$.
- **`coefficientIdeal X cf.coefficient S w R`** (lines 90–91): $\mathrm{span}_R\{\chi^{m + c(w - w(m)) - c(w)} : m \in P,\; w(m) \in S\}$ (equal to `gradedIdealSum` by `CoefficientIdealOfToric`).
- **`KeyCondition T Tc`** (lines 102–104):
  $$\forall j \in U,\quad (\mathrm{inr}\,(\mathrm{inl}\,j)) \in T_c \implies \forall m \in P,\; w(m) = w(e_j) \implies 0 \le \sum_{t \in T_c} \lambda_t(m - e_j).$$
  Under a coordinate blowup at $C = (\chi^{b_t} : t \in T_c)$ with chart denominator $t_0 \in T_c$ (`ToricBasisUpdate/InvariantStep.lean`), the new exceptional boundary coordinate has dual functional $\lambda'_{t_0} = \sum_{t \in T_c} \lambda_t$; `KeyCondition` is precisely what preserves `second_condition` on the blowup chart.
- **`KeyConditionOfPresentation`** (lines 192–200): Assumes $I_{S,w} = \chi^h \cdot I'$ for a single marked exponent $h$, $I'$ log-monomial with respect to $T$, $y_j \in I'$ for all $j \in A \subseteq U$, $I' \subseteq C$, and $C = (y_j : j \in A) + (x_i \text{ if } io = \mathrm{some}\,i)$; concludes `KeyCondition` for $T_c = A \cup io$.
- **`KeyConditionOfPresentationCenter`** (lines 247–255): Replaces the single marked monomial $\chi^h$ by an **arbitrary nonempty set** $G \subseteq (\mathrm{Fin}\,T.\mathrm{numCoords} \to \mathbb{N})$ of boundary-coordinate exponent vectors satisfying:
  1. $\forall j \in A,\; \forall a \in G,\; \left(\prod_i x_i^{a_i}\right) y_j \in I_{S,w}$,
  2. $I_{S,w} \subseteq \mathrm{span}_R \left\{ g \cdot \prod_i x_i^{a_i} : g \in C_R,\; a \in G \right\}$,
  3. $C_R = \mathrm{span}_R \left( \{y_j : j \in A\} \cup \mathrm{Option.elim}\,io\,\emptyset\,(\{x_i\}) \right)$,
  and concludes `KeyCondition` for $T_c = A \cup io$.
- **Why `KeyConditionOfPresentationCenter` exists in Lean:** In `ToricTowers/KeyLemmaAtPoints.lean` (lines 77–197), `KeyConditionAtPoint` takes `MonomialTowers.CoordinatesFor` (lines 44–50 of `BlowupTowers.lean`), which asserts $I_{S,w} \subseteq C \cdot \mathrm{monomialHull}(D, I_{S,w})$ and $C = (y_j : j \in A) + (\text{optional } x_i)$ for $A = \{j : (x^a : a \in \mathrm{size}\,j) = \mathrm{monomialHull}(D, I_{S,w})\}$, **without** carrying the hypothesis `IsPrincipalAt (monomialHull D I_{S,w}) R` (which is only present in the primed predicate `CoordinatesFor'`, lines 52–58). Setting $G = \mathrm{size}\,j_0$ (for any $j_0 \in A$) produces a nonempty (possibly non-principal) exponent set $G$, and `KeyLemma/PerfectField.lean` (`key_lemma_of_perfect_field`, lines 153–307) proves `KeyConditionOfPresentationCenter` by choosing $a \in G$ minimizing $a_i$ when $io = \mathrm{some}\,i$ (lines 179–187).

---

## 3. Nearest Printed Antecedents: Verbatim Statements and Exact Deviations

Nothing below is an original printed source for `KeyConditionOfPresentationCenter`, `KeyConditionOfPresentation`, or `KeyCondition`. Each entry quotes the closest printed statement in the source's own notation and specifies the exact mathematical divergence from `WallSideData.lean`.

### Group A: Nearest Antecedents to `KeyCondition`, `second_condition`, and the Toric-Tower Lifting Step

#### A1. Włodarczyk (`Wlo03`), *Toroidal varieties and the weak factorization theorem*
- **Citation:** Jarosław Włodarczyk, *Toroidal varieties and the weak factorization theorem*, Invent. Math. 154 (2003), no. 2, 223–331; arXiv: `math/9904076v5` (`https://arxiv.org/abs/math/9904076`), DOI `10.1007/s00222-003-0305-8`.
- **Local PDF SHA-256:** `2f7a0bce5871db86bf84f54c4562fc053c53a4313180a6eecb66587d21e4fcfe` (`W3/papers/Wlo03_toroidal.pdf`, 70 pp.).
- **Nearest Passages (verbatim in source notation):**
  - **Lemma 5.1.4** (arXiv p. 29):
    > "Let $\nu$ be a nonnegative monomial valuation of a local noetherian ring $R$ with basis $u_1, \dots, u_k$. Let $g$ be an automorphism of $R$ such that $\nu(g(u_i)) \ge \nu(u_i)$ for any $i = 1, \dots, k$. Then $\nu(g(f)) = \nu(u_i)$ [sic; intended $\nu(f)$] for any $f \in R$."
  - **Proposition 13.2.7** (arXiv pp. 67–68):
    > "Let $(X, \mathcal{S})$ be an oriented stratified toroidal variety with an associated oriented semicomplex $\Sigma$. Then for any $\sigma \in \Sigma$ there is a $G_\sigma$-invariant ideal
    > $$I_\sigma := (G_\sigma \cdot u_1) \cdot \ldots \cdot (G_\sigma \cdot u_k),$$
    > where $u_1, \dots, u_k$ are toric parameters on $\tilde{X}_\sigma$ such that $\Delta(I_\sigma)$ contains the face $\mathrm{Inv}(\sigma)$. In particular $\mathrm{Inv}(\sigma) = \mathrm{conv}((\mathrm{Vert}(\Delta(I_\sigma)) \setminus \mathrm{Vert}(\sigma)) \cup \mathrm{Vert}_{\mathrm{semic}}(\sigma))$, where $\mathrm{Vert}_{\mathrm{semic}}(\sigma)$ denotes the set of 1-dimensional faces in the semicone $\sigma$."
    > Proof excerpt (p. 68):
    > "Denote by $v_\nu$ the vector corresponding to a toric valuation $\nu$. Note that a toric valuation $\nu$ is $G_\sigma$-invariant iff $\nu(g^*(u_i)) = \nu(u_i)$ for any $i = 1, \dots, k$ and $g \in G_\sigma$. It follows from Lemma 5.1.4 that the latter statement is equivalent to the following one: $\nu(g^*(u_i)) \ge \nu(u_i)$ for any $g \in G_\sigma$. This can be reformulated as follows: $\nu$ is $G_\sigma$-invariant iff $\mathrm{ord}(I_\sigma)(v_\nu) = \nu(u_1 \cdot \ldots \cdot u_k)$."
- **Exact differences from `WallSideData.lean`:**
  1. `Wlo03` characterizes $G_\sigma$-invariance of a valuation $\nu$ on the completion $\tilde{X}_\sigma$ over an algebraically closed field $K$ (using the proalgebraic automorphism group $G_\sigma$, with weak factorization in char 0, while Theorem 8.3.2 on p. 49 resolves stratified toroidal varieties over an algebraically closed field of arbitrary characteristic).
  2. When $g$ is the unipotent automorphism $z_j \mapsto z_j + c \cdot z^m$ with $w(m) = w(e_j)$, the inequality $\nu(g^*(z_j)) \ge \nu(z_j)$ specializes to $\nu(m - e_j) \ge 0$, which matches `ToricPoint.valuation_condition` (`GradedExtensionsAndWalls.lean` lines 201–203), `ToricChartData.second_condition` (`WallSideData.lean` line 64), and — when $\nu = \sum_{t \in T_c} \lambda_t$ is the exceptional divisorial valuation of a coordinate blowup — `KeyCondition` (`WallSideData.lean` lines 102–104).
  3. However, `Wlo03` never considers a coordinate blowup of a twisted weight/coefficient ideal `coefficientIdeal X cf.coefficient S w` on $W^{\mathrm{res}}_{i\pm}$, never writes the sum inequality $0 \le \sum_{t \in T_c} \lambda_t(m - e_j)$ for a blowup center $T_c$, and never proves anything resembling `KeyConditionOfPresentation` or `KeyConditionOfPresentationCenter`. Its proof of weak factorization (Section 12.4, p. 66) uses Morelli's $\pi$-desingularization of $\Sigma$ via stable valuations rather than torification on $W^{\mathrm{res}}_{i\pm}$.

#### A2. Abramovich–Karu–Matsuki–Włodarczyk (`AKMW02`), *Torification and factorization of birational maps*
- **Citation:** Dan Abramovich, Kalle Karu, Kenji Matsuki, and Jarosław Włodarczyk, *Torification and factorization of birational maps*, J. Amer. Math. Soc. 15 (2002), no. 3, 531–572; arXiv: `math/9904135v4` (`https://arxiv.org/abs/math/9904135`), DOI `10.1090/S0894-0347-02-00396-X`.
- **Local PDF SHA-256:** `55bbc2c58f29d4b9dbe965035f80f3844f6968eaf98076ac625132ac3b3977a5` (`W3/papers/AKMW02.pdf`, 30 pp.).
- **Nearest Passages (verbatim in source notation):**
  - **Corollary 3.2.8** (arXiv p. 21; together with p. 20 lines preceding it):
    > "Let $B = X(N, \sigma) = \mathrm{Spec}\, K[z_1, \dots, z_n^{\pm 1}]$ be a nonsingular affine toric variety, and assume that $K^*$ acts on $z_i$ by character $c_i$. Let $Y \subset B^{\mathrm{tor}}$ be an affine toric chart corresponding to a cone $\tau$ containing $v_1, \dots, v_k$, the rays in $\tau$ corresponding to the divisors to be removed from the toroidal structure. Then there exist $m_i \in \sigma^\vee$ such that $(m_i, v_j) = 0$ for $i, j = 1, \dots, k$ and $z_i/z^{m_i}$ are invariant, and a toric variety $Y'$, such that
    > $$Y = \mathrm{Spec}\, K\left[\frac{z_1}{z^{m_1}}, \dots, \frac{z_k}{z^{m_k}}\right] \times Y'.$$"
    (On p. 20: "Since $v_j \in \tau$ we have that $(v_i^* - m_i, v_j) \ge 0$ for $i, j = 1, \dots, k$, Since $m_i$ is positive we have $(m_i, v_j) = 0$, $i, j = 1, \dots, k$.")
  - **Proposition 4.2.1** (arXiv p. 23):
    > "The embedding $U^{\mathrm{can}}_{i\pm} \subset W^{\mathrm{can}}_{i\pm}$ is a toroidal embedding, and the morphism $W^{\mathrm{can}}_{i\pm} \to W^{\mathrm{tor}}_{i\pm}$ is toroidal."
  - **Lemma 4.2.2** (arXiv pp. 23–24):
    > "For each $y = (y_1, \dots, y_k) \in K^k$ consider the automorphism $\theta_y$ of $B$ defined by
    > $$\theta_y(z_i) = z_i + y_i \cdot z^{m_i},\quad i \le k, \qquad \theta_y(z_i) = z_i,\quad i > k.$$
    > Then 1. $\theta_y$ defines an action of the additive group $K^k$ on $B$. 2. The action of $\theta_y$ commutes with the given $K^*$-action. 3. The ideals $I_c$ are invariant under this action. 4. The action leaves $B_\pm$ invariant, and descends to $W_\pm$. 5. The action lifts to $B^{\mathrm{tor}}$. 6. This action on $B^{\mathrm{tor}}$ leaves the open set $B_\sigma$ invariant. 7. The induced action on $B_\sigma$ descends to a fixed-point-free action of $K^k$ on $X_\sigma$. 8. The resulting action on $X_\sigma$ is given by $\bar{\theta}_y(z_i/m_i) = z_i/m_i + y_i$; $\theta_c(f) = f$ for $f \in A_{X_{\sigma'}}$."
- **Exact differences from `WallSideData.lean`:**
  1. Characteristic 0 only: `AKMW02` proves Proposition 4.2.1 by applying char-0 canonical resolution $W^{\mathrm{res}}_{i\pm} \to W_{i\pm}$ and char-0 canonical principalization $W^{\mathrm{can}}_{i\pm} \to W^{\mathrm{res}}_{i\pm}$ of the balanced torific ideal $I^{\mathrm{res}}_{i\pm}$, and lifting the $\mathbb{G}_a^k$-action $\theta_y$ by functoriality.
  2. There is no level induction on subsets $S \subseteq \Lambda$, no twisted `coefficientIdeal`, no `IsLogMonomialWrtBasis` reduction, no `KeyCondition` inequality, and no center-from-presentation lemma (`KeyConditionOfPresentation` / `KeyConditionOfPresentationCenter`).

#### A3. Matsuki (`Matsuki00`), *Lectures on Factorization of Birational Maps*
- **Citation:** Kenji Matsuki, *Lectures on Factorization of Birational Maps*, RIMS preprint 1999; arXiv: `math/0002084v1` (`https://arxiv.org/abs/math/0002084`).
- **Local PDF SHA-256:** `dbb92853abbef108d986de12593c2ad65f99b9cedc9054543a1137560ee244c6` (`wallside/Matsuki00_math0002084.pdf`, 105 pp.).
- **Nearest Passage (verbatim in source notation):**
  - **Proposition 4-1-4** (arXiv pp. 77–78, expanding `AKMW02` Proposition 4.2.1):
    > "Let $\pi(\partial_-\sigma_{Z\max})^{\mathrm{can}}$ be the subfan of $\Sigma_-^{\mathrm{can}}$ lying over the cone $\pi(\partial_-\sigma_{Z\max})$ of $\Sigma^{\mathrm{tor}}_-$. Let $v_j$ ($j = 1, \dots, l$) be such primitive vector with $v_j \notin D^{\mathrm{tor}}$ and $v_j \in \sigma_{Z\max}$. Then any new extremal ray $w \in \pi(\partial_-\sigma_{Z\max})^{\mathrm{can}}$ to subdivide $\pi(\partial_-\sigma_{Z\max})$ sits inside of the cone $\pi(\partial_-\tau_{Z'\max, j})$, where $\pi(\partial_-\sigma_{Z\max})$ has the product structure $\pi(\partial_-\sigma_{Z\max}) = \langle \pi(v_j) \rangle \oplus \pi(\partial_-\tau_{Z'\max, j})$..."
    > Proof excerpt (p. 78):
    > "Therefore, in order to show that a new extremal ray $w \in \pi(\partial_-\sigma_{Z\max})^{\mathrm{can}}$ to subdivide $\pi(\partial_-\sigma_{Z\max})$ sits inside of $\partial_-\tau_{Z'\max, j}$ it suffices to show
    > $$(v_j^* - m_1, w) = \mathrm{ord}_{E_w}(z_j \cdot z^{-m_1}) \le 0,$$
    > where $\mathrm{ord}_{E_w}(r)$ denotes the order of the rational function $r$ on the divisor (necessarily exceptional for $h_{i-}$) corresponding to the ray $w$."
- **Exact differences from `WallSideData.lean`:**
  1. Notice the valuation inequality $(v_j^* - m_1, w) \le 0$ — equivalently $\mathrm{ord}_{E_w}(z^{m_1} / z_j) \ge 0$ — which is the single-monomial ($m_1$) divisorial-valuation reflection of `second_condition` / `KeyCondition` on an exceptional ray $w$ of $W^{\mathrm{can}}_{i-} \to W^{\mathrm{tor}}_{i-}$.
  2. However, Matsuki proves it exclusively in characteristic 0 by applying the $\mathbb{G}_a$-action $\theta_c^*(z_j) = z_j + c \cdot z^{m_1}$ via properties $(\spadesuit_{\mathrm{res}}-1)$ and $(\spadesuit_{\mathrm{can}}-1)$ of canonical resolution/principalization, obtaining $\mathrm{ord}_{E_w}(z_j z^{-m_1}) = \mathrm{ord}_{E_w}(z_j z^{-m_1} + c)$ for all $c \in K$, hence $\le 0$. There is no explicit coordinate-center blowup tower, no `coefficientIdeal`, and no `KeyConditionOfPresentation` / `KeyConditionOfPresentationCenter`.

#### A4. Abramovich–Temkin (`AT17`), *Torification of diagonalizable group actions on toroidal schemes*
- **Citation:** Dan Abramovich and Michael Temkin, *Torification of diagonalizable group actions on toroidal schemes*, J. Algebra 472 (2017), 279–338; arXiv: `1407.2629v4` (`https://arxiv.org/abs/1407.2629`), DOI `10.1016/j.jalgebra.2016.09.027`.
- **Local PDF SHA-256:** `d471338ce4c0f785e24fd8b7c63509eaeda45d2a95ba27e9ba134f4063fb3bc0` (`W4/AT17_Torification.pdf`, 51 pp.).
- **Nearest Passages (verbatim in source notation):**
  - **Theorem 4.5.1** (arXiv p. 37):
    > "Assume that a toroidal scheme $(X, D)$ is provided with a $G$-simple relatively affine action of a diagonalizable group $G = D_L$ and $S$ is a locally constant coherent multiset of characters in $L_{(X, D)}$ containing the support of $\sigma_{(X, D)}$. Then the torific blowing up $b_{X, S} : (X', D') \to (X, D)$ is permissible and $G$ acts on $(X', D')$ toroidally. Moreover, if the action on $(X, D)$ is potentially taut or loose then the action on $(X', D')$ is taut or loose, respectively."
  - **Lemma 4.5.4** (arXiv pp. 37–38):
    > "Keeping the above notation [$P = M \oplus \mathbb{N}^\sigma$, $X = \mathbb{A}_P$, $D = \mathbb{A}_P \setminus \mathbb{A}_{M^{\mathrm{gp}} \oplus \mathbb{N}^\sigma}$, $D' =$ preimage of $D$ plus exceptional divisor], let $S$ be a finite multiset in $L$ containing the support of $\sigma$. Consider the $S$-torific blowing up $b_{X, S} : X' \to X$ and let $D' \subset X'$ be the union of the preimage of $D$ and the exceptional divisor. Then the action of $G$ on $(X', D')$ is toroidal. In addition, if the action on $(X, D)$ is taut or loose then the same is true for $(X', D')$."
  - **Theorem 4.6.3** (arXiv p. 39): balanced torification along $I^X_{\sigma^0}$, giving $X' \mathbin{/\!/} G \to X \mathbin{/\!/} G$ as the normalized blowup along $\pi_*(I^X_{\sigma^0}) \cap \mathcal{O}_{X_0}$.
- **Exact differences from `WallSideData.lean`:**
  1. `AT17` works over $\mathbb{Z}$ (arbitrary characteristic) for general diagonalizable groups $G = D_L$ on log-regular schemes, and establishes the existence and toroidal structure of the normalized blowup `weightedSpace` ($W^{\mathrm{tor}}_i = B^{\mathrm{tor}}_{a_i} \mathbin{/\!/} \mathbb{G}_m$).
  2. `AT17` does **not** treat smoothing $W_{i\pm}$ or factoring $W^{\mathrm{can}}_{i\pm} \to W^{\mathrm{res}}_{i\pm}$ into regular coordinate blowups; it has no `LevelCondition`, no `coefficientIdeal`, no `KeyCondition`, and no `KeyConditionOfPresentation(Center)`.

#### A5. Abramovich–Temkin (`AT19`), *Functorial factorization of birational maps for qe schemes in characteristic 0*
- **Citation:** Dan Abramovich and Michael Temkin, *Functorial factorization of birational maps for qe schemes in characteristic 0*, Algebra & Number Theory 13 (2019), no. 2, 379–424; arXiv: `1606.08414v1` (`https://arxiv.org/abs/1606.08414`), DOI `10.2140/ant.2019.13.379`.
- **Local PDF SHA-256:** `f99f90341af717d3aa4b3ed95cd1f817bcc7e0eca302f712426b09aa668454f1` (`wallside/AT19_1606.08414.pdf`, 45 pp.).
- **Nearest Passages (verbatim in source notation):**
  - **Hypothetical Statement 2.3.6** (arXiv pp. 11–12):
    > "(1) Each locally monoidal $\mathbb{F}_p$-triple (respectively, $\mathbb{Z}$-triple) $(X, D, I)$ of dimension $\le d$ admits a principalization $\varphi_{(X, D, I)} : \tilde{X} \to \dots \to X$ in a manner functorial for regular morphisms $X' \to X$.
    > (2) Moreover, if $a : \mathbb{G}_a^d \times X \to X$ is an action such that $I$ and $D$ are equivariant: $a^{-1}I = p_X^{-1}I$ and $a^{-1}D = p_X^{-1}D$, where $p_X : \mathbb{G}_a^d \times X \to X$ is the projection, then $\tilde{X} \to X$ is $\mathbb{G}_a^d$-equivariant as well.
    > Again in mixed characteristics we also need: (3) Functoriality of toroidal charts..."
  - **Lemma 5.3.7** (arXiv p. 25):
    > "The ideal $J^{\mathrm{res}}_{i\pm}$ is locally monoidal."
  - **Lemma 5.4.2** (arXiv p. 26):
    > "The ideal $J^{\mathrm{can}}_{i\pm}$ is toroidal. Thus, $(W^{\mathrm{can}}_{i\pm}, D^{\mathrm{can}}_{i\pm}) \to (W^{\mathrm{tor}}_{i\pm}, D^{\mathrm{tor}}_{i\pm})$ is a functorial toroidal blowing up."
    > Proof excerpt (p. 26):
    > "As in [AKMW02, Proposition 4.2.2] one constructs an action of $\mathbb{G}_a^k$ on $(Y, E)$. One shows that the morphism $Y^{\mathrm{tor}} \to Y$ of charts is equivariant under this action, as well as the normalized torific ideal $J_Y$; the scheme $Y^{\mathrm{tor}}$ is written as a product of $\mathbb{G}_a^k$ with a toric scheme providing its toroidal structure. It suffices to show that the ideal defining the blowing up $Y^{\mathrm{can}} \to Y^{\mathrm{tor}}$ is a $\mathbb{G}_a^k$-equivariant monomial ideal, since then its generating monomials are not divisible by the coordinates of the $\mathbb{G}_a^k$ factor."
- **Exact differences from `WallSideData.lean`:**
  1. `AT19` isolates the exact architectural problem that `WallSideData.lean` solves in positive characteristic, and explicitly leaves it as an **unproved hypothesis** (`Hypothetical Statement 2.3.6`) over $\mathbb{F}_p$.
  2. Where `AT19` hypothesizes $\mathbb{G}_a^d$-equivariant functorial principalization of the single locally monoidal torific ideal $J^{\mathrm{res}}_{i\pm}$, `WallSideData.lean` replaces that hypothesis with an explicit, non-functorial, level-indexed tower of permissible coordinate blowups of twisted coefficient ideals `coefficientIdeal X cf.coefficient S w` and explicitly tracks `ToricChartData.second_condition` via `KeyCondition` and `KeyConditionOfPresentationCenter`.

---

### Group B: Nearest Antecedents to the Monomial-Hull / Center Reduction (`KeyConditionOfPresentation`, `KeyConditionOfPresentationCenter`, `MonomialTowers`)

#### B1. Abramovich–Temkin–Włodarczyk (`ATW20_princ`), *Principalization of ideals on toroidal orbifolds*
- **Citation:** Dan Abramovich, Michael Temkin, and Jarosław Włodarczyk, *Principalization of ideals on toroidal orbifolds*, J. Eur. Math. Soc. (JEMS) 22 (2020), no. 12, 3805–3866; arXiv: `1709.03185v1` (`https://arxiv.org/abs/1709.03185`), DOI `10.4171/JEMS/997`.
- **Local PDF SHA-256:** `31e295d8d57d2a86a2e17bbfbb97647a3acb0c8a1bad2b4e5944f627a6e2d677` (`W1_W8/ATW20_princ_1709.03185.pdf`, 55 pp.).
- **Nearest Passages (verbatim in source notation):**
  - **Definition 3.4.1** (arXiv p. 23):
    > "Let $\mathcal{I}$ be an ideal sheaf on a toroidal orbifold. Define the *monomial saturation* of $\mathcal{I}$ to be
    > $$\mathcal{M}(\mathcal{I}) := \bigcap_{\substack{\mathcal{N} \supseteq \mathcal{I} \\ \mathcal{N}\text{ monomial}}} \mathcal{N}.$$
    > Clearly $\mathcal{M}(\mathcal{I})$ is a monomial ideal containing $\mathcal{I}$, and $\mathcal{I}$ is monomial if and only if $\mathcal{M}(\mathcal{I}) = \mathcal{I}$."
  - **Theorem 3.4.2** (arXiv pp. 23–24):
    > "Let $\mathcal{I}$ be an ideal sheaf on a toroidal orbifold $X$. (1) $\mathcal{I}$ is monomial if and only if $\mathcal{D}^{(\le 1)}_X \mathcal{I} = \mathcal{I}$. (2) $\mathcal{D}^\infty_X \mathcal{I} = \mathcal{M}(\mathcal{I})$. (3) If $Y \to X$ is logarithmically smooth then $\mathcal{M}(\mathcal{I}\mathcal{O}_Y) = \mathcal{M}(\mathcal{I})\mathcal{O}_Y$."
  - **Definition 3.5.1** (arXiv p. 24):
    > "A nowhere zero ideal $\mathcal{I}$ on a toroidal orbifold is • *balanced* if the monomial ideal $\mathcal{M}(\mathcal{I})$ is invertible. • *clean* if $\mathcal{M}(\mathcal{I}) = 1$. Given a balanced ideal $\mathcal{I}$ we define its *clean part* $\mathcal{I}^{\mathrm{cln}} := (\mathcal{M}(\mathcal{I}))^{-1}\mathcal{I}$."
- **Exact differences from `WallSideData.lean`:**
  1. `MonomialTowers.monomialHull` (`BlowupTowers.lean` lines 41–42) uses the same intersection-of-monomial-ideals definition as `ATW20_princ` Definition 3.4.1 (and when principal, $\chi^h I'$ mirrors the balanced factorization $\mathcal{I} = \mathcal{M}(\mathcal{I}) \cdot \mathcal{I}^{\mathrm{cln}}$).
  2. However, `ATW20_princ` operates exclusively in **characteristic 0** (using logarithmic differential operators $\mathcal{D}^\infty_X$ in Theorem 3.4.2, Kummer blowups $\mathcal{M}(\mathcal{I})^{1/a}$, homogenization, and maximal contact), deals with arbitrary ideals on toroidal orbifolds rather than `coefficientIdeal X cf.coefficient S w` on a `ToricChartData`, and contains nothing resembling `KeyCondition`, `KeyConditionOfPresentation`, or `KeyConditionOfPresentationCenter`.

#### B2. Bierstone–Milman (`BM06`), *Desingularization of toric and binomial varieties*
- **Citation:** Edward Bierstone and Pierre D. Milman, *Desingularization of toric and binomial varieties*, J. Algebraic Geom. 15 (2006), no. 3, 443–486; arXiv: `math/0411340v1` (`https://arxiv.org/abs/math/0411340`), DOI `10.1090/S1056-3911-06-00422-X`.
- **Local PDF SHA-256:** `476dbf69e2a804b65396a8086bb2c6e48e9f884b1c2b8b074b53db67ddb2a824` (`W3/papers/BM06.pdf`, 45 pp.).
- **Nearest Passages (verbatim in source notation):**
  - **Theorem 8.5 & Remark 8.6** (arXiv p. 32):
    > "**Theorem 8.5.** Let $\underline{\mathcal{H}} = (M, N, P, \mathcal{H}, e)$ be a marked monomial ideal. Then $\underline{\mathcal{H}}$ admits a resolution of singularities. ... In these theorems, $M = M(\Sigma)$ denotes a smooth toric variety over a perfect field $k$, corresponding to a fan $\Sigma$, and $X$ denotes a closed toric subvariety of $M$."
    > "**Remark 8.6.** Theorem 8.5 in the special case $P = N$ and $e = 1$ is the principalization theorem for a marked monomial ideal (cf. [BM5, V, W])."
  - **Step 2 (monomial case $\mathcal{H} = \mathcal{D}(\mathcal{H})$)** (arXiv pp. 35–36): resolves a principal monomial ideal $(u^{\omega_1}_1 \cdots u^{\omega_q}_q)$ of marking $e$ by blowing up coordinate centers $u_{j_1} = \dots = u_{j_l} = 0$ with $\omega_{j_1} + \dots + \omega_{j_l} \ge e$ and minimality $\omega_{j_1} + \dots + \widehat{\omega_{j_k}} + \dots + \omega_{j_l} < e$.
- **Exact differences from `WallSideData.lean`:**
  1. Works over an arbitrary perfect field $k$ (like `WallSideData.lean` and `PerfectField.lean`), but only for toric/binomial ideals embedded in a smooth toric variety $M(\Sigma)$ (using standard bases of binomials and marked monomial ideals with respect to codimension-one torus-orbit closures).
  2. Has no $\mathbb{G}_m$-cobordism wall, no weight/coefficient ideals `coefficientIdeal X cf.coefficient S w`, no dual-basis `KeyCondition` inequality, and no arbitrary-set $G$ lemma `KeyConditionOfPresentationCenter`.

#### B3. Włodarczyk (`Wlo05`), *Simple Hironaka resolution in characteristic zero* (and `Villamayor92`, `BM97`, `Kollar05`)
- **Citation:** Jarosław Włodarczyk, *Simple Hironaka resolution in characteristic zero*, J. Amer. Math. Soc. 18 (2005), no. 4, 779–822; arXiv: `math/0401401v1` (`https://arxiv.org/abs/math/0401401`), DOI `10.1090/S0894-0347-05-00493-5`.
- **Local PDF SHA-256:** `40ae1c6d294838c7dc820ea6e377b117f29700cab98b8998b3dec053c8f7d8fc` (`W3/papers/Wlo05.pdf`, 28 pp.).
- **Nearest Passage (verbatim in source notation):**
  - **Step 2, Definition 3.0.10, Steps 2a–2b** (arXiv pp. 20–21):
    > "For any marked ideal $(X, \mathcal{I}, E, \mu)$ write $\mathcal{I} = \mathcal{M}(\mathcal{I})\mathcal{N}(\mathcal{I})$, where $\mathcal{M}(\mathcal{I})$ is the monomial part of $\mathcal{I}$, that is, the product of the principal ideals defining the irreducible components of the divisors in $E$, and $\mathcal{N}(\mathcal{I})$ is a nonmonomial part which is not divisible by any ideal of a divisor in $E$."
- **Exact differences from `WallSideData.lean`:** Characteristic 0 embedded resolution; $\mathcal{M}(\mathcal{I})$ is the *divisible* (principal) exceptional-divisor factor (the greatest common divisor of boundary divisors), not the minimal containing monomial ideal (`monomialHull`) nor an arbitrary nonempty exponent set $G$; no $\mathbb{G}_m$-weight `KeyCondition`.

#### B4. Goward (2005) / Harris (`Harris13`), *Monomial principalization in the singular setting*
- **Citation:** Russell A. Goward, Jr., *A simple algorithm for principalization of monomial ideals*, Trans. Amer. Math. Soc. 357 (2005), no. 12, 4805–4812, DOI `10.1090/S0002-9947-05-03866-3` (AMS PDF returned HTTP 403; verified via Corey Harris, *Monomial principalization in the singular setting*, arXiv: `1310.1261v3`, `https://arxiv.org/abs/1310.1261`).
- **Local PDF SHA-256:** `04bfcc2e9094ee892fee8522eb4d567b3fa784a66be11e9682f30a32482fb4cf` (`wallside/Harris13_1310.1261.pdf`, 7 pp.).
- **Nearest Passage (verbatim in source notation):**
  - **Theorem 1** (`Harris13`, p. 7):
    > "Let $\{Y_1, \dots, Y_n\}$ have c.i. crossings. If $D_1, \dots, D_h$ are given by $D_j = \sum a_{ij} Y_i$, where $a_{ij} > 0$, then there exists a sequence of c.i. monomial blowups at codimension 2 centers $\tilde{X} = X_n \xrightarrow{\beta_n} X_{n-1} \to \dots \xrightarrow{\beta_1} X$ such that $(I_{D_1} + \dots + I_{D_h})\mathcal{O}_{X_i}$ is c.i. monomial for each $i$ and $(I_{D_1} + \dots + I_{D_h})\mathcal{O}_{\tilde{X}}$ is locally principal."
- **Exact differences from `WallSideData.lean`:** Covers only pure boundary-monomial ideal principalization by codimension-2 centers $(x_i, x_{i'})$ (`MonomialTowers.MonomialIdealPairs` / `BoundaryCenter`, where `KeyCondition` holds vacuously because no free index $j \in U$ belongs to $T_c$); says nothing about non-boundary free coordinates $y_j$, weight ideals, `KeyCondition`, or `KeyConditionOfPresentation(Center)`.

---

## 4. Synthesis of the Four Explicit Questions

| Question | Answer | Evidence Basis |
|---|---|---|
| 1. Does any printed text state `KeyConditionOfPresentationCenter` (arbitrary nonempty exponent-vector set `G`, `WallSideData.lean` 247–255)? | **No.** | Verified across all 37 primary PDFs listed in Section 5; confirmed as an internal Lean interface generalization in `KeyLemmaAtPoints.lean` / `KeyLemma/PerfectField.lean` (and noted as absent from the C5 principal-hull derivation in `earlier_28_ov_j01.tex` 423–428 and `ARTICLE_C2.tex` 1933–1941). |
| 2. Does any printed text state `KeyConditionOfPresentation` (single marked monomial $\chi^h \cdot I'$, lines 192–200) or `KeyCondition` ($0 \le \sum_{t \in T_c} \lambda_t(m - e_j)$, lines 102–104)? | **No.** | Verified across all 37 primary PDFs; all published torification proofs (`AKMW02`, `Matsuki00`, `AT19`) use char-0 canonical principalization + $\mathbb{G}_a^k$-equivariance (or leave positive char as `AT19` Hypothetical Statement 2.3.6), while `Wlo03`/`Wlo06` use Morelli $\pi$-desingularization of stratified toroidal cobordisms. |
| 3a. Closest printed antecedent to the toric-tower `KeyCondition` / toroidal-lifting invariant? | `Wlo03` Lemma 5.1.4 & Prop. 13.2.7 ($G_\sigma$-stability $\nu(g^*(u_i)) \ge \nu(u_i)$); `AKMW02` Cor. 3.2.8, Prop. 4.2.1 & Lem. 4.2.2; `Matsuki00` Prop. 4-1-4 ($(v_j^* - m_1, w) \le 0$); `AT17` Thm. 4.5.1, Lem. 4.5.4, Thm. 4.6.3; `AT19` Hyp. Stmt. 2.3.6 & Lem. 5.4.2. | See Section 3, Group A for verbatim statements and exact structural divergences. |
| 3b. Closest printed antecedent to the center-from-hull / log-monomial reduction? | `ATW20_princ` Def. 3.4.1, Thm. 3.4.2, Def. 3.5.1 (monomial saturation $\mathcal{M}(\mathcal{I})$ and balanced factorization $\mathcal{I} = \mathcal{M}(\mathcal{I}) \mathcal{I}^{\mathrm{cln}}$); `BM06` §8 Thm. 8.5 (marked monomial ideals over a perfect field); `Wlo05` Step 2; Goward (2005) / `Harris13` Thm. 1 (codim-2 boundary blowups). | See Section 3, Group B for verbatim statements and exact structural divergences. |

---

## 5. Complete Manifest of Inspected Primary Texts (37 PDFs, All Verified First-Hand)

All files were inspected directly from local cached PDF copies verified by the full 64-hex SHA-256 digests below.

| # | Cache Subpath | Authors / Short Title | arXiv ID / DOI / URL | Pages | Bytes | Full SHA-256 |
|---|---|---|---|---:|---:|---|
| 1 | `W3\papers\AKMW02.pdf` | Abramovich–Karu–Matsuki–Włodarczyk, *Torification and factorization of birational maps* (JAMS 2002) | `arXiv:math/9904135v4`, DOI `10.1090/S0894-0347-02-00396-X` | 30 | 451510 | `55bbc2c58f29d4b9dbe965035f80f3844f6968eaf98076ac625132ac3b3977a5` |
| 2 | `W3\papers\Wlo03_toroidal.pdf` | Włodarczyk, *Toroidal varieties and the weak factorization theorem* (Invent. Math. 2003) | `arXiv:math/9904076v5`, DOI `10.1007/s00222-003-0305-8` | 70 | 938326 | `2f7a0bce5871db86bf84f54c4562fc053c53a4313180a6eecb66587d21e4fcfe` |
| 3 | `W3\papers\Wlo00_cobordisms.pdf` | Włodarczyk, *Birational cobordisms and factorization of birational maps* (JAG 2000) | `arXiv:math/9904074v1` | 23 | 213771 | `ac86c460c3a039284565630ef63a77028af53a71697d4d0deb356574d2b3aa9c` |
| 4 | `W4\AT17_Torification.pdf` | Abramovich–Temkin, *Torification of diagonalizable group actions on toroidal schemes* (J. Algebra 2017) | `arXiv:1407.2629v4`, DOI `10.1016/j.jalgebra.2016.09.027` | 51 | 661004 | `d471338ce4c0f785e24fd8b7c63509eaeda45d2a95ba27e9ba134f4063fb3bc0` |
| 5 | `wallside\AT19_1606.08414.pdf` | Abramovich–Temkin, *Functorial factorization of birational maps for qe schemes in characteristic 0* (ANT 2019) | `arXiv:1606.08414v1`, DOI `10.2140/ant.2019.13.379` | 45 | 594587 | `f99f90341af717d3aa4b3ed95cd1f817bcc7e0eca302f712426b09aa668454f1` |
| 6 | `wallside\Wlo06_math0601649.pdf` | Włodarczyk, *Simple constructive weak factorization* (Proc. Sympos. Pure Math. 80, 2009) | `arXiv:math/0601649v1` | 32 | 593137 | `811c0cbf4c8376cc073302b74a8dd7b1b26cfeac44bd2d39527f99e72f3cded8` |
| 7 | `wallside\Matsuki00_math0002084.pdf` | Matsuki, *Lectures on factorization of birational maps* (RIMS 1999) | `arXiv:math/0002084v1` | 105 | 738142 | `dbb92853abbef108d986de12593c2ad65f99b9cedc9054543a1137560ee244c6` |
| 8 | `wallside\AdJ97_alggeom9603018.pdf` | Abramovich–de Jong, *Smoothness, semistability, and toroidal geometry* (JAG 1997) | `arXiv:alg-geom/9603018v1` | 12 | 177702 | `c9265d149f37a8a9d254ca8f0eb40262009006a660b827b7e80a3c2a6d1b0397` |
| 9 | `W3\papers\AMR99.pdf` | Abramovich–Matsuki–Rashid, *A note on the factorization theorem of toric birational maps after Morelli and its toroidal extension* (Tohoku 1999) | `arXiv:math/9803126v2` | 56 | 415314 | `f8d6de590e469d568c3601d67958a4e2b177f5340beb8dee257fbca1d25bc521` |
| 10 | `W3\papers\MatsukiKaru00.pdf` | Matsuki, *Erratum to [AMR99]* | `arXiv:math/0006038v1` | 3 | 65578 | `79769438d7ff366abe065e48378bc208c629e59789984c7a4a9a82b1f7865222` |
| 11 | `W3\papers\Wlod20.pdf` | Włodarczyk, *Functorial resolution except for toroidal locus. Toroidal compactification* | `arXiv:2007.13846v1` | 82 | 887813 | `5fe055dfab628d6636212f3a385139c00987228df8a4c8eabaa3a8ffdc8ec425` |
| 12 | `W3\papers\Wlo05.pdf` | Włodarczyk, *Simple Hironaka resolution in characteristic zero* (JAMS 2005) | `arXiv:math/0401401v1`, DOI `10.1090/S0894-0347-05-00493-5` | 28 | 438468 | `40ae1c6d294838c7dc820ea6e377b117f29700cab98b8998b3dec053c8f7d8fc` |
| 13 | `W1_W8\ATW20_princ_1709.03185.pdf` | Abramovich–Temkin–Włodarczyk, *Principalization of ideals on toroidal orbifolds* (JEMS 2020) | `arXiv:1709.03185v1`, DOI `10.4171/JEMS/997` | 55 | 662697 | `31e295d8d57d2a86a2e17bbfbb97647a3acb0c8a1bad2b4e5944f627a6e2d677` |
| 14 | `W1_W8\ATW20_destack_1709.03206.pdf` | Abramovich–Temkin–Włodarczyk, *Toroidal orbifolds, destackification, and Kummer blowings up* | `arXiv:1709.03206v1` | 29 | 412055 | `bb1be02086dd014170fa7021ce44906d1c3c4a2f664977c823697e5155e7117f` |
| 15 | `W3\papers\ATW20Weight.pdf` | Abramovich–Temkin–Włodarczyk, *Functorial embedded resolution via weighted blowings up* | `arXiv:1906.07106v3` | 20 | 316203 | `8707c3d6f77a68bd7aacce8ce878ae8e58c4274189c1b84cd1934a770196ea6c` |
| 16 | `W4\ATW20_RelativeDesing.pdf` | Abramovich–Temkin–Włodarczyk, *Relative desingularization and principalization of ideals* | `arXiv:2003.03659v2` | 90 | 1083631 | `98044835f4a2133732352dcf901b88f6f675143eee1dc1a0047a2ff963522cd2` |
| 17 | `wallside\ATW25_2503.13345.pdf` | Abramovich–Temkin–Włodarczyk, *Functorial monomialization and uniqueness of centers for relative principalization* | `arXiv:2503.13345v1` | 7 | 139022 | `d0fd1c9a73fbbb083502a37ca3feeddb6955343b5b12d9c0fd9779060b0cf292` |
| 18 | `W3\papers\BM97.pdf` | Bierstone–Milman, *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant* (Invent. Math. 1997) | DOI `10.1007/s002220050141` | 30 | 316665 | `df21a46219e040ff5489a640a761aedc3be2b88a0bce1720d843cd3665fc82bd` |
| 19 | `W3\papers\BM06.pdf` | Bierstone–Milman, *Desingularization of toric and binomial varieties* (JAG 2006) | `arXiv:math/0411340v1`, DOI `10.1090/S1056-3911-06-00422-X` | 45 | 466756 | `476dbf69e2a804b65396a8086bb2c6e48e9f884b1c2b8b074b53db67ddb2a824` |
| 20 | `W3\papers\BM07.pdf` | Bierstone–Milman, *Functoriality in resolution of singularities* (Publ. RIMS 2008) | `arXiv:math/0702375v1` | 27 | 316042 | `5fb3846588234976bf8281f58a04f3755398457734189ddcc18a2d8c1318a463` |
| 21 | `W3/papers/Villamayor89.pdf` | Villamayor, *Constructiveness of Hironaka's resolution* (Ann. Sci. ÉNS 1989) | `https://www.numdam.org/item/ASENS_1989_4_22_1_1_0/` | 33 | 2899583 | `3d0b98a51d764a62cc422a75c449c2074529008098868805c214b529051991d1` |
| 22 | `W3/papers/Villamayor92.pdf` | Villamayor, *Patching local uniformizations* (Ann. Sci. ÉNS 1992) | `https://www.numdam.org/item/ASENS_1992_4_25_6_629_0/` | 50 | 5447427 | `0a915ab02c23c9accddece642aa409e3c6a6e401d1914da4015ad0f4fbebe996` |
| 23 | `wallside\Kollar05_math0508332.pdf` | Kollár, *Resolution of Singularities — Seattle Lecture* | `arXiv:math/0508332v3` | 69 | 742087 | `b4d7f612cab880d7b7ad5e805ec386f99a3d604944648d6bd11c2a850e97b537` |
| 24 | `wallside\Harris13_1310.1261.pdf` | Harris, *Monomial principalization in the singular setting* (generalizing Goward 2005) | `arXiv:1310.1261v3` | 7 | 681651 | `04bfcc2e9094ee892fee8522eb4d567b3fa784a66be11e9682f30a32482fb4cf` |
| 25 | `wallside\Blanco09_0902.2887.pdf` | Blanco, *Desingularization of binomial varieties in arbitrary characteristic. Part I* | `arXiv:0902.2887v2` | 31 | 387723 | `f67b1adf9f5cec10c6ed54898d312e90ce6f10ae6216e07d8e14b4c8cc120ed0` |
| 26 | `wallside\Blanco10_1009.0636.pdf` | Blanco, *Desingularization of binomial varieties in arbitrary characteristic. Part II* | `arXiv:1009.0636v1` | 21 | 299567 | `080165650d408e39e8c3f582627ceacdb52402c51290791bcfb369700516babe` |
| 27 | `wallside\AW97_alggeom9609013.pdf` | Abramovich–Wang, *Equivariant resolution of singularities in characteristic 0* (MRL 1997) | `arXiv:alg-geom/9609013v1` | 7 | 123218 | `847b71181994515497ad884536aa772f4795b3a8a40e141bb4f93ce73f983c82` |
| 28 | `wallside\AT15_Luna_1505.00754.pdf` | Abramovich–Temkin, *Luna's fundamental lemma for diagonalizable groups* | `arXiv:1505.00754v1` | 38 | 491979 | `aa9b7ac260cd24915038109daf6c2cd8a8e9527857735681bb0f01f242742cff` |
| 29 | `wallside\Wlo22_TorusActions_2203.03090.pdf` | Włodarczyk, *Functorial resolution by torus actions* | `arXiv:2203.03090v4` | 50 | 774627 | `112fd1d1d9a652c0f4921e162f5736a61ad273e399dcce9112a95eecb121981f` |
| 30 | `wallside\BR19_1905.00872.pdf` | Bergh–Rydh, *Functorial destackification and weak factorization of orbifolds* | `arXiv:1905.00872v1` | 37 | 446955 | `dd358b6e10e8b28bbc5b34d1e3d28dd6e112712d0220fd342023d498e943983c` |
| 31 | `wallside\AK00_alggeom9707012.pdf` | Abramovich–Karu, *Weak semistable reduction in characteristic 0* (Invent. Math. 2000) | `arXiv:alg-geom/9707012v1` | 23 | 307413 | `d8ea2413d02d52091b06aab4581f42628a3678f082c20784c204961ffbbed8d3` |
| 32 | `W3\papers\Karu05_LocalStrong.pdf` | Karu, *Local strong factorization of birational maps* (JAG 2005) | `arXiv:math/0303148v1` | 9 | 140254 | `a7fb769b02da42b3841b59d1b9586461fdb85baa0be708d0f31aa87de6a44984` |
| 33 | `W3\papers\Cutkosky09.pdf` | Cutkosky, *Resolution of singularities for 3-folds in positive characteristic* (AJM 2009) | `arXiv:math/0606530v4` | 55 | 674745 | `5f8628d855b0cd1d51757f72721384c1c2c78757c5defe60e5eead86575b3fba` |
| 34 | `W6_W7\Quek22_2005.05939.pdf` | Quek, *Logarithmic resolution via weighted toroidal blow-ups* | `arXiv:2005.05939v7` | 53 | 681538 | `4912ede4dca8d4701123d5665524f1d012a0932011bff94cda11d15dc37ba3a9` |
| 35 | `W5\Temkin_1503.05729v2.pdf` | Temkin, *Altered local uniformization of Berkovich spaces* | `arXiv:1503.05729v2` | 14 | 239777 | `f8a5fdd932b530345ada35a816e700a8ae59eee5587ac3dbaeac64b5929be990` |
| 36 | `W5\Temkin_1610.09162v2.pdf` | Temkin, *Topological transcendence degree* | `arXiv:1610.09162v2` | 21 | 315580 | `df32be2841a71677ded61b9957fe50e650b2e41ba9874daf96b15330bc4c75af` |
| 37 | `W5\Temkin_2301.09160.pdf` | Temkin, *Height reduction for local uniformization of varieties and non-Archimedean spaces* | `arXiv:2301.09160v2` | 26 | 368290 | `c60c7fb28afcbcda4490cf72b33104f84c80d9e13a320d185ef50bf1eeca67f7` |

*Note on non-OA / 403 items:* Russell Goward's 2005 *Trans. Amer. Math. Soc.* paper (`DOI 10.1090/S0002-9947-05-03866-3`) returned HTTP 403 from `ams.org` and was not directly downloaded; its algorithm and exact center structure (codimension-2 boundary-intersection blowups) are verified via `Harris13` (`arXiv:1310.1261v3`, #24 above) and citations in `Blanco09`/`Blanco10` (#25–26). Robert Morelli's *The birational geometry of toric varieties* (*J. Algebraic Geom.* 5 (1996), 751–782) is verified via its complete exposition in `AMR99` (`arXiv:math/9803126v2`, #9) and `Wlo03` (#2).
