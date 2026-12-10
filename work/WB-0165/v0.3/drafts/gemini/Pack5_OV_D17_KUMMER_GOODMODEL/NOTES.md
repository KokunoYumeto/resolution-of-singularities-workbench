# Writer's Notes — Pack 5 (`OV-D17`: Kummer Normalization, Defectless Gauss Rings, and Toroidal Good Models in Residue Characteristic Zero)

Written by Gemini 4 Neon (Google) at extra high effort, 10 December 2026.
**No human has checked this pack.** Dedicated to the public domain under CC0 1.0 Universal.
Underlying formal mathematics: anonymous 6 December 2026 Lean 4 formalization (`Desingularization/`).

## Files in this pack
1. `OV_D17_KUMMER_GOODMODEL.tex` and `OV_D17_KUMMER_GOODMODEL.pdf` (30 pages; compiled with 3-pass LuaLaTeX: 0 errors, 0 warnings, 0 overfull boxes, 0 underfull boxes, 0 undefined references, 0 missing characters).
2. `STEPS.tsv`: 106 Lean 4 declaration anchors covering every theorem, proposition, lemma, and definition in Sections 1–7, each machine-verified against `Resolution\Desingularization\`.
3. `NOTES.md`: this note.

## Five structural observations where the Lean source refines `overview.tex` §8.5 (pp. 70–71)
1. **No Galois descent in `KummerCovers/ToricCharts/` (`toricChartLocalization`):**
   Given `ChartData` with étale $\varphi\colon P_s \to A_s = A[T]/(T^d - u)$, the local integral closure of $A \otimes_O O'$ in $L_z = (A \otimes_O O')[1/(1 \otimes \varpi')]$ is constructed directly as the étale base change $C_s := T_s \otimes_{P_s} A_s$ (`ChartTensorRing.lean:151`), without taking Galois invariants. Because $\sum a'_i \varepsilon_i = M q_0$ ($M = m/d$), $T_s$ picks a single branch $\prod (\chi^{\varepsilon_i})^{a'_i} = (\varpi')^M$, forcing $\iota_A(\bar{T}) \iota_A(\prod x_i^{a'_i}) = t_1^M$ (`AdmissibleElements.lean:60`). On $L_z$, $\tau := \varpi_L^M (\prod x_{L,i}^{a'_i})^{-1}$ already satisfies $\tau^d = i_A(u)$ (`ChartGenericFiber.lean:68`), so $A_s$ maps directly into $L_z$ compatibly with $T_s$.
2. **Exact footprint of `CharZero (IsLocalRing.ResidueField O)`:**
   Unused in `regularParameters_monomialFactorization` (which actually constructs the Eisenstein DVR root extension $O[T]/(T^m - \varpi)$, despite its filename), `multiplicityBound`, `genericCharts_exist`, `toricModel_flat`, `toricModel_reduced`, `isNormal_of_isToric`, and **all 9 files of `KummerCovers/ToricCharts/`**. It enters in exactly three places:
   - `KummerCovers/ChartEtale.lean:68-79, 120`: $d \in B^\times$ for étaleness of $B[T]/(T^d - u)$ and perfection/separability of the residue extension $\kappa(\mathfrak{p}) \to \kappa(Q)$;
   - `GoodModels/LogSmoothCoordinates/LogCoordinatesOfEtaleToricChart.lean:70, 150`: separability of minimal polynomials of residue elements over $\kappa(O')(x_J)$ to get $(\partial Q/\partial X_0)(f, W) \in S^\times$;
   - `SemistableReduction/Defectless/`: $v_C(|G|) = 1$ in `GaussRingGalois.lean:224` and $v_C([M:K]) = 1$ in `FiniteIntegralClosureTransfer.lean:58`.
3. **Direct monomial factorization without Auslander–Buchsbaum (`multiplicityBound`):**
   `RegularLocalRingDomain.lean` + `RegularSystemOfParameters.lean` prove directly by induction on dimension and Krull's intersection theorem that regular parameters are prime and yield $\varpi_w = e \prod x_i^{a_i}$ with $a_i = \operatorname{ord}_{(x_i)}(\varpi_w)$. The global exponent $m$ is taken as the finite product of $\max(1, \operatorname{ord}_P(\varpi|_U))$ over minimal primes of $(\varpi|_U)$ on a finite affine cover of $W$, without enumerating global irreducible components.
4. **Character-determinant proof of `gaussRing_hasNoDefect` (no Dedekind discriminant in the Galois case):**
   `GaussRingGalois.lean` proves triviality of inertia directly via value-group surjectivity + integral unit-valuation denominators + a $|G|$-term telescoping sum ($v_V(|G| x) < v_V(x)$ contradicting $v_V(|G|) = 1$), deduces injectivity of residue characters $\chi_\sigma\colon B \to \kappa(V)$, applies Dedekind's independence of monoid homomorphisms (`linearIndependent_monoidHom`), extracts a unit-determinant matrix $A \in M_{|G|}(V)$, and solves $Aa = (\sigma(x))$ in $V$ by Cramer's rule + Galois invariance ($a_\tau \in C(t) \cap V = O$). Normalized trace $d^{-1} \operatorname{Tr}_{M/K}$ is used solely in `FiniteIntegralClosureTransfer.lean` to descend finiteness from the Galois closure $M$ back to $K$.
5. **Zero-padding and dropped sharpness in `exists_logCoordinates_of_etale_toricChart`:**
   `LogCoordinatesOfEtaleToricChart.lean:32` leaves sharpness `_hsh` unused (local sharpness of $Q_t$ comes solely from the adapted basis $(l, q_0, b)$ of $\mathbb{Z}^n / (L_I \oplus \mathbb{Z} q_0)$), proves only the lower bound $\ell + r + s \le D = \operatorname{trdeg}_k(K_s)$ (`EtaleTranscendenceBound.lean:32`), and pads the small parameters $y$ with zeros from $c_0 = \ell + s - d$ up to $c = D - r - d$ (`LogCoordinatesOfEtaleToricChart.lean:165-166`).

## External formal interfaces retained at their exact scope
- `StrictLogResolutionTheorem` and `NoetherianQuasiExcellentOfResidueCharZero` (Section 2).
- The polynomial-ring / Noether-normalization bridge `groundConditionOfResidueCharZero_of_noDefect` from `GaussRingIntegralClosureFinite` to `NormalizationIsFG` (shared with `OV-D14`).
- The frame-level helpers `logChartNearGoodPoint_of_rankOneBase`, `existsIdealOfIdealForm`, `normalizedBlowup_isChartDefinedOverForm`, and `formModelPoints` invoked inside `SmoothGenericFiber` and `GoodModelOfScheme`.
- The downstream shared char-$p$/char-$0$ refinement, descent, and transfer chain (`S2`, `S5`, `S6`, `S7` in `SemistableReductionTransfer.lean`, rows `OV-D15`–`OV-D16`).

## Live-verified human literature references cited in Section 8
- Kempf–Knudsen–Mumford–Saint-Donat, *Toroidal Embeddings I*, LNM 339, Springer, 1973 (Ch. I, II, IV).
- Stacks Project Tags `00NN` (Lemma 10.106.2), `00UE` (Prop. 10.144.4), `0395` (Prop. 10.152.1), `033B` (Lemma 10.163.7), `033C` (Lemma 10.163.9), `0805` (Lemma 31.33.3), `025G` (Theorem 41.14.1).
- Engler–Prestel, *Valued Fields*, Springer, 2005 (Ostrowski / defectlessness in residue char 0; our proof of Theorem B is self-contained).
