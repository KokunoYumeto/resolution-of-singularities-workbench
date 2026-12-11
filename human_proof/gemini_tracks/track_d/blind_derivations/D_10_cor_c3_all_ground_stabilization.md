# Blind Independent Derivation D_10: `cor:c3-all-ground-stabilization` (C6 8.45)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `c36500c462282f15fa4f865f312733e3c6b388c5836865cfde0954ac9dc86d2e`
- Blind derivation SHA-256: `cf0e8c54cc6bb0f3cd184c688a879c1a0af5c6081dbd7c0be9cb53d4df6e6362`
- Verdict: `proved_with_clarified_hypothesis`
- Dependencies used: thm:c3-inverse-pair, cor:c3-translation-of-pair, thm:c3-tower-from-pair, thm:c3-grounded-point-tower

## Obstructions / Notes

Strictly from the truncated proof-free packet, three scope/hypothesis clarifications are required to make the modus ponens from `thm:c3-inverse-pair` and `cor:c3-translation-of-pair` to `cor:c3-all-ground-stabilization` airtight: (1) "over all grounds" must mean over all trivially valued $F$-finite (finite Frobenius) grounds $\lambda$ (as assumed in `thm:c3-inverse-pair` and its section preamble; we give an explicit counterexample showing `lem:c3-fibre-support` fails when $[\lambda:\lambda^p] = \infty$); (2) the standing hypotheses of the all-ground inverse additive letter pair assertion invoked in `thm:c3-tower-from-pair` and `cor:c3-translation-of-pair` must include "$K$ is full" (explicitly required by `thm:c3-inverse-pair`, whose definition lies in the truncated earlier part of the chapter) together with the section's ambient real Hahn field hypotheses ($\Omega = \kappa((t^{\mathbb R}))$, $k = \mathbb F_p$, $\kappa$ algebraically closed of uncountable cardinality, $K$ a small nontrivially valued function field over $\lambda$, finite unit Gauss tuple $a$, finitely many families with group laws and a distinguished entire additive family at a selected tuple coordinate); and (3) the two assertions concluded by `cor:c3-translation-of-pair` must coincide with the unconditional conclusions of the Hahn stabilizing chart theorem and the stable translation chart theorem over all grounds. The only non-trivial mathematical verification between the explicit hypotheses of `thm:c3-tower-from-pair` and `thm:c3-inverse-pair`—the equivalence between $\tilde\omega$ being transcendental over $k$ and $|g(\omega)|=1$ for all $0 \neq g \in k[X]$—holds unconditionally and is proved in Step 1.

## Independent Proof

### Clarified Standing Hypotheses and Scope

Strictly from the proof-free packet (whose earlier chapter definitions are truncated), the deduction of `cor:c3-all-ground-stabilization` from `thm:c3-inverse-pair` and `cor:c3-translation-of-pair` holds under the following explicit scope identifications:

1. **$F$-finite grounds ("finite Frobenius grounds").** The phrase "over all grounds" / "all-ground" in `thm:c3-tower-from-pair`, `cor:c3-translation-of-pair`, and `cor:c3-all-ground-stabilization` ranges over all trivially valued $F$-finite ground fields $\lambda$ (i.e., $[\lambda:\lambda^p] < \infty$), matching the standing hypotheses of the section containing `thm:c3-inverse-pair`. (Section 4 below proves that the uniform finite rank bound `lem:c3-fibre-support` used to derive `thm:c3-inverse-pair` fails if $[\lambda:\lambda^p] = \infty$.)
2. **Ambient real Hahn field and fullness hypotheses.** "The real Hahn fields of the standing hypotheses" on which `thm:c3-tower-from-pair` and `cor:c3-translation-of-pair` invoke the all-ground inverse additive letter pair assertion satisfy the hypotheses of `thm:c3-inverse-pair` and its section preamble: $\Omega = \kappa((t^{\mathbb R}))$ with $k = \mathbb F_p$, $\kappa$ algebraically closed of uncountable cardinality, $K \subset \Omega$ a small, **full**, nontrivially valued function field over the trivially valued $F$-finite ground $\lambda$, with a finite unit Gauss tuple $a$ over $K$ and finitely many families with group law, one of them distinguished and entire additive at a selected tuple coordinate.
3. **Identification of the named assertions.** The "all-corank Hahn stabilizing chart assertion" and "stable translation chart assertion over all grounds" concluded by `cor:c3-translation-of-pair` are the unconditional conclusions (without auxiliary tower or shift-letter hypotheses) of the Hahn stabilizing chart theorem and the stable translation chart theorem over all grounds.

---

### Proof of `cor:c3-all-ground-stabilization`

#### Step 1: Equivalence of the residue-transcendence condition on $\omega$

**Claim.** Let $K$ be a valued field containing the trivially valued prime field $k = \mathbb F_p$, with valuation ring $V = K^\circ$, maximal ideal $\mathfrak m$, and residue field $\widetilde K = V/\mathfrak m$. For any $\omega \in K$, the following are equivalent:
1. $\omega \in V$ and its residue $\tilde\omega \in \widetilde K$ is transcendental over $k$.
2. $|g(\omega)| = 1$ for every nonzero polynomial $g \in k[X]$.

*Proof of Claim.* Since $k$ is trivially valued, $k \subset V$ and every $c \in k^\times$ has $|c| = 1$. In particular, the residue projection $\pi: V \to \widetilde K$ restricts to a field embedding $k \hookrightarrow \widetilde K$, through which we identify $k$ with a subfield of $\widetilde K$.

- $(1) \Rightarrow (2)$: Assume $\omega \in V$ and $\tilde\omega = \pi(\omega)$ is transcendental over $k$. Let $g(X) = \sum_{i=0}^d c_i X^i \in k[X]$ be nonzero. Because $c_i \in k \subset V$ and $\omega \in V$, we have $g(\omega) \in V$, so $|g(\omega)| \le 1$. Applying the ring homomorphism $\pi$ gives
  $$\pi(g(\omega)) = \sum_{i=0}^d \pi(c_i)\tilde\omega^i = g(\tilde\omega).$$
  Since $g \neq 0$ and $\tilde\omega$ is transcendental over $k$, we have $g(\tilde\omega) \neq 0$ in $\widetilde K$. Hence $g(\omega) \notin \mathfrak m$, which means $|g(\omega)| = 1$.

- $(2) \Rightarrow (1)$: Assume $|g(\omega)| = 1$ for every nonzero $g \in k[X]$. Taking $g(X) = X \in k[X] \setminus \{0\}$ yields $|\omega| = 1$, so $\omega \in V$ and $\tilde\omega = \pi(\omega) \in \widetilde K$ is defined. For any nonzero $g \in k[X]$, we have $g(\omega) \in V$ and $|g(\omega)| = 1$, so $g(\omega) \notin \mathfrak m$ and therefore
  $$g(\tilde\omega) = \pi(g(\omega)) \neq 0 \quad \text{in } \widetilde K.$$
  Thus $\tilde\omega$ is transcendental over $k$. $\square$

---

#### Step 2: Verification of the all-ground inverse additive letter pair assertion

Let $(\Omega, \lambda, K, a, \{\phi_t\}, \omega)$ be any input datum to the all-ground inverse additive letter pair assertion on a real Hahn field satisfying the standing hypotheses (as specified in `thm:c3-tower-from-pair` and Clarified Hypotheses 1–2):
- $\Omega = \kappa((t^{\mathbb R}))$ with $k = \mathbb F_p$ and $\kappa$ algebraically closed of uncountable cardinality;
- $\lambda \subset \Omega$ is a trivially valued $F$-finite ground field;
- $K \subset \Omega$ is a small, full, nontrivially valued function field over $\lambda$;
- $a$ is a finite unit Gauss tuple over $K$;
- finitely many families $\{\phi_t\}$ with group laws are given, including a distinguished entire additive family at a selected tuple coordinate;
- $\omega \in K$ is semi-invariant for all the families, fixed by the distinguished family, and has residue $\tilde\omega \in \widetilde K$ transcendental over $k$.

By Step 1, the condition that $\tilde\omega$ is transcendental over $k$ is equivalent to $|g(\omega)| = 1$ for every nonzero $g \in k[X]$. Every hypothesis of `thm:c3-inverse-pair` is therefore satisfied.

Applying `thm:c3-inverse-pair` produces two grounded point letters $\Theta^+, \Theta^-$ with $e \ge 1$ parameters such that:
1. They satisfy all the shift-letter hypotheses of the point-tower theorem `thm:c3-grounded-point-tower`.
2. They are equivariant for every isometric $k$-automorphism of $\Omega$.
3. Both fix the evaluations of every element of $K$ that is semi-invariant for all the families and fixed by the distinguished family, at every isometric point and unit-bounded parameter (on the full closed unit polydisc).
4. In particular, $\Theta^+$ and $\Theta^-$ are exact inverses on the full closed unit polydisc, and the additive systems $\Psi_t$ for all families have a common degree bound with identity right leading matrix and unit left determinant.

These are precisely the shift-letter data and invariance properties required by the all-ground inverse additive letter pair assertion (as invoked in `thm:c3-tower-from-pair`, including item (2) thereof, and in `cor:c3-translation-of-pair`). Hence the all-ground inverse additive letter pair assertion holds unconditionally on the real Hahn fields of the standing hypotheses.

---

#### Step 3: Elimination of the auxiliary tower and letter hypotheses

1. By `thm:c3-tower-from-pair`, since the all-ground inverse additive letter pair assertion holds on the real Hahn fields of the standing hypotheses (Step 2), the all-ground radius-bounded tower assertion holds without any auxiliary shift-letter hypothesis.
2. By `cor:c3-translation-of-pair`, the all-ground inverse additive letter pair assertion implies both the all-corank Hahn stabilizing chart assertion and the stable translation chart assertion over all grounds.

Combining Step 2 with `cor:c3-translation-of-pair` (under Clarified Hypotheses 1–3), both the Hahn stabilizing chart theorem and the stable translation chart theorem over all grounds hold without any auxiliary tower or letter hypothesis. $\blacksquare$

---

### Remark: Necessity of $F$-finiteness of $\lambda$ for `lem:c3-fibre-support`

Because `cor:c3-all-ground-stabilization` is stated "over all grounds" while `thm:c3-inverse-pair` is stated "over every finite Frobenius ground" ($F$-finite $\lambda$), we record why $F$-finiteness cannot simply be dropped from the proof mechanism of `thm:c3-inverse-pair`: `lem:c3-fibre-support` fails when $[\lambda:\lambda^p] = \infty$.

**Counterexample to `lem:c3-fibre-support` when $[\lambda:\lambda^p] = \infty$.**
Let $k = \mathbb F_p$ and let $\kappa$ be an algebraically closed field of characteristic $p$ of uncountable cardinality (so $\mathrm{trdeg}(\kappa/k) = |\kappa|$ is uncountable). Choose a countably infinite $k$-algebraically independent subset $\{u_i\}_{i \ge 1} \subset \kappa$, and set
$$\lambda := k(u_1, u_2, \dots) \subset \kappa \subset \Omega = \kappa((t^{\mathbb R})).$$
Then $\lambda$ is trivially valued in $\Omega$ with residue image $l = \lambda$, and $[\lambda:\lambda^p] = \infty$.

Let $s := t^{\sqrt{2}} \in \Omega$ and $K := \lambda(t, s) \subset \Omega$. Then $K$ is a small ($|K| = \aleph_0 < |\kappa|$), nontrivially valued function field of transcendence degree $2$ over $\lambda$. Because $1$ and $\sqrt{2}$ are $\mathbb Q$-linearly independent, distinct monomials $t^a s^b$ ($a, b \in \mathbb Z$) have strictly distinct norms $|t|^{a + b\sqrt{2}}$ (where $0 < |t| < 1$). Consequently, every nonzero $Q(t,s) = \sum c_{a,b} t^a s^b \in \lambda[t,s]$ has a unique term of maximal norm, the residue field of $K$ is $\widetilde K = \lambda = l$, and the value group is $|K^\times| = |t|^{\mathbb Z + \mathbb Z\sqrt{2}}$.

Since $\mathbb Z + \mathbb Z\sqrt{2}$ is dense in $\mathbb R$, for each $i \ge 1$ choose integers $a_i, b_i \in \mathbb Z$ with $0 < a_i + b_i\sqrt{2} < 1/i$, and put $x_i := t^{a_i} s^{b_i} \in K^\times$. Then $0 < |x_i| < 1$ for all $i \ge 1$ and $|x_i| \to 1^-$ as $i \to \infty$.

Let $P_0: K \hookrightarrow \Omega$ be the inclusion and $y_0 = [P_0] \in Y$, so $L_{y_0} = \lambda$. Fix an arbitrary integer $m \ge 1$, and pick $\alpha_1, \dots, \alpha_m \in \kappa$ algebraically independent over $\lambda$. For each $i \ge 1$, let $r(i) \in \{1, \dots, m\}$ satisfy $r(i) \equiv i \pmod m$.

Define a $k$-algebra homomorphism $\varphi: k[u_1, u_2, \dots] \to \Omega^\circ$ by $\varphi(u_i) = u_i + \alpha_{r(i)} x_i$. Since $|x_i| < 1$, reducing modulo $\mathfrak m_\Omega$ gives $\widetilde{\varphi(h)} = h(u_1, u_2, \dots) \neq 0$ for every nonzero $h \in k[u_1, u_2, \dots]$, so $|\varphi(h)| = 1$. Thus $\varphi$ extends uniquely to an isometric $k$-embedding $\varphi: \lambda \to \Omega^\circ$ with the same residue embedding $\lambda \hookrightarrow \kappa$ as $P_0$. Setting $P(t) = t$ and $P(s) = s$ gives $|P(Q)| = \max_{a,b} |\varphi(c_{a,b}) t^a s^b| = |Q|$ for every nonzero $Q(t,s) = \sum c_{a,b} t^a s^b \in \lambda[t,s]$ (as the monomials have strictly distinct norms), so $P$ extends uniquely to an isometric $k$-embedding $P: K \to \Omega$ with residue embedding $l$ on $\lambda$. Let $y = [P] \in Y$ (in fact $y \in \xi^{-1}(\xi(y_0))$, because each $f \in K^\times$ involves only finitely many $u_1, \dots, u_N$, where $|P(u_i) - u_i| \le \max_{1 \le i \le N} |x_i| < 1$).

1. **The closed field $F := \overline{\lambda(\alpha_1, \dots, \alpha_m)} \subset \kappa$ of transcendence degree $m$ over $L_{y_0} = \lambda$ supports $y$ under $\Gamma = \operatorname{Stab}_{\mathcal A}(y_0)$.**
   Let $g \in \Gamma$ fix $F$ pointwise in residue. Since $g$ stabilizes $y_0$, there exists $\eta_g \in [0, 1)$ with $|g(f) - f| \le \eta_g |f|$ for all $f \in K^\times$. Since $\{\alpha_1, \dots, \alpha_m\} \subset F$ is finite and $g$ fixes $F$ pointwise in residue, $\eta'_g := \max_{1 \le j \le m} |g(\alpha_j) - \alpha_j| < 1$. Put $\delta := \max(\eta_g, \eta'_g) < 1$.
   - For every $i \ge 1$, because $u_i, x_i \in K^\times$, $|g(x_i)| = |x_i| < 1$, and $|\alpha_{r(i)}| = 1$:
     $$|g(P(u_i)) - P(u_i)| = |(g(u_i) - u_i) + (g(\alpha_{r(i)}) - \alpha_{r(i)}) g(x_i) + \alpha_{r(i)}(g(x_i) - x_i)| \le \max(\eta_g, \eta'_g |x_i|, \eta_g |x_i|) \le \delta.$$
   - Writing $g(P(u_i)) = P(u_i) + e_i$ with $|P(u_i)| = 1$ and $|e_i| \le \delta$, expanding each monomial and applying the ultrametric inequality gives $|g(P(h)) - P(h)| \le \delta$ for every $h \in k[u_1, u_2, \dots]$.
   - For $c = h_1/h_2 \in \lambda^\times$ ($|P(h_1)| = |P(h_2)| = |g(P(h_2))| = 1$), the fraction difference identity gives $|g(P(c)) - P(c)| \le \delta = \delta |P(c)|$.
   - For any monomial $c t^a s^b$ ($c \in \lambda^\times$, $a,b \ge 0$), since $t^a s^b \in K^\times$ satisfies $|g(t^a s^b) - t^a s^b| \le \eta_g |t^a s^b| \le \delta |t^a s^b|$,
     $$|g(P(c t^a s^b)) - P(c t^a s^b)| = |(g(P(c)) - P(c)) g(t^a s^b) + P(c)(g(t^a s^b) - t^a s^b)| \le \delta |P(c t^a s^b)|.$$
   - For any nonzero $Q(t,s) = \sum c_{a,b} t^a s^b \in \lambda[t,s]$, distinctness of monomial norms yields $|P(Q)| = \max_{a,b} |P(c_{a,b} t^a s^b)|$, so $|g(P(Q)) - P(Q)| \le \delta |P(Q)|$.
   - Finally, for any $f = Q_1/Q_2 \in K^\times$, $|g(P(Q_2))| = |P(Q_2)|$ implies $|g(P(f)) - P(f)| \le \delta |P(f)|$.
   Hence $g \circ P$ is uniformly near $P$ with uniform constant $\delta < 1$, so $g(y) = y$.

2. **No closed subfield $E \subset \kappa$ over $L_{y_0} = \lambda$ of transcendence degree $< m$ supports $y$ under $\Gamma$.**
   Let $E \subset \kappa$ be algebraically closed over $\lambda$ with $\mathrm{trdeg}(E/\lambda) < m$. Since $\alpha_1, \dots, \alpha_m$ are algebraically independent over $\lambda$, some $\alpha_j$ ($1 \le j \le m$) is transcendental over $E$. Extend $\{\alpha_j\}$ to a transcendence basis $B$ of $\kappa/E$; the $E$-automorphism of $E(B)$ mapping $\alpha_j \mapsto \alpha_j + 1$ and fixing $B \setminus \{\alpha_j\}$ extends to an automorphism $\sigma \in \operatorname{Aut}_E(\kappa)$ with $\sigma(\alpha_j) \neq \alpha_j$. Define $g: \Omega \to \Omega$ coefficientwise by $g(\sum c_\gamma t^\gamma) = \sum \sigma(c_\gamma) t^\gamma$. Then $g$ is an isometric $k$-automorphism of $\Omega$ whose residue action $\sigma$ fixes $E \supset \lambda = l$, so $g \in \mathcal A$. Moreover, $g$ fixes $K = \lambda(t, s)$ pointwise, so $g \in \Gamma$. Yet for all $i \ge 1$ with $i \equiv j \pmod m$,
   $$\frac{|g(P(u_i)) - P(u_i)|}{|P(u_i)|} = |(\sigma(\alpha_j) - \alpha_j) x_i| = |x_i| \longrightarrow 1 \qquad (i \to \infty),$$
   so $g \circ P$ is not uniformly near $P$, i.e., $g(y) \neq y$. Thus $E$ does not support $y$.

Since $m \ge 1$ is arbitrary, there is no uniform finite rank bound $n$ in `lem:c3-fibre-support` when $\lambda$ is not $F$-finite. $\square$

