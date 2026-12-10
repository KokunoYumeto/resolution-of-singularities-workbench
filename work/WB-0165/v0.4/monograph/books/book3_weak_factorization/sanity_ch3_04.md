# Mathematical Sanity-Check Log: Book III, Chapter 4 (`OV-J03`)

- **Source chapter:** `WB-0165/v0.3/tome/chapters/earlier_30_ov_j03.tex` (416 lines; 20 labeled statements; 12 bibliographic entries)
- **Monograph chapter:** `monograph_v04/books/book3_weak_factorization/chapters/ch3_04_ordinary_blowup_realization.tex`
- **Overall mathematical verdict:** **PASS — ZERO GENUINE MATHEMATICAL ERRORS OR LOGICAL GAPS.** Every theorem, proposition, and lemma in the source chapter is mathematically sound and its proof is valid. Below we record one substantive exposition/convention reconciliation with Module 0B (`rem:M1-M2-conductor`), two directional/phrasing slips fixed cleanly, several minor implicit hypotheses/edge cases made explicit, and full independent verification of all 12 Stacks Project citations.

---

## 1. Focal Mechanism Audit

### 1.1 Realizing $\operatorname{nBl}$ as a Single Ordinary Blowup (Conductor vs. Veronese vs. Lean)

- **Module 0B Remark~\ref{rem:M1-M2-conductor} vs. `earlier_30_ov_j03.tex` vs. Lean `BlowupOfModel.lean`:**
  - Module 0B (`00B_DEFINITIONS_CONVENTIONS.tex`, line 139, Remark `rem:M1-M2-conductor`) summarizes the general M1 $\to$ M2 passage as: *"Realizing $\operatorname{Bl}^\nu_I(X)$ as a single ordinary blowup $\operatorname{Bl}_{\mathcal{J}}(X)$ requires multiplying a high power $I^N$ by a conductor ideal $\mathfrak{c}$ (proved in Book III Chapter 4 for varieties over perfect fields, and in Book VI for models over DVRs)..."*
  - **Finding (convention/mechanism reconciliation, NOT a mathematical error):** Over a general (possibly non-normal) base $Y$, the degree-$n$ piece of the normalized Rees algebra is a fractional ideal and multiplying by a conductor ideal is needed to clear denominators into $\mathcal{O}_Y$. In Book III Chapter 4 (`Proposition~\ref{prop:c2-j03-scheme-model}`), however, the base $Y$ is **regular** and therefore **already normal**. Consequently, **no conductor multiplication is needed**:
    1. In `earlier_30_ov_j03.tex` (Proposition `prop:c2-j03-scheme-model`), one forms the Rees algebra $\mathcal{R} = \bigoplus_{n \ge 0} I_0^n T^n \subset \mathcal{O}_Y[T]$ and its integral closure $\overline{\mathcal{R}}$ in $K(T)$. Because $K[T]$ is integrally closed in $K(T)$, $\overline{\mathcal{R}}$ is the integral closure of $\mathcal{R}$ in the $\mathbb{N}$-graded ring $K[T]$, hence $\mathbb{N}$-graded ($\overline{\mathcal{R}} = \bigoplus_{n \ge 0} \mathcal{H}_n T^n$, Stacks Tag `077G`). Taking the degree-$mn$ part of a monic integral equation for $hT^n$ shows $h$ is integral over $A$ (in fact $h \in \overline{I^n}$), so normality of $A$ puts $\mathcal{H}_n \subseteq \mathcal{O}_Y$ automatically. Lemma `lem:c2-j03-veronese` produces a uniform $N > 0$ across a finite affine cover such that $\overline{\mathcal{R}}^{(N)} = \bigoplus_{q \ge 0} \mathfrak{a}^q T^{Nq}$ with $\mathfrak{a} = \mathcal{H}_N = \overline{I_0^N} \subseteq \mathcal{O}_Y$, yielding $\operatorname{Proj}_Y \overline{\mathcal{R}} \cong \operatorname{Proj}_Y \overline{\mathcal{R}}^{(N)} = \operatorname{Bl}_{\mathfrak{a}} Y$.
    2. In the Lean formalization (`Desingularization/WeakFactorization/SchemeModels/BlowupOfModel/BlowupOfModel.lean`, `exists_blowup_principalizing` / `scheme_of_model`), the ideal is instead realized via uniform chart bounds as $\mathfrak{a} = \mathcal{I}_0^s \cdot \overline{\mathcal{I}_0^d} \subseteq \mathcal{O}_Y$ (also needing no conductor since $Y$ is normal).
  - **Verification of every step of the Veronese proof:**
    - Edge case $H_n = 0$ for all $n > 0$ in Lemma `lem:c2-j03-veronese`: trivial ($N = 1$ works); added explicitly so $\operatorname{lcm}(d_i)$ is never taken over an empty set.
    - Degree-zero identification $(\overline{\mathcal{R}}(U)_{fT})_0 = \overline{A[I/f]}$: checked via $\mathcal{R}(U)_{fT} = A[I/f][fT, (fT)^{-1}]$ and taking the degree-$0$ part of a monic integral equation; also checked that $\{D_+(fT) : 0 \neq f \in I\}$ covers $\operatorname{Proj}\overline{\mathcal{R}}(U)$ because $\overline{\mathcal{R}}(U)$ is integral over $\mathcal{R}(U)$.
    - Outside $\supp(I_0)$, $I_0^n \subseteq \mathcal{H}_n \subseteq \mathcal{O}_Y$ forces $\mathcal{H}_n = \mathcal{O}_Y$ immediately without even needing normality of $\mathcal{O}_Y[T]$.
  - **Action taken:** Documented transparently in the chapter's `conventionsbox` (reconciling with `rem:M1-M2-conductor`) and in `provenancebox` (noting the Lean $\mathcal{I}_0^s \cdot \overline{\mathcal{I}_0^d}$ variant). Recommend optionally refining the parenthetical in Module 0B `rem:M1-M2-conductor` to note that over a normal base the normalized Rees algebra already has ideal coefficients in $\mathcal{O}_Y$.

---

### 1.2 The Two Universal Properties for Actual Scheme Steps (`thm:c2-j03-step`)

- **Verification:**
  1. `W` is regular (hence normal) directly from the one-way stalk-membership clause of `def:c2-j03-weak-record`(3). `lem:c2-j03-ideal-transport` transports `C` to a coherent generically nonzero ideal sheaf $\mathcal{C} \subseteq \mathcal{O}_W$, and `lem:c2-j03-subscheme` gives regularity of $V(\mathcal{C})$.
  2. Every stalk $R' = \mathcal{O}_{W', w'} \in X' = \operatorname{nBl}_C X$ dominates some $R \in X$, which dominates a unique $R_0 \in M$ (`lem:c2-j03-unique-center`); by center uniqueness on $M$, $R_0 = \mathcal{O}_{Y, g'(w')}$, so $(\mathfrak{a}\mathcal{O}_{W'})_{w'} = fR'$ is nonzero principal. `lem:c2-j03-cartier` yields effective Cartierness of $\mathfrak{a}\mathcal{O}_{W'}$, and the universal property of $g = \operatorname{Bl}_{\mathfrak{a}} Y$ yields a unique $\pi\colon W' \to W$ with $g \circ \pi = g'$.
  3. **Subtle check 1 ($\pi$ is compatible with $K$):** Because $g = \operatorname{Bl}_{\mathfrak{a}} Y$ is an isomorphism over the nonempty open $Y \setminus \supp(\mathfrak{a}) \ni \eta_Y$, the identity $g \circ \pi = g'$ forces $\pi(\eta_{W'}) = \eta_W$ and $\pi^\# = \mathrm{id}_K$. Hence $R' = \mathcal{O}_{W', w'}$ dominates $\mathcal{O}_{W, \pi(w')}$; center uniqueness on $X$ identifies $\mathcal{O}_{W, \pi(w')} = R$, so $(\mathcal{C}\mathcal{O}_{W'})_{w'} = C(R)R'$ is nonzero principal, making $\mathcal{C}\mathcal{O}_{W'}$ effective Cartier (`lem:c2-j03-cartier`). Clarified explicitly in prose.
  4. **Subtle check 2 (arbitrary pivots and $\operatorname{Bl}_C(X) = \operatorname{nBl}_C(X)$ in `prop:c2-j03-arbitrary-pivot`):** In `prop:c2-j03-arbitrary-pivot`(1), the pivot-change identity $1 = \sum r_i (x_i/x)$ uses only that $T$ is a local ring containing $R[P/x]$ — it does *not* require $T$ to dominate $R$. Thus *every* localization of $R[C(R)/x]$ (at every prime, not just primes lying over $\mathfrak{m}_R$) is regular and hence normal, proving $R[C(R)/x]$ itself is integrally closed in $K$ for every $R \in X$ and $0 \neq x \in C(R)$ (including the unit-ideal case $C(R) = R$, where $R[1/x]$ is a localization of $R$, and only unit pivots $x \in R^\times$ admit dominating localizations). Clarified explicitly in prose.
  5. **Subtle check 3 (effective Cartierness of $\mathfrak{a}\mathcal{O}_Z$ on $Z = \operatorname{Bl}_{\mathcal{C}} W$):** In general, pullback of an effective Cartier divisor need not remain effective Cartier, so line 250 ("Since $\mathfrak{a}\mathcal{O}_Z$ is effective Cartier") relies on $z\colon Z \to W$ being dominant between integral schemes (so local nonzerodivisor equations remain nonzero in domains) — or equivalently extending the nonzero principal stalks of $\mathfrak{a}$ from $W$ to $Z$ via `lem:c2-j03-cartier`. Clarified explicitly in prose.
  6. The three uniqueness invocations ($g \circ (\pi \circ v) = g \circ z \implies \pi \circ v = z$; $z \circ (u \circ v) = z \implies u \circ v = \mathrm{id}_Z$; $g' \circ (v \circ u) = g' \implies v \circ u = \mathrm{id}_{W'}$) are 100% valid and prove $W' \cong Z = \operatorname{Bl}_{\mathcal{C}} W$ over $W$ using only one-way stalk inclusions.

---

### 1.3 Boundary Contraction, Orthant Log Coordinates, and Generization Preservation

- **Directional slip fixed (Definition `def:c2-j03-weak-record`, source line 51):**
  - Source wrote: *"at every generization $w'$ of $w$, membership $w' \in V$ is equivalent to invertibility of the **specialization** of $\prod_{i \in S} z_i$."*
  - **Issue:** When $w'$ is a generization of $w$ ($w \in \overline{\{w'\}}$), the stalk map $\mathcal{O}_{W,w} \to \mathcal{O}_{W,w'}$ is the *generization* (localization / cospecialization) map, opposite in name to specialization (the slip originated from Mathlib's `stalkSpecializes` lemma for `w' ⤳ w`).
  - **Fix:** Rewritten cleanly as *"the image of $\prod_{i \in S} z_i$ under the generization (localization) map $\mathcal{O}_{W,w} \to \mathcal{O}_{W,w'}$."*

- **English inversion fixed (Proposition `prop:c2-j03-boundary-interfaces`(1), source line 290):**
  - Source wrote: *"Each affine ideal is nonzero because the snc complement contains the generic point."*
  - **Issue:** If the *complement* $Y \setminus V_2$ contained the generic point $\eta$, then $Y \setminus V_2 = Y$ and $D = 0$. In reality, the *open set $V_2$* contains $\eta$ — and this is forced automatically by testing the generization $w' = \eta$ in Definition `def:c2-j03-weak-record`, since $t = \prod_{i \in S} z_i$ is nonzero in the regular local domain $\mathcal{O}_{Y,w}$ and hence a unit in $\mathcal{O}_{Y,\eta} = K$.
  - **Fix:** Corrected and proved explicitly in Proposition `prop:c2-j03-boundary-interfaces`(1).

- **Self-containedness of orthant log coordinates (`lem:c2-j03-log-snc`):**
  - Source referred directly to Lean field names (`IsRegularWithNormalCrossings`, `LogCoordinates`, `maxl`, `res`, `dim`, `bdry`, `sep`) without defining the five mathematical conditions in prose.
  - **Fix:** Added the exact five-condition mathematical definition of orthant log coordinates right before `lem:c2-j03-log-snc` and moved the Lean field names to `provenancebox`. Verified every implication of `lem:c2-j03-log-snc`, including the clearing of denominators in the minimal polynomial $P(T) \in k(\overline{W}_1,\dots,\overline{W}_d)[T]$ to obtain $q(f, W) \in \mathfrak{m}_R$ and $(\partial_T q)(f, W) \in R^\times$.

- **Generization lemma (`lem:c2-j03-generization`) and both directions:**
  - Verified that $(t) = \bigcap_{i \in S} (z_i)$ is radical in the regular local UFD $\mathcal{O}_{W,w}$, that $\operatorname{rad}(D_w) = (t)$ is equivalent to the unit-in-$\mathcal{O}_{W,w'}$ test across *every* generization $w'$ of $w$ (both directions are needed: forward for `prop:c2-j03-boundary-interfaces`(3)--(4), converse for `prop:c2-j03-boundary-interfaces`(1)--(2) and `thm:c2-j03-bridge`), and that finite generation on Noetherian affine opens allows lifting the regular system of parameters and shrinking once to obtain simultaneous affine ideal equalities.

- **Open-immersion check in `prop:c2-j03-boundary-interfaces`(1):**
  - Verified the common localization $A_f = B_g$ inside $K$ and noted explicitly why the glued locally-open-immersion morphism $\iota\colon \Spec A \to Y$ is injective on points ($\iota(\mathfrak{p}_1) = \iota(\mathfrak{p}_2) \implies A_{\mathfrak{p}_1} = A_{\mathfrak{p}_2} \implies \mathfrak{p}_1 = \mathfrak{m}_{A_{\mathfrak{p}_1}} \cap A = \mathfrak{p}_2$), hence a global open immersion.

- **Implicit compatibility hypothesis in `prop:c2-j03-boundary-interfaces`(4):**
  - Source line 285 omitted stating explicitly that $g\colon W \to Y$ is compatible with the function-field identifications with $K$ (which is required so that $g^\#_w$ agrees with the subalgebra inclusion $\mathcal{O}_{Y,g(w)} \hookrightarrow \mathcal{O}_{W,w}$ inside $K$). Stated explicitly.

- **Bidirectional snc propagation (`prop:c2-j03-snc-step`):**
  - Verified the total-transform exponent $|S \cap T|$ directly on the radical generator via the general commutative-algebra identity $\operatorname{rad}(IR') = \operatorname{rad}(\operatorname{rad}(I) R')$ (valid for any ring homomorphism $R \to R'$ and ideal $I \subseteq R$).
  - Checked all three cases for a point $R' = A_{\mathfrak{p}}$ of a standard chart $A = R[t_i : i \in T \setminus \{j\}]$:
    1. Off the exceptional divisor ($x_j \notin \mathfrak{p}$): $R' = R_{\mathfrak{q}}$, and $\{x_i : i \in S'\}$ is a regular sequence with regular local quotient of dimension $\dim R_{\mathfrak{q}} - |S'|$.
    2. On the exceptional divisor ($x_j \in \mathfrak{p}$) with $S \cap T \neq \varnothing$: quotienting by $x_j$ gives $(R/(x_i : i \in T))[t_i : i \in T \setminus \{j\}]$, and further quotienting by $\{t_i : i \in S_1\}$ and $\{x_i : i \in S_2\}$ lowers dimension by $1$ at each step and leaves a regular local domain of dimension $\dim R' - (1 + |S_1| + |S_2|)$.
    3. On the exceptional divisor ($x_j \in \mathfrak{p}$) with $S \cap T = \varnothing$: quotienting $A$ first by any subset $S_2' \subseteq S_2$ produces the standard blowup chart of $R/(x_i : i \in S_2')$ along $\{x_i : i \in T\}$, which is a regular domain by `lem:c2-j03-regular-chart`, so $\{x_i : i \in S_2\}$ is a regular sequence with regular local quotient of dimension $\dim R' - |S_2|$.
  - Reverse direction: on the center, permissibility supplies snc downstairs directly; off the center ($C(R) = R$), pivot $1$ places $R \in \operatorname{Bl}_C(X) = \operatorname{nBl}_C(X) = X'$.

---

### 1.4 Minor Unstated Hypothesis in `lem:c2-j03-cartier`

- Source line 73 stated *"Suppose an ideal sheaf $\mathfrak{a}$ on $Y$"* while the proof (line 76) explicitly uses *"Since the ideal is coherent"*. Restated cleanly as *"a coherent ideal sheaf $\mathfrak{a} \subseteq \mathcal{O}_Y$"* (which matches all applications on the Noetherian scheme $Y$).

---

## 2. Independent Verification of All 12 Stacks Project Citations

All 12 Stacks Project tags in `earlier_30_ov_j03.tex` were checked independently against the Stacks Project:

| BibTeX Key | Tag | Cited Lemma / Section | Verified Status |
|---|---|---|---|
| `c2-j03-stacks-normalization` | `0BXR` | Lemma 33.27.1 (normalization of schemes locally of finite type over a field is finite) | **Verified exact** |
| `c2-j03-stacks-graded` | `0EGH`, `077G` | Lemmas 10.56.2--3 (generated Veronese subalgebras and graded integral closure) | **Verified exact** |
| `c2-j03-stacks-localize` | `0307` | Lemma 10.36.11 (integral closure commutes with localization) | **Verified exact** |
| `c2-j03-stacks-blowup` | `0806` | Lemma 31.33.5 (universal property of blowing up) | **Verified exact** |
| `c2-j03-stacks-projective` | `02NS` | Lemma 31.33.13 (blowing up a finite-type ideal is projective) | **Verified exact** |
| `c2-j03-stacks-regular` | `00NN` | Section 10.106, Lemmas 10.106.2--4 and 10.106.7 (regular local rings, domains, regular sequences/quotients, lifting across nonzerodivisor) | **Verified exact** (note: polynomial-ring regularity over general regular rings sits in Section 10.110 / Tag `065U` and Lemma 15.49.4 / Tag `07PG`, not inside Section 10.106, though standard) |
| `c2-j03-stacks-local-regular` | `0AFS` | Lemma 10.110.6 (regular local ring $\iff$ finite global dimension; localizations of regular local rings are regular) | **Verified exact** |
| `c2-j03-stacks-normal` | `0AG0` | Lemma 15.123.2 (regular local rings are UFDs, hence normal) | **Verified exact** |
| `c2-j03-stacks-dimension` | `00P1` | Lemma 10.116.3 ($\dim_x(X) = \dim(S_{\mathfrak{p}}) + \operatorname{trdeg}_k \kappa(\mathfrak{p})$) | **Verified exact** |
| `c2-j03-stacks-perfect` | `05DU` | Section 10.45 (perfect fields) | **Verified exact** |
| `c2-j03-stacks-separable` | `030I` | Section 10.42, Definition 10.42.1 and Lemma 10.42.3 (separable extensions / separating transcendence bases) | **Verified exact** (note: `030I` is the Section 10.42 tag containing Def. 10.42.1 and Lemma 10.42.3) |
| `c2-j03-stacks-valuation` | `00IA` | Lemma 10.50.2 (valuation ring dominating a local subring of $K$) | **Verified exact** |

---

## 3. Statement-by-Statement Preservation & Verification Table

All 20 source labels and theorem-like environments are preserved verbatim:

1. `def:c2-j03-weak-record` (Definition) — Verified; fixed "specialization" $\to$ generization/localization map.
2. `lem:c2-j03-ideal-transport` (Lemma) — Verified in full.
3. `lem:c2-j03-unique-center` (Lemma) — Verified in full (plus non-normal separatedness remark).
4. `lem:c2-j03-cartier` (Lemma) — Verified; made coherence of $\mathfrak{a}$ explicit in statement.
5. `lem:c2-j03-record-equality` (Lemma) — Verified; clarified generic-point lift $\widetilde{\varphi}(\eta_R) = \eta_W$.
6. `lem:c2-j03-veronese` (Lemma) — Verified; added trivial $H_n = 0$ ($n > 0$) edge case.
7. `prop:c2-j03-scheme-model` (Proposition) — Verified; clarified gradedness in $K[T]$, cover by $D_+(fT)$, and degree-$0$ integral-closure identity.
8. `lem:c2-j03-adapted` (Lemma) — Verified in full.
9. `lem:c2-j03-regular-lift` (Lemma) — Verified in full.
10. `lem:c2-j03-regular-chart` (Lemma) — Verified in full (including iterative nonzerodivisor induction).
11. `prop:c2-j03-arbitrary-pivot` (Proposition) — Verified; noted pivot-change does not need domination, proving normality of $R[C(R)/x]$ directly (and handled unit-ideal edge case).
12. `lem:c2-j03-subscheme` (Lemma) — Verified in full.
13. `thm:c2-j03-step` (Theorem) — Verified; clarified compatibility of $\pi$ with $K$ and effective Cartierness of $\mathfrak{a}\mathcal{O}_Z$.
14. `lem:c2-j03-log-snc` (Lemma) — Verified; preceded by explicit prose definition of orthant log coordinates.
15. `lem:c2-j03-generization` (Lemma) — Verified; made both directions of generization equivalence explicit.
16. `prop:c2-j03-boundary-interfaces` (Proposition) — Verified; fixed generic-point phrasing in (1), added injectivity of $\Spec A \hookrightarrow Y$, and stated compatibility of $g$ with $K$ in (4).
17. `prop:c2-j03-snc-step` (Proposition) — Verified; justified radical pullback via $\operatorname{rad}(IR') = \operatorname{rad}(\operatorname{rad}(I) R')$ and verified all three cases ($x_j \notin \mathfrak{p}$, $x_j \in \mathfrak{p}$ with $S\cap T \neq \varnothing$, and $x_j \in \mathfrak{p}$ with $S \cap T = \varnothing$).
18. `lem:c2-j03-product` (Lemma) — Verified in full.
19. `thm:c2-j03-convert` (Theorem) — Verified in full (no-boundary and boundary versions, both endpoints, properness).
20. `thm:c2-j03-bridge` (Theorem) — Verified in full (clopen component splitting, nonvanishing of $I|_Z$ by birationality, serialization, affine strict snc + center compatibility, empty boundary, empty scheme).

---

## 4. Bibliographic Entries for Unified Book III Bibliography

The local `\begin{thebibliography}...\end{thebibliography}` block was removed from `ch3_04_ordinary_blowup_realization.tex` while keeping all `\cite{c2-j03-stacks-...}` keys intact in the prose. Please include these 12 entries verbatim in the unified Book III bibliography:

```latex
\bibitem{c2-j03-stacks-normalization} The Stacks Project, Lemma 33.27.1, normalization of schemes locally of finite type over a field, \url{https://stacks.math.columbia.edu/tag/0BXR}.
\bibitem{c2-j03-stacks-graded} The Stacks Project, Lemmas 10.56.2--3, generated Veronese subalgebras and graded integral closure, \url{https://stacks.math.columbia.edu/tag/0EGH} and \url{https://stacks.math.columbia.edu/tag/077G}.
\bibitem{c2-j03-stacks-localize} The Stacks Project, Lemma 10.36.11, integral closure and localization, \url{https://stacks.math.columbia.edu/tag/0307}.
\bibitem{c2-j03-stacks-blowup} The Stacks Project, Lemma 31.33.5, the universal property of blowing up, \url{https://stacks.math.columbia.edu/tag/0806}.
\bibitem{c2-j03-stacks-projective} The Stacks Project, Lemma 31.33.13, projectivity of a finite-type ideal blowup, \url{https://stacks.math.columbia.edu/tag/02NS}.
\bibitem{c2-j03-stacks-regular} The Stacks Project, Section 10.106, regular local rings, in particular Lemmas 10.106.2--4 and 10.106.7, \url{https://stacks.math.columbia.edu/tag/00NN}.
\bibitem{c2-j03-stacks-local-regular} The Stacks Project, Lemma 10.110.6, regularity of localizations, \url{https://stacks.math.columbia.edu/tag/0AFS}.
\bibitem{c2-j03-stacks-normal} The Stacks Project, Lemma 15.123.2, regular local rings are factorial and hence normal, \url{https://stacks.math.columbia.edu/tag/0AG0}.
\bibitem{c2-j03-stacks-dimension} The Stacks Project, Lemma 10.116.3, the local dimension and residue transcendence-degree formula, \url{https://stacks.math.columbia.edu/tag/00P1}.
\bibitem{c2-j03-stacks-perfect} The Stacks Project, Section 10.45, perfect fields, \url{https://stacks.math.columbia.edu/tag/05DU}.
\bibitem{c2-j03-stacks-separable} The Stacks Project, Definition 10.42.1 and Lemma 10.42.3, separating transcendence bases, \url{https://stacks.math.columbia.edu/tag/030I}.
\bibitem{c2-j03-stacks-valuation} The Stacks Project, Lemma 10.50.2, a valuation ring dominating a local subring, \url{https://stacks.math.columbia.edu/tag/00IA}.
```
