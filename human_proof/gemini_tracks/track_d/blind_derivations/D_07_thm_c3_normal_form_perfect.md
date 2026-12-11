# Blind Independent Derivation D_07: `thm:c3-normal-form-perfect` (C6 4.25)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `c9b3068976f13af8df21aa9f350a1adaed578aa10e0dce05d4214b45ea0438c9`
- Blind derivation SHA-256: `3481125aaca5213f565bf369dd6a33162ec593596e57188e941e2a955aa2d615`
- Verdict: `gap_or_obstruction_found`
- Dependencies used: thm:layer-expansion-full, thm:origin-hull-independent-full, thm:admissible-layer-action-full, thm:hull-at-level-full, thm:taylor-state-transport-full, thm:hull-at-zero-full, thm:c3-quotient-anchor, thm:normal-form-eleven

## Obstructions / Notes

No mathematical counterexample or logical contradiction was found in `thm:c3-normal-form-perfect` or in the packet's assembly theorems. However, an unconditional blind proof strictly from the provided packet plus standard published mathematics is blocked by packet incompleteness: of the 11 predicate inputs to `thm:normal-form-eleven`, only 2 (`EveryLayerHasExpansion(k,p)` and `EveryOriginHullIndependent(k,p)`) are discharged unconditionally by theorems in the packet, 4 (`HullsExistAfterExtension(k,p)`, `FieldDataExists(k,p)`, `TaylorDataExists(k,p)`, `EveryLayerTangentSurjective(k,p)`) are completely absent from the packet, and the remaining 5 reduce via packet theorems to 17 distinct upstream predicates (`TowerInvariantFactors(k,p)`, `TowerProperties(p)`, `StateBaseChangeExists(k,p)`, `StateConjugateTriangular(k,p)`, `VirtualCoordinatesIsFiberSystem(k,p)`, `FiberSystemBaseChangeAndVolume(k,p)`, `TaylorDataConjugate(k,p)`, `FiberIsPolydisc(k,p)`, `OrthonormalTaylorExpansion`, `IsometryExtends`, `BlockNormEqCoeffNorm(k,p)`, `SameFiberPointsDifferByDeckTransformation(k,p)`, `ExistsVirtualCoordinatesPolydisc(k,p)`, `IntermediateFieldHasRelativePBasis(k,p)`, `FiberSystemHomogeneous(k)`, `IsometriesTransitiveOnBlocksOfSeparatingBasis(k,p)`, `BlockNormTranslationInvariant(k,p)`) that are neither proved nor defined in the packet. In addition, the formal definitions of `NormalFormExists(k,p)`, `DescentLevel`, and all 21 missing custom predicates are omitted by the truncation, preventing either discharge of the 21 predicates or a direct proof bypassing `thm:normal-form-eleven`. The full conditional derivation from those 21 predicates (plus the definitional unfolding of `NormalFormExists(k,p)`) is given in `independent_proof_md`.

## Independent Proof

# Blind Independent Derivation Analysis for `thm:c3-normal-form-perfect`

## 1. Verdict and Exact Scope

- **Unconditional provability from the provided packet + standard published mathematics:** **Obstructed (incomplete packet dependencies and missing definitions).**
- **Internal consistency:** No mathematical counterexample or internal contradiction is found in `thm:c3-normal-form-perfect` or in the packet's assembly logic.
- **What is rigorously proved below from the packet:** Assuming $k$ is a perfect field of prime characteristic $p$, the eight stated theorems in the packet yield a complete **conditional proof** that $\operatorname{NormalFormExists}(k,p)$ holds provided **21 distinct upstream monograph predicates** hold (4 direct inputs to `thm:normal-form-eleven` absent from the packet, plus 17 distinct upstream predicate inputs required by the 5 conditional reduction theorems in the packet), together with the definitional equivalence between $\operatorname{NormalFormExists}(k,p)$ and its explicit `DescentLevel` unfolding as summarized in `thm:normal-form-eleven`.
- **Why the unconditional statement cannot be proved strictly from this packet:**
  1. None of the 21 upstream predicates is proved—or even formally defined—in the packet (due to earlier-chapter omission and the 18,000-character truncation of earlier sections of `03_transport.tex`).
  2. None of the custom record types and terminology appearing in the explicit statement (`NormalFormExists`, `DescentLevel` with fields `.s_F`, `.e_F`, `.T.an.kap`, `.S_0`, thick real valuation, ground data `G`, small image in a large valued field, valued $p$-basis frame, tangent model with norm-detecting fibres and uniform fibre-closeness bound, the three quotient kinds including $\mathrm{inv}$, quotient coordinates, deck properties, and deck transformations) is defined in the packet or fixed by standard published literature. Hence a direct proof bypassing `thm:normal-form-eleven` is also impossible strictly from the packet.

---

## 2. Complete Conditional Proof (Assembly from the Packet Theorems)

Fix a perfect field $k$ of prime characteristic $p$.

**Additional unprovided hypotheses required to complete the derivation strictly from the packet:**

- **Group A (4 missing direct inputs of `thm:normal-form-eleven`):**
  - (A1) $\operatorname{HullsExistAfterExtension}(k,p)$,
  - (A2) $\operatorname{FieldDataExists}(k,p)$,
  - (A3) $\operatorname{TaylorDataExists}(k,p)$,
  - (A4) $\operatorname{EveryLayerTangentSurjective}(k,p)$.

- **Group B (17 distinct upstream predicate inputs to the 5 conditional theorems in the packet):**
  - (B1) $\operatorname{TowerInvariantFactors}(k,p)$,
  - (B2) $\operatorname{TowerProperties}(p)$,
  - (B3) $\operatorname{StateBaseChangeExists}(k,p)$,
  - (B4) $\operatorname{StateConjugateTriangular}(k,p)$,
  - (B5) $\operatorname{VirtualCoordinatesIsFiberSystem}(k,p)$,
  - (B6) $\operatorname{FiberSystemBaseChangeAndVolume}(k,p)$,
  - (B7) $\operatorname{TaylorDataConjugate}(k,p)$,
  - (B8) $\operatorname{FiberIsPolydisc}(k,p)$,
  - (B9) $\operatorname{OrthonormalTaylorExpansion}$,
  - (B10) $\operatorname{IsometryExtends}$,
  - (B11) $\operatorname{BlockNormEqCoeffNorm}(k,p)$,
  - (B12) $\operatorname{SameFiberPointsDifferByDeckTransformation}(k,p)$,
  - (B13) $\operatorname{ExistsVirtualCoordinatesPolydisc}(k,p)$,
  - (B14) $\operatorname{IntermediateFieldHasRelativePBasis}(k,p)$,
  - (B15) $\operatorname{FiberSystemHomogeneous}(k)$,
  - (B16) $\operatorname{IsometriesTransitiveOnBlocksOfSeparatingBasis}(k,p)$,
  - (B17) $\operatorname{BlockNormTranslationInvariant}(k,p)$.

Assuming (A1)–(A4) and (B1)–(B17) at their full source scopes, we verify all eleven hypotheses of `thm:normal-form-eleven` in order:

1. **$\operatorname{HullsExistAfterExtension}(k,p)$:** Holds by (A1).
2. **$\operatorname{FieldDataExists}(k,p)$:** Holds by (A2).
3. **$\operatorname{TaylorDataExists}(k,p)$:** Holds by (A3).
4. **$\operatorname{TaylorDataTransportsState}(k,p)$:** Apply `thm:taylor-state-transport-full` at the perfect-base prime-characteristic scope $(k,p)$ using the seven inputs (B4) $\operatorname{StateConjugateTriangular}(k,p)$, (B3) $\operatorname{StateBaseChangeExists}(k,p)$, (B7) $\operatorname{TaylorDataConjugate}(k,p)$, (B2) $\operatorname{TowerProperties}(p)$, (B10) $\operatorname{IsometryExtends}$, (B11) $\operatorname{BlockNormEqCoeffNorm}(k,p)$, and (B12) $\operatorname{SameFiberPointsDifferByDeckTransformation}(k,p)$. (Note: `thm:taylor-state-transport-full` states that its internal proof also uses `Theorem~\ref{PFF-NORM-BOUNDED-COEFFICIENT-TRANSFER}`, which is not reproduced in this packet.)
5. **$\operatorname{EveryLayerTangentSurjective}(k,p)$:** Holds by (A4).
6. **$\operatorname{EveryAdmissibleLayerActs}(k,p)$:** Apply `thm:admissible-layer-action-full` for perfect $k$ of prime characteristic $p$ using the six inputs (B1) $\operatorname{TowerInvariantFactors}(k,p)$, (B2) $\operatorname{TowerProperties}(p)$, (B3) $\operatorname{StateBaseChangeExists}(k,p)$, (B4) $\operatorname{StateConjugateTriangular}(k,p)$, (B5) $\operatorname{VirtualCoordinatesIsFiberSystem}(k,p)$, and (B6) $\operatorname{FiberSystemBaseChangeAndVolume}(k,p)$.
7. **$\operatorname{EveryLayerHasExpansion}(k,p)$:** Discharged unconditionally at the perfect-base prime-characteristic scope by `thm:layer-expansion-full` (which requires no additional predicate input).
8. **$\operatorname{HullAtLevelExists}(k,p)$:** Apply `thm:hull-at-level-full` for perfect $k$ of prime characteristic $p$ using the three inputs (B7) $\operatorname{TaylorDataConjugate}(k,p)$, (B8) $\operatorname{FiberIsPolydisc}(k,p)$, and (B9) $\operatorname{OrthonormalTaylorExpansion}$.
9. **$\operatorname{HullAtZeroExists}(k,p)$:** Apply `thm:hull-at-zero-full` at the perfect-base prime-characteristic scope using the six inputs (B13) $\operatorname{ExistsVirtualCoordinatesPolydisc}(k,p)$, (B14) $\operatorname{IntermediateFieldHasRelativePBasis}(k,p)$, (B7) $\operatorname{TaylorDataConjugate}(k,p)$, (B8) $\operatorname{FiberIsPolydisc}(k,p)$, (B5) $\operatorname{VirtualCoordinatesIsFiberSystem}(k,p)$, and (B15) $\operatorname{FiberSystemHomogeneous}(k)$. (Note: `thm:hull-at-zero-full` states that its internal proof uses the finite separable common-zero theorem and the strict extension theorem for graded-trivial embeddings at their proved scopes without requiring a new predicate input.)
10. **$\operatorname{EveryOriginHullIndependent}(k,p)$:** Discharged unconditionally at the perfect-base scope by `thm:origin-hull-independent-full` (which quantifies internally over the induction data $L, Y$, smooth-model hull $J$, and origin hull $Z$, and requires no external predicate input).
11. **$\operatorname{ExistsAnchor}(k,p)$:** Since $k$ has prime characteristic $p$ (perfectness is not even needed here), apply `thm:c3-quotient-anchor` using the two inputs (B16) $\operatorname{IsometriesTransitiveOnBlocksOfSeparatingBasis}(k,p)$ and (B17) $\operatorname{BlockNormTranslationInvariant}(k,p)$.

Now all eleven original predicates hold at their full source scopes for the perfect field $k$ of prime characteristic $p$. Applying `thm:normal-form-eleven` yields the full predicate
\[
\operatorname{NormalFormExists}(k,p).
\]

### Explicit Clause-by-Clause Unfolding

By the concluding summary of `thm:normal-form-eleven` (assuming the formal definition of $\operatorname{NormalFormExists}(k,p)$ omitted from the packet matches both that summary and the "More explicitly" expansion of `thm:c3-normal-form-perfect`), instantiating $\operatorname{NormalFormExists}(k,p)$ on:
- a field extension $K/k$ with nontrivial thick real valuation $v$, ground data $G$, and small-image isometric $k$-embedding $\iota: K \to P$ in a large valued field (an original small isometric point),
- a valued $p$-basis frame $(t, s, e')$ of length $n$ and a level $s \le j \le n$,
- a tangent model $S$ with norm-detecting fibres and the uniform fibre-closeness bound for $s, e'$ (an original state), and
- any of the three quotient kinds $\lambda$ equipped with quotient coordinates for $S$, satisfying $\operatorname{DeckTransformProperties}(S)$ whenever $\lambda = \mathrm{inv}$ (the original antecedent),

produces:
- an ultrametric valued $k$-field $Q$, an isometric $k$-embedding $\eta_1: K \to Q$ of small image, and a complete $\operatorname{DescentLevel}$ record $\mathcal{Y}$ for $(p, \eta_1, t, j, \lambda)$ preserving the prescribed invariants and original ground subfield:
  \[
  \mathcal{Y}.s_F = s, \qquad \mathcal{Y}.e_F = e', \qquad \mathcal{Y}.T.\mathrm{an}.\mathrm{kap} = G.\mathrm{kap},
  \]
- together with both outer deck-transformation implications:
  1. if $S$ has the deck properties, then $\mathcal{Y}.S_0$ has the deck properties;
  2. if the deck transformations of $\mathcal{Y}.S_0$ are finite and $S$ has the deck properties, then the deck transformations of $S$ are finite.

---

## 3. Exact Inventory of Obstructions to an Unconditional Blind Proof

### Summary Counts of the 11 Inputs of `thm:normal-form-eleven`

| Status in Packet | Count | Predicates |
| --- | ---: | --- |
| Discharged unconditionally (perfect $k$, char $p$) | 2 / 11 | `EveryLayerHasExpansion(k,p)` (`thm:layer-expansion-full`), `EveryOriginHullIndependent(k,p)` (`thm:origin-hull-independent-full`) |
| Reduced conditionally by packet theorems | 5 / 11 | `TaylorDataTransportsState(k,p)` (7 inputs), `EveryAdmissibleLayerActs(k,p)` (6 inputs), `HullAtLevelExists(k,p)` (3 inputs), `HullAtZeroExists(k,p)` (6 inputs), `ExistsAnchor(k,p)` (2 inputs) |
| Completely absent (neither proved nor reduced nor defined) | 4 / 11 | `HullsExistAfterExtension(k,p)`, `FieldDataExists(k,p)`, `TaylorDataExists(k,p)`, `EveryLayerTangentSurjective(k,p)` |

Across the 5 conditional reductions there are $7 + 6 + 3 + 6 + 2 = 24$ input slots corresponding to **17 distinct upstream predicates** (B1)–(B17), with multiplicities:
- 3 uses: `TaylorDataConjugate(k,p)` (`thm:hull-at-level-full`, `thm:taylor-state-transport-full`, `thm:hull-at-zero-full`);
- 2 uses each: `TowerProperties(p)`, `StateBaseChangeExists(k,p)`, `StateConjugateTriangular(k,p)`, `VirtualCoordinatesIsFiberSystem(k,p)`, `FiberIsPolydisc(k,p)`;
- 1 use each: `TowerInvariantFactors(k,p)`, `FiberSystemBaseChangeAndVolume(k,p)`, `OrthonormalTaylorExpansion`, `IsometryExtends`, `BlockNormEqCoeffNorm(k,p)`, `SameFiberPointsDifferByDeckTransformation(k,p)`, `ExistsVirtualCoordinatesPolydisc(k,p)`, `IntermediateFieldHasRelativePBasis(k,p)`, `FiberSystemHomogeneous(k)`, `IsometriesTransitiveOnBlocksOfSeparatingBasis(k,p)`, `BlockNormTranslationInvariant(k,p)`.

Combined with the 4 missing direct inputs (A1)–(A4) (which are disjoint from (B1)–(B17)), exactly **21 distinct custom predicates** are missing from the packet.

### Additional Missing Definitions and Unreproduced Internal Citations

1. **Missing formal definitions:** The formal definitions of `NormalFormExists(k,p)`, `DescentLevel`, `HasHulls`, `IsQuotientCoordinates`, `DeckTransformProperties`, and all 21 missing predicates are absent from the packet. The remaining lemmas in the packet (`lem:hull-level-matrix-norm`, `lem:layer-graded-expansion`, `lem:layer-gauss-residue-constants`, `lem:layer-simple-root-descent`, `lem:origin-two-hull-norms`, `lem:origin-residue-tools`, `lem:anchor-finite-pbasis-extension`, `cor:anchor-finite-approximation-join`) serve only as internal helpers for the already-included theorems and do not establish any of (A1)–(A4) or (B1)–(B17).
2. **Unreproduced internal dependencies of packet theorems:** `thm:taylor-state-transport-full` mentions `Theorem~\ref{PFF-NORM-BOUNDED-COEFFICIENT-TRANSFER}`, and `thm:hull-at-zero-full` mentions the finite separable common-zero theorem and the strict extension theorem for graded-trivial embeddings; none of these statements is included in the packet (though they are already absorbed when `thm:taylor-state-transport-full` and `thm:hull-at-zero-full` are used as given packet theorems).
3. **Likely cause of obstruction:** `thm:c3-normal-form-perfect` is the top-level assembly theorem of Chapter 3; its statement contains no explicit `\ref{...}` citations (leaving Section 1 of the packet empty), while the upstream Chapter 1–2 theorems supplying (B1)–(B17) and the earlier Chapter 3 theorems supplying (A1)–(A4) were excluded by the 18,000-character truncation and cross-chapter omission.

