# Blind Independent Derivation D_08: `thm:c2-pff-finite-pairs-perfect` (C6 71.3)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `bb10de47761e68c1f410fea141a072f4bbd1e37fbe1f93d506c25f7a9e1cb6fa`
- Blind derivation SHA-256: `52b6f9deecf206b77f532243ff98e90c38545786f2b666922b835dcfd54d7699`
- Verdict: `gap_or_obstruction_found`
- Dependencies used: Zorn's Lemma (used in independent proof of auxiliary Proposition PFF-SELF), Steinitz's theorem on extension of field isomorphisms to algebraic closures (used in auxiliary Proposition PFF-SELF), Artin-Whaples Weak Approximation Theorem (used in auxiliary Proposition PFF-SELF), Tychonoff's theorem for inverse limits of nonempty finite sets (used in auxiliary Proposition PFF-SELF), Packet Proposition PFF-SELF (self-contained preceding statement; proved independently below), Packet Theorem thm:c2-pff-finite-fibre-perfect (inspected for bridgeability; unusable without missing definitions and missing prior producers)

## Obstructions / Notes

Target theorem thm:c2-pff-finite-pairs-perfect cannot be derived strictly from the proof-free packet plus standard published mathematics due to two fatal packet-level obstructions:
(1) Complete omission of definitions for all project-specific records, symbols, and predicates appearing in the target theorem (descent-level record Y of quotient kind inv, Y.S_0, Y.S, Y.T, Y.T.toUltrametricSetting, unbound P, j, h_j, DeckTransformProperties, orthonormal flag frame F, FrobeniusFiniteFrameDatum, Δ.IsWound, SameBetaValues — including whether SameBetaValues constrains a to D_j(P) or ranges over all of P^j) as well as all custom predicates in the preceding theorem thm:c2-pff-finite-fibre-perfect (IsHomogeneousPolydisc, generic anchor A, IsFramed, DistBoundImprovesOfLinked, RelationCoeffsRigid, MovingBasisDisplacementLe, SeparatesPartners). Because none of these are standard published terminology, a trivial interpretation of the undefined predicates falsifies (4).
(2) Complete omission of 14 explicitly cited prior statements: the "other thirteen named producers" referenced in the final sentence of thm:c2-pff-finite-pairs-perfect (0 of 13 included; packet header notes "None outside chapter prefix") and Theorem~\ref{PFF-ISO} cited in Section 3.
The two well-defined auxiliary valuation-theoretic results in Section 3 (Proposition PFF-SELF and the Moving-Coordinate Isometry Corollary) are proved in full in independent_proof_md, but they cannot bridge to thm:c2-pff-finite-pairs-perfect without the missing definitions and 14 missing statements.

## Independent Proof

# Blind Independent Derivation Report for `D_08` (`thm:c2-pff-finite-pairs-perfect`)

## Verdict: `gap_or_obstruction_found` (Unprovable from Packet + Standard Published Mathematics)

The target theorem `thm:c2-pff-finite-pairs-perfect` (**Concrete finite pairs from a wound frame**) **cannot be proved** from the provided proof-free packet plus standard published mathematics. The packet has two fatal self-containment obstructions:

1. **All domain-specific objects, records, and predicates in the target theorem (and in the only preceding theorem `thm:c2-pff-finite-fibre-perfect`) are undefined in the packet and are not standard published mathematical notions.**
2. **The target theorem explicitly depends on thirteen omitted prior results ("the other thirteen named producers") and Section 3 additionally cites an omitted `Theorem~\ref{PFF-ISO}`**, none of whose statements appear in the packet.

Below we give:
1. A complete, itemized audit of every missing definition, unbound symbol, and missing prior statement obstructing a proof of `thm:c2-pff-finite-pairs-perfect` (including a trivial formal countermodel showing non-entailment).
2. Complete, rigorous, self-contained proofs of the only well-defined mathematical statements present in Section 3 of the packet: **Proposition `PFF-SELF`** and the **Moving-Coordinate Isometry Corollary**.
3. The minimal set of definitions and statements that would need to be included in the packet for a blind derivation of `thm:c2-pff-finite-pairs-perfect` to be well-posed.

---

## 1. Exact Obstruction Analysis

### 1.1 Undefined records, symbols, and predicates in `thm:c2-pff-finite-pairs-perfect`

The target statement asserts that for every prime $p$ and every perfect field $k$ of characteristic $p$, $\operatorname{FinitePairsOfWound}(k,p)$ holds: for every full source descent-level record $Y$ of quotient kind $\mathrm{inv}$ satisfying
$$\operatorname{DeckTransformProperties}(Y.S_0, h_j), \tag{3}$$
for every full orthonormal flag frame $F$ of $Y.T.\mathrm{toUltrametricSetting}$, every full datum $\Delta : \operatorname{FrobeniusFiniteFrameDatum}(F)$, and every $\Delta.\mathrm{IsWound}$ witness,
$$\{a \in P^j : \operatorname{SameBetaValues}(Y.S, h_j, 0, a)\} \quad \text{is finite.} \tag{4}$$

None of the following symbols or predicates are defined anywhere in the packet, nor do they have fixed definitions in standard published mathematics:

1. **Descent-level record $Y$ and quotient kind $\mathrm{inv}$**:
   - The fields, types, and axioms of a "full source descent-level record $Y$" are absent.
   - The meaning of "quotient kind $\mathrm{inv}$" is absent.
   - The four projections $Y.S_0$, $Y.S$, $Y.T$, and $Y.T.\mathrm{toUltrametricSetting}$ have no stated types, axioms, or relations to one another.
2. **Unbound symbols $P$, $j$, and $h_j$ in (3)–(4)**:
   - In Section 1, $P$ and $j$ are introduced only as components of a homogeneous Gauss polydisc $(G, \beta)$; the packet does not specify how $P$ and $j$ are extracted from $Y$ (or whether $P$ satisfies the hypotheses of `PFF-SELF`, namely algebraic closure, spherical completeness, and $|P| = \mathbb{R}_{\ge 0}$).
   - $h_j$ appears in (3) and (4) without an explicit quantifier or type signature (it is mentioned only in the closing remark "Here $Y, F, \Delta, h_j$, their valuations, algebra structures, specified subfields and embeddings retain all original record fields").
3. **$\operatorname{DeckTransformProperties}(Y.S_0, h_j)$**: completely undefined.
4. **Orthonormal flag frame $F$ of $Y.T.\mathrm{toUltrametricSetting}$**: completely undefined.
5. **$\Delta : \operatorname{FrobeniusFiniteFrameDatum}(F)$**: completely undefined.
6. **$\Delta.\mathrm{IsWound}$**: completely undefined (the geometric/valuation/Frobenius content of "wound" is never stated).
7. **$\operatorname{SameBetaValues}(Y.S, h_j, 0, a)$**: completely undefined. In particular, there is a concrete structural ambiguity comparing (1) and (4): in (1), $\mathcal{F}(\beta)$ is explicitly a subset of the open unit polydisc $D_j(P) = \{a \in P^j : |a_m| < 1\ \forall m\}$, whereas (4) quantifies over $a \in P^j$. Without the definition of $\operatorname{SameBetaValues}$, it is not even determined whether $\operatorname{SameBetaValues}(Y.S, h_j, 0, a)$ includes the condition $a \in D_j(P)$ or requires a separate reduction from $P^j$ to $D_j(P)$.

### 1.2 Undefined predicates in the only preceding theorem `thm:c2-pff-finite-fibre-perfect`

Even assuming one intends to deduce `thm:c2-pff-finite-pairs-perfect` by reducing (4) to the finiteness of $\mathcal{F}(\beta)$ in Theorem `thm:c2-pff-finite-fibre-perfect`, the hypotheses of `thm:c2-pff-finite-fibre-perfect` are themselves opaque in the packet:

- `IsHomogeneousPolydisc` on $(G,\beta)$: Section 1 names "the full large-valued-field conditions, the ordinary and generic conjugacy conditions, and the specified coefficient embedding" and defines $E = G.E$, $P$, $j$, $D_j(P)$, and $\mathcal{F}(\beta)$ in (1), but omits the definitions of the polydisc conditions and of the map $\beta$ itself.
- The "full generic anchor" $A$: undefined.
- The five non-arithmetic pointwise conditions in (2):
  - $\operatorname{IsFramed}(G, M)$,
  - $\operatorname{DistBoundImprovesOfLinked}(G, \beta, A, M, b)$,
  - $\operatorname{RelationCoeffsRigid}(G, \beta, A, M, b)$,
  - $\operatorname{MovingBasisDisplacementLe}(G, \beta, A, M, b)$,
  - $\operatorname{SeparatesPartners}(G, \beta, M, b, c)$.
  None of these five predicates are defined in the packet. Consequently, it is impossible to construct $(G, \beta, A, m_0, r, M, b, c)$ from $(Y, h_j, F, \Delta)$ or verify (2).

### 1.3 Omitted prior results explicitly required by the chapter

1. **Thirteen omitted named producers**: The final sentence of `thm:c2-pff-finite-pairs-perfect` states explicitly:
   > "The finite-fibre predicate and the other thirteen named producers are conclusions of prior proofs, not added hypotheses of this theorem."
   While the finite-fibre predicate is Theorem `thm:c2-pff-finite-fibre-perfect` ($\operatorname{IsFiniteFiberOfSeparated}(k,p)$), **zero of the thirteen other named producers** are named or stated in the packet (Section 1 of the packet notes `% (None outside chapter prefix)`).
2. **Omitted `Theorem~\ref{PFF-ISO}`**: Section 3 states:
   > "We need both alternatives in the extension of isometries. A small domain is covered by Theorem~\ref{PFF-ISO}."
   The statement of `Theorem~\ref{PFF-ISO}` (including its exact smallness/cardinality hypotheses on the domain and universality/saturation hypotheses on $P$) is absent from the packet.
3. **Omitted external source**: Section 1 refers all record fields and quantifiers to `\cite{bib:c2-pff_perfect_finite_pairs-source}`, which is not included in the packet.

### 1.4 Formal non-entailment (trivial countermodel)

Because every predicate in (3)–(4) is uninterpreted in the packet and absent from standard published literature, the target statement is not logically entailed by the packet plus standard mathematics. Explicitly, for any prime $p$, any perfect field $k$ of characteristic $p$, any infinite field $P$ (for instance, an algebraically closed spherically complete valued field extending trivially valued $k$ with $|P| = \mathbb{R}_{\ge 0}$), and $j = 1$, interpreting all record types as inhabited singletons (with $Y, h_j, F, \Delta$ arbitrary witnesses), interpreting $\operatorname{DeckTransformProperties}$, $\Delta.\mathrm{IsWound}$, and all predicates in (2) as identically false except for vacuously satisfying `thm:c2-pff-finite-fibre-perfect`, and interpreting $\operatorname{SameBetaValues}(Y.S, h_j, 0, a)$ as identically true for all $a \in P$ yields a model of everything stated in the packet in which
$$\{a \in P^1 : \operatorname{SameBetaValues}(Y.S, h_j, 0, a)\} = P$$
is infinite, falsifying (4).

---

## 2. Independent Proofs of the Well-Defined Auxiliary Results in Section 3

While `thm:c2-pff-finite-pairs-perfect` itself cannot be proved from the packet, Section 3 contains two self-contained nonarchimedean valuation-theoretic statements—**Proposition `PFF-SELF`** and the **Moving-Coordinate Isometry Corollary**—which *are* completely well-defined in standard published mathematics. We provide complete, rigorous proofs of both below (explicitly noting that these do not bridge to `thm:c2-pff-finite-pairs-perfect` without the missing definitions and missing producers listed in Section 1).

### Lemma 1 (Isometric extension to algebraic closures)

Let $(P, |\cdot|)$ be an algebraically closed field equipped with a real-valued nonarchimedean absolute value. Let $K_1, K_2 \subseteq P$ be subfields, and let $\tau : K_1 \xrightarrow{\sim} K_2$ be an isometric field isomorphism. Let $K_i^{\mathrm{alg}}$ denote the relative algebraic closure of $K_i$ in $P$ ($i = 1, 2$). Then there exists an isometric field isomorphism $\tilde{\tau} : K_1^{\mathrm{alg}} \xrightarrow{\sim} K_2^{\mathrm{alg}}$ extending $\tau$.

**Proof.**
Since $P$ is algebraically closed, $K_1^{\mathrm{alg}}$ and $K_2^{\mathrm{alg}}$ are algebraic closures of $K_1$ and $K_2$, respectively. By Steinitz's theorem, $\tau$ extends to a field isomorphism $\hat{\tau} : K_1^{\mathrm{alg}} \xrightarrow{\sim} K_2^{\mathrm{alg}}$. Define a second real-valued nonarchimedean absolute value $|\cdot|'$ on $K_1^{\mathrm{alg}}$ by $|a|' := |\hat{\tau}(a)|$. Since $\hat{\tau}|_{K_1} = \tau$ is isometric, $|\cdot|'$ agrees with $|\cdot|$ on $K_1$.

**Case 1: $|\cdot|$ is trivial on $K_1$.**
We show that any nonarchimedean absolute value $\|\cdot\|$ on $K_1^{\mathrm{alg}}$ that is trivial on $K_1$ is trivial on $K_1^{\mathrm{alg}}$. Let $a \in (K_1^{\mathrm{alg}})^\times$ have minimal polynomial $T^d + c_{d-1} T^{d-1} + \dots + c_0 \in K_1[T]$, so $\|c_i\| \le 1$ for all $0 \le i < d$. If $\|a\| > 1$, then $\|c_i a^i\| \le \|a\|^i < \|a\|^d$ for all $0 \le i < d$, whence by the strict ultrametric triangle inequality $\|a^d + \sum_{i=0}^{d-1} c_i a^i\| = \|a\|^d > 0$, contradicting $a^d + \sum_{i=0}^{d-1} c_i a^i = 0$. Thus $\|a\| \le 1$. Applying the same argument to $a^{-1}$ yields $\|a\|^{-1} \le 1$, so $\|a\| = 1$. Applying this to both $|\cdot|$ and $|\cdot|'$ gives $|a|' = 1 = |a|$ for all $a \in (K_1^{\mathrm{alg}})^\times$, so $\tilde{\tau} := \hat{\tau}$ is isometric.

**Case 2: $|\cdot|$ is nontrivial on $K_1$.**
Let $K_1^{\mathrm{sep}} \subseteq K_1^{\mathrm{alg}}$ be the separable closure of $K_1$ in $K_1^{\mathrm{alg}}$, and let $\mathcal{F}$ be the directed poset (under inclusion) of all finite Galois subextensions $F/K_1$ inside $K_1^{\mathrm{sep}}$. For each $F \in \mathcal{F}$, set $G_F := \operatorname{Gal}(F/K_1)$ and
$$S_F := \{\gamma \in G_F : |\gamma(a)|' = |a| \text{ for all } a \in F\}.$$

We first show that $S_F \neq \emptyset$ for every $F \in \mathcal{F}$. For each $\gamma \in G_F$, the map $|a|_\gamma := |\gamma(a)|'$ is a real-valued nonarchimedean absolute value on $F$ agreeing with $|\cdot|$ on $K_1$. Notice that if $|\cdot|_\gamma$ is equivalent to $|\cdot|$ on $F$, then $|\cdot|_\gamma = |\cdot|^t$ for some $t > 0$; choosing $c \in K_1^\times$ with $|c| \neq 1$, we have $|c|^t = |c|_\gamma = |c|$, so $t = 1$ and $|\cdot|_\gamma = |\cdot|$. Suppose toward a contradiction that $S_F = \emptyset$, so $|\cdot|$ is inequivalent to $|\cdot|_\gamma$ for every $\gamma \in G_F$. Choosing one representative from each equivalence class in $\{|\cdot|_\gamma : \gamma \in G_F\}$, these together with $|\cdot|$ form a finite set of pairwise inequivalent nontrivial absolute values on $F$. By the Artin–Whaples Weak Approximation Theorem, there exists $x \in F$ such that $|x| > 1$ and $|x|_\gamma < 1$ for every chosen representative, hence $|\gamma(x)|' < 1$ for all $\gamma \in G_F$ (as any equivalent absolute value is a positive power of its representative). Consider the polynomial
$$P(T) := \prod_{\gamma \in G_F} (T - \gamma(x)) = T^n + c_{n-1} T^{n-1} + \dots + c_0, \qquad n = |G_F|.$$
Since $G_F$ permutes the factors, $P(T)$ is $G_F$-invariant, so $c_0, \dots, c_{n-1} \in K_1$. Each $c_i$ ($0 \le i < n$) is $\pm$ the $(n-i)$-th elementary symmetric polynomial in $\{\gamma(x) : \gamma \in G_F\}$, a sum of products of $n - i \ge 1$ factors each of $|\cdot|'$-norm strictly less than $1$. By the nonarchimedean triangle inequality for $|\cdot|'$, we have $|c_i|' < 1$ for every $0 \le i < n$. Because $c_i \in K_1$, this gives $|c_i| = |c_i|' < 1$ for all $0 \le i < n$. Since $|x| > 1$, every term with $0 \le i < n$ satisfies $|c_i x^i| < |x|^i < |x|^n$. By the strict ultrametric triangle inequality, $|P(x)| = |x|^n > 0$, contradicting $P(x) = 0$ (from the factor $\gamma = \mathrm{id}$). Thus $S_F \neq \emptyset$.

For $F \subseteq F'$ in $\mathcal{F}$, restriction $\rho_{F',F} : G_{F'} \to G_F$ maps $S_{F'}$ into $S_F$. Thus $(S_F, \rho_{F',F})_{F \in \mathcal{F}}$ is an inverse system of nonempty finite sets. Endowing each $S_F$ with the discrete topology (compact Hausdorff), the product $\prod_{F \in \mathcal{F}} S_F$ is compact by Tychonoff's theorem, and $\varprojlim_{F \in \mathcal{F}} S_F$ is the intersection of the closed compatibility subsets $C_{F,F'} := \{(\gamma_H) : \rho_{F',F}(\gamma_{F'}) = \gamma_F\}$ ($F \subseteq F'$). Any finite collection $\{C_{F_r, F'_r}\}_{r=1}^m$ has nonempty intersection: let $E \in \mathcal{F}$ be the compositum of $F'_1, \dots, F'_m$ in $K_1^{\mathrm{sep}}$ (a finite Galois extension of $K_1$), choose $\gamma_E \in S_E$, set $\gamma_H := \gamma_E|_H$ for $H \subseteq E$, and choose $\gamma_H \in S_H$ arbitrarily for $H \not\subseteq E$. By compactness, $\varprojlim_{F \in \mathcal{F}} S_F \neq \emptyset$.

Pick $(\gamma_F)_{F \in \mathcal{F}} \in \varprojlim_{F \in \mathcal{F}} S_F$. Since $K_1^{\mathrm{sep}} = \bigcup_{F \in \mathcal{F}} F$, the compatible automorphisms $\gamma_F$ assemble to a field homomorphism $\gamma : K_1^{\mathrm{sep}} \to K_1^{\mathrm{sep}}$ fixing $K_1$. It is surjective because every $b \in K_1^{\mathrm{sep}}$ lies in some $F \in \mathcal{F}$ and $\gamma_F \in \operatorname{Gal}(F/K_1)$ is bijective on $F$. Hence $\gamma \in \operatorname{Gal}(K_1^{\mathrm{sep}}/K_1)$ and $|\gamma(a)|' = |a|$ for all $a \in K_1^{\mathrm{sep}}$.

Finally, extend $\gamma$ to $\bar{\gamma} \in \operatorname{Aut}(K_1^{\mathrm{alg}}/K_1)$:
- If $\operatorname{char}(K_1) = 0$, then $K_1^{\mathrm{sep}} = K_1^{\mathrm{alg}}$ and we set $\bar{\gamma} := \gamma$.
- If $\operatorname{char}(K_1) = p > 0$, every $a \in K_1^{\mathrm{alg}}$ satisfies $a^{p^n} \in K_1^{\mathrm{sep}}$ for some $n \ge 0$. Since $K_1^{\mathrm{alg}}$ is algebraically closed of characteristic $p$, $x \mapsto x^{p^n}$ is an automorphism of $K_1^{\mathrm{alg}}$, so there is a unique element $\bar{\gamma}(a) \in K_1^{\mathrm{alg}}$ satisfying $\bar{\gamma}(a)^{p^n} = \gamma(a^{p^n})$. This is independent of $n$ (for $m \ge n$, $(\bar{\gamma}(a)^{p^n})^{p^{m-n}} = \gamma(a^{p^n})^{p^{m-n}} = \gamma(a^{p^m})$), defines a field homomorphism (given $a, b \in K_1^{\mathrm{alg}}$, choose a common $n$ with $a^{p^n}, b^{p^n} \in K_1^{\mathrm{sep}}$ and apply $p^n$-th powers), and is bijective (its inverse is constructed identically from $\gamma^{-1}$). Moreover, for any $a \in K_1^{\mathrm{alg}}$ with $a^{p^n} \in K_1^{\mathrm{sep}}$,
  $$|\hat{\tau}(\bar{\gamma}(a))|^{p^n} = |\hat{\tau}(\bar{\gamma}(a)^{p^n})| = |\hat{\tau}(\gamma(a^{p^n}))| = |\gamma(a^{p^n})|' = |a^{p^n}| = |a|^{p^n},$$
  so $|\hat{\tau}(\bar{\gamma}(a))| = |a|$ by uniqueness of nonnegative $p^n$-th roots in $\mathbb{R}_{\ge 0}$.

Thus $\tilde{\tau} := \hat{\tau} \circ \bar{\gamma} : K_1^{\mathrm{alg}} \xrightarrow{\sim} K_2^{\mathrm{alg}}$ is an isometric field isomorphism extending $\tau$. $\square$

---

### Proof of Proposition `PFF-SELF` (Extension of an isometry onto its own domain)

**Statement (from packet Section 3).** Let $P$ be an algebraically closed, spherically complete nonarchimedean valued field such that every $r \in \mathbb{R}_{\ge 0}$ occurs as $|a|$ for some $a \in P$. Let $M \subseteq P$ be a subfield, and let $\sigma : M \to P$ be an isometric field embedding with $\sigma(M) = M$. Then there exists an isometric field automorphism $g : P \to P$ such that $g|_M = \sigma$.

**Proof.**
Let $\mathcal{O}_P := \{a \in P : |a| \le 1\}$, $\mathfrak{m}_P := \{a \in P : |a| < 1\}$, and $\overline{P} := \mathcal{O}_P / \mathfrak{m}_P$ be the residue field of $P$. For any subfield $K \subseteq P$, identify its residue field $\overline{K} = (\mathcal{O}_P \cap K)/(\mathfrak{m}_P \cap K)$ with a subfield of $\overline{P}$. We proceed in two stages.

#### Stage 1: Extending $\sigma$ to an isometric automorphism of an algebraically closed subfield $L \subseteq P$ with $|L^\times| = \mathbb{R}_{>0}$ and $\overline{L} = \overline{P}$.

Consider the poset $\mathcal{P}$ of pairs $(L, \tau)$ where $M \subseteq L \subseteq P$ is a subfield and $\tau : L \xrightarrow{\sim} L$ is an isometric field automorphism of $L$ with $\tau|_M = \sigma$, ordered by $(L_1, \tau_1) \le (L_2, \tau_2)$ iff $L_1 \subseteq L_2$ and $\tau_2|_{L_1} = \tau_1$.
- $\mathcal{P}$ is nonempty: $(M, \sigma) \in \mathcal{P}$, because $\sigma$ is a field embedding (hence injective) with $\sigma(M) = M$.
- Every nonempty chain $\{(L_i, \tau_i)\}_{i \in I}$ in $\mathcal{P}$ has an upper bound $(L_\cup, \tau_\cup)$ where $L_\cup := \bigcup_{i \in I} L_i$ and $\tau_\cup(x) := \tau_i(x)$ for $x \in L_i$: clearly $L_\cup$ is a subfield of $P$ containing $M$, $\tau_\cup$ is a well-defined isometric field embedding extending $\sigma$, and $\tau_\cup(L_\cup) = L_\cup$ because each $\tau_i$ maps $L_i$ onto $L_i$.

By Zorn's Lemma, $\mathcal{P}$ has a maximal element $(L, \tau)$. We verify three properties of $L$:

1. **$L$ is algebraically closed.**
   Applying Lemma 1 to $\tau : L \xrightarrow{\sim} L$ yields an isometric field automorphism $\tilde{\tau} : L^{\mathrm{alg}} \xrightarrow{\sim} L^{\mathrm{alg}}$ extending $\tau$, so $(L^{\mathrm{alg}}, \tilde{\tau}) \in \mathcal{P}$. By maximality, $L = L^{\mathrm{alg}}$.

2. **$|L^\times| = \mathbb{R}_{>0}$.**
   Suppose toward a contradiction that there exists $d \in \mathbb{R}_{>0} \setminus |L^\times|$. By hypothesis on $P$, choose $x \in P$ with $|x| = d$. Then $x \notin L$, so $x$ is transcendental over $L$ because $L$ is algebraically closed. For every $r \in L$, we have $|r| \neq d = |x|$ and $|\tau(r)| = |r| \neq d$, so by the strict ultrametric triangle inequality,
   $$|x - r| = \max(d, |r|) = \max(d, |\tau(r)|) = |x - \tau(r)|.$$
   Because $x$ is transcendental over $L$ and $\tau$ is an automorphism of $L$, there is a unique field automorphism $\tilde{\tau} : L(x) \xrightarrow{\sim} L(x)$ extending $\tau$ with $\tilde{\tau}(x) = x$. Every nonzero polynomial $f(T) \in L[T]$ splits over the algebraically closed field $L$ as $f(T) = c \prod_{i=1}^m (T - r_i)$ ($c \in L^\times$, $r_i \in L$), and applying $\tau$ to its coefficients gives $(\tau f)(T) = \tau(c) \prod_{i=1}^m (T - \tau(r_i))$. Hence
   $$|\tilde{\tau}(f(x))| = |(\tau f)(x)| = |\tau(c)| \prod_{i=1}^m |x - \tau(r_i)| = |c| \prod_{i=1}^m |x - r_i| = |f(x)|.$$
   Taking quotients of nonzero polynomials in $x$, $\tilde{\tau}$ is isometric on $L(x)$, so $(L(x), \tilde{\tau}) \in \mathcal{P}$ strictly extends $(L, \tau)$, contradicting maximality.

3. **$\overline{L} = \overline{P}$.**
   Suppose toward a contradiction that there exists $\alpha \in \overline{P} \setminus \overline{L}$, and choose $x \in \mathcal{O}_P$ with $\overline{x} = \alpha$. Since $\alpha \neq 0$, we have $|x| = 1$; since $\alpha \notin \overline{L}$, we have $x \notin L$, so $x$ is transcendental over $L$. For every $r \in L$:
   - if $|r| \neq 1$, then $|x - r| = \max(1, |r|)$;
   - if $|r| = 1$, then $\overline{r} \in \overline{L}$ whereas $\overline{x} = \alpha \notin \overline{L}$, so $\overline{x - r} = \overline{x} - \overline{r} \neq 0$, hence $|x - r| = 1 = \max(1, |r|)$.
   Since $\tau(r) \in L$ and $|\tau(r)| = |r|$, the same holds with $\tau(r)$ in place of $r$, giving $|x - \tau(r)| = \max(1, |r|) = |x - r|$ for all $r \in L$. By the same polynomial-factorization calculation as in (2), the unique field automorphism $\tilde{\tau} : L(x) \xrightarrow{\sim} L(x)$ extending $\tau$ with $\tilde{\tau}(x) = x$ is an isometry, contradicting maximality of $(L, \tau)$.

#### Stage 2: Extending $\tau$ across the immediate extension $P/L$ to an automorphism $g : P \xrightarrow{\sim} P$.

Consider the poset $\mathcal{Q}_L$ of triples $(K_1, K_2, \psi)$ where $L \subseteq K_1 \subseteq P$ and $L \subseteq K_2 \subseteq P$ are subfields and $\psi : K_1 \xrightarrow{\sim} K_2$ is an isometric field isomorphism with $\psi|_L = \tau$, ordered by $(K_1, K_2, \psi) \le (K'_1, K'_2, \psi')$ iff $K_1 \subseteq K'_1$, $K_2 \subseteq K'_2$, and $\psi'|_{K_1} = \psi$.
- $(L, L, \tau) \in \mathcal{Q}_L$, and every nonempty chain in $\mathcal{Q}_L$ has an upper bound given by taking componentwise unions.

By Zorn's Lemma, $\mathcal{Q}_L$ has a maximal element $(K_1, K_2, \psi)$.
- By Lemma 1, $\psi$ extends to an isometric field isomorphism $K_1^{\mathrm{alg}} \xrightarrow{\sim} K_2^{\mathrm{alg}}$, so by maximality $K_1$ and $K_2$ are algebraically closed.

We prove $K_1 = P$. Suppose toward a contradiction that there exists $x \in P \setminus K_1$. We first claim that for every $r \in K_1$, there exists $r' \in K_1$ with $|x - r'| < |x - r|$. Indeed, since $x \notin K_1$, $|x - r| > 0$; since $L \subseteq K_1$ and $|L^\times| = \mathbb{R}_{>0}$, there exists $c \in K_1^\times$ with $|c| = |x - r|$. Then $|(x - r)/c| = 1$. Since $L \subseteq K_1$ and $\overline{L} = \overline{P}$, there exists $u \in K_1 \cap \mathcal{O}_P$ with $\overline{u} = \overline{(x - r)/c}$, i.e., $|(x - r)/c - u| < 1$. Setting $r' := r + c u \in K_1$ gives
$$|x - r'| = |c| \cdot \left|\frac{x - r}{c} - u\right| < |c| = |x - r|.$$

Consequently, $\rho := \inf_{r \in K_1} |x - r| \ge 0$ is not attained on $K_1$. We may therefore choose a sequence $(r_n)_{n \ge 1}$ in $K_1$ such that $|x - r_1| > |x - r_2| > \cdots$ and $\lim_{n \to \infty} |x - r_n| = \rho$. Define closed balls in $P$ by
$$B_n := \{z \in P : |z - \psi(r_n)| \le |x - r_n|\} \qquad (n \ge 1).$$
For $m > n$, we have $|x - r_m| < |x - r_n|$, so $|r_m - r_n| = |(x - r_n) - (x - r_m)| = |x - r_n|$, hence $|\psi(r_m) - \psi(r_n)| = |x - r_n|$. Thus every $z \in B_m$ satisfies
$$|z - \psi(r_n)| \le \max(|z - \psi(r_m)|, |\psi(r_m) - \psi(r_n)|) \le \max(|x - r_m|, |x - r_n|) = |x - r_n|,$$
meaning $B_1 \supseteq B_2 \supseteq \cdots$. Because $P$ is spherically complete, there exists $y \in \bigcap_{n=1}^\infty B_n$.

For every $r \in K_1$, since $|x - r| > \rho = \lim_{n \to \infty} |x - r_n|$, choose $n$ with $|x - r_n| < |x - r|$. Then $|r - r_n| = |(x - r) - (x - r_n)| = |x - r|$, so $|\psi(r) - \psi(r_n)| = |x - r|$. Since $y \in B_n$, we have $|y - \psi(r_n)| \le |x - r_n| < |x - r| = |\psi(r) - \psi(r_n)|$, whence by the strict ultrametric triangle inequality,
$$|y - \psi(r)| = |(y - \psi(r_n)) + (\psi(r_n) - \psi(r))| = |\psi(r) - \psi(r_n)| = |x - r|.$$
In particular, $|y - s| > 0$ for all $s = \psi(r) \in K_2$, so $y \notin K_2$. Because $K_1$ and $K_2$ are algebraically closed, $x$ is transcendental over $K_1$ and $y$ is transcendental over $K_2$, so $\psi$ extends uniquely to a field isomorphism $\tilde{\psi} : K_1(x) \xrightarrow{\sim} K_2(y)$ sending $x \mapsto y$. Every nonzero $f(T) \in K_1[T]$ splits as $f(T) = c \prod_{i=1}^m (T - s_i)$ ($c \in K_1^\times$, $s_i \in K_1$), giving
$$|\tilde{\psi}(f(x))| = |(\psi f)(y)| = |\psi(c)| \prod_{i=1}^m |y - \psi(s_i)| = |c| \prod_{i=1}^m |x - s_i| = |f(x)|.$$
Taking quotients, $\tilde{\psi}$ is isometric, so $(K_1(x), K_2(y), \tilde{\psi}) \in \mathcal{Q}_L$ strictly extends $(K_1, K_2, \psi)$, contradicting maximality. Hence $K_1 = P$.

Finally, we show $K_2 = P$. If there existed $y \in P \setminus K_2$, then because $L \subseteq K_2$ gives $|K_2^\times| = \mathbb{R}_{>0}$ and $\overline{K_2} = \overline{P}$, applying the exact same nested-ball construction to $\psi^{-1} : K_2 \xrightarrow{\sim} K_1 = P$ would produce an element $x \in P$ satisfying $|x - \psi^{-1}(s)| = |y - s| > 0$ for every $s \in K_2$. Since $\psi^{-1}(K_2) = P$, choosing $s = \psi(x) \in K_2$ gives $0 = |x - x| = |y - \psi(x)| > 0$, a contradiction. Thus $K_2 = P$, and $g := \psi : P \xrightarrow{\sim} P$ is an isometric field automorphism of $P$ with $g|_M = \tau|_M = \sigma$. $\square$

---

### Proof of the Moving-Coordinate Isometry Corollary (Section 3 Example)

**Statement (from packet Section 3).** Let $P$ be as in Proposition `PFF-SELF`, let $K_1 \subseteq P$ be a subfield, let $x \in P$ have $|x| = 1$ with residue $\overline{x} \in \overline{P}$ transcendental over $\overline{K_1}$, and let $\pi \in K_1$ satisfy $|\pi| < 1$. Then there exists an isometric field automorphism $g : P \to P$ fixing $K_1$ pointwise and satisfying $g(x) = x + \pi$.

**Proof.**
First, let $y \in P$ be any element with $|y| = 1$ whose residue $\overline{y} \in \overline{P}$ is transcendental over $\overline{K_1}$. For any nonzero polynomial $f(T) = \sum_{i=0}^d c_i T^i \in K_1[T]$, let $M := \max_{0 \le i \le d} |c_i| > 0$ and pick $i_0$ with $|c_{i_0}| = M$. Then $|f(y)| \le \max_i |c_i| |y|^i = M$. Dividing by $c_{i_0}$, each coefficient $c_i / c_{i_0}$ lies in $K_1 \cap \mathcal{O}_P$, and $\overline{c_{i_0}/c_{i_0}} = 1 \neq 0$, so the residue of $f(y)/c_{i_0}$ is $\sum_{i=0}^d \overline{c_i / c_{i_0}}\, \overline{y}^i \neq 0$ (by transcendence of $\overline{y}$ over $\overline{K_1}$). Hence $|f(y)/c_{i_0}| = 1$, i.e., $|f(y)| = M = \max_{0 \le i \le d} |c_i| > 0$. In particular, $y$ is transcendental over $K_1$.

Since $|\pi| < 1$ and $|x| = 1$, we have $|x + \pi| = 1$ and $\overline{x + \pi} = \overline{x}$, so both $x$ and $x + \pi$ satisfy the hypotheses above. Both are transcendental over $K_1$, so there is a unique $K_1$-algebra homomorphism $\sigma : K_1(x) \to K_1(x)$ with $\sigma(x) = x + \pi$. For every nonzero $f(T) \in K_1[T]$, the Gauss norm identity gives $|f(x + \pi)| = \max_i |c_i| = |f(x)|$, so taking quotients $\sigma$ is an isometric field embedding $K_1(x) \hookrightarrow P$. Because $\pi \in K_1$, we have $x = (x + \pi) - \pi \in K_1(x + \pi)$, hence $\sigma(K_1(x)) = K_1(x)$. Applying Proposition `PFF-SELF` to $M := K_1(x)$ and $\sigma$ yields an isometric field automorphism $g : P \to P$ extending $\sigma$, hence fixing $K_1$ pointwise and sending $x \mapsto x + \pi$. $\square$

---

## 3. Minimal Additions Required for a Self-Contained Blind Packet for `D_08`

To make `thm:c2-pff-finite-pairs-perfect` independently provable in a blind derivation packet, the packet would need to include:
1. Complete definitions of all record types and predicates in (3)–(4): descent-level record $Y$ (with quotient kind $\mathrm{inv}$ and fields $Y.S_0, Y.S, Y.T, Y.T.\mathrm{toUltrametricSetting}$), the binding and types of $P, j, h_j$, $\operatorname{DeckTransformProperties}$, orthonormal flag frame $F$, $\operatorname{FrobeniusFiniteFrameDatum}$, $\Delta.\mathrm{IsWound}$, and $\operatorname{SameBetaValues}$.
2. Complete definitions of `IsHomogeneousPolydisc`, generic anchor $A$, and the five non-arithmetic predicates in (2) of Theorem `thm:c2-pff-finite-fibre-perfect`.
3. The explicit statements of all thirteen named prior producers relied upon by `thm:c2-pff-finite-pairs-perfect`, together with the statement of `Theorem~\ref{PFF-ISO}`.

