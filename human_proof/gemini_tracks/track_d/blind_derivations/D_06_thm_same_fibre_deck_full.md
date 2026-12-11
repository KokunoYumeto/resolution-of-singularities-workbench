# Blind Independent Derivation D_06: `thm:same-fibre-deck-full` (C6 2.9)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `99636527b5cbe6756255ea7801acb828171f7a374cc4827c33e27195f068e483`
- Blind derivation SHA-256: `9837b6bc83ac1bf6414a9963bf5d560d05a756ad32890799f7ee25abdeb46ad3`
- Verdict: `gap_or_obstruction_found`
- Dependencies used: thm:c3-action-deck (prose statement of the seven deck properties in DeckTransformProperties(S), specifically Properties 1, 4, and 7), Standard nonarchimedean analysis: unconditional summability and Fubini's theorem in complete nonarchimedean valued fields, bounded power series on open unit polydiscs, and composition/evaluation of bounded power series

## Obstructions / Notes

OBSTRUCTION TYPE: Missing definitions and omitted upstream theorem in the proof-free packet (not a refutation of the intended theorem). Specifically, thm:same-fibre-deck-full relies on TowerProperties(p), all fields and hypotheses of an original induction state (S, \kappa, w_0, \beta_0), \kappa = \mathrm{inv}, original field tower L and L.O, Taylor record Y with Y.w and Y.taylorPoint, E.Q and its relation to P, unbound dimension j, bounded series ring \B_j(P), baseToAll, and formal definitions of blocks/deck transformations/big isometric extensions in DeckTransformProperties(S). None of these are defined in the packet or in standard published mathematics. Three explicit countermodels show that the theorem is unprovable from the packet as given. Under explicit minimal interface axioms (A1)-(A5) specifying those omitted definitions, independent_proof_md gives a complete, gap-free proof of the nonarchimedean analytic composition/evaluation core and descent of \delta to P via Properties 1, 4, and 7 of DeckTransformProperties(S). What remains unverified is how TowerProperties(p) and \kappa = \mathrm{inv} imply the bridge axioms (A4)-(A5) in the full monograph.

## Independent Proof

# Blind Independent Analysis of `thm:same-fibre-deck-full` (C6 2.9)

## Verdict Summary

**Verdict:** `gap_or_obstruction_found` (packet specification / missing-dependency obstruction; no mathematical contradiction found under natural nonarchimedean interpretations).

`thm:same-fibre-deck-full` **cannot be proved strictly and solely from the provided proof-free packet plus standard published mathematics.** The target statement explicitly invokes a monograph-specific upstream theorem ($\operatorname{TowerProperties}(p)$), an open pointer to an unspecified data structure ("retain every field and hypothesis of an original induction state $(S,\kappa,w_0,\beta_0)$"), and multiple custom record fields and maps ($\kappa = \mathrm{inv}$, $L$, $L.O$, $Y$, $Y.w$, $Y.\operatorname{taylorPoint}$, $E.Q$, $\operatorname{baseToAll}$, $\mathcal{B}_j(P)$) that are **completely undefined** in the packet and are not standard published mathematical notions. Treating these undefined symbols as arbitrary objects yields immediate countermodels (Section 2 below).

At the same time, once the omitted definitions and the bridge supplied by $\operatorname{TowerProperties}(p)$ and $\kappa = \mathrm{inv}$ are formulated as explicit minimal interface axioms **(A1)–(A5)** (Section 3), the entire analytic and deck-action core of `thm:same-fibre-deck-full` admits a complete, self-contained, gap-free proof using Properties 1, 4, and 7 of $\operatorname{DeckTransformProperties}(S)$ (from `thm:c3-action-deck`) together with first-principles nonarchimedean power-series analysis (Section 4). Because verifying whether $\operatorname{TowerProperties}(p)$ and $\kappa = \mathrm{inv}$ actually imply **(A4)–(A5)** (or whether they supply a different mechanism) is impossible without their definitions, this cannot honestly be classified as `"proved"` or `"proved_with_clarified_hypothesis"`.

---

## 1. Complete Inventory of Missing Definitions and Unstated Dependencies

None of the following objects, predicates, or hypotheses appearing in `thm:same-fibre-deck-full` are defined in the packet or in standard published mathematics:

1. **$\operatorname{TowerProperties}(p)$:** The statement opens with *"The tower theorem $\operatorname{TowerProperties}(p)$ implies the following statement."* No statement or definition of $\operatorname{TowerProperties}(p)$ appears anywhere in the packet.
2. **Original induction state $(S,\kappa,w_0,\beta_0)$:** The statement explicitly directs: *"retain every field and hypothesis of an original induction state $(S,\kappa,w_0,\beta_0)$."* Neither the fields nor the hypotheses of this induction state are given in the packet. In particular, the roles of $w_0$ and $\beta_0$ never appear elsewhere in the packet.
3. **$\kappa = \mathrm{inv}$:** Undefined. (Note also a notation collision: in Section 2 of the packet, $\kappa = \widetilde{J}$ denotes a residue field.)
4. **Formal definition of $\operatorname{DeckTransformProperties}(S)$:** `thm:c3-action-deck` lists seven properties of a tangent model in prose, but the packet contains no formal definitions of *tangent model*, *block*, *deck transformation*, *displacement*, *base map*, *big isometric extension*, or *coefficientwise base change* $i_*$.
5. **Original field tower $L$ and $L.O$:** Undefined. (Note a notation collision with Section 1 of the packet, where $L = \eta(K) \subset E \subset P$ is a plain subfield rather than a record with field $L.O$.)
6. **Taylor record $Y$, $Y.w$, and $Y.\operatorname{taylorPoint}(i,a,f)$:** Completely absent from the packet. In particular, no relation is stated between $Y.w$ and the base map / blocks of $S$, and no formula or characterization is stated for $Y.\operatorname{taylorPoint}(i,a,f)$.
7. **$E.Q$ and its relation to the original field $P$:** Undefined (clashing with Section 1, where $E \subset P$ is a closed subfield). The theorem quantifies over a *"later big isometric extension $i:E.Q \to Q$"* while placing test series in $\mathcal{B}_j(P)$ and asking for $\delta$ *"defined over the original field $P$"*. The packet does not specify whether $E.Q = P$ or whether there is an earlier isometric embedding $e : P \to E.Q$ whose composition with $i$ is a big isometric extension of $P$.
8. **Dimension $j$, space $\mathcal{B}_j(P)$, and composition $g \circ \delta$:** The integer $j$ is an unbound variable in $Q^j$ and $\mathcal{B}_j(P)$. The bounded power-series space $\mathcal{B}_j(P)$ is not defined in the packet (in particular, whether boundedness means $\sup_\alpha |c_\alpha| < \infty$ vs. pointwise boundedness on the open polydisc, which differ over discretely valued fields), nor is completeness of $P$ and $Q$ stated.
9. **$\operatorname{baseToAll}$ and subtype witnesses:** Neither $\operatorname{baseToAll}$ nor the subtype structure of $L.O$ (referenced in *"and their actual subtype witnesses"*) is defined in the packet.

Note also that Sections 1–2 of the packet (`lem:c3-action-approximation` through `thm:c3-action-residue`) assume the setting with hull, absolute $p$-basis, reduction relation, and orthonormal flag frame, none of which are hypotheses of `thm:same-fibre-deck-full`; conversely, `thm:same-fibre-deck-full` directly assumes $\operatorname{DeckTransformProperties}(S)$, which is the conclusion of Section 3 (`thm:c3-action-deck`).

---

## 2. Explicit Obstructions / Countermodels Under the Packet Alone

Because the packet places no constraints on $Y.w$, $Y.\operatorname{taylorPoint}$, $L.O$, $\operatorname{baseToAll}$, or completeness of $P,Q$, the target claim fails in explicit models satisfying all stated assumptions in the packet:

1. **Countermodel 1 (Fibre of $i_* Y.w$ not contained in a block of $S$):**
   Let $P$ be any complete nonarchimedean field of characteristic $p$ with nontrivial valuation, $j = 1$, $E.Q = P$, and let $S$ be the trivial tangent model on the open unit disc $\mathbb{D}_P^1$ whose base map is the identity $w_S(x) = x$, whose blocks are singletons $\{x\}$, and whose sole deck transformation is $\delta = \mathrm{id}$ (displacement $0 < 1$). All seven deck properties of `thm:c3-action-deck` hold trivially for $S$ (for every big isometric extension $i:P \to Q$, the blocks of $i_* S$ are singletons and its sole deck transformation is $i_* \mathrm{id} = \mathrm{id}$). Now set $Y.w(x) := 0$ (constant map), $L.O := \mathcal{B}_1(P)$, $\operatorname{baseToAll} := \mathrm{id}$, and $Y.\operatorname{taylorPoint}(i, x, f) := (i_* f)(x)$. Pick any $a \neq a' \in \mathbb{D}_Q^1$. Then $(i_* Y.w)(a) = 0 = (i_* Y.w)(a')$, yet for the unique original deck transformation $\delta = \mathrm{id}$ and the bounded test series $g(X) = X \in \mathcal{B}_1(P)$ (so $f = f' = X$),
   $$Y.\operatorname{taylorPoint}(i, a', f) = a' \neq a = Y.\operatorname{taylorPoint}(i, a, f').$$
   Hence no proof can avoid an unstated axiom/theorem linking fibres of $i_* Y.w$ to blocks of the base change of $S$.

2. **Countermodel 2 (Unconstrained `Y.taylorPoint` or subtype-witness dependence):**
   Even when blocks of $i_* S$ equal fibres of $i_* Y.w$, nothing in the packet forces $Y.\operatorname{taylorPoint}(i, x, \operatorname{baseToAll}(g))$ to compute evaluation of $i_* g$ (or to be invariant under changing the subtype witness of $f \in L.O$). For instance, setting $Y.\operatorname{taylorPoint}(i, x, f) := x_1$ (ignoring $f$) or depending on a non-canonical witness breaks identity (1) whenever $a \neq a'$.

3. **Countermodel 3 (Missing completeness of $P$ and $Q$):**
   If $P$ is not complete (e.g., $P = \mathbb{F}_p(t)$ with the $t$-adic valuation), then for $\delta(X) = X + t$ (displacement $|t| < 1$) and a bounded series $g(X) = \sum_{n \ge 0} c_n X^n \in P[[X]]$ with $|c_n| \le 1$, the constant term $(g \circ \delta)(0) = \sum_{n \ge 0} c_n t^n$ need not lie in $P$ (for instance, choosing $c_n \in \{0,1\}$ so $\sum c_n t^n \in \mathbb{F}_p[[t]] \setminus \mathbb{F}_p(t)$). Likewise, if $Q$ is incomplete, evaluation $(i_* g)(a)$ does not converge in $Q$ at general open points $a \in \mathbb{D}_Q^j$.

---

## 3. Minimal Interface Axioms Required to Complete the Proof

To isolate precisely what is mathematically missing from the packet, state the following interface axioms **(A1)–(A5)**:

- **(A1) Completeness and extension composition.**
  $P$, $E.Q$, and $Q$ are complete nonarchimedean valued fields (each equipped with a nonarchimedean absolute value $|\cdot|$ satisfying $|0|=0$, $|xy|=|x||y|$, $|x+y| \le \max(|x|,|y|)$). Either $E.Q = P$ (set $e := \mathrm{id}_P$) or the induction state supplies an isometric field embedding $e : P \to E.Q$ such that for every later big isometric extension $i : E.Q \to Q$, the composite $\iota := i \circ e : P \to Q$ is a big isometric extension of $P$ (in particular, an isometric field embedding).

- **(A2) Bounded power series and open unit polydisc.**
  Let $j \in \mathbb{N}$ be the base dimension of $S$. For any complete nonarchimedean valued field $K$, define:
  - the open unit polydisc $\mathbb{D}_K^j := \{x = (x_1,\dots,x_j) \in K^j : \|x\|_\infty < 1\}$, where $\|x\|_\infty := \max_{1 \le r \le j} |x_r|$ (with $\max \emptyset := 0$ when $j=0$);
  - the ring of bounded power series
    $$\mathcal{B}_j(K) := \left\{ g(X) = \sum_{\alpha \in \mathbb{N}^j} c_\alpha X^\alpha \in K[[X_1,\dots,X_j]] : \|g\|_\infty := \sup_{\alpha \in \mathbb{N}^j} |c_\alpha| < \infty \right\}.$$
  For an isometric embedding $\iota : P \to Q$, coefficientwise base change $\iota_* : \mathcal{B}_j(P) \to \mathcal{B}_j(Q)$ acts by $\iota_*(\sum_\alpha c_\alpha X^\alpha) := \sum_\alpha \iota(c_\alpha) X^\alpha$.

- **(A3) Realization of $\operatorname{DeckTransformProperties}(S)$.**
  Every original deck transformation $\delta$ of $S$ is defined over $P$ as a $j$-tuple $\delta = (\delta_1,\dots,\delta_j) \in \mathcal{B}_j(P)^j$ whose displacement is strictly less than $1$, specifically satisfying
  $$\|\delta_r(X) - X_r\|_\infty < 1 \qquad (1 \le r \le j)$$
  (in fact, the proof below only uses $\|\delta_r\|_\infty \le 1$ and $|\delta_r(0)| < 1$ for all $1 \le r \le j$).
  For any big isometric extension $\iota : P \to Q$, the coefficientwise image $\iota_* \delta = (\iota_* \delta_1,\dots,\iota_* \delta_j) \in \mathcal{B}_j(Q)^j$ acts on $\mathbb{D}_Q^j$ by coordinatewise evaluation $z \mapsto ((\iota_* \delta_1)(z),\dots,(\iota_* \delta_j)(z))$. By Properties 1, 4, and 7 of $\operatorname{DeckTransformProperties}(S)$ (from `thm:c3-action-deck`), for the coefficientwise base change $\iota_* S$:
  - the deck transformations of $\iota_* S$ are precisely the coefficientwise images $\iota_* \delta$ of original deck transformations $\delta$ of $S$ over $P$;
  - the blocks of $\iota_* S$ on $\mathbb{D}_Q^j$ are precisely the orbits of these deck transformations on $\mathbb{D}_Q^j$;
  - each ordered pair in the same block determines a unique deck transformation carrying the first point to the second.

- **(A4) Fibre-to-block compatibility (to be supplied by $\operatorname{TowerProperties}(p)$ and $\kappa = \mathrm{inv}$).**
  There is a map $\tau : \mathbb{D}_Q^j \to \mathbb{D}_Q^j$ (in the direct coordinate setting, $\tau = \mathrm{id}_{\mathbb{D}_Q^j}$) such that whenever open points $a, a' \in \mathbb{D}_Q^j$ satisfy $(i_* Y.w)(a) = (i_* Y.w)(a')$, the points $\tau(a)$ and $\tau(a')$ lie in the same block of $\iota_* S$.

- **(A5) Taylor-point evaluation compatibility (to be supplied by $\operatorname{TowerProperties}(p)$ and $\kappa = \mathrm{inv}$).**
  With the same map $\tau : \mathbb{D}_Q^j \to \mathbb{D}_Q^j$ as in (A4), there is a map $\Psi$ (in the direct setting, $\tau = \mathrm{id}_{\mathbb{D}_Q^j}$ and $\Psi = \mathrm{id}_Q$) such that for every bounded $h \in \mathcal{B}_j(P)$, every $u \in L.O$ satisfying $u = \operatorname{baseToAll}(h)$ (independent of the subtype witness witnessing $u \in L.O$), and every open point $x \in \mathbb{D}_Q^j$,
  $$Y.\operatorname{taylorPoint}(i, x, u) = \Psi\big((\iota_* h)(\tau(x))\big).$$

---

## 4. Complete Conditional Proof Under (A1)–(A5) and $\operatorname{DeckTransformProperties}(S)$

We first prove three self-contained lemmas in nonarchimedean analysis and then deduce `thm:same-fibre-deck-full`.

### Lemma 1 (Unconditional Convergence, Nonarchimedean Fubini, and Isometric Preservation)

Let $K$ be a complete nonarchimedean valued field, and let $I, J$ be index sets.

1. A family $(u_\lambda)_{\lambda \in I}$ in $K$ is unconditionally summable (i.e., the net of finite partial sums $s_F := \sum_{\lambda \in F} u_\lambda$, directed by inclusion on finite subsets $F \subset I$, converges in $K$) if and only if for every $\varepsilon > 0$ the set $\{\lambda \in I : |u_\lambda| \ge \varepsilon\}$ is finite. When this holds, the sum $s := \sum_{\lambda \in I} u_\lambda$ satisfies
   $$\left|\sum_{\lambda \in I} u_\lambda\right| \le \sup_{\lambda \in I} |u_\lambda|,$$
   and for every $c \in K$, $\sum_{\lambda \in I} c u_\lambda$ converges unconditionally to $c \sum_{\lambda \in I} u_\lambda$.
2. *(Nonarchimedean Fubini)* Suppose $(w_{\alpha,\gamma})_{(\alpha,\gamma) \in I \times J}$ in $K$ satisfies that $\{(\alpha,\gamma) \in I \times J : |w_{\alpha,\gamma}| \ge \varepsilon\}$ is finite for every $\varepsilon > 0$. Then the double sum $S := \sum_{(\alpha,\gamma) \in I \times J} w_{\alpha,\gamma}$, the inner sums $R_\alpha := \sum_{\gamma \in J} w_{\alpha,\gamma}$ (for each $\alpha \in I$) and $C_\gamma := \sum_{\alpha \in I} w_{\alpha,\gamma}$ (for each $\gamma \in J$), and both iterated sums $\sum_{\alpha \in I} R_\alpha$ and $\sum_{\gamma \in J} C_\gamma$ all converge unconditionally and satisfy
   $$\sum_{\alpha \in I} \left(\sum_{\gamma \in J} w_{\alpha,\gamma}\right) = S = \sum_{\gamma \in J} \left(\sum_{\alpha \in I} w_{\alpha,\gamma}\right).$$
3. *(Isometric preservation)* If $\iota : P \to Q$ is an isometric homomorphism between complete nonarchimedean valued fields and $(u_\lambda)_{\lambda \in I}$ is unconditionally summable in $P$, then $(\iota(u_\lambda))_{\lambda \in I}$ is unconditionally summable in $Q$ and
   $$\iota\!\left(\sum_{\lambda \in I} u_\lambda\right) = \sum_{\lambda \in I} \iota(u_\lambda).$$

**Proof.**

*(1)* ($\Rightarrow$) Suppose $s_F \to s$. Given $\varepsilon > 0$, choose a finite $F_0 \subset I$ such that $|s_F - s| < \varepsilon$ for all finite $F \supseteq F_0$. For any $\lambda \notin F_0$, taking $F = F_0 \cup \{\lambda\}$ gives
$$|u_\lambda| = |s_{F_0 \cup \{\lambda\}} - s_{F_0}| \le \max(|s_{F_0 \cup \{\lambda\}} - s|,\, |s_{F_0} - s|) < \varepsilon.$$
Hence $\{\lambda \in I : |u_\lambda| \ge \varepsilon\} \subseteq F_0$ is finite.

($\Leftarrow$) Suppose $F_\varepsilon := \{\lambda \in I : |u_\lambda| \ge \varepsilon\}$ is finite for every $\varepsilon > 0$. For any finite $F_1, F_2 \supseteq F_\varepsilon$, every $\lambda \in F_1 \triangle F_2$ lies outside $F_\varepsilon$ and thus satisfies $|u_\lambda| < \varepsilon$. By the ultrametric inequality,
$$|s_{F_1} - s_{F_2}| = \left|\sum_{\lambda \in F_1 \setminus F_2} u_\lambda - \sum_{\lambda \in F_2 \setminus F_1} u_\lambda\right| \le \max_{\lambda \in F_1 \triangle F_2} |u_\lambda| < \varepsilon$$
(with $\max \emptyset = 0 < \varepsilon$). Hence $(s_F)$ is a Cauchy net in the complete metric space $K$, so it converges to a unique limit $s \in K$. For every finite $F \subset I$, $|s_F| \le \max_{\lambda \in F} |u_\lambda| \le \sup_{\lambda \in I} |u_\lambda|$; by continuity of $|\cdot|$, $|s| \le \sup_{\lambda \in I} |u_\lambda|$. Multiplication by a fixed $c \in K$ is continuous and satisfies $|c u_\lambda| = |c||u_\lambda|$, so $\sum_\lambda c u_\lambda$ converges unconditionally to $c s$.

*(2)* Existence of $S$ follows from (1). Fix $\varepsilon > 0$ and let $E := \{(\alpha,\gamma) \in I \times J : |w_{\alpha,\gamma}| \ge \varepsilon/2\}$, which is finite by hypothesis. Let $A \subset I$ and $B \subset J$ be the finite images of $E$ under the two coordinate projections.
- For each fixed $\alpha \in I$, $\{\gamma \in J : |w_{\alpha,\gamma}| \ge \varepsilon/2\} \subseteq B$ is finite. Since $\varepsilon > 0$ is arbitrary, $R_\alpha = \sum_{\gamma \in J} w_{\alpha,\gamma}$ exists by (1).
- For every $\alpha \notin A$ and every $\gamma \in J$, $(\alpha,\gamma) \notin E$, so $|w_{\alpha,\gamma}| < \varepsilon/2$; by (1), $|R_\alpha| \le \sup_{\gamma \in J} |w_{\alpha,\gamma}| \le \varepsilon/2 < \varepsilon$. Thus $\{\alpha \in I : |R_\alpha| \ge \varepsilon\} \subseteq A$ is finite for every $\varepsilon > 0$, so $\sum_{\alpha \in I} R_\alpha$ converges unconditionally by (1).
- Now take any finite $F_1 \supseteq A$ and $F_2 \supseteq B$.
  - Every $(\alpha,\gamma) \notin F_1 \times F_2$ lies outside $E$ and satisfies $|w_{\alpha,\gamma}| < \varepsilon/2$; hence for any finite $H \supseteq F_1 \times F_2$, $|\sum_H w_{\alpha,\gamma} - \sum_{F_1 \times F_2} w_{\alpha,\gamma}| < \varepsilon/2$, and passing to the limit yields
    $$\left|S - \sum_{(\alpha,\gamma) \in F_1 \times F_2} w_{\alpha,\gamma}\right| \le \frac{\varepsilon}{2}.$$
  - For each $\alpha \in F_1$ and every $\gamma \notin F_2$, we have $\gamma \notin B$, so $(\alpha,\gamma) \notin E$ and $|w_{\alpha,\gamma}| < \varepsilon/2$; hence $|R_\alpha - \sum_{\gamma \in F_2} w_{\alpha,\gamma}| \le \varepsilon/2$. By the ultrametric inequality,
    $$\left|\sum_{\alpha \in F_1} R_\alpha - \sum_{(\alpha,\gamma) \in F_1 \times F_2} w_{\alpha,\gamma}\right| = \left|\sum_{\alpha \in F_1} \left(R_\alpha - \sum_{\gamma \in F_2} w_{\alpha,\gamma}\right)\right| \le \max_{\alpha \in F_1} \left|R_\alpha - \sum_{\gamma \in F_2} w_{\alpha,\gamma}\right| \le \frac{\varepsilon}{2}.$$
  - For every $\alpha \notin F_1$, $\alpha \notin A$, so $|R_\alpha| \le \varepsilon/2$; hence
    $$\left|\sum_{\alpha \in I} R_\alpha - \sum_{\alpha \in F_1} R_\alpha\right| \le \frac{\varepsilon}{2}.$$
  Combining these three bounds by the ultrametric inequality gives $|\sum_{\alpha \in I} R_\alpha - S| \le \varepsilon/2 < \varepsilon$. Since $\varepsilon > 0$ was arbitrary, $\sum_{\alpha \in I} R_\alpha = S$. By symmetry of $I$ and $J$, $\sum_{\gamma \in J} C_\gamma = S$.

*(3)* Since $|\iota(u_\lambda)| = |u_\lambda|$, the family $(\iota(u_\lambda))$ satisfies the criterion of (1) in $Q$. For any $\varepsilon > 0$, let $F_\varepsilon := \{\lambda \in I : |u_\lambda| \ge \varepsilon\}$. Then for $F = F_\varepsilon$, since $\iota$ is an isometric ring homomorphism,
$$\left|\iota\!\left(\sum_{\lambda \in I} u_\lambda\right) - \sum_{\lambda \in F} \iota(u_\lambda)\right| = \left|\iota\!\left(\sum_{\lambda \in I} u_\lambda - \sum_{\lambda \in F} u_\lambda\right)\right| = \left|\sum_{\lambda \in I} u_\lambda - \sum_{\lambda \in F} u_\lambda\right| \le \varepsilon,$$
and likewise $|\sum_{\lambda \in I} \iota(u_\lambda) - \sum_{\lambda \in F} \iota(u_\lambda)| \le \varepsilon$. By the ultrametric inequality, $|\iota(\sum_\lambda u_\lambda) - \sum_\lambda \iota(u_\lambda)| \le \varepsilon$ for every $\varepsilon > 0$, whence equality holds. $\square$

---

### Lemma 2 (Algebra Structure of $\mathcal{B}_j(K)$ and Evaluation Homomorphism on $\mathbb{D}_K^j$)

Let $K$ be a complete nonarchimedean valued field and $j \in \mathbb{N}$.

1. $\mathcal{B}_j(K)$ is a unital subring of $K[[X_1,\dots,X_j]]$, and $\|FG\|_\infty \le \|F\|_\infty \|G\|_\infty$ for all $F, G \in \mathcal{B}_j(K)$.
2. For every open point $z \in \mathbb{D}_K^j$ and every $F = \sum_{\alpha \in \mathbb{N}^j} c_\alpha X^\alpha \in \mathcal{B}_j(K)$, the series $F(z) := \sum_{\alpha \in \mathbb{N}^j} c_\alpha z^\alpha$ converges unconditionally in $K$ with $|F(z)| \le \|F\|_\infty$. Moreover, $\mathrm{ev}_z : \mathcal{B}_j(K) \to K$, $F \mapsto F(z)$, is a unital ring homomorphism.
3. For every isometric embedding $\iota : P \to Q$ between complete nonarchimedean valued fields, $\iota_* : \mathcal{B}_j(P) \to \mathcal{B}_j(Q)$ is an isometric injective unital ring homomorphism.

**Proof.**

*(1)* Clearly $1 \in \mathcal{B}_j(K)$ and $\mathcal{B}_j(K)$ is closed under addition/negation by the ultrametric inequality. For $F = \sum_\mu a_\mu X^\mu$ and $G = \sum_\nu b_\nu X^\nu$ in $\mathcal{B}_j(K)$, the $\gamma$-th coefficient of the Cauchy product $FG$ is the finite sum $\sum_{\mu + \nu = \gamma} a_\mu b_\nu$, whose norm satisfies
$$\left|\sum_{\mu + \nu = \gamma} a_\mu b_\nu\right| \le \max_{\mu + \nu = \gamma} |a_\mu||b_\nu| \le \|F\|_\infty \|G\|_\infty.$$
Taking the supremum over $\gamma \in \mathbb{N}^j$ gives $\|FG\|_\infty \le \|F\|_\infty \|G\|_\infty < \infty$, so $FG \in \mathcal{B}_j(K)$.

*(2)* Let $r := \|z\|_\infty < 1$. For any $\alpha \in \mathbb{N}^j$, write $|\alpha| := \alpha_1 + \dots + \alpha_j$. Using the convention $0^0 = 1$, we have $|z^\alpha| = \prod_{k=1}^j |z_k|^{\alpha_k} \le r^{|\alpha|}$, so $|c_\alpha z^\alpha| \le \|F\|_\infty r^{|\alpha|}$. For any $\varepsilon > 0$, since $0 \le r < 1$, there exists $N \in \mathbb{N}$ such that $\|F\|_\infty r^N < \varepsilon$; then $|c_\alpha z^\alpha| < \varepsilon$ whenever $|\alpha| \ge N$. Since $\{\alpha \in \mathbb{N}^j : |\alpha| < N\}$ is finite, Lemma 1(1) gives unconditional convergence of $F(z) = \sum_\alpha c_\alpha z^\alpha$ with $|F(z)| \le \sup_\alpha |c_\alpha z^\alpha| \le \|F\|_\infty$.

Clearly $1(z) = 1$ and $(F+G)(z) = F(z) + G(z)$. For multiplicativity, let $F = \sum_\mu a_\mu X^\mu$ and $G = \sum_\nu b_\nu X^\nu$ in $\mathcal{B}_j(K)$, and define on $\mathbb{N}^j \times \mathbb{N}^j$
$$v_{\gamma,\mu} := \begin{cases} a_\mu b_{\gamma - \mu} z^\gamma & \text{if } \mu \le \gamma \text{ coordinatewise}, \\ 0 & \text{otherwise.} \end{cases}$$
Whenever $\mu \le \gamma$, we have $|\mu| \le |\gamma|$, so $|\gamma| \ge (|\gamma| + |\mu|)/2$ and
$$|v_{\gamma,\mu}| \le \|F\|_\infty \|G\|_\infty r^{|\gamma|}.$$
For any $\varepsilon > 0$, pick $N \in \mathbb{N}$ with $\|F\|_\infty \|G\|_\infty r^N < \varepsilon$; then $|v_{\gamma,\mu}| \ge \varepsilon$ forces $\mu \le \gamma$ and $|\gamma| < N$, hence $|\gamma| + |\mu| < 2N$, which holds for only finitely many pairs $(\gamma,\mu) \in \mathbb{N}^j \times \mathbb{N}^j$. By Lemma 1(2):
- Summing over $\mu$ first (a finite sum over $\mu \le \gamma$) and then over $\gamma$ yields
  $$\sum_{\gamma \in \mathbb{N}^j} \left(\sum_{\mu \le \gamma} a_\mu b_{\gamma - \mu}\right) z^\gamma = (FG)(z).$$
- Summing over $\gamma$ first (for fixed $\mu$, reindexing the nonzero terms via $\gamma = \mu + \nu$, $\nu \in \mathbb{N}^j$) and then over $\mu$ yields
  $$\sum_{\mu \in \mathbb{N}^j} \left(\sum_{\nu \in \mathbb{N}^j} a_\mu b_\nu z^{\mu + \nu}\right) = \sum_{\mu \in \mathbb{N}^j} a_\mu z^\mu \left(\sum_{\nu \in \mathbb{N}^j} b_\nu z^\nu\right) = F(z)\,G(z).$$
Therefore $(FG)(z) = F(z)G(z)$.

*(3)* Since $\iota : P \to Q$ is an isometric field embedding, it is an injective unital ring homomorphism preserving norms of all coefficients. Coefficientwise application preserves $1$, addition, and the finite Cauchy-product sums $\iota(\sum_{\mu+\nu=\gamma} a_\mu b_\nu) = \sum_{\mu+\nu=\gamma} \iota(a_\mu)\iota(b_\nu)$, and $\|\iota_* F\|_\infty = \sup_\alpha |\iota(c_\alpha)| = \sup_\alpha |c_\alpha| = \|F\|_\infty$. Injectivity on coefficients implies injectivity of $\iota_*$. $\square$

---

### Lemma 3 (Composition in $\mathcal{B}_j(P)$ and Base-Change Evaluation Identity)

Let $\iota : P \to Q$ be an isometric field embedding between complete nonarchimedean valued fields, and let $j \in \mathbb{N}$. Let $g(Y) = \sum_{\alpha \in \mathbb{N}^j} c_\alpha Y^\alpha \in \mathcal{B}_j(P)$ with $M := \|g\|_\infty < \infty$, and let $\delta = (\delta_1,\dots,\delta_j) \in \mathcal{B}_j(P)^j$ satisfy
$$\|\delta_k\|_\infty \le 1 \quad\text{and}\quad |\delta_k(0)| \le \rho < 1 \qquad (1 \le k \le j).$$
*(In particular, this holds whenever $\|\delta_k(X) - X_k\|_\infty < 1$ for all $1 \le k \le j$, taking $\rho := \max_{1 \le k \le j} \|\delta_k(X) - X_k\|_\infty < 1$, or $\rho := 0$ when $j = 0$.)*

Then:
1. For every $\alpha, \gamma \in \mathbb{N}^j$, the coefficient $[X^\gamma](\delta(X)^\alpha) \in P$ of $X^\gamma$ in $\delta(X)^\alpha := \prod_{k=1}^j \delta_k(X)^{\alpha_k} \in \mathcal{B}_j(P)$ satisfies
   $$\big|[X^\gamma](\delta(X)^\alpha)\big| \le \rho^{\max(0,\, |\alpha| - |\gamma|)}.$$
2. For each $\gamma \in \mathbb{N}^j$, the sum $\tilde{c}_\gamma := \sum_{\alpha \in \mathbb{N}^j} c_\alpha [X^\gamma](\delta(X)^\alpha)$ converges unconditionally in $P$, and the composed series $(g \circ \delta)(X) := \sum_{\gamma \in \mathbb{N}^j} \tilde{c}_\gamma X^\gamma$ belongs to $\mathcal{B}_j(P)$ with $\|g \circ \delta\|_\infty \le \|g\|_\infty$.
3. For every open point $z \in \mathbb{D}_Q^j$, the image $z' := (\iota_* \delta)(z) = ((\iota_* \delta_1)(z),\dots,(\iota_* \delta_j)(z))$ lies in $\mathbb{D}_Q^j$, and
   $$(\iota_*(g \circ \delta))(z) = (\iota_* g)\big((\iota_* \delta)(z)\big).$$

**Proof.**

*(1)* For each $1 \le k \le j$, write $\delta_k(X) = d_{k,0} + u_k(X)$, where $d_{k,0} := \delta_k(0) \in P$ satisfies $|d_{k,0}| \le \rho < 1$, and $u_k(X) := \delta_k(X) - d_{k,0} \in \mathcal{B}_j(P)$ satisfies $u_k(0) = 0$ and $\|u_k\|_\infty \le \|\delta_k\|_\infty \le 1$.
For any $\alpha \in \mathbb{N}^j$, expanding $\delta(X)^\alpha = \prod_{k=1}^j (d_{k,0} + u_k(X))^{\alpha_k}$ via the binomial theorem in the commutative ring $\mathcal{B}_j(P)$ gives
$$\delta(X)^\alpha = \sum_{0 \le \beta \le \alpha} \binom{\alpha}{\beta} d_0^{\alpha - \beta} u(X)^\beta,$$
where $\beta \le \alpha$ means $\beta_k \le \alpha_k$ for all $k$, $\binom{\alpha}{\beta} := \prod_{k=1}^j \binom{\alpha_k}{\beta_k} \in \mathbb{Z}$, $d_0^{\alpha - \beta} := \prod_{k=1}^j d_{k,0}^{\alpha_k - \beta_k}$ (with $0^0 = 1$), and $u(X)^\beta := \prod_{k=1}^j u_k(X)^{\beta_k}$.

Fix $\gamma \in \mathbb{N}^j$.
- Since every monomial $X^\nu$ with nonzero coefficient in $u_k(X)$ has $|\nu| \ge 1$, induction on $|\beta|$ shows that every monomial $X^\nu$ with nonzero coefficient in $u(X)^\beta$ has $|\nu| \ge |\beta|$. Hence $[X^\gamma](u(X)^\beta) = 0$ whenever $|\beta| > |\gamma|$.
- By Lemma 2(1) and induction on $|\beta|$, $\|u(X)^\beta\|_\infty \le \prod_{k=1}^j \|u_k\|_\infty^{\beta_k} \le 1$, so $|[X^\gamma](u(X)^\beta)| \le 1$.
- Since $\binom{\alpha}{\beta} \in \mathbb{Z}$ and $|\cdot|$ is nonarchimedean, $|\binom{\alpha}{\beta} \cdot 1_P| \le 1$.
- For every $\beta$ with $0 \le \beta \le \alpha$ and $|\beta| \le |\gamma|$, we have $|\alpha - \beta| = |\alpha| - |\beta| \ge \max(0, |\alpha| - |\gamma|)$. Because $0 \le \rho < 1$, $|d_0^{\alpha - \beta}| \le \rho^{|\alpha| - |\beta|} \le \rho^{\max(0, |\alpha| - |\gamma|)}$ (including $\rho = 0$, since if $\rho = 0$ then $d_0^{\alpha - \beta} = 0$ whenever $|\alpha| - |\beta| > 0$, while $0^0 = 1$ when $|\alpha| - |\beta| = 0$).

Since $\beta = 0$ always lies in $\{0 \le \beta \le \alpha : |\beta| \le |\gamma|\}$, applying the ultrametric inequality to the remaining finite sum gives
$$\big|[X^\gamma](\delta(X)^\alpha)\big| \le \max_{\substack{0 \le \beta \le \alpha \\ |\beta| \le |\gamma|}} \left|\binom{\alpha}{\beta}\right| \cdot |d_0^{\alpha - \beta}| \cdot \big|[X^\gamma](u(X)^\beta)\big| \le \rho^{\max(0,\, |\alpha| - |\gamma|)}.$$

*(2)* Fix $\gamma \in \mathbb{N}^j$. By (1), for every $\alpha \in \mathbb{N}^j$,
$$\big|c_\alpha [X^\gamma](\delta(X)^\alpha)\big| \le M \cdot \rho^{\max(0,\, |\alpha| - |\gamma|)}.$$
Given $\varepsilon > 0$, choose $N \in \mathbb{N}$ such that $M \rho^N < \varepsilon$ (using $0 \le \rho < 1$). Then $|c_\alpha [X^\gamma](\delta(X)^\alpha)| < \varepsilon$ for all $\alpha$ with $|\alpha| \ge |\gamma| + N$, leaving only finitely many $\alpha \in \mathbb{N}^j$. By Lemma 1(1) and completeness of $P$, $\tilde{c}_\gamma = \sum_{\alpha \in \mathbb{N}^j} c_\alpha [X^\gamma](\delta(X)^\alpha)$ converges unconditionally in $P$ and satisfies
$$|\tilde{c}_\gamma| \le \sup_{\alpha \in \mathbb{N}^j} \big|c_\alpha [X^\gamma](\delta(X)^\alpha)\big| \le M = \|g\|_\infty.$$
Taking the supremum over $\gamma \in \mathbb{N}^j$ yields $g \circ \delta \in \mathcal{B}_j(P)$ with $\|g \circ \delta\|_\infty \le \|g\|_\infty$.

*(3)* Let $z \in \mathbb{D}_Q^j$ with $r := \|z\|_\infty < 1$, and set $s := \max(\rho, r) < 1$.
First, for each $1 \le k \le j$, writing $\delta_k(X) = d_{k,0} + \sum_{|\beta| \ge 1} d_{k,\beta} X^\beta$, we have $|\iota(d_{k,0})| = |d_{k,0}| \le \rho \le s$, and for $|\beta| \ge 1$, $|\iota(d_{k,\beta}) z^\beta| = |d_{k,\beta}||z^\beta| \le 1 \cdot r^{|\beta|} \le r \le s$. By Lemma 1(1), $|z'_k| = |(\iota_* \delta_k)(z)| \le s < 1$ for every $k$, so $z' = (\iota_* \delta)(z) \in \mathbb{D}_Q^j$ with $\|z'\|_\infty \le s < 1$.

Next, define on $\mathbb{N}^j \times \mathbb{N}^j$
$$w_{\alpha,\gamma} := \iota(c_\alpha) \cdot \iota\!\big([X^\gamma](\delta(X)^\alpha)\big) \cdot z^\gamma \in Q.$$
Because $\iota$ is isometric, (1) gives
$$|w_{\alpha,\gamma}| = |c_\alpha| \cdot \big|[X^\gamma](\delta(X)^\alpha)\big| \cdot |z^\gamma| \le M \cdot \rho^{\max(0,\, |\alpha| - |\gamma|)} \cdot r^{|\gamma|} \le M \cdot s^{\max(0,\, |\alpha| - |\gamma|) + |\gamma|} = M \cdot s^{\max(|\alpha|,\, |\gamma|)}$$
(this also holds when $s = 0$, where $\rho = r = 0$ and the only potentially nonzero term is $\alpha = \gamma = 0$). Since $\max(|\alpha|, |\gamma|) \ge (|\alpha| + |\gamma|)/2$ and $0 \le s < 1$, for every $\varepsilon > 0$ choosing $N \in \mathbb{N}$ with $M s^N < \varepsilon$ ensures $|w_{\alpha,\gamma}| < \varepsilon$ whenever $|\alpha| + |\gamma| \ge 2N$. Thus $\{(\alpha,\gamma) : |w_{\alpha,\gamma}| \ge \varepsilon\}$ is finite for every $\varepsilon > 0$.

Applying Lemma 1(2) (nonarchimedean Fubini) to $(w_{\alpha,\gamma})$:
- **Summing over $\alpha$ first:** For each fixed $\gamma \in \mathbb{N}^j$, using Lemma 1(1) (scalar factor $z^\gamma$) and Lemma 1(3) (continuity of $\iota$),
  $$\sum_{\alpha \in \mathbb{N}^j} w_{\alpha,\gamma} = \left(\sum_{\alpha \in \mathbb{N}^j} \iota\!\big(c_\alpha [X^\gamma](\delta(X)^\alpha)\big)\right) z^\gamma = \iota\!\left(\sum_{\alpha \in \mathbb{N}^j} c_\alpha [X^\gamma](\delta(X)^\alpha)\right) z^\gamma = \iota(\tilde{c}_\gamma)\, z^\gamma.$$
  Summing over $\gamma \in \mathbb{N}^j$ produces $(\iota_*(g \circ \delta))(z)$.
- **Summing over $\gamma$ first:** For each fixed $\alpha \in \mathbb{N}^j$,
  $$\sum_{\gamma \in \mathbb{N}^j} w_{\alpha,\gamma} = \iota(c_\alpha) \sum_{\gamma \in \mathbb{N}^j} \iota\!\big([X^\gamma](\delta(X)^\alpha)\big) z^\gamma = \iota(c_\alpha) \cdot \big(\mathrm{ev}_z \circ \iota_*\big)\!\big(\delta(X)^\alpha\big).$$
  By Lemma 2(2)–(3), $\mathrm{ev}_z \circ \iota_* : \mathcal{B}_j(P) \to Q$ is a unital ring homomorphism, so
  $$\big(\mathrm{ev}_z \circ \iota_*\big)\!\big(\delta(X)^\alpha\big) = \prod_{k=1}^j \big((\iota_* \delta_k)(z)\big)^{\alpha_k} = \big((\iota_* \delta)(z)\big)^\alpha = (z')^\alpha.$$
  Summing over $\alpha \in \mathbb{N}^j$ produces $\sum_{\alpha \in \mathbb{N}^j} \iota(c_\alpha) (z')^\alpha = (\iota_* g)(z') = (\iota_* g)((\iota_* \delta)(z))$.

By Lemma 1(2), the two iterated sums are equal:
$$(\iota_*(g \circ \delta))(z) = (\iota_* g)\big((\iota_* \delta)(z)\big). \qquad \square$$

---

### Proof of `thm:same-fibre-deck-full` Under (A1)–(A5) and $\operatorname{DeckTransformProperties}(S)$

Let $L$ be an original field tower, $Y$ a Taylor record, $i : E.Q \to Q$ a later big isometric extension, and $a, a' \in \mathbb{D}_Q^j$ open points satisfying
$$(i_* Y.w)(a) = (i_* Y.w)(a').$$

1. **Passing to the base-changed tangent model:** By (A1), the composite $\iota := i \circ e : P \to Q$ (with $e = \mathrm{id}_P$ if $E.Q = P$) is a big isometric extension of the complete nonarchimedean field $P$ into the complete nonarchimedean field $Q$. By (A4), the fibre equality $(i_* Y.w)(a) = (i_* Y.w)(a')$ implies that $\tau(a)$ and $\tau(a')$ belong to the same block of the coefficientwise base change $\iota_* S$ on $\mathbb{D}_Q^j$.

2. **Existence (and uniqueness) of one original deck transformation $\delta$ over $P$:** By $\operatorname{DeckTransformProperties}(S)$ (specifically Property 7, as stated in `thm:c3-action-deck`, and its realization (A3)), the blocks of $\iota_* S$ on $\mathbb{D}_Q^j$ are precisely the orbits of its deck transformations on $\mathbb{D}_Q^j$, and its deck transformations are precisely the coefficientwise images $\iota_* \delta$ of the original deck transformations $\delta$ of $S$ defined over $P$. Since $\tau(a)$ and $\tau(a')$ lie in the same block of $\iota_* S$, there exists an original deck transformation $\delta$ of $S$, defined over $P$, such that
   $$(\iota_* \delta)(\tau(a)) = \tau(a').$$
   (In fact, by Property 1 of $\operatorname{DeckTransformProperties}(S)$, the base-changed deck transformation $\iota_* \delta$ carrying $\tau(a)$ to $\tau(a')$ is unique, and by Lemma 2(3), $\iota_* : \mathcal{B}_j(P)^j \to \mathcal{B}_j(Q)^j$ is injective, so $\delta$ is unique.) Crucially, $\delta$ depends only on $(S, i, a, a')$ and is completely independent of any test series $g \in \mathcal{B}_j(P)$ or any subtype witnesses $f, f' \in L.O$.

3. **Uniform verification for all bounded test series and subtype witnesses:** By Property 4 of $\operatorname{DeckTransformProperties}(S)$ and (A3), $\delta \in \mathcal{B}_j(P)^j$ has displacement strictly less than $1$, so $\|\delta_k(X) - X_k\|_\infty < 1$ (hence $\|\delta_k\|_\infty \le 1$ and $|\delta_k(0)| < 1$) for all $1 \le k \le j$. Now let $g \in \mathcal{B}_j(P)$ be any bounded power series, and let $f, f' \in L.O$ be any elements (with arbitrary subtype witnesses) satisfying
   $$f = \operatorname{baseToAll}(g), \qquad f' = \operatorname{baseToAll}(g \circ \delta).$$
   By Lemma 3(2), $g \circ \delta \in \mathcal{B}_j(P)$ is well-defined and bounded. Since $\tau(a) \in \mathbb{D}_Q^j$, Lemma 3(3) and step 2 yield
   $$(\iota_*(g \circ \delta))(\tau(a)) = (\iota_* g)\big((\iota_* \delta)(\tau(a))\big) = (\iota_* g)(\tau(a')).$$
   Finally, applying (A5) to $(a', g, f)$ and to $(a, g \circ \delta, f')$ gives
   $$Y.\operatorname{taylorPoint}(i, a', f) = \Psi\big((\iota_* g)(\tau(a'))\big) = \Psi\big((\iota_*(g \circ \delta))(\tau(a))\big) = Y.\operatorname{taylorPoint}(i, a, f').$$
   This establishes identity (1) uniformly for all bounded $g \in \mathcal{B}_j(P)$ and all $f, f' \in L.O$ (and all their subtype witnesses), using the single original deck transformation $\delta$ defined over $P$. $\square$

---

## 5. Scope Limitation

The conditional proof in Section 4 verifies the nonarchimedean analytic composition/evaluation identity and the descent of $\delta$ from $Q$ to $P$ via $\operatorname{DeckTransformProperties}(S)$. It does **not** verify how the omitted upstream theorem $\operatorname{TowerProperties}(p)$ and the hypothesis $\kappa = \mathrm{inv}$ on an induction state $(S, \kappa, w_0, \beta_0)$ establish **(A1)**, **(A4)**, and **(A5)** (nor whether the monograph's actual proof uses a different mechanism to deduce (1) from $\operatorname{TowerProperties}(p)$). Closing that gap requires including the definitions of $(S, \kappa, w_0, \beta_0)$, $\kappa = \mathrm{inv}$, $L.O$, $Y.w$, $Y.\operatorname{taylorPoint}$, $E.Q$, $\operatorname{baseToAll}$, and the statement of $\operatorname{TowerProperties}(p)$ in the dependency packet.

