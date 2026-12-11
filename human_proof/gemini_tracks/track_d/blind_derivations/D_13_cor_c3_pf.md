# Blind Independent Derivation D_13: `cor:c3-pf` (C6 9.2)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `322c8b37d4455f919a6b06876ff7d1e4861876bde7ed249df62750f0b2ee43d7`
- Blind derivation SHA-256: `28134442ac5584fc2215a0b74907656eb528ef407e5a13cfb5034048026851d7`
- Verdict: `proved_with_clarified_hypothesis`
- Dependencies used: thm:c3-pff (Theorem: The normalized family, from packet), Definition of normalized datum (from packet, five conditions), Standard valuation theory (completion, extension of rank-1 valuation to algebraic closure, Kurschak's theorem; proved self-containedly), Standard characteristic-p field theory (Mac Lane's theorem, p-bases, Hasse-Schmidt derivations, Hensel recursion in formal power series; proved self-containedly)

## Obstructions / Notes

No mathematical falsehood or counterexample to `cor:c3-pf` was found; every mathematical bridge visible in the packet between `thm:c3-pff` and `cor:c3-pf` proves cleanly and unconditionally (embedding into complete algebraically closed real-valued $\Omega$, Frobenius-finiteness of $k$, automatic existence of a normalized datum over perfect $k$, equivalence of bounded $k$-derivations with bounded absolute derivations / separable completion $\widehat{K}/K$ / bounded $K^{p^m}$-projections / positive convergence polydisk of the Hasse-Schmidt Taylor map / non-discreteness of $\Gamma$, equivalence of absolute $p$-bases and separating transcendence bases, automatic $k$-linearity from $\Phi(a) \equiv a \pmod T$, and automatic descent from $\Omega[[T]]$ to $K[[T]]$).

However, the proof-free packet omits the definitions of three cited labels from earlier chapters:
1. `\eqref{eq:pf-thickness}` (used in `thm:c3-pff`),
2. `Definition~\ref{def:c2-pff-main-family}` (used in `thm:c3-pff`),
3. `\eqref{eq:pf-constant}--\eqref{eq:pf-exits}` (used in `cor:c3-pf`),
as well as the formal definition of "positive corank".

Consequently, strictly from the packet alone, it cannot be verified without the upstream text that:
- (H1) `\eqref{eq:pf-thickness}` is implied by the equivalent bounded-derivation / separable-completion / positive-Taylor-radius / non-discrete-$\Gamma$ conditions proved in Lemma 4;
- (H2) `Definition~\ref{def:c2-pff-main-family}` produces a ring homomorphism $\Phi: L \to L[[T]]$ (or $L \to \Omega[[T]]$ sending an absolute $p$-basis into $L[T]$) satisfying `\eqref{eq:pf-constant}--\eqref{eq:pf-exits}`, including $\Phi(a) \equiv a \pmod T$;
- (H3) "positive corank" has the same meaning in `thm:c3-pff` and `cor:c3-pf` when $\kappa = k$ is perfect.

Verdict is therefore `proved_with_clarified_hypothesis`, with (H1)--(H3) isolated explicitly.

## Independent Proof

# Independent Derivation of `cor:c3-pf` (The perfect-ground family)

## Scope and Clarified Interface Hypotheses

In the proof-free packet, `thm:c3-pff` and `cor:c3-pf` reference three definitions/equations from earlier chapters whose text is not included in the packet:
1. `\eqref{eq:pf-thickness}` ("thickness as in `\eqref{eq:pf-thickness}`", a hypothesis of `thm:c3-pff`),
2. `Definition~\ref{def:c2-pff-main-family}` ("the family of `Definition~\ref{def:c2-pff-main-family}`", the output of `thm:c3-pff`),
3. `\eqref{eq:pf-constant}--\eqref{eq:pf-exits}` (the properties required of $K \to K[[T]]$ in `cor:c3-pf`),
together with the formal definition of "positive corank".

Below we prove unconditionally (from the packet and standard mathematics alone) every mathematical bridge between the hypotheses/conclusions of `cor:c3-pf` and those of `thm:c3-pff`:
- **Lemma 1:** Embedding $k \subset K$ into a complete algebraically closed real-valued field $\Omega$ of characteristic $p$, and Frobenius-finiteness of $k$.
- **Lemma 2:** Algebraic independence of $p$-independent sets over a perfect field, Mac Lane's theorem, and the exact equivalence between absolute $p$-bases of $K$ and separating transcendence bases of $K/k$.
- **Lemma 3:** Automatic existence of a **normalized datum** $(\emptyset, \emptyset; W, x, t'')$ satisfying all five conditions stated in the packet.
- **Lemma 4:** Equivalence of "boundedness of each $k$-derivation" with boundedness of every absolute derivation, continuity of derivations, separability of $\widehat{K}/K$ (i.e. $[\widehat{K}:\widehat{K}^p] = [K:K^p]$), boundedness of $K^p$- and $K^{p^m}$-coordinate projections, uniform positive polydisk of convergence (and isometry) of the multivariate Hasse–Schmidt Taylor map, and positive distance $\operatorname{dist}(b_i, \widehat{K}^p(b_{\ne i})) > 0$; plus non-discreteness (density in $\mathbb{R}_{>0}$) of the value group $\Gamma$ in positive corank.
- **Lemma 5:** Automatic $k$-linearity of any ring homomorphism $\Phi: K \to R[[T]]$ ($\operatorname{char} R = p$) satisfying $\Phi(a) \equiv a \pmod T$, and automatic descent $\Phi(K) \subset K[[T]]$ whenever $\Phi$ sends some absolute $p$-basis of $K$ into $K[[T]]$ (in particular $K[T]$).

The final deduction of `cor:c3-pf` from `thm:c3-pff` then holds under the following explicit interface hypotheses for the omitted labels:
- **(H1) Thickness interface:** For $L = K$ over perfect $\kappa = k$, the condition `\eqref{eq:pf-thickness}` is implied by the equivalent bounded-derivation / separable-completion / positive-Taylor-radius conditions of Lemma 4 (and, if needed, non-discreteness of $\Gamma$).
- **(H2) Family interface:** The family of `Definition~\ref{def:c2-pff-main-family}` on $L = K$ with polynomiality on an absolute $p$-basis $B$ furnishes a ring homomorphism $\Phi: K \to K[[T]]$ (or more generally $\Phi: K \to \Omega[[T]]$ with $\Phi(B) \subset K[T]$) satisfying `\eqref{eq:pf-constant}--\eqref{eq:pf-exits}`, where `\eqref{eq:pf-constant}` includes the constant-term condition $\Phi(a) \equiv a \pmod{T}$ for all $a \in K$.
- **(H3) Corank interface:** "Positive corank" in `thm:c3-pff` for $L/\kappa$ agrees with "positive corank" in `cor:c3-pf` for $K/k$ when $\kappa = k$ is perfect and $L = K$.

---

## Setup and Notation

Let $k$ be a perfect field of characteristic $p > 0$, let $K/k$ be a finitely generated extension with $d := \operatorname{tr.deg}_k K < \infty$, and let $v$ be a nontrivial real valuation on $K$ that is trivial on $k$. Fixing $c > 1$ (e.g. $c = e$), work with the corresponding nontrivial non-archimedean (ultrametric) absolute value
$$|\cdot|: K \to \mathbb{R}_{\ge 0}, \qquad |a| := c^{-v(a)} \;\; (a \in K^\times), \qquad |0| := 0.$$
It satisfies $|ab| = |a||b|$, $|a+b| \le \max(|a|, |b|)$ (with equality when $|a| \ne |b|$), $|a| = 1$ for all $a \in k^\times$, and nontrivial multiplicative value group $\Gamma := |K^\times| \subset \mathbb{R}_{>0}$ ($\Gamma \ne \{1\}$). Set
$$\mathcal{O}_K := \{a \in K : |a| \le 1\}, \qquad \mathfrak{m}_K := \{a \in K : |a| < 1\}, \qquad \mathcal{O}_K^\times := \{a \in K : |a| = 1\}, \qquad \widetilde{K} := \mathcal{O}_K / \mathfrak{m}_K,$$
with residue map $a \mapsto \widetilde{a}$. Since $|\cdot|$ is trivial on $k$, $k \subset \mathcal{O}_K$ and $k \cap \mathfrak{m}_K = \{0\}$, so $k$ embeds into $\widetilde{K}$ as a perfect subfield.

Note that $d \ge 1$: if $K/k$ were algebraic, every $a \in K^\times$ would satisfy a monic polynomial $a^n + \sum_{i=0}^{n-1} c_i a^i = 0$ with $c_i \in k$ and $c_0 \ne 0$; if $|a| > 1$ then $|a^n| > \max_{i < n} |c_i a^i|$, and if $|a| < 1$ then $|c_0| = 1 > \max_{1 \le i \le n} |c_i a^i|$ (with $c_n = 1$), both contradicting the ultrametric inequality. Hence $|a| = 1$ for all $a \in K^\times$, contradicting nontriviality.

---

## Lemma 1 (Embedding into $\Omega$ and Frobenius-finiteness)

There exists a complete, algebraically closed, real-valued field $(\Omega, |\cdot|)$ of characteristic $p$ containing $k \subset K$ as valued subfields. Moreover, $\kappa := k$ is Frobenius-finite with empty absolute $p$-basis.

### Proof

Since $k$ is perfect, $k = k^p$, so $[k : k^p] = 1 < \infty$; hence $k$ is Frobenius-finite and $\emptyset$ is an absolute $p$-basis of $k$.

For the embedding into $\Omega$:
1. Let $(\widehat{K}, |\cdot|)$ be the metric completion of $(K, |\cdot|)$. It is a complete real-valued field of characteristic $p$ extending $(K, |\cdot|)$.
2. Let $\overline{\widehat{K}}$ be an algebraic closure of $\widehat{K}$. For every finite extension $E/\widehat{K}$ of degree $n = [E : \widehat{K}]$ and every $a \in E$, define
   $$|a|_E := |N_{E/\widehat{K}}(a)|^{1/n}.$$
   If $E \subset E'$ is a tower of finite extensions with $[E':E] = m$, then $N_{E'/\widehat{K}}(a) = N_{E/\widehat{K}}(a)^m$, so $|a|_{E'} = |a|_E$; and for $a \in \widehat{K}$, $N_{E/\widehat{K}}(a) = a^n$, so $|a|_E = |a|$. Definiteness and multiplicativity are immediate from those of the norm.

   To verify the ultrametric inequality, it suffices to prove $|a|_E \le 1 \implies |a + 1|_E \le 1$ (for $x, y \in E$ with $x \ne 0$ and $|y|_E \le |x|_E$, $|x + y|_E = |x|_E |1 + y/x|_E$). Let $f(X) = X^r + c_{r-1} X^{r-1} + \dots + c_0 \in \widehat{K}[X]$ be the minimal polynomial of $a$ over $\widehat{K}$. Then $N_{E/\widehat{K}}(a) = ((-1)^r c_0)^{n/r}$, so $|a|_E = |c_0|^{1/r}$.

   *Claim:* If $|c_0| \le 1$, then $f(X) \in \mathcal{O}_{\widehat{K}}[X]$.

   *Proof of Claim:* Suppose for contradiction that $M := \max_{0 \le i \le r} |c_i| > 1$ (with $c_r = 1$). Let $j \in \{1, \dots, r-1\}$ be the largest index such that $|c_j| = M$ ($j \ge 1$ because $|c_0| \le 1 < M$, and $j \le r - 1$ because $|c_r| = 1 < M$). Set $g(X) := c_j^{-1} f(X) = \sum_{i=0}^r b_i X^i \in \mathcal{O}_{\widehat{K}}[X]$. Then $b_j = 1$, $|b_i| \le 1$ for all $i$, and $\varepsilon := \max_{i > j} |b_i| < 1$. Equip $\widehat{K}[X]$ with the Gauss norm $\|\sum a_i X^i\| := \max_i |a_i|$. Construct recursively polynomials $u_m, v_m \in \mathcal{O}_{\widehat{K}}[X]$ such that $u_m$ is monic of degree $j$, $\deg v_m \le r - j$, $\|v_m - 1\| \le \varepsilon$, and $\|g - u_m v_m\| \le \varepsilon^{m+1}$:
   - Base $m = 0$: $u_0(X) := \sum_{i=0}^j b_i X^i$ and $v_0(X) := 1$. Then $\|g - u_0 v_0\| = \|\sum_{i=j+1}^r b_i X^i\| = \varepsilon$.
   - Step $m \to m+1$: Put $h_m := g - u_m v_m$, so $\deg h_m \le r$ and $\|h_m\| \le \varepsilon^{m+1}$. Since $u_m \in \mathcal{O}_{\widehat{K}}[X]$ is monic of degree $j$, Euclidean division yields $h_m = q_m u_m + r_m$ with $q_m, r_m \in \mathcal{O}_{\widehat{K}}[X]$, $\deg r_m < j$, $\deg q_m \le r - j$, $\|q_m\| \le \|h_m\| \le \varepsilon^{m+1}$, and $\|r_m\| \le \|h_m\| \le \varepsilon^{m+1}$. Set $u_{m+1} := u_m + r_m$ and $v_{m+1} := v_m + q_m$. Then $u_{m+1}$ is monic of degree $j$, $\deg v_{m+1} \le r - j$, $\|v_{m+1} - 1\| \le \max(\|v_m - 1\|, \|q_m\|) \le \varepsilon$, and
     $$g - u_{m+1} v_{m+1} = (h_m - q_m u_m - r_m) - r_m(v_m - 1 + q_m) = -r_m(v_m - 1 + q_m),$$
     whence $\|g - u_{m+1} v_{m+1}\| \le \|r_m\| \max(\|v_m - 1\|, \|q_m\|) \le \varepsilon^{m+2}$.

   Since $\|u_{m+1} - u_m\| \le \varepsilon^{m+1}$ and $\|v_{m+1} - v_m\| \le \varepsilon^{m+1}$ and $\widehat{K}$ is complete, $u_m \to u$ (monic of degree $j$) and $v_m \to v$ ($\deg v \le r - j$, $\|v - 1\| \le \varepsilon$) in $\mathcal{O}_{\widehat{K}}[X]$ with $g = uv$. Since $1 \le j < r$, $u$ is a nontrivial factor of $f = c_j g$ in $\widehat{K}[X]$, contradicting irreducibility of $f$. This proves the Claim.

   Now if $|a|_E \le 1$, then $|c_0| \le 1$, so $f \in \mathcal{O}_{\widehat{K}}[X]$. The minimal polynomial of $a + 1$ over $\widehat{K}$ is $f(X - 1) \in \mathcal{O}_{\widehat{K}}[X]$, whose constant term $f(-1)$ satisfies $|f(-1)| \le 1$; hence $|a + 1|_E = |f(-1)|^{1/r} \le 1$. Thus $|\cdot|$ extends to an ultrametric absolute value on $\overline{\widehat{K}}$.

3. Let $\Omega$ be the metric completion of $(\overline{\widehat{K}}, |\cdot|)$. Then $\Omega$ is a complete real-valued field of characteristic $p$ containing $k \subset K$. We verify that $\Omega$ is algebraically closed (Kürschák's theorem):
   - First, $\Omega$ is perfect: every $x \in \Omega$ is the limit of a Cauchy sequence $(x_m)$ in $\overline{\widehat{K}}$; since $\overline{\widehat{K}}$ is algebraically closed, each $x_m$ has a $p$-th root $y_m \in \overline{\widehat{K}}$, and $|y_m - y_l| = |x_m - x_l|^{1/p} \to 0$, so $(y_m)$ converges in $\Omega$ to $y$ with $y^p = x$.
   - Suppose for contradiction that $P(X) = X^n + \sum_{i=0}^{n-1} c_i X^i \in \Omega[X]$ is monic irreducible of degree $n \ge 2$. Choosing $\lambda \in \Omega^\times$ with $|\lambda| \ge \max(1, \max_{0 \le i < n} |c_i|^{1/(n-i)})$ and replacing $P(X)$ by $\lambda^{-n} P(\lambda X)$, we may assume $P \in \mathcal{O}_\Omega[X]$. Since $\Omega$ is perfect and $P$ is irreducible, $P' \ne 0$, so $\gcd(P, P') = 1$ in $\Omega[X]$ and there exist $U, V \in \Omega[X]$ with $UP + VP' = 1$. Fix $M > 1$ with $M \ge \max(\|U\|, \|V\|)$.
   - Choose a monic polynomial $Q \in \mathcal{O}_{\overline{\widehat{K}}}[X]$ of degree $n$ with $\|P - Q\| < M^{-2}$. Since $\overline{\widehat{K}}$ is algebraically closed, $Q$ has a root $\alpha \in \overline{\widehat{K}}$, and $|\alpha| \le 1$ (otherwise $|\alpha^n| > \max_{i < n} |b_i \alpha^i|$). Then $|P(\alpha)| = |P(\alpha) - Q(\alpha)| \le \|P - Q\| < M^{-2}$, so $|U(\alpha) P(\alpha)| \le M \cdot M^{-2} = M^{-1} < 1$. From $U(\alpha) P(\alpha) + V(\alpha) P'(\alpha) = 1$ we obtain $|V(\alpha) P'(\alpha)| = 1$, whence $|P'(\alpha)| \ge M^{-1}$ and therefore $\delta := |P(\alpha)| / |P'(\alpha)|^2 < 1$.
   - Set $s := |P'(\alpha)| \le 1$ and define Newton iterates $x_0 := \alpha$, $x_{m+1} := x_m + h_m$ with $h_m := -P(x_m)/P'(x_m)$. Write the Hasse Taylor expansion $P(x + h) = P(x) + P'(x) h + \sum_{j=2}^n P^{[j]}(x) h^j$, where $P^{[j]} \in \mathcal{O}_\Omega[X]$ (since $P \in \mathcal{O}_\Omega[X]$ and binomial coefficients are integers). By induction on $m$, $|x_m| \le 1$, $|P'(x_m)| = s$, and $|P(x_m)| \le s^2 \delta^{2^m}$: indeed, $|h_m| \le s \delta^{2^m} < s \le 1$, so $|x_{m+1}| \le 1$; $|P(x_{m+1})| = |\sum_{j=2}^n P^{[j]}(x_m) h_m^j| \le |h_m|^2 \le s^2 \delta^{2^{m+1}}$; and $|P'(x_{m+1}) - P'(x_m)| = |\sum_{j=2}^n j P^{[j]}(x_m) h_m^{j-1}| \le |h_m| < s = |P'(x_m)|$, giving $|P'(x_{m+1})| = s$. Since $|x_{m+1} - x_m| = |h_m| \le s \delta^{2^m} \to 0$ and $\Omega$ is complete, $(x_m)$ converges to a root $x \in \Omega$ of $P$, contradicting irreducibility of $P$ of degree $n \ge 2$. $\square$

---

## Lemma 2 ($p$-Independence, Mac Lane's Theorem, and Separating Transcendence Bases)

Let $k$ be a perfect field of characteristic $p > 0$.
1. **(Algebraic independence)** For any field extension $E/k$ (not necessarily finitely generated), every $p$-independent finite tuple $a = (a_1, \dots, a_m)$ in $E$ is algebraically independent over $k$.
2. **(Mac Lane's theorem and $p$-degree)** If $K/k$ is finitely generated of transcendence degree $d = \operatorname{tr.deg}_k K$, then $K/k$ admits a separating transcendence basis of cardinality $d$, and $[K : K^p] = p^d$.
3. **(Equivalence of bases)** For $K/k$ finitely generated, a subset $B \subset K$ is an absolute $p$-basis of $K$ if and only if $B$ is a separating transcendence basis of $K/k$.

### Proof

**(1)** The case $m = 0$ is vacuous. Assume $m \ge 1$ and suppose for contradiction that $a_1, \dots, a_m$ are algebraically dependent over $k$. Choose a nonzero polynomial $P \in k[X_1, \dots, X_m]$ of minimal total degree such that $P(a) = 0$; clearly $\deg P \ge 1$. Group monomials of $P$ according to exponent vectors modulo $p$:
$$P(X_1, \dots, X_m) = \sum_{\alpha \in \{0, \dots, p-1\}^m} Q_\alpha(X_1^p, \dots, X_m^p) X^\alpha, \qquad Q_\alpha \in k[Y_1, \dots, Y_m].$$
Because distinct $\alpha$ yield disjoint sets of monomials, no cancellation occurs between summands, so $\deg(Q_\alpha(X^p) X^\alpha) \le \deg P$ for every $\alpha$, and $Q_{\alpha_0} \ne 0$ for at least one $\alpha_0$. Since $k$ is perfect, every coefficient of $Q_\alpha$ is a $p$-th power in $k$, so $Q_\alpha(X^p) = (R_\alpha(X))^p$ for a unique $R_\alpha \in k[X_1, \dots, X_m]$, satisfying $p \deg R_\alpha + |\alpha|_1 \le \deg P$ whenever $R_\alpha \ne 0$. Evaluating at $a$ gives
$$0 = P(a) = \sum_{\alpha \in \{0, \dots, p-1\}^m} (R_\alpha(a))^p a^\alpha.$$
Since $R_\alpha(a) \in E$ and $a$ is $p$-independent in $E$, $(R_\alpha(a))^p = 0$ and hence $R_\alpha(a) = 0$ for every $\alpha$. For $\alpha = \alpha_0$, $R_{\alpha_0} \in k[X_1, \dots, X_m]$ is a nonzero polynomial vanishing at $a$ with $\deg R_{\alpha_0} \le (\deg P)/p < \deg P$ (since $p \ge 2$ and $\deg P \ge 1$). If $\deg R_{\alpha_0} = 0$, then $R_{\alpha_0} \in k^\times$ cannot vanish at $a$; if $\deg R_{\alpha_0} \ge 1$, this contradicts minimality of $\deg P$.

**(2)** Write $K = k(a_1, \dots, a_m)$ with $m \ge d = \operatorname{tr.deg}_k K$. We first construct a separating transcendence basis $B \subset \{a_1, \dots, a_m\}$ by induction on $m$:
- If $m = d$: $a_1, \dots, a_d$ are algebraically independent over $k$ and $K = k(a_1, \dots, a_d)$ is separable over itself.
- If $m = d + 1$: $a_1, \dots, a_{d+1}$ are algebraically dependent over $k$. Choose a nonzero polynomial $P \in k[X_1, \dots, X_{d+1}]$ of minimal total degree with $P(a_1, \dots, a_{d+1}) = 0$. If $\partial P / \partial X_i = 0$ for all $i$, then $P \in k[X_1^p, \dots, X_{d+1}^p]$, and by perfection of $k$, $P = Q^p$ for some nonzero $Q \in k[X_1, \dots, X_{d+1}]$ with $Q(a) = 0$ and $\deg Q = (\deg P)/p < \deg P$, impossible. Hence $\partial P / \partial X_i \ne 0$ for some $i$; relabeling, assume $i = d + 1$. Since $\deg(\partial P/\partial X_{d+1}) < \deg P$, minimality yields $(\partial P/\partial X_{d+1})(a_1, \dots, a_{d+1}) \ne 0$. Thus $P(a_1, \dots, a_d, X) \in k(a_1, \dots, a_d)[X]$ is a nonzero polynomial having $a_{d+1}$ as a simple root, so $a_{d+1}$ is separable algebraic over $k(a_1, \dots, a_d)$. Since $K = k(a_1, \dots, a_d)(a_{d+1})$ has transcendence degree $d$, $\{a_1, \dots, a_d\}$ is algebraically independent over $k$, hence a separating transcendence basis of $K/k$.
- If $m > d + 1$: By induction on $m$, $L := k(a_1, \dots, a_{m-1})$ has a separating transcendence basis $B \subset \{a_1, \dots, a_{m-1}\}$. If $\operatorname{tr.deg}_k L = d - 1$, then $a_m$ is transcendental over $L$, so $B \cup \{a_m\}$ is algebraically independent over $k$ and $K = L(a_m)$ is separable algebraic over $k(B)(a_m) = k(B \cup \{a_m\})$. If $\operatorname{tr.deg}_k L = d$, relabel so $B = \{a_1, \dots, a_d\}$, and set $E := k(a_1, \dots, a_d, a_m)$. Then $\operatorname{tr.deg}_k E = d$, so by the $m = d + 1$ case $E/k$ has a separating transcendence basis $B' \subset \{a_1, \dots, a_d, a_m\}$. Then $k(B) = k(a_1, \dots, a_d) \subset E$ is separable algebraic over $k(B')$; since $L/k(B)$ is separable algebraic, transitivity of separability implies $L/k(B')$ is separable algebraic, and since $a_m \in E$ is separable algebraic over $k(B')$, $K = L(a_m)$ is separable algebraic over $k(B')$.

Next, let $B = (b_1, \dots, b_d)$ be *any* separating transcendence basis of $K/k$, and set $F := k(B)$. Since $k = k^p$ and $b_1, \dots, b_d$ are algebraically independent over $k$, $F^p = k(b_1^p, \dots, b_d^p)$, and the $p^d$ monomials $b^\alpha$ ($\alpha \in \{0, \dots, p-1\}^d$) form an $F^p$-basis of $F$ (linear independence holds because distinct $\alpha$ give disjoint exponent classes mod $p$; spanning holds because for any $g \in k[b] \setminus \{0\}$, $g^{-1} = g^{p-1}/g^p$ with $g^p \in F^p$). Thus $[F : F^p] = p^d$. Since $[K : F] < \infty$, we have $[K : F^p] = [K : F][F : F^p] = [K : F] p^d < \infty$. On the other hand, the Frobenius isomorphism $x \mapsto x^p$ carries $K \xrightarrow{\sim} K^p$ and $F \xrightarrow{\sim} F^p$, so $[K^p : F^p] = [K : F]$. Therefore
$$[K : K^p] = \frac{[K : F^p]}{[K^p : F^p]} = p^d.$$
Moreover, $K / (F \cdot K^p)$ is both separable (as a subextension of the separable extension $K/F$) and purely inseparable (since $K^p \subset F \cdot K^p$), hence $K = F \cdot K^p = K^p(B)$. The $K^p$-linear span of $\{b^\alpha : \alpha \in \{0, \dots, p-1\}^d\}$ is a finite-dimensional $K^p$-subalgebra of $K$ (since $b_i^p \in K^p$), hence a subfield containing $K^p$ and $B$, hence equals $K^p(B) = K$. Because $\dim_{K^p} K = p^d$, these $p^d$ monomials are linearly independent over $K^p$, so $B$ is an absolute $p$-basis of $K$.

**(3)** The direction ($\Leftarrow$) was just proved. For ($\Rightarrow$), let $B \subset K$ be an absolute $p$-basis of $K$. Since $[K : K^p] = p^d$ by (2), $B$ must be finite with $|B| = d$ (any $r$ $p$-independent elements span a $p^r$-dimensional $K^p$-subspace, so $|B| \le d$, and $K = K^p(B)$ forces $p^d \le p^{|B|}$). By (1), $B$ is algebraically independent over $k$. Since $|B| = d = \operatorname{tr.deg}_k K$, $B$ is a transcendence basis of $K/k$, so $K/k(B)$ is finite algebraic. From $K = K^p(B) = k(B) \cdot K^p$, induction on $m \ge 1$ gives $K = k(B) \cdot K^{p^m}$ (assuming $K = k(B) \cdot K^{p^m}$, taking $p$-th powers gives $K^p = k(B)^p \cdot K^{p^{m+1}} \subset k(B) \cdot K^{p^{m+1}}$, so $K = k(B) \cdot K^p = k(B) \cdot K^{p^{m+1}}$). Let $K_s$ be the separable closure of $k(B)$ in $K$. Because $K/K_s$ is finite purely inseparable, $K^{p^m} \subset K_s$ for some $m \ge 1$, whence $K = k(B) \cdot K^{p^m} \subset K_s$, so $K = K_s$ is separable over $k(B)$. Thus $B$ is a separating transcendence basis of $K/k$. $\square$

---

## Lemma 3 (Existence of a Normalized Datum)

For $\kappa = k \subset L = K$, there exist finite tuples $W, x, t''$ in $K$ such that, with $s_I := \emptyset$ and $s' := \emptyset$ in $k$, the tuple $(s_I, s'; W, x, t'')$ is a normalized datum:
1. $(W, x, t'')$ is an absolute $p$-basis of $K$;
2. $\emptyset$ is an absolute $p$-basis of $k$;
3. every entry of $W$ has absolute value $1$, and the residues $\widetilde{W}$ give an absolute $p$-basis of $\widetilde{K}$;
4. every entry of $x$ is nonzero, and the absolute values of $x$ give an $\mathbf{F}_p$-basis of $\Gamma/\Gamma^p$;
5. the residues of $W$ are algebraically independent over the image of $k$ in $\widetilde{K}$.

### Proof

We first establish two auxiliary facts.

**Claim 3.1 (Valuation $p$-independence):** Let $w_1, \dots, w_f \in \mathcal{O}_K^\times$ have residues $\widetilde{w}_1, \dots, \widetilde{w}_f$ that are $p$-independent in $\widetilde{K}$, and let $x_1, \dots, x_e \in K^\times$ have absolute values $|x_1|, \dots, |x_e|$ whose cosets in $\Gamma/\Gamma^p$ are linearly independent over $\mathbf{F}_p$ (allowing $f = 0$ or $e = 0$). Then $(w_1, \dots, w_f, x_1, \dots, x_e)$ is $p$-independent in $K$.

*Proof of Claim 3.1:* Suppose
$$\sum_{\beta \in \{0, \dots, p-1\}^e} S_\beta x^\beta = 0, \qquad S_\beta := \sum_{\alpha \in \{0, \dots, p-1\}^f} c_{\alpha, \beta}^p w^\alpha,$$
with $c_{\alpha, \beta} \in K$ not all zero. Fix any $\beta$ for which not all $c_{\alpha, \beta}$ vanish, and choose $\alpha_0$ maximizing $|c_{\alpha, \beta}| > 0$. Then
$$c_{\alpha_0, \beta}^{-p} S_\beta = \sum_{\alpha} \left(\frac{c_{\alpha, \beta}}{c_{\alpha_0, \beta}}\right)^p w^\alpha \in \mathcal{O}_K.$$
(If $f = 0$, this is simply $1$.) Reducing modulo $\mathfrak{m}_K$ gives
$$\widetilde{c_{\alpha_0, \beta}^{-p} S_\beta} = \sum_\alpha \widetilde{\left(\frac{c_{\alpha, \beta}}{c_{\alpha_0, \beta}}\right)}^p \widetilde{w}^\alpha \in \widetilde{K},$$
in which the coefficient of $\widetilde{w}^{\alpha_0}$ is $1 \ne 0$. Since $\widetilde{w}_1, \dots, \widetilde{w}_f$ are $p$-independent in $\widetilde{K}$, this residue is nonzero, so $|c_{\alpha_0, \beta}^{-p} S_\beta| = 1$ and hence $|S_\beta| = |c_{\alpha_0, \beta}|^p \in \Gamma^p$ (in particular $S_\beta \ne 0$).

For distinct $\beta, \beta' \in \{0, \dots, p-1\}^e$ with $S_\beta, S_{\beta'} \ne 0$, we cannot have $|S_\beta x^\beta| = |S_{\beta'} x^{\beta'}|$: otherwise $|x|^{\beta - \beta'} = |S_{\beta'}| / |S_\beta| \in \Gamma^p$, so $\prod_{i=1}^e |x_i|^{\beta_i - \beta'_i} \in \Gamma^p$, forcing $\beta_i \equiv \beta'_i \pmod p$ by $\mathbf{F}_p$-linear independence of $|x_1|, \dots, |x_e|$ in $\Gamma/\Gamma^p$, whence $\beta = \beta'$ (since $0 \le \beta_i, \beta'_i < p$). Therefore the nonempty set of nonzero terms $S_\beta x^\beta$ have pairwise distinct absolute values, contradicting $\sum_\beta S_\beta x^\beta = 0$ by the strict ultrametric inequality.

**Claim 3.2 (Extension to a $p$-basis):** Let $E$ be a field of characteristic $p$ in which every $p$-independent subset has cardinality at most $N < \infty$. Then every $p$-independent subset $S \subset E$ extends to a maximal $p$-independent subset $B \supset S$ ($|B| \le N$), and any maximal $p$-independent subset $B$ of $E$ is an absolute $p$-basis of $E$.

*Proof of Claim 3.2:* Existence of a maximal $p$-independent subset $B \supset S$ follows from the finite upper bound $N$. To show $E = E^p(B)$, take any $z \in E$ and suppose $z \notin E^p(B)$. Over $E$, $X^p - z^p = (X - z)^p$. Any monic factor $g(X) \in E^p(B)[X]$ of $X^p - z^p$ of degree $r$ ($1 \le r < p$) must equal $(X - z)^r = X^r - r z X^{r-1} + \dots$, whose $X^{r-1}$-coefficient is $-rz \in E^p(B)$; since $1 \le r < p$, $r \ne 0$ in $E$, forcing $z \in E^p(B)$, contradiction. Thus $X^p - z^p$ is irreducible over $E^p(B)$, so $[E^p(B)(z) : E^p(B)] = p$ and $1, z, \dots, z^{p-1}$ are linearly independent over $E^p(B)$. Combining this with the $E^p$-linear independence of the monomials in $B$, the monomials in $B \cup \{z\}$ are linearly independent over $E^p$, contradicting maximality of $B$. Hence $E = E^p(B)$.

**Construction of the normalized datum:**
By Lemma 2(2), $[K : K^p] = p^d$, so every $p$-independent subset of $K$ has size at most $d$.
- Applying Claim 3.1 with $e = 0$, every $p$-independent subset of $\widetilde{K}$ has size at most $d$. By Claim 3.2 applied to $E = \widetilde{K}$ and $S = \emptyset$, $\widetilde{K}$ has a finite absolute $p$-basis $\widetilde{W} = (\widetilde{w}_1, \dots, \widetilde{w}_f)$ with $f \le d$. Lift each $\widetilde{w}_j$ to $w_j \in \mathcal{O}_K^\times$ (so $|w_j| = 1$), obtaining $W = (w_1, \dots, w_f)$.
- Applying Claim 3.1 with $f = 0$, every $\mathbf{F}_p$-linearly independent subset of $\Gamma/\Gamma^p$ has size at most $d$, so $e := \dim_{\mathbf{F}_p}(\Gamma/\Gamma^p) \le d$. Choose elements $x = (x_1, \dots, x_e)$ in $K^\times$ whose absolute values form an $\mathbf{F}_p$-basis of $\Gamma/\Gamma^p$.
- By Claim 3.1, $(W, x)$ is $p$-independent in $K$ (so $f + e \le d$). By Claim 3.2 applied to $E = K$ and $S = (W, x)$, extend $(W, x)$ to an absolute $p$-basis $(W, x, t'')$ of $K$, where $t''$ has length $d - f - e$.
- Set $s_I = \emptyset$ and $s' = \emptyset$; by Lemma 1, $\emptyset$ is an absolute $p$-basis of $k$.
- Since $|\cdot|$ is trivial on $k$, the image of $k$ in $\widetilde{K}$ is a perfect subfield. By Lemma 2(1) applied to $\widetilde{K}/k$, the $p$-independent tuple $\widetilde{W}$ is algebraically independent over the image of $k$.

Thus $(\emptyset, \emptyset; W, x, t'')$ satisfies all five conditions of a normalized datum.

*(Remark on corank: By Lemma 2(1), $f = p\text{-deg}(\widetilde{K}) \le \operatorname{tr.deg}_k \widetilde{K}$. Because $\Gamma$ is torsion-free abelian, any $\operatorname{rat.rk}(\Gamma) + 1$ elements of $\Gamma$ satisfy a nontrivial $\mathbb{Z}$-linear relation; dividing out the highest common power of $p$ yields a nontrivial $\mathbf{F}_p$-linear relation in $\Gamma/\Gamma^p$, so $e = \dim_{\mathbf{F}_p}(\Gamma/\Gamma^p) \le \operatorname{rat.rk} \Gamma$. Consequently $|t''| = d - f - e \ge d - \operatorname{tr.deg}_k \widetilde{K} - \operatorname{rat.rk} \Gamma$, so classical positive corank implies positive $p$-corank $|t''| > 0$.)* $\square$

---

## Lemma 4 (Characterizations and Consequences of Boundedness of $k$-Derivations)

Let $b = (b_1, \dots, b_d)$ be any absolute $p$-basis (equivalently, by Lemma 2(3), separating transcendence basis) of $K/k$, and let $\partial_1, \dots, \partial_d \in \operatorname{Der}_k(K)$ be the dual $k$-derivations determined by $\partial_i(b_j) = \delta_{ij}$. The following are equivalent:
1. Every $k$-derivation $D \in \operatorname{Der}_k(K)$ is bounded: $\|D\| := \sup_{a \in K^\times} |D(a)|/|a| < \infty$.
2. Every absolute derivation $D \in \operatorname{Der}(K)$ is bounded.
3. Every $k$-derivation (equivalently, every absolute derivation) of $K$ is continuous for the valuation topology.
4. $\widehat{K}/K$ is separable; equivalently $[\widehat{K} : \widehat{K}^p] = [K : K^p] = p^d$; equivalently $b$ is an absolute $p$-basis of $\widehat{K}$.
5. There exists $C \ge 1$ such that every $x = \sum_{\alpha \in \{0, \dots, p-1\}^d} c_\alpha^p b^\alpha \in K$ satisfies $\max_\alpha |c_\alpha^p| |b^\alpha| \le C |x|$ (with explicit constant $C = \prod_{i=1}^d \max(1, \|\partial_i\| |b_i|)^{p-1}$).
6. For every $m \ge 1$, the unique $K^{p^m}$-expansion $x = \sum_{\gamma \in \{0, \dots, p^m - 1\}^d} d_\gamma^{p^m} b^\gamma$ satisfies $\max_\gamma |d_\gamma^{p^m}| |b^\gamma| \le C^{\frac{p^m - 1}{p - 1}} |x|$ for all $x \in K$.
7. The multivariate Hasse–Schmidt Taylor homomorphism $\Psi: K \to K[[T_1, \dots, T_d]]$ defined by $\Psi(b_i) = b_i + T_i$ and $\Psi(x) = \sum_{\beta \in \mathbb{Z}_{\ge 0}^d} D_\beta(x) T^\beta$ ($D_0 = \operatorname{id}_K$) has uniform positive convergence radii $\rho_i > 0$: specifically, with $\rho_i := |b_i| C^{-\frac{p}{p-1}} > 0$,
   $$|D_\beta(x)| \prod_{i=1}^d \rho_i^{\beta_i} \le |x| \qquad \text{for all } \beta \in \mathbb{Z}_{\ge 0}^d \text{ and all } x \in K.$$
   In particular, for every $T \in \Omega^d$ with $|T_i| < \rho_i$, $x \mapsto \Psi(x)(T)$ converges and defines an isometric $k$-algebra embedding $K \hookrightarrow \Omega$, and $\operatorname{dist}(b_i, \widehat{K}^p(b_{\ne i})) \ge \|\partial_i\|^{-1} > 0$ for each $i = 1, \dots, d$.

Furthermore, if (1)–(7) hold and $K/k$ has positive corank (either classical or $p$-corank), then $\Gamma = |K^\times|$ is non-discrete (hence dense in $\mathbb{R}_{>0}$).

### Proof

Note first that since $b = (b_1, \dots, b_d)$ is a separating transcendence basis of $K/k$, each $b_i \ne 0$, the partial derivatives $\partial/\partial b_i$ on $k(b)$ extend uniquely to $k$-derivations $\partial_i \in \operatorname{Der}_k(K)$ (for any $a \in K$ with minimal polynomial $P(X) = \sum c_j X^j \in k(b)[X]$, $P'(a) \ne 0$ and $\partial_i(a) = -(\sum \partial_i(c_j) a^j)/P'(a)$), $\partial_1, \dots, \partial_d$ form a $K$-basis of $\operatorname{Der}_k(K)$, and they commute pairwise (for any $i, j$, $[\partial_i, \partial_j] \in \operatorname{Der}_k(K)$ vanishes on $k(b)$, hence on the finite separable extension $K$).

**$(1) \iff (2)$:** Every derivation $D: K \to K$ in characteristic $p$ vanishes on $K^p$. Because $k$ is perfect, $k = k^p \subset K^p$, so $\operatorname{Der}(K) = \operatorname{Der}_k(K)$.

**$(1) \iff (3)$:** Boundedness immediately implies Lipschitz continuity. Conversely, if $D \in \operatorname{Der}_k(K)$ is continuous at $0$, choose $\delta > 0$ such that $|x| \le \delta \implies |D(x)| \le 1$. Since $|\cdot|$ is nontrivial, pick $\pi \in K^\times$ with $0 < |\pi| < 1$. For any $a \in K^\times$, choose $m \in \mathbb{Z}$ with $\delta |\pi|^p < |a| |\pi|^{pm} \le \delta$. Then $|a \pi^{pm}| \le \delta$, so $|D(a \pi^{pm})| \le 1$. Because $D$ is $K^p$-linear, $D(a \pi^{pm}) = \pi^{pm} D(a)$, whence $|D(a)| \le |\pi|^{-pm} < (\delta |\pi|^p)^{-1} |a|$. Thus $\|D\| \le (\delta |\pi|^p)^{-1} < \infty$.

**$(1) \implies (5)$:** Put $M_i := \max(1, \|\partial_i\| |b_i|) \ge 1$ and $C := \prod_{i=1}^d M_i^{p-1} \ge 1$. For $x = \sum_{\alpha \in \{0, \dots, p-1\}^d} c_\alpha^p b^\alpha \in K$, we prove $|c_\alpha^p| |b^\alpha| \le C |x|$ by downward induction on $|\alpha|_1 = \alpha_1 + \dots + \alpha_d$ from $d(p-1)$ to $0$. Applying $\partial^\alpha := \partial_1^{\alpha_1} \cdots \partial_d^{\alpha_d}$ (which vanishes on $K^p$):
$$\partial^\alpha(x) = \left(\prod_{i=1}^d \alpha_i!\right) c_\alpha^p + \sum_{\substack{\gamma \in \{0, \dots, p-1\}^d \\ \gamma > \alpha}} \left(\prod_{i=1}^d \frac{\gamma_i!}{(\gamma_i - \alpha_i)!}\right) c_\gamma^p b^{\gamma - \alpha},$$
where $\gamma > \alpha$ means $\gamma_i \ge \alpha_i$ for all $i$ and $\gamma \ne \alpha$. Since $0 \le \alpha_i < p$, $\alpha! := \prod_i \alpha_i! \not\equiv 0 \pmod p$, so $|\alpha!| = 1$, while every integer coefficient in the sum has absolute value $\le 1$. By the ultrametric inequality,
$$|c_\alpha^p| |b^\alpha| \le \max\left(|\partial^\alpha(x)| |b^\alpha|, \; \max_{\gamma > \alpha} |c_\gamma^p| |b^\gamma|\right).$$
Here $|\partial^\alpha(x)| |b^\alpha| \le \left(\prod_{i=1}^d (\|\partial_i\| |b_i|)^{\alpha_i}\right) |x| \le \left(\prod_{i=1}^d M_i^{p-1}\right) |x| = C |x|$, and by the induction hypothesis $|c_\gamma^p| |b^\gamma| \le C |x|$ for all $\gamma > \alpha$ (vacuously for $\alpha = (p-1, \dots, p-1)$). Thus $|c_\alpha^p| |b^\alpha| \le C |x|$.

**$(5) \implies (6)$:** Induct on $m \ge 1$. The case $m = 1$ is (5). Assuming (6) for $m$, write $x = \sum_{\alpha \in \{0, \dots, p-1\}^d} c_\alpha^p b^\alpha$ with $|c_\alpha^p| |b^\alpha| \le C |x|$, and expand each $c_\alpha = \sum_{\beta \in \{0, \dots, p^m-1\}^d} e_{\alpha, \beta}^{p^m} b^\beta$ with $|e_{\alpha, \beta}^{p^m}| |b^\beta| \le C^{\frac{p^m - 1}{p - 1}} |c_\alpha|$. Taking $p$-th powers gives $x = \sum_{\alpha, \beta} e_{\alpha, \beta}^{p^{m+1}} b^{\alpha + p\beta}$, where $\alpha + p\beta$ ranges bijectively over $\{0, \dots, p^{m+1}-1\}^d$ (uniqueness follows because $y \mapsto y^p$ is an isomorphism $K \to K^p$), and
$$|e_{\alpha, \beta}^{p^{m+1}}| |b^{\alpha + p\beta}| = (|e_{\alpha, \beta}^{p^m}| |b^\beta|)^p |b^\alpha| \le \left(C^{\frac{p^m - 1}{p - 1}}\right)^p |c_\alpha^p| |b^\alpha| \le C^{\frac{p^{m+1} - p}{p - 1} + 1} |x| = C^{\frac{p^{m+1} - 1}{p - 1}} |x|.$$

**$(6) \implies (7)$:** Existence and uniqueness of $\Psi: K \to K[[T_1, \dots, T_d]]$ follow from Hensel's lemma in the $(T_1, \dots, T_d)$-adically complete local ring $K[[T_1, \dots, T_d]]$: any nonzero $g(b) \in k[b]$ maps to $g(b + T)$ with constant term $g(b) \in K^\times$ (a unit in $K[[T_1, \dots, T_d]]$), and since $K/k(b)$ is finite separable, $K = k(b)(\theta)$ has a minimal polynomial $P(X) \in k(b)[X]$ with $P'(\theta) \ne 0$, so $(\Psi P)(Y) = 0$ has a unique solution $\Psi(\theta) \in K[[T_1, \dots, T_d]]$ with constant term $\theta$.

For $\beta = 0$, $D_0(x) = x$, so the inequality holds trivially. Fix $\beta \in \mathbb{Z}_{\ge 0}^d \setminus \{0\}$ and choose $m \ge 1$ such that $p^{m-1} \le |\beta|_\infty < p^m$. Write $x = \sum_{\gamma \in \{0, \dots, p^m - 1\}^d} d_\gamma^{p^m} b^\gamma$. Applying $\Psi$:
$$\Psi(x) = \sum_{\gamma \in \{0, \dots, p^m - 1\}^d} (\Psi(d_\gamma))^{p^m} \prod_{i=1}^d (b_i + T_i)^{\gamma_i}.$$
Since $(\Psi(d_\gamma))^{p^m} \in K[[T_1^{p^m}, \dots, T_d^{p^m}]]$ and $0 \le \beta_i < p^m$ for all $i$, only the constant term $d_\gamma^{p^m}$ of $(\Psi(d_\gamma))^{p^m}$ contributes to the coefficient of $T^\beta$. Hence
$$D_\beta(x) = \sum_{\substack{\gamma \in \{0, \dots, p^m - 1\}^d \\ \gamma \ge \beta}} d_\gamma^{p^m} \left(\prod_{i=1}^d \binom{\gamma_i}{\beta_i}\right) b^{\gamma - \beta}.$$
Using (6) and $p^m - 1 < p^m \le p |\beta|_\infty \le p |\beta|_1$ (with $C \ge 1$):
$$|D_\beta(x)| \le \max_{\gamma \ge \beta} |d_\gamma^{p^m}| |b^\gamma| |b|^{-\beta} \le C^{\frac{p^m - 1}{p - 1}} |b|^{-\beta} |x| \le \left(C^{\frac{p}{p - 1}}\right)^{|\beta|_1} |b|^{-\beta} |x| = |x| \prod_{i=1}^d \rho_i^{-\beta_i}.$$
If $T \in \Omega^d$ satisfies $|T_i| < \rho_i$ for all $i$, put $q := \max_i (|T_i|/\rho_i) < 1$. Then $|D_\beta(x) T^\beta| \le q^{|\beta|_1} |x| \to 0$ as $|\beta|_1 \to \infty$, so $\Psi(x)(T) = \sum_\beta D_\beta(x) T^\beta$ converges in the complete ultrametric field $\Omega$, defines a $k$-algebra homomorphism (ultrametric Cauchy products commute with evaluation), and satisfies $|\Psi(x)(T)| = |D_0(x)| = |x|$ by the strict ultrametric inequality.

**$(7) \implies (1)$:** Extracting the coefficient of $T_i$ in $\Psi(xy) = \Psi(x)\Psi(y)$ shows $D_{e_i} \in \operatorname{Der}_k(K)$ with $D_{e_i}(b_j) = \delta_{ij}$, so $D_{e_i} = \partial_i$. By (7), $\|\partial_i\| \le \rho_i^{-1} < \infty$. Since $\partial_1, \dots, \partial_d$ form a $K$-basis of $\operatorname{Der}_k(K)$, every $D = \sum_{i=1}^d a_i \partial_i \in \operatorname{Der}_k(K)$ has $\|D\| \le \max_i |a_i| \|\partial_i\| < \infty$.

**$(1) \implies (4)$ (and the distance lower bound):** By $(1) \implies (5)$, if $(x_n)$ is Cauchy in $K$ with $x_n = \sum_\alpha c_{n, \alpha}^p b^\alpha$, then $|c_{n,\alpha} - c_{m,\alpha}|^p |b^\alpha| = |c_{n,\alpha}^p - c_{m,\alpha}^p| |b^\alpha| \le C |x_n - x_m| \to 0$, so each $(c_{n,\alpha})$ converges in $\widehat{K}$ to some $c_\alpha \in \widehat{K}$, yielding $\lim x_n = \sum_\alpha c_\alpha^p b^\alpha \in \widehat{K}^p(b)$. Thus $\widehat{K} = \widehat{K}^p(b)$. Each $\partial_i$ extends uniquely by continuity to a bounded derivation $\widehat{\partial}_i: \widehat{K} \to \widehat{K}$ with $\|\widehat{\partial}_i\| = \|\partial_i\|$, $\widehat{\partial}_i(b_j) = \delta_{ij}$, and $\widehat{\partial}_i(\widehat{K}^p) = 0$. If $\sum_\alpha c_\alpha^p b^\alpha = 0$ with $c_\alpha \in \widehat{K}$ not all zero, pick $\beta$ of maximal $|\beta|_1$ with $c_\beta \ne 0$; applying $\widehat{\partial}^\beta$ yields $0 = \beta! c_\beta^p$, impossible. Hence $b$ is an absolute $p$-basis of $\widehat{K}$, $[\widehat{K} : \widehat{K}^p] = p^d = [K : K^p]$, and $K \otimes_{K^p} \widehat{K}^p \xrightarrow{\sim} \widehat{K}$, i.e., $\widehat{K}/K$ is separable. Furthermore, for any $y \in \widehat{K}^p(b_{\ne i})$, $\widehat{\partial}_i(y) = 0$, so $1 = |\widehat{\partial}_i(b_i - y)| \le \|\partial_i\| |b_i - y|$, whence $\operatorname{dist}(b_i, \widehat{K}^p(b_{\ne i})) \ge \|\partial_i\|^{-1} > 0$.

**$(4) \implies (1)$:** Assume $\widehat{K}/K$ is separable, i.e., $b$ is $p$-independent in $\widehat{K}$, so the $p^d$ monomials $b^\alpha$ ($\alpha \in \{0, \dots, p-1\}^d$) are linearly independent over $\widehat{K}^p$. Notice that $\widehat{K}^p$ is a complete nontrivially real-valued field (if $(a_n^p)$ is Cauchy in $\widehat{K}^p$, then $|a_n - a_m| = |a_n^p - a_m^p|^{1/p} \to 0$, so $a_n \to a \in \widehat{K}$ and $a_n^p \to a^p \in \widehat{K}^p$). On any finite-dimensional vector space $V$ over a complete nontrivially real-valued field $F$, all norms are equivalent (by induction on $N = \dim_F V$ with basis $v_1, \dots, v_N$: each hyperplane $W_i = \operatorname{span}_F(v_j : j \ne i)$ is complete by the induction hypothesis, hence closed in $V$, so $\delta_i := \inf_{w \in W_i} \|v_i - w\| > 0$, giving $|c_i| \le \delta_i^{-1} \|\sum c_j v_j\|$). Applying this to $V := \bigoplus_\alpha \widehat{K}^p b^\alpha \subset \widehat{K}$ over $F = \widehat{K}^p$ gives a constant $C \ge 1$ such that $\max_\alpha |c_\alpha^p| |b^\alpha| \le C |x|$ for all $x = \sum_\alpha c_\alpha^p b^\alpha \in V$, and in particular for all $x \in K \subset V$. Then for all $x \in K$,
$$|\partial_i(x)| = \left|\sum_{\alpha_i \ge 1} \alpha_i c_\alpha^p b^{\alpha - e_i}\right| \le |b_i|^{-1} \max_{\alpha_i \ge 1} |c_\alpha^p| |b^\alpha| \le C |b_i|^{-1} |x|,$$
so $\|\partial_i\| \le C |b_i|^{-1} < \infty$ for all $i$, proving (1).

**Non-discreteness of $\Gamma$ in positive corank:** Suppose for contradiction that $\Gamma$ is discrete. Since $|\cdot|$ is nontrivial and real-valued, $\Gamma = \langle |\pi| \rangle \cong \mathbb{Z}$ for some $\pi \in K^\times$ with $0 < |\pi| < 1$. Let $\widetilde{W} = (\widetilde{w}_1, \dots, \widetilde{w}_f)$ be an absolute $p$-basis of $\widetilde{K} = \widetilde{\widehat{K}}$ (Lemma 3), lifted to $W = (w_1, \dots, w_f) \subset \mathcal{O}_K^\times$. For any $u \in \mathcal{O}_{\widehat{K}}$, recursively set $u_0 := u$; given $u_r \in \mathcal{O}_{\widehat{K}}$ ($0 \le r < p$), write $\widetilde{u}_r = \sum_\alpha \widetilde{d}_{\alpha, r}^p \widetilde{w}^\alpha$ with $d_{\alpha, r} \in \mathcal{O}_{\widehat{K}}$ and set $u_{r+1} := \pi^{-1}(u_r - \sum_\alpha d_{\alpha, r}^p w^\alpha) \in \mathcal{O}_{\widehat{K}}$. Telescoping yields $u - \sum_{r=0}^{p-1} \sum_\alpha d_{\alpha, r}^p w^\alpha \pi^r = \pi^p u_p \in \pi^p \mathcal{O}_{\widehat{K}}$. Iterating this decomposition for any $a \in \mathcal{O}_{\widehat{K}}$ produces $d_{\alpha, r}^{(n)} \in \mathcal{O}_{\widehat{K}}$ ($n \ge 0$) with
$$a - \sum_{\alpha, r} \left(\sum_{n=0}^{N-1} d_{\alpha, r}^{(n)} \pi^n\right)^p w^\alpha \pi^r \in \pi^{pN} \mathcal{O}_{\widehat{K}}.$$
By completeness of $\widehat{K}$, $c_{\alpha, r} := \sum_{n=0}^\infty d_{\alpha, r}^{(n)} \pi^n$ converges in $\mathcal{O}_{\widehat{K}}$ and $a = \sum_{\alpha, r} c_{\alpha, r}^p w^\alpha \pi^r \in \widehat{K}^p(W, \pi)$. Scaling by $\pi^{pm}$ shows $\widehat{K} = \widehat{K}^p(W, \pi)$, so $[\widehat{K} : \widehat{K}^p] \le p^{f + 1}$. By (4), $[\widehat{K} : \widehat{K}^p] = p^d$, whence $d \le f + 1$. Since $\Gamma \cong \mathbb{Z}$, $\dim_{\mathbf{F}_p}(\Gamma/\Gamma^p) = 1 = \operatorname{rat.rk} \Gamma$, and by Lemma 3, $f + 1 = p\text{-deg}(\widetilde{K}) + \dim_{\mathbf{F}_p}(\Gamma/\Gamma^p) \le \operatorname{tr.deg}_k \widetilde{K} + \operatorname{rat.rk} \Gamma \le d$, forcing $d = f + 1 = \operatorname{tr.deg}_k \widetilde{K} + \operatorname{rat.rk} \Gamma$, contradicting positive corank (in either the classical or $p$-corank sense). Thus $\Gamma$ is non-discrete (and hence dense) in $\mathbb{R}_{>0}$. $\square$

---

## Lemma 5 (Automatic $k$-Linearity and Descent to $K[[T]]$)

Let $R \supset K$ be any commutative ring of characteristic $p$ (e.g., $R = K$ or $R = \Omega$), and let $\Phi: K \to R[[T]]$ be a ring homomorphism such that $\Phi(a) \equiv a \pmod{T R[[T]]}$ for all $a \in K$.
1. $\Phi(c) = c$ for all $c \in k$, so $\Phi$ is a $k$-algebra homomorphism.
2. If there exists an absolute $p$-basis $B = (b_1, \dots, b_d)$ of $K$ such that $\Phi(b_i) \in K[[T]]$ for each $i = 1, \dots, d$ (in particular, if $\Phi(b_i) \in K[T]$), then $\Phi(K) \subset K[[T]]$, and $B$ is a separating transcendence basis of $K/k$.

### Proof

**(1)** Fix $c \in k$ and any integer $n \ge 1$. Choose $m \ge 1$ with $p^m > n$. Since $k$ is perfect, there exists $b \in k$ with $b^{p^m} = c$. Write $\Phi(b) = b + T g(T)$ with $g(T) \in R[[T]]$. Since $\Phi$ is a ring homomorphism and $\operatorname{char}(R[[T]]) = p$,
$$\Phi(c) = \Phi(b^{p^m}) = (\Phi(b))^{p^m} = (b + T g(T))^{p^m} = b^{p^m} + T^{p^m} g(T)^{p^m} = c + T^{p^m} g(T)^{p^m}.$$
Because $p^m > n$, the coefficient of $T^n$ in $\Phi(c)$ vanishes. As $n \ge 1$ is arbitrary, $\Phi(c) = c$.

**(2)** By Lemma 2(3), $B = (b_1, \dots, b_d)$ is a separating transcendence basis of $K/k$. For any nonzero polynomial $g(X_1, \dots, X_d) \in k[X_1, \dots, X_d]$, part (1) yields $\Phi(g(b)) = g(\Phi(b)) \in K[[T]]$ with constant term $g(b) \in K^\times$, so $\Phi(g(b))$ is invertible in $K[[T]]$; its unique inverse in $R[[T]]$ therefore lies in $K[[T]]$. Hence $\Phi(k(B)) \subset K[[T]]$.

Now let $a \in K$. Because $K/k(B)$ is finite separable, let $P(X) = \sum_{j=0}^m c_j X^j \in k(B)[X]$ be the minimal polynomial of $a$ over $k(B)$, so $P(a) = 0$ and $P'(a) \ne 0$. Set $Q(X) := \sum_{j=0}^m \Phi(c_j) X^j \in K[[T]][X]$; then $Q(\Phi(a)) = \Phi(P(a)) = 0$. Write $\Phi(a) = \sum_{n=0}^\infty \alpha_n T^n$ ($\alpha_n \in R$), where $\alpha_0 = a \in K$. We prove $\alpha_n \in K$ by induction on $n \ge 0$. For $n \ge 1$, assume $\alpha_0, \dots, \alpha_{n-1} \in K$, set $A_{n-1}(T) := \sum_{r=0}^{n-1} \alpha_r T^r \in K[T]$, and write $\Phi(a) = A_{n-1}(T) + \alpha_n T^n + T^{n+1} h(T)$ with $h(T) \in R[[T]]$. Since $2n \ge n + 1$, Taylor expansion in $R[[T]]$ modulo $T^{n+1} R[[T]]$ gives
$$0 = Q(\Phi(a)) \equiv Q(A_{n-1}(T)) + Q'(A_{n-1}(T)) \cdot \alpha_n T^n \pmod{T^{n+1} R[[T]]}.$$
Here $Q(A_{n-1}(T)) \in K[[T]]$, so its coefficient $\beta_n$ of $T^n$ lies in $K$. Moreover, $Q'(A_{n-1}(T)) \equiv Q'(a) \equiv P'(a) \pmod{T R[[T]]}$, so the coefficient of $T^n$ in $Q'(A_{n-1}(T)) \cdot \alpha_n T^n$ is $P'(a) \alpha_n$. Comparing $T^n$-coefficients gives $\beta_n + P'(a) \alpha_n = 0$; since $P'(a) \in K^\times$, $\alpha_n = -\beta_n / P'(a) \in K$. By induction, $\Phi(a) \in K[[T]]$. $\square$

---

## Proof of `cor:c3-pf` from `thm:c3-pff` (under Interface Hypotheses (H1)–(H3))

Let $K/k$ be a finitely generated extension of a perfect field $k$ of characteristic $p > 0$ equipped with a nontrivial real valuation trivial on $k$, positive corank, and boundedness of each $k$-derivation.

1. **Setting up `thm:c3-pff`:** By Lemma 1, embed $k \subset K$ as valued subfields of a complete algebraically closed real-valued field $\Omega$ of characteristic $p$, and set $\kappa := k$ and $L := K$. Then $\kappa$ is Frobenius-finite, and $L/\kappa$ is finitely generated with a nontrivial valuation trivial on $\kappa$.
2. **Normalized datum:** By Lemma 3, $(\emptyset, \emptyset; W, x, t'')$ is a normalized datum for $\kappa \subset L$.
3. **Thickness and positive corank:** By Lemma 4, boundedness of each $k$-derivation of $K$ implies all equivalent conditions (1)–(7) (boundedness of all absolute derivations, separability of $\widehat{K}/K$, bounded $K^{p^m}$-projections, uniform positive convergence polydisk of the Hasse–Schmidt Taylor map, and positive distance $\operatorname{dist}(b_i, \widehat{K}^p(b_{\ne i})) > 0$), as well as non-discreteness of $\Gamma$. Under (H1) and (H3), both thickness `\eqref{eq:pf-thickness}` and positive corank hold for $\kappa \subset L \subset \Omega$.
4. **Applying `thm:c3-pff`:** By `thm:c3-pff`, the family of `Definition~\ref{def:c2-pff-main-family}` exists on $L = K$, including polynomiality on an absolute $p$-basis $B$ of $K$.
5. **Passing to the perfect-ground conclusion:** By (H2), this family yields a ring homomorphism $\Phi: K \to K[[T]]$ (or $\Phi: K \to \Omega[[T]]$ with $\Phi(B) \subset K[T]$) satisfying `\eqref{eq:pf-constant}--\eqref{eq:pf-exits}`, including $\Phi(a) \equiv a \pmod T$ for all $a \in K$. By Lemma 5(1), $\Phi$ fixes $k$ pointwise and is therefore a $k$-algebra map. By Lemma 5(2) (and Lemma 2(3)), $\Phi$ maps $K$ into $K[[T]]$, and the absolute $p$-basis $B$ on which $\Phi$ has polynomial images is a separating transcendence basis of $K/k$. $\square$

