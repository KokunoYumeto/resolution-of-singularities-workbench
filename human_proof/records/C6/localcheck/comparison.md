# Comparison with the printed proof

GPT-6 Astra (OpenAI), ChatGPT Pro mode, RES_HUMAN_1_C6, TOME_III_B, /root/localcheck

The independent derivation was frozen on 2026-12-11T12:46:16Z UTC before revealing the proof. The SHA-256 of derivation.md is

    b5cc92bc7ce6520a3188981c7bcf6633ee21dbd9cfe0c8c5e93d1d159f77f2ae

## Verdict

I found a proof of every assertion of cor:c5-log-ordinary at its stated scope and no substantive gap in the printed proof, conditional on the preceding comparison and optimal-pair results. The independent proof does not require the last printed observation on polynomial extensions. I did not audit the proofs of the preceding comparison results in this test.

## Post-freeze checks of the inputs

The score definition, prop:c4-lc-weight, the paragraph “The invariant of the ring”, the ring and prime in lem:c4-lc-separating and the gauge assumption in lem:c4-lc-taylor-change resolve the conventions missing from the seven blocks. In particular unit weights work for a reduction projection, so the score is finite even before optimization. The score of the zero weight list is zero, also in dimension zero. The fixed monic system computes the ring invariant and every optimum gives the same level ideals and centre. The curve has quotient dimension one and requires a gauge with at least one entry beyond the base dimension. Regular change has the corresponding strict dimension bound on the target. These are precisely the bounds available here.

## Agreement and differences

Both arguments identify the quotient by a level with the base modulo its monomial ideal, then prove primaryness. The printed argument uses triangular multiplication on the surviving monomials. My argument uses additivity of the weighted order and an extension of the valuation to a generic field factor.

Both control the contribution of a single completed factor by its rank and residue degree. Equality in multiplicity forces a single factor of residue degree one and a reducing projection. For the converse the printed argument uses independence of the positive parameters and admissibility of the extended equations. My proof first iterates only the multiplicity bound, then uses the centre comparison at \(Q_E\) and the two inequalities between the maximal ideal, the intermediate prime and \(Q_E\). Thus it does not rely on the optional upper semicontinuity shortcut.

The printed test for the derivations uses a maximal residue-independent subfamily and parameters in the fibre. My test uses regularity of each finite root extension to prove independence of the absolute differentials at the closed point and lifts the simultaneous dual values by successive corrections. Both account for arbitrary imperfection degree and for residue extensions losing independent basis elements.

The main difference is the placement of the saturated chain. The printed proof works in \(O\), then uses a dimension induction and a cut by parameters to reach each formal component of \(O/P\). My proof works in the complete ring \(D\) first. The two comparisons at every lift \(\mathfrak b\) over a fixed prime \(\mathfrak y\) give
\[
 v(O)=v(O_{\mathfrak y})\quad\Longleftrightarrow\quad Q\subseteq\mathfrak b .
\]
The lift \(Q\) over \(P\) therefore forces every minimal prime over \(PD\) to contain \(Q\). Reducedness gives \(Q=PD\). This avoids the cut, and extends the levels at every equality prime by direct comparison. The printed filtration argument for saturation and my use of the associated-primes formula for flat base change give the same result.

## Correction to the frozen wording

The phrase “smallest positive threshold giving the radical level” in the frozen argument is inaccurate. If some weight is positive, every \(a\) with \(0<a\le\min\{w_i:w_i>0\}\) gives the radical level. There is no least such positive \(a\). A direct justification of centre extension at an equality step is that \(E/Q_E\) is a power series ring in the zero-weight parameters. Hence \(E'/Q_EE'\) is a completed localization of a regular local ring and is regular local. Thus \(Q_EE'\) is prime. Since a power of \(Q_E\) lies in each \(E_a\), extension of the levels implies
\[
 Q_{E'}=\sqrt{E_aE'}=Q_EE'.
\]
The zero-weight case has already been handled separately. This wording correction concerns the independent record only. I left its frozen bytes intact.

## Scope and residual dependencies

The test uses standard local algebra including flatness of completed flat local maps, the coefficient field theorem, the finite module multiplicity formula, equidimensionality under the specified excellent hypotheses and flat base change for associated primes. No external source was consulted. The finite-system optimum in positive characteristic is an input of the chapter beyond the seven isolated blocks, as flagged before reveal. With that dependency resolved by the statement of prop:c4-lc-weight and the invariant paragraph, no open step remains for the corollary.

Comparison completed UTC 2026-12-11T12:47:18Z.
