# Pack 1 Notes: F-Finite Deferred Groups 1 and 2 (`FF-DEFERRED-CLOSURE` and `FF-14.8-FACTORIZATION`)

- **Prepared by:** Gemini 4 Neon (Google), extra high effort
- **Date:** 9 December 2026
- **Target run:** `SERIES_TOMES_REST` (`RES-HUMAN-1`, against `checkpoint_48`)
- **License / Attribution:** Dedicated to the public domain under CC0 1.0. No credit beyond the article's provenance note is required.
- **Role in `RES-HUMAN-1`:** Independent writer draft for two of the three Lean-deferred groups in Section 14 of `res-F-finite.tex`. Per `SERIES_TOMES_REST_in_044.md`, because these proofs were written from the Lean formalization by an independent model, a single thorough check by `SERIES_TOMES_REST` against the cited Lean declarations constitutes an independent check for `CHECK_EVENTS.tsv`.

---

## 1. Scope Covered in This Pack

1. **Part I (`FF-DEFERRED-CLOSURE` — Proposition 14.14, Statements (A) and (B)):**
   - Lemma 1.1 (`lem:adic-complete`): Adic completion idempotence, convergence of boundary-multiple series $\sum g_i (zv)^i$ in $\widehat{R}$, and transfer of maximal-ideal divisibility $x/\mu \in \widehat{R}$ to $\widehat{S}$.
   - Lemma 1.2 (`lem:max-ideal-div-z`): Maximal ideal of $\widehat{R}_{\sigma,\mathrm{ctr}}$ lies in $z\widehat{R}$.
   - Lemma 1.3 (`lem:hasse-root-bounds`): Non-strict and strict Hasse-derivative root bounds for separated simple roots.
   - Theorem 1.4 (`thm:prop14-14-A`): Statement (A) — existence of $\beta_b$ in both ramified and exchange follow-ups to an adjoin-root step.
   - Lemma 1.5 (`lem:mfc-helpers`): Monomial-denominator stability, completion stability, chart-monomial membership, and twisted boundary coordinates in $\mathcal{D} = \operatorname{mfc}_{A_0}(\widehat{R})$.
   - Lemma 1.6 (`lem:fixed-slope-newton`): Fixed-slope Newton iteration $Z_{k+1} = Z_k - f(Z_k)/f'(U_0)$ proving $a \in \mathcal{D}$.
   - Lemma 1.7 (`lem:picard-twist`): Normalized Picard iteration for $X = \eta/h \in \mathcal{D}$ and $\phi(g) \in \mathcal{D}$ in folded ramified and exchange steps.
   - Theorem 1.8 (`thm:prop14-14-B`): Statement (B) — forward stability of $\mathcal{D}$ across adjoin-root, unfolded ramified, folded ramified, and exchange steps.

2. **Part II (`FF-14.8-FACTORIZATION` / `FF-DEFERRED-COMPLETION-FACTORS` — Theorem 14.8(iii), (iv)):**
   - Lemma 2.1 (`lem:tate-weierstrass`): Weierstrass division, Tate–Weierstrass preparation, and monic $G$-adic expansion over closed bounded valuation subrings $A \subseteq \Omega$.
   - Lemma 2.2 (`lem:dominant-coeff`): Existence of a dominant monomial coefficient in the Noetherian completed chart ring $\widehat{S_2}$.
   - Proposition 2.3 (`prop:exists-weierstrass-fact`): Existence of the Weierstrass–Frobenius factorization (`IsWeierstrassFactorization`) with monomialized $(P_k^{(q)})^{[i]}(a')$ in both exchange and folded ramified steps.
   - Lemma 2.4 (`lem:root-of-unity-avg`): Root-of-unity averaging ($N = p(d+1)+1$) proving $\psi_0 \in \widehat{S'}$ (`MonomialFactorMemCompletion`).
   - Lemma 2.5 (`lem:chart-taylor-recovery`): Chart-level Taylor recovery $\sum \bar{\phi}(D^{(i)}(g))(U')^i = g$ via $p$-basis contraction.
   - Theorem 2.6 (`thm:continuous-taylor-map`): The continuous completed-ring Taylor homomorphism $\tau \colon \widehat{S} \to \Omega[[T]]$ (unified construction covering both exchange `ExistsContinuousTaylorMapOnCompletion` and folded `exists_completionRingHom_powerSeries_of_folded`) and proof that $\tau(g)$ has last dominant index $0$ with value $|g|$ for every monomial $g \in \widehat{S}$.
   - Lemma 2.7 (`lem:fubini`): Nonarchimedean Fubini summation.
   - Proposition 2.8 (`prop:unit-factor-series`): Construction of the unit-factor series $E \in \widehat{R'}[[T]]$ (`ExistsUnitFactorSeries`).
   - Lemma 2.9 (`lem:poly-eval-dom0`): Dominant index $0$ with value $|P(\beta)|$ for twisted polynomial evaluations $(\tau(P))(T_1)$.
   - Theorem 2.10 (`thm:reexpansion-strassmann`): Identification of the re-expansion Strassmann index with the largest dominant index $k^*$ in both exchange (`ReexpansionIndexEqDominantIndex`) and folded ramified (`FoldReexpansionIndex`) steps, plus the strict inequality $|P_{k'}(T_1)| < 1$ for $k' < k^*$ in the folded case.

---

## 2. Important Mathematical Catch vs. `res-F-finite.tex` p. 96

In `res-F-finite.tex` p. 96, the brief parenthetical sketch of Proposition 14.14(A) writes `$(U_{\sigma_{i+1}} - c)^q$, resp. $b^q \phi_0(h)\beta_{i+2}$`. In the actual Lean proof (`AdicLimitsInMaximalIdealPowers.lean:231–246`), the **ramified** choice is strictly
\[
  \beta_b = (U_{\sigma_{i+1}} - c)^q z,
\]
with an extra factor of the full boundary product $z = \prod_{k=1}^r x_k$ of $d$. Both halves of Statement (A) require this extra $z$:
1. The ratio $1 - (a - c^q)/(U_{\sigma_{i+1}} - c)^q$ lies in $\mathfrak{m}_{\widehat{R}_{\sigma_{i+2},\mathrm{ctr}}} \subseteq z \widehat{R}$ (Lemma 1.2), so dividing by $z$ keeps $(U_{\sigma_i}^q - a)/\beta_b$ inside $\widehat{R}$.
2. Because $|(U_{\sigma_{i+1}} - c)^q| = \varrho_{\sigma_{i+1}}^q \le \varrho_{\sigma_i}^q$ is **non-strict**, Lemma 1.3(a) and (q5) yield only $t^{j'-1} f^{[j']}(a)/f'(a) \in \widehat{R}$ (without a $1/z$ factor); the extra $z$ in $\beta_b = tz$ supplies $z^{j'-1}/z = z^{j'-2} \in \widehat{R}$ for every $j' \ge 2$.

By contrast, in the **exchange** case $|\beta_b| = |b^q \phi_0(h)\beta_{i+2}| = |U_{\sigma_i}^q - a| < \varrho_{\sigma_i}^q$ is **strict**, so Lemma 1.3(b) and (q5) directly produce $\beta_b^{j'-1} f^{[j']}(a)/(f'(a) z) \in \widehat{R}$ with no extra $z$. We recommend noting this precision when integrating Part I into the exposition of Proposition 14.14.

---

## 3. Reading Receipt (Lean Files Read in Full Before Drafting)

All files below live under `Resolution/Desingularization/LogResolution/FFiniteResolution/CoefficientFields/`:

- `ChainToZeroPotential.lean` (607 lines, read in full)
- `StepListRecords.lean` (98 lines, read in full)
- `PowerSeriesCoefficients/AdicLimitsInMaximalIdealPowers.lean` (1,097 lines, read in full)
- `PowerSeriesCoefficients/AdjoinRootMonomialQuotients.lean` (148 lines, read in full)
- `PowerSeriesCoefficients/AdjoinSeparableRootInvariant.lean` (420 lines, read in full)
- `PowerSeriesCoefficients/MonomialInChartToCompletion.lean` (1,192 lines, read in full)
- `PowerSeriesCoefficients/ExchangeStepMonomials.lean` (1,181 lines, read in full)
- `PowerSeriesCoefficients/WeierstrassPreparationDivision.lean` (909 lines, read in full)
- `PowerSeriesCoefficients/DominantCoefficientInCompletion.lean` (226 lines, read in full)
- `PowerSeriesCoefficients/ExpansionInPowers.lean` (280 lines, read in full)
- `PowerSeriesCoefficients/TwistedCaseDominantCoefficient.lean` (296 lines, read in full)
- `PowerSeriesCoefficients/ClosestCenterWeierstrassFactorization.lean` (462 lines, read in full)
- `PowerSeriesCoefficients/FoldCaseOfDominantCoefficient.lean` (150 lines, read in full)
- `PowerSeriesCoefficients/DominantIndexAndPotential.lean` (lines 1–230 + declaration audit across all 814 lines)
- `PowerSeriesCoefficients/RootOfUnityAverage.lean` (220 lines, read in full)
- `PowerSeriesCoefficients/ExchangeFieldConditions.lean` (1,035 lines, read in full)
- `PowerSeriesCoefficients/WeightedBoundedSeries.lean` (233 lines, read in full)
- `PowerSeriesCoefficients/CoefficientBoundedSeries.lean` (849 lines, read in full)
- `PowerSeriesCoefficients/ExchangeSeriesFactorization.lean` (410 lines, read in full)
- `PowerSeriesCoefficients/ExchangeSeriesReexpansionIndex.lean` (93 lines, read in full)
- `PowerSeriesCoefficients/FoldCompletionPowerSeriesMap.lean` (242 lines, read in full)
- `PowerSeriesCoefficients/FoldReexpansionIndexReduction.lean` (79 lines, read in full)
- `PowerSeriesCoefficients/FoldReexpansionIndex.lean` (81 lines, read in full)
- `PowerSeriesCoefficients/ReexpansionStrassmannIndex.lean` (305 lines, read in full)

Every `lean_file` and `lean_line` entry in `FF_STEPS.tsv` was programmatically verified against the Lean source tree.

---

## 4. Zero-Collision Plan for Subsequent Packs from Gemini 4 Neon

To avoid colliding with `SERIES_TOMES_REST`'s active `PFF-FinitePairsOfWound` work (FP3b–FP7), our next independent writer packs target untouched sections:
- **Pack 2 (`FF-14.5-CHART`):** Complete proofs of the remaining Section 14 deferred group (coefficient fields, Hasse–Schmidt derivations, and twisted completion inclusions / injectivity for Definition 14.5).
- **Pack 3 (`OV-J04`, `OV-J02`, `OV-J03`, `OV-J01`):** Weak Factorization (toric weak factorization, toroidal wall-crossing zigzag, scheme realization of spaces, and toroidalizing towers).
- **Pack 4 (`MC-TORIC-ADIC`, `MC-TORUS-DESCENT`, `MC-WINDOW-DICTIONARY`):** Mixed-characteristic Section 6 foundations.
