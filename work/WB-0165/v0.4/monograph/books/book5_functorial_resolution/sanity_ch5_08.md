# Mathematical Sanity-Check Log: Book V, Chapter 8 (`OV-I08`)

- **Source chapter:** `WB-0165/v0.3/tome/chapters/26_log.tex` (624 lines; 17 labeled statements; 20 non-ASCII bytes)
- **Monograph chapter:** `monograph_v04/books/book5_functorial_resolution/chapters/ch5_08_log_descent_integers.tex`
- **Overall mathematical verdict:** **PASS — ZERO GENUINE MATHEMATICAL ERRORS OR LOGICAL GAPS.** Every theorem, proposition, and lemma in `26_log.tex` is mathematically sound and its proof is valid. Below we document our line-by-line verification of all five core mechanisms, highlight one verified citation-scope subtlety in `prop:c3-log-ideal` (made explicit in the rewritten proof) and one minor notation-clash cleanup in `lem:c3-log-jets`, and record complete statement-by-statement and cross-reference audits.

---

## 1. Focal Mechanism Audit

### 1.1 Jet Ideals, Witt-Representative Invariance, and Regularity of the Saturated Transform (`lem:c3-log-jets`, `thm:c3-log-moves`)

- **Rooted setup & admissible constant inequalities:**
  - $E_r = \Spec_E \cO_E[t, w, w^{-1}]/(t^r w - T)$ is faithfully flat over $E$ (free basis $\{t^a w^b : 0 \le a < r, b \in \ZZ\}$) and regular everywhere ($T \in \fm_x \setminus \fm_x^2$ implies $t^r w - T \notin \fm^2$ at $t=0$ since $r \ge 2$, and $E_r[T^{-1}] \cong E[T^{-1}] \times \GG_m$).
  - $X_r = V(I\cO_{E_r})$ is $t$-torsion free (flatness of $E_r \to E$ preserves $T$-regularity, and $T = t^r w$) and reduced (injecting into $X_r[t^{-1}] \cong X[T^{-1}] \times \GG_m$, which is regular). Normality of $X_r$ is *not* assumed (and can fail, e.g., $t^r w = x^2$); $X_r$ is normalized to $N = \operatorname{Nor}(X_r)$ in Section 2.
  - Checked all three uses of $N \ge h + 3$:
    1. Ordinary $c$-minor error bound $|\tau|^{N-1} \le |\tau|^{h+1}$ ($N - 1 \ge h + 2 > h + 1$).
    2. Bordered $c$-minor error bound $|\tau|^{2N-2} \le |\tau|^{N+h+1} \le |\tau|^N a$ ($2N - 2 \ge N + h + 1 \iff N \ge h + 3$). Edge case $c = 1$ also checked: bordered $1$-minors are simply $v_i$, which transform linearly and *exactly* (error $0$).
    3. Row-representative congruence error in `thm:c3-log-moves` (source line 104): changing rows of $A$ modulo $\tau^{N-1}$ induces an error in $D_0(e) = \bar\lambda \bar d^{-1}\operatorname{adj}(\bar D)\bar A_*$ bounded by $|\bar\tau|^{N-1}/|\bar d| \le |\bar\tau|^{N-h-2}$ using even the floor $|\bar d| \ge |\bar\tau|^{h+1}$ (strictly $< |\bar\tau|^{N-h-1}$ using $|\bar d| > |\bar\tau|^h$). Since $N \ge h + 3$, $N - h - 2 \ge 1$, so the error lies in $\bar\tau^{N-h-2} V \subseteq \bar\tau V \subseteq \fm_V$ and has zero residue in $\kappa(V)$.
  - Checked tower length bounds against `thm:c3-arith-length`: first input contains $\tau^{N-1} = \pi^{N-1}$ with $L > r(N-1)$; second input $\mathfrak{a}\mathfrak{b}$ contains $\tau^{h+1}\cdot\tau^{N+h+1} = \tau^{N+2h+2} = \pi^{N+2h+2}$ with $L' > r(N+2h+2)$.

- **Witt-representative change (`lem:c3-log-jets`, source lines 41--53):**
  - Independently verified $j' = j + \xi\delta$, $j'F = u\xi$ ($u = 1 + \delta F \in W^\times$), $\delta \bmod \xi$ a derivation $S \to V = W/(\xi)$, log-axis factorization $j'x = (jx) v_x$ with $v_x = 1 + \xi e_x$ (using $|[b_1]| = |[b_2]| > 0 \implies b_2/b_1 \in O^\times \implies [b_2]/[b_1] \in W^\times$), formal \'etaleness yielding $\delta g \equiv (j\partial g)e \pmod{\xi}$, and $\delta(\tau^{N-1}) \in (\tau^{N-1})V$.
  - Independently verified $u b'_i = b_i + \delta g_i - a_i\delta(\tau^{N-1}) \equiv b_i u + A_i e \pmod{\tau^{N-1}}$ and $A'_i \equiv A_i(I - ef/u) \pmod{\tau^{N-1}}$ with matrix determinant lemma $\det(I - ef/u) = 1 - fe/u = (u - fe)/u = 1/u \in V^\times$, becoming an exact equality at zeros ($a_i = 0$).
  - **Minor notation polish:** Source line 45 used the letter $V$ for the unit ratio $j'x/jx$, while `thm:c3-log-moves` uses $V = W/(\xi)$ for the untilt ring. Renamed the unit ratio to $v_x$ in the monograph rewrite to avoid collision.

- **Repaired equation-multiplier unit test (`lem:c3-log-jets`, source line 55):**
  - Verified that reducing $\Phi F = u F'$ modulo a nonunit log coordinate $y$ dividing both target and pulled-back source boundary monomials yields $p \equiv up \pmod{y}$ in the \'etale ambient ring $S'$, even when the coefficient of the boundary monomial in $F$ or $F'$ vanishes at the marked point. Because $S'$ is flat over the coordinate ring where $p$ is regular modulo $y$, cancellation yields $u \equiv 1 \pmod{y}$, hence $u \in (S'_{\fq})^\times$.
  - Verified that Zariski *open* strict charts exist at every boundary point by `lem:c3-arith-cover` (Chapter 6), and that integral closure of $(\text{bordered}) + \tau^N\mathfrak{a}$ coincides with that of $(\text{bordered}) + \tau^N H_1$.

- **Saturated transform (`thm:c3-log-moves`):**
  - Verified that $\overline{X_r[t^{-1}]} \subseteq U$ (since $g_i/d$ vanish on the closure while generating $(1)$ together with $\tau^{N-1}/d$), giving properness of $Y \to E_r$.
  - Verified that $\mathfrak{a}R$ and $\mathfrak{b}R$ are separately principal in the local domain $R$ (despite $\mathfrak{a}\mathfrak{b}$ not being claimed integrally closed) and equal to their unclosed minor ideals $H_1, H_2$ by dividing a monic integral equation by $d_0^m$.
  - Verified Cramer's rule $e = \operatorname{adj}(D)v_*/(\tau^N d) \in R^c$ (each entry of $\operatorname{adj}(D)v_*$ is up to sign a bordered $c$-minor in $\mathfrak{b}R = (\tau^N d)$), membership $e \in I_{Y,x}$ via $d \mid \tau^{h+1} \implies \tau^{N+h+1}e \in IR$, well-definedness of $D_0\colon \ker\phi_0 \to V^n$ and the derivation $\delta_0\colon R \to \kappa(V)^n$, and equality $I_{Y,x} = (e)R$ by radicality and equal height $c$ of every horizontal minimal prime.

---

### 1.2 Two-Tower Descent, Equivariance, and Uniform Blowup Exponents (`lem:c3-log-grad`, `lem:c3-log-pull`, `prop:c3-log-polar`, `lem:c3-log-exp`)

- **Equivariance & weight ideals (`lem:c3-log-grad`):**
  - Verified $r \ge 2(n_{\max}+1)+1$ supplies the window dimension bound for $\GG_m \times E_r$ (extra variable).
  - Verified that $H_l$ is independent of graded affine covers: for any homogeneous $f$ of degree $d \in \ZZ$ (positive, zero, or negative) and fraction $a/f^m$ of weight $l$, rewriting as $(a f^{qr-m} w^{qd})/(f^{qr} w^{qd})$ uses invertibility of $w$ (weight $-r$) so $w^{qd}$ is regular for every sign of $d$, producing a weight-zero unit denominator and a weight-$l$ numerator in $B_l$.
- **Smooth-surjective descent (`lem:c3-log-pull`):**
  - Verified graded cartesian lift $t \mapsto t'$, $w \mapsto vw'$ when $T \mapsto vT'$.
  - Verified fpqc descent of ideal invertibility (giving $\alpha\colon Y \to \Bl_P N$ and $\beta\colon S \to \Bl_J N$) and fpqc descent of finiteness for $\beta$ (descending the finite algebra structure on a single affine cover $\Spec A' \to \Spec A$ and verifying finite-generation descent by choosing finitely many elements of $M$ expressing the $A'$-generators and killing the cokernel via faithful flatness).
- **Polarization realization (`prop:c3-log-polar`):**
  - Verified the two-step projective composition argument across the intermediate closure $Y_1 \subseteq U$.
  - Verified the multi-component Rees-chart identification (source line 181): on a normal Noetherian affine $\Spec A = \bigsqcup_k \Spec A_k$, even if a global section $p_i \in A$ vanishes on some connected components $k \in S_0$, inverting $p_i$ kills those components, and on the remaining components the closure of the graph has coordinate ring $A[p_j/p_i] \subset A_{p_i}$, matching the ordinary blowup chart $D_+(p_i\theta)$ verbatim.
- **Blowup composition over a non-normal reduced Noetherian base (`lem:c3-log-exp`):**
  - Verified why $Q_d = f_{\#}(L^d H) = f_*(L^d H)$ inside $I^d \subseteq \cO_B$ holds for $d \gg 0$ without assuming $B$ is normal: the finite graded presentation of the Rees algebra gives $I^d \xrightarrow{\sim} \Gamma(V_A, L^d)$ for $d \gg 0$, compatible with the injection $\cO_B \hookrightarrow f_*\cO_V$ (since both $B$ and $V = \Bl_I B$ are reduced and $f$ is an isomorphism over the dense open $B \setminus V(I)$); hence $f_*(L^d H) \subseteq f_*(L^d) = I^d \subseteq \cO_B$.
  - Verified $Q_d = I Q_{d-1}$, $(Q_d)_V = L^d H$, and the universal property identification $\Bl_H V \cong \Bl_{Q_d} B$ (plus $\NBl_H V \cong \NBl_{Q_d} B$ without needing global finite normalization).

---

### 1.3 Weight-Zero Quotient and Arithmetic Toroidal Charts (`prop:c3-log-charts`, `lem:c3-log-hom`, `thm:c3-log-quot`, `thm:c3-log-tor`)

- **Dimension-bound preservation over $\ZZ_{(p)}$ (`lem:c3-log-hom`):**
  - Verified that for any proper birational morphism of flat finite-type integral $\ZZ_{(p)}$-schemes, universal catenarity of the DVR $\ZZ_{(p)}$ gives $\dim\cO_{W,w} + \trdeg_{\FF_p}\kappa(w) = \trdeg_\QQ K(W) + 1$ over $(p)$ and $\dim\cO_{W,w} + \trdeg_\QQ\kappa(w) = \trdeg_\QQ K(W)$ over $(0)$, preserving any upper bound $n$ on local dimensions at every stage of the tower.
- **Weight-zero quotient (`thm:c3-log-quot`):**
  - Verified $I_0 = (J_0)_X(B) = J^r \cap B$, $u_i = h_i^r w^{d_i} \in I_0$, and $I_0\cO_S = J^r\cO_S$.
  - Verified integrality of $I_0$ over $U = (u_i)B$: every $r$-fold product $h_{i_1}\cdots h_{i_r}$ has $r$-th power in $U^r D$, making the Rees algebra of $J^r$ integral over that of $UD$, and taking weight-$0$ components of a monic equation for $a \in I_0$ yields coefficients in $(U^k D)_0 = U^k$.
  - Verified $(D_i)_0 = B_i$ using $(h_j/h_i)^r = (u_j/u_i)w^{d_i - d_j}$ and the fact that $w = Tt^{-r}$ is transcendental over $\Frac(B)$, so $(B_i[w^{\pm 1}])_0 = B_i$.
  - Verified existence of a prime $\fq \subset D_i$ over any $\fp \subset B_i$ (because $B_i = (D_i)_0$ is a $B_i$-module direct summand of $D_i$, so $\fp D_i \cap B_i = \fp$) and equality $(B_i)_\fp = (D_i)_\fq \cap \Frac(B)$ by clearing homogeneous denominators with $b_d^{r-1}w^d$.
- **Arithmetic toroidal chart $S_0/(p - G)$ (`thm:c3-log-tor`):**
  - Checked all hypotheses of the torification theorem (`thm:c3-q-log`, Book IV) in the general invariant-chart setting (without assuming $cf = 1$): simple torus action on strict normal crossings, stabilizer $\subseteq \mu_r$ via the unit $ct^r$, finite generation of the invariant chart ring over $k = \ZZ_{(p)}$ by Gordan's lemma.
  - Checked every step from Zariski log regularity of $R$ to $S'/(p - G) \xrightarrow{\sim} R$:
    - Lifting a basis of $Q^{\rm gp}$ into $K'^\times$ lands in $R$ for $a \in Q$ (up to units of $R$); $f = u\chi^\alpha$ has $\alpha \in Q \setminus \{0\}$ interior.
    - $\fp_0 = (p, Q^+, y_1, \dots, y_d) \subset k[Q][y]$ has height $1 + b + d$ (using that $k[Q][y]/(p) = \FF_p[Q][y]$ is a domain and $k = \ZZ_{(p)}$ is universally catenary), so $\dim S' = 1 + b + d$.
    - Under a strictly positive linear form $\ell\colon Q^{\rm gp} \to \ZZ$, the filtration $F^i S'$ is separated by Krull intersection and satisfies $\operatorname{gr}_F(S') \cong B[Q]$ with $B = S'/(Q^+ S')$ regular local and $p$ regular in $B$.
    - Since $G \in (\chi^\alpha)S' \subseteq F^1 S'$ and $p$ is a nonzerodivisor in $B[Q]$, $(p - G)S' \cap F^i S' = (p - G)F^i S'$, giving $\operatorname{gr}_{\bar F}(S'/(p-G)) \cong (B/pB)[Q]$, a domain. Separatedness makes $S'/(p-G)$ a domain of dimension $(1+b+d)-1 = b+d = \dim R$ (by catenarity of $S'$), forcing $S'/(p-G) \xrightarrow{\sim} R$.
    - Spreading out via a principal open in $S_0$ preserves \'etaleness, the form of $G$, and normality (from $Z$).

---

### 1.4 Intrinsic Monoid, Symmetric Fans, and Regularity of the Ordinary Blowup (`lem:c3-log-fans`, `thm:c3-log-rule`, `lem:c3-log-stalk`, `lem:c3-log-glue`, `prop:c3-log-monomial`)

- **Barycentric subdivision, index reduction, and star height functions (`lem:c3-log-fans`):**
  - Verified that the star height function $\psi(u) = \min_{\lambda(v) > 0} \lambda(u)/\lambda(v)$ holds verbatim on **non-simplicial** cones during Phase 1 (barycentric subdivision): for any strongly convex rational polyhedral cone $\sigma$ and $v \in \relint(\tau)$, $\psi(u)$ is the largest $t \ge 0$ with $u - tv \in \sigma$, its maximal cones of linearity are precisely $\cone(v, F_j)$ over facets $F_j$ with $\lambda_j(v) > 0$ (i.e. $\tau \not\subseteq F_j$), it vanishes identically on unaffected faces $\eta \not\supseteq \tau$ (every such face lies in some facet not containing $\tau$), and it restricts compatibly to affected faces $\eta \supseteq \tau$.
  - Verified that in Phase 1, starring all faces of dimension $k$ in decreasing order acts on disjoint stars of cones (each maximal cone contains at most one original face of dimension $k$), and in Phase 2, distinct ray labels force any self-isomorphism of a starred face to fix it pointwise and forbid two equivalent copies from lying in the same cone.
  - Verified index divisibility on faces ($\operatorname{ind}(\gamma') \mid \operatorname{ind}(\gamma)$ via injection of quotient lattices) and strict index drop $\operatorname{ind}(\eta_i) = (a_i/d)\operatorname{ind}(\eta) < \operatorname{ind}(\eta)$.
- **Admissible monoidal rule (`thm:c3-log-rule`):**
  - Verified $C = \operatorname{conv}(v_\gamma) + \sigma^\vee$ by Hahn--Banach separation, exact surjectivity $q(E(P)) = E(P')$ under face quotients by adding a large multiple of a relative interior element $f_0 \in F$, uniform scaling $d$ making $dv + e_j \in E(P)$ so $P_{dv} = \gamma^\vee \cap L$ without saturation, and the arbitrary-$k$ rational convex combination argument yielding $P_k = P_{dv} + \ZZ(k - dv) \cong \NN^{b'} \oplus \ZZ^{b - b'}$.
- **Completion-free stalk monoid (`lem:c3-log-stalk`):**
  - Independently checked the proofs of `lem:c3-adic-exact` and `thm:c3-adic-mono` in `09_adic.tex` (Book IV): neither proof requires adic completion once $p - G$ is a nonzerodivisor on every monomial quotient $S'/I_E$, $H = S'/(p, I_{P^+})$ is a regular local domain, and Krull intersection holds in the Noetherian local ring $S'$.
  - Verified injectivity of $p - G$ on $S'/I_E$ via the face-ring filtration (reducing to $p$ on proper faces $\Phi \subsetneq P$, and using $t = x^\alpha \mid G^a \implies p^a v = G^a v \in (t) \implies v \in (t)$ plus iteration and Krull intersection on $\Phi = P$, which also handles the edge case $G = 0$ with $a = 1$).
- **Regularity of the ordinary toroidal blowup (`prop:c3-log-monomial`):**
  - Verified nonemptiness of the generating set of $E(P_x)$ at boundary points (the trivial monoid $\{0\}$ is always a face quotient of $P_x$ and has $0 \in E(\{0\})$).
  - Verified that finite generators $k_1, \dots, k_m$ of $E(P)$ yield $P + \NN\{k_i - k\} = P_k$, and that $k \in E(P) \subseteq P$ gives $P + \ZZ k = P_k + \ZZ k$, making $\ker(S'_k/(p - G) \twoheadrightarrow R[x^{q-k}])$ purely $x^k$-power torsion.
  - Verified the edge case where an interior monomial becomes a unit in $P_k$ (e.g., an interior element $k \in E(P)$ with $P_k = L$): then no prime $\fP \subset S'_k$ can contract to $\fm_{S'}$, so the fibre over $x$ in that chart is empty.
  - Verified that at every prime $\fP \subset S'_k$ containing $(p - G)$ and lying over $\fm_{S'}$, every interior monomial lies in $(z_1, \dots, z_r)(S'_k)_\fP$ (where $z_1, \dots, z_r$ are the nonunit orthant coordinates in $\fP$), so $G \in (z_1, \dots, z_r)(S'_k)_\fP$; hence $p - G$ replaces $p$ in the partial regular system of parameters $(p, z_1, \dots, z_r)$ of $(S'_k)_\fP$, making $(S'_k)_\fP/(p - G)$ a regular local domain in which every character (including $x^k$) is a nonzerodivisor, which kills the $x^k$-power torsion kernel automatically.

---

### 1.5 Compatibility with Smooth Surjections over $\Spec \ZZ$ (`prop:c3-log-ideal`, `thm:c3-log-descent`)

- **Verified citation-scope subtlety in `prop:c3-log-ideal` (source line 613):**
  - Source line 613 wrote: *"Their regularity ascends and descends under the resulting smooth surjection by Lemma~\ref{lem:c3-chain-regular} and the regular local criterion used there."*
  - **Check:** In `20_chain.tex` (Book V, Chapter 2), `lem:c3-chain-regular` is stated for smooth morphisms of reduced schemes locally of finite type over a *perfect field*, whereas here the schemes $\Bl_{D_X} X$ lie over $\ZZ_{(p)}$. However, the proof of `lem:c3-chain-regular` relies purely on `lem:c3-chain-flat` (Stacks Project Tags `031E` and `00OF`: for a flat local homomorphism of Noetherian local rings with regular closed fibre, regularity ascends and descends) together with regularity of smooth schemes over the residue field $\kappa(f(x))$ (Stacks Project Tag `04QM`). That local criterion applies unconditionally to any smooth morphism of Noetherian schemes over $\ZZ_{(p)}$.
  - **Action taken:** Preserved `\ref{lem:c3-chain-regular}` verbatim and stated the flat-with-regular-fibre local criterion explicitly in the rewritten proof of `prop:c3-log-ideal` so there is zero ambiguity.
- **Final centre selection (`thm:c3-log-descent`):**
  - Verified nonemptiness of $\mathcal{S}(E,I,T)$ (using comparison over $\mathrm{id}_E$ to prove witness independence of $D_{M,k_1}$), bidirectional equality $\mathcal{S}(E',I',T') = \mathcal{S}(E,I,T)$ across smooth surjections (requiring surjectivity both for fpqc descent and to fix the finite class of toroidal monoid isomorphism types in `prop:c3-log-monomial`), and the vacuous edge case $X = \varnothing$ ($I = \cO_E \implies D_{M,k_1} = \cO_E$).

---

## 2. Statement-by-Statement Preservation and Verification Table

| # | Label | Type & Title | Status | Notes |
|---|---|---|---|---|
| 1 | `lem:c3-log-jets` | Lemma: Jet ideals on the equality open | Verified & preserved | All invariance checks (decomposition, generators, monomial lift, Witt representative, chart change, smooth pullback, gluing & \'etale descent) verified; unit ratio renamed $v_x$. |
| 2 | `thm:c3-log-moves` | Theorem: The saturated transform | Verified & preserved | All 5 proof blocks verified; exponent check $N - h - 2 \ge 1$ clarified; `proofidea` added. |
| 3 | `lem:c3-log-grad` | Lemma: Equivariant comparisons and weight ideals | Verified & preserved | Root-algebra basis, $\GG_m$-action/grading equivalence, normalization, and signed-degree localization of $H_l$ verified. |
| 4 | `lem:c3-log-pull` | Lemma: Change of the embedded setup | Verified & preserved | Graded cartesian lift, pullback of all 5 ideals, and fpqc descent of invertibility & finiteness verified. |
| 5 | `prop:c3-log-polar` | Proposition: Realizing a polarization by a blowup | Verified & preserved | Projective composition across $Y_1\subseteq U$ and multi-component Rees-chart identification verified; `proofidea` added. |
| 6 | `lem:c3-log-exp` | Lemma: A uniform choice of exponents | Verified & preserved | Non-normal reduced-base composition $Q_d = f_{\#}(L^d H) = f_*(L^d H)$ via $I^d \cong \Gamma(V, L^d)$ verified. |
| 7 | `prop:c3-log-charts` | Proposition: The graded chart above the boundary | Verified & preserved | Weight-zero idempotents, transcendence of $t$ over $K'$, homogeneous denominator ideal $I_b$, and stalk blowup matching verified. |
| 8 | `lem:c3-log-hom` | Lemma: Homogeneity of the centre | Verified & preserved | Partial coaction induction, DVR dimension formula over $\ZZ_{(p)}$, and weight-zero descent to $E$ verified. |
| 9 | `thm:c3-log-quot` | Theorem: The quotient and its local rings | Verified & preserved | Integrality of $I_0$ over $(u_i)$, $(D_i)_0 = B_i$, direct-summand lying-over, and $\cO_{Z,z} \cong \cO_{S,x}\cap K'$ verified; `proofidea` added. |
| 10 | `thm:c3-log-tor` | Theorem: The arithmetic toroidal chart | Verified & preserved | General invariant-chart torification (`thm:c3-q-log`), height $1+b+d$, filtration $\operatorname{gr}_{\bar F}(S'/(p-G)) \cong (B/pB)[Q]$, and spreading verified; `proofidea` added. |
| 11 | `lem:c3-log-fans` | Lemma: Simultaneous integral support functions | Verified & preserved | Non-simplicial star function $\min_{\lambda(v)>0}\lambda(u)/\lambda(v)$, distinct-label symmetry breaking, and lexicographic index termination verified. |
| 12 | `thm:c3-log-rule` | Theorem: An admissible monoidal rule | Verified & preserved | Dual polyhedron $C$, face-quotient surjectivity, $d$-scaled orthant $P_{dv}$, and arbitrary-$k$ face localization $P_k$ verified; `proofidea` added. |
| 13 | `lem:c3-log-stalk` | Lemma: The monoid on a toroidal chart | Verified & preserved | Completion-free injectivity of $p-G$ on $S'/I_E$ (including $G=0$), smooth extension lifting, and nearby face quotients verified. |
| 14 | `lem:c3-log-glue` | Lemma: Ideals specified by their stalks | Verified & preserved | Localization-test intersection formula, gluing, support, and pullback stalks verified. |
| 15 | `prop:c3-log-monomial` | Proposition: The ordinary resolving ideal | Verified & preserved | Gluing, smooth-surjective functoriality, $x^k$-torsion kernel, empty-fibre case, and $p-G$ parameter replacement verified; `proofidea` added. |
| 16 | `prop:c3-log-ideal` | Proposition: From the toroidal model to the original ideal | Verified & preserved | Twisted Rees embedding, polarization contraction, and smooth-surjective regularity ascent/descent (with `lem:c3-chain-regular` flat-fibre criterion clarified) verified. |
| 17 | `thm:c3-log-descent` | Theorem: Equivariant regularizing centre via jets | Verified & preserved | Nonemptiness via $\mathrm{id}_E$ witness independence, bidirectional set equality $\mathcal{S}(E',I',T') = \mathcal{S}(E,I,T)$, and global choice function verified; `proofidea` added. |

---

## 3. Hygiene, Encoding, and Cross-Reference Audit

- **ASCII check:** All 20 non-ASCII occurrences (`é` in `étale`/`étaleness`) converted to pure 7-bit ASCII (`\'e`). Zero characters above ASCII 127 remain.
- **Label preservation:** All 17 `\label{...}` keys from `26_log.tex` are preserved verbatim.
- **Book-V-internal references:** All 7 Book-V-internal labels (`lem:c3-canonical-compose`, `lem:c3-chain-regular`, `lem:c3-witt-testing`, `thm:c3-arith-length`, `thm:c3-arith-regular`, `thm:c3-arith-tower`, `thm:c3-witt-lift`) preserved verbatim with `\ref{...}`.
- **Cross-volume references:** All 3 Book-IV labels (`lem:c3-adic-exact`, `thm:c3-adic-mono`, `thm:c3-q-log`) converted cleanly to `\extref{<lbl>}{Book~IV}`; Module~0B conventions referenced via `\extref{conv:...}{...}`.
- **Macro hygiene:** Zero local `\def`, `\newcommand`, `\begingroup`, or `\expandafter` hacks; zero chapter-local `thebibliography`; all Lean/provenance metadata cleanly placed in the closing `provenancebox`.
- **Literature attributions preserved in prose (for unified Book V bibliography if desired):**
  1. D. Abramovich and M. Temkin, *Torification of diagonalizable group actions on toroidal schemes*, J. Algebra 472 (2017), 279--338, arXiv:1407.2629.
  2. J. W{\l}odarczyk, *Functorial resolution except for toroidal locus. Toroidal compactification*, \S\S4.3--4.5 (especially Lemma 4.3.6, Definition 4.4.2, and Lemma 4.4.3).
