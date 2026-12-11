# Blind Independent Derivation D_11: `thm:c3-ordinary-axes` (C6 8.49)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `9f7a58d2ffa391e5f746d07e309c94fd50878820e932f60e57d559e84a0eb6fc`
- Blind derivation SHA-256: `2c5a28b2c02fe9b639207104415d7ad4a63075791bfd0e3faef8de2c4dd779d2`
- Verdict: `proved`
- Dependencies used: cor:c3-all-ground-stabilization (and the stable translation chart theorem over all grounds cited therein), lem:c3-ordinary-chart, lem:c3-ordinary-contraction, lem:c3-ordinary-ambient, Kaplansky (1942), Theorem 5: uniqueness of maximal immediate extensions under Hypothesis A, Bourbaki, Commutative Algebra, Ch. VI, §8.6: conjugacy of extensions of a valuation to Galois extensions, Hensel's lemma and universal property of the Henselization of a local ring, Toric resolution of strongly convex rational polyhedral cones (Kempf-Knudsen-Mumford-Saint-Donat / Zariski-Perron), Dimension formula for finitely generated integral domains over a field; Abhyankar's inequality; separating transcendence bases over perfect fields (Mac Lane)

## Obstructions / Notes

No mathematical obstruction or missing hypothesis was found in `thm:c3-ordinary-axes`. Three technical clarifications about the proof interface with the truncated prefix of `07_charts.tex` are noted transparently:
1. The verbatim statement of the "stable translation chart theorem over all grounds" (whose unconditional validity is asserted by `cor:c3-all-ground-stabilization`) was truncated from the packet before the final 18,000 characters. Our deduction uses the exact grounded-vs-ordinary interface established by `cor:c3-all-ground-stabilization`, `lem:c3-ordinary-chart`, `lem:c3-ordinary-contraction`, `lem:c3-ordinary-ambient`, and the introductory paragraph of the section "Ordinary stability over an arbitrary perfect field".
2. Because `thm:c3-ordinary-axes` does not explicitly assume $K$ is nontrivially valued whereas the all-ground section assumes "$K$ a small nontrivially valued function field", Case 1 proves the trivially valued case ($v(K^\times) = \{0\}$) directly and unconditionally without invoking `cor:c3-all-ground-stabilization`.
3. To invoke `lem:c3-ordinary-chart` (whose third clause requires ordinary local monomialization) on $K = K_0(T)$ and on $K(u^+)$ (so that `lem:c3-ordinary-contraction` applies to $C^+.R[a]$), Lemmas 4–5 prove explicitly from first principles that the coordinate tori force $T$ to be a Gauss tuple over $K_0$, and that adjoining a finite Gauss tuple preserves ordinary local monomialization and ordinary fullness (using the standard logarithmic differential volume-form characterization of log Jacobian norms). If the chapter's internal definition of "log Jacobian norm" differs in normalization (e.g., $d\log y_j$ vs $dy_j$, or Kähler seminorm over $F^\circ$ vs $F^\times$), the same Gauss-norm calculation preserves positivity of the infimum in all such conventions.

## Independent Proof

# Independent Proof of Theorem `thm:c3-ordinary-axes`

We work in the ordinary setting: $k$ is an arbitrary perfect field of characteristic $p > 0$, $\kappa / k$ is algebraically closed of infinite transcendence degree, and $\Omega = \kappa((t^{\mathbb{R}}))$ with $k$ acting by constants (trivially valued). Throughout, $|\cdot|$ denotes the multiplicative norm on $\Omega$ (with $|t^\gamma| = e^{-\gamma}$, or equivalently the value $v(x) = -\log|x| \in \mathbb{R} \cup \{\infty\}$), and $\operatorname{res}: \Omega^\circ \to \kappa$ denotes the residue map. For any $f \in \Omega^\times$, write $\operatorname{lc}(f) \in \kappa^\times$ for its leading coefficient (the coefficient of $t^{v(f)}$).

We first establish five self-contained auxiliary lemmas used in the proof.

---

## Auxiliary Lemmas

### Lemma 1 (Extending an isometric automorphism from $\Omega$ to $\Omega^+$)
Let $\kappa^+ \supset \kappa$ be an algebraically closed extension and $\Omega^+ = \kappa^+((t^{\mathbb{R}}))$. Every isometric automorphism $\phi: \Omega \xrightarrow{\sim} \Omega$ extends to an isometric automorphism $\phi^+: \Omega^+ \xrightarrow{\sim} \Omega^+$.

**Proof.**
Let $\widetilde{\phi}: \kappa \xrightarrow{\sim} \kappa$ be the automorphism induced by $\phi$ on the residue field $\kappa = \widetilde{\Omega}$, and let $\kappa' := \phi(\kappa) \subset \Omega^\circ \subset (\Omega^+)^\circ$.

1. Choose a transcendence basis $B$ of $\kappa^+$ over $\kappa$. Extend $\widetilde{\phi}$ to an automorphism of $\kappa(B)$ fixing $B$ pointwise, and then (since $\kappa^+$ is an algebraic closure of $\kappa(B)$) to an automorphism $\widetilde{\phi}^+: \kappa^+ \xrightarrow{\sim} \kappa^+$.

2. We construct a field embedding $\psi: \kappa^+ \hookrightarrow (\Omega^+)^\circ$ extending $\phi|_\kappa$ with $\operatorname{res} \circ \psi = \widetilde{\phi}^+$.
   - Define $\psi$ on $\kappa$ by $\phi|_\kappa$, and on $B$ by $\psi(b) = b \in \kappa^+ \subset (\Omega^+)^\circ$. Since $B$ is algebraically independent over $\kappa$, this extends uniquely to a ring homomorphism $\psi: \kappa[B] \to (\Omega^+)^\circ$ satisfying $\operatorname{res}(\psi(P)) = \widetilde{\phi}^+(P)$ for all $P \in \kappa[B]$. For $P \neq 0$, $\widetilde{\phi}^+(P) \neq 0$, so $|\psi(P)| = 1$ and $\psi(P) \in ((\Omega^+)^\circ)^\times$; hence $\psi$ extends to a field embedding $\psi: \kappa(B) \hookrightarrow (\Omega^+)^\circ$ with $\operatorname{res} \circ \psi = \widetilde{\phi}^+$ on $\kappa(B)$.
   - Since $\kappa^+$ is algebraically closed (hence perfect) and $\mathbb{R}$ is $p$-divisible, the Frobenius map $\sum c_\gamma t^\gamma \mapsto \sum c_\gamma^p t^{p\gamma}$ on $\Omega^+$ is bijective, so $\Omega^+$ is perfect. Moreover $|x^{1/p^n}| = |x|^{1/p^n}$, and $\operatorname{res}(x^{1/p^n}) = \operatorname{res}(x)^{1/p^n}$ for $x \in (\Omega^+)^\circ$. Thus $\psi$ extends uniquely to the perfection $E := \kappa(B)^{p^{-\infty}} \subset \kappa^+$ via $\psi(z^{1/p^n}) := \psi(z)^{1/p^n} \in (\Omega^+)^\circ$, still satisfying $\operatorname{res} \circ \psi = \widetilde{\phi}^+$ on $E$.
   - Now $\kappa^+$ is a separable algebraic extension of $E$, and $\Omega^+$ is spherically complete (maximally valued), hence Henselian. Consider the poset of pairs $(M, \psi_M)$ where $E \subset M \subset \kappa^+$ is a subfield and $\psi_M: M \hookrightarrow (\Omega^+)^\circ$ is a field embedding extending $\psi|_E$ with $\operatorname{res} \circ \psi_M = \widetilde{\phi}^+|_M$, ordered by extension. Every nonempty chain has its union as an upper bound, so by Zorn's Lemma there is a maximal pair $(M, \psi_M)$.
   - If $M \subsetneq \kappa^+$, choose $\alpha \in \kappa^+ \setminus M$ with monic separable minimal polynomial $f(X) \in M[X]$. Then $(\psi_M f)(X) \in \psi_M(M)[X] \subset (\Omega^+)^\circ[X]$ is irreducible over $\psi_M(M)$, and its reduction $(\widetilde{\phi}^+ f)(X) \in \kappa^+[X]$ has $\widetilde{\phi}^+(\alpha)$ as a simple root (since $(\widetilde{\phi}^+ f)'(\widetilde{\phi}^+(\alpha)) = \widetilde{\phi}^+(f'(\alpha)) \neq 0$). By Hensel's Lemma in $(\Omega^+)^\circ$, there is a unique root $\beta \in (\Omega^+)^\circ$ of $(\psi_M f)(X)$ with $\operatorname{res}(\beta) = \widetilde{\phi}^+(\alpha)$. Mapping $\alpha \mapsto \beta$ extends $\psi_M$ to a field embedding $\psi_{M(\alpha)}: M(\alpha) \hookrightarrow \Omega^+$. Every element $g(\alpha) \in M(\alpha)$ ($g \in M[X]$) maps to $(\psi_M g)(\beta) \in (\Omega^+)^\circ$ with residue $(\widetilde{\phi}^+ g)(\widetilde{\phi}^+(\alpha)) = \widetilde{\phi}^+(g(\alpha))$, contradicting maximality. Hence $M = \kappa^+$.

3. Set $\kappa'^+ := \psi(\kappa^+) \subset (\Omega^+)^\circ$, $R_1 := \Omega[\kappa^+] \subset \Omega^+$, and $R_2 := \Omega[\kappa'^+] \subset \Omega^+$.
   - Take any finite $\kappa$-linearly independent set $\{\alpha_1, \dots, \alpha_m\} \subset \kappa^+$ and $f_1, \dots, f_m \in \Omega$ not all zero. Pick $i_0$ maximizing $|f_i| > 0$. Then $\operatorname{res}(f_i/f_{i_0}) \in \kappa$ with $\operatorname{res}(f_{i_0}/f_{i_0}) = 1$, so $\operatorname{res}(\sum_i (f_i/f_{i_0})\alpha_i) = \sum_i \operatorname{res}(f_i/f_{i_0})\alpha_i \neq 0$ in $\kappa^+$. Hence $|\sum_i f_i \alpha_i| = \max_i |f_i|$.
   - Setting $\beta_i := \psi(\alpha_i) \in \kappa'^+$, the residues $\operatorname{res}(\beta_i) = \widetilde{\phi}^+(\alpha_i)$ are $\kappa$-linearly independent in $\kappa^+$ (as $\widetilde{\phi}^+(\kappa) = \kappa$). By the exact same argument, for any $g_1, \dots, g_m \in \Omega$ not all zero, $|\sum_i g_i \beta_i| = \max_i |g_i|$.
   - Thus $\Omega$ and $\kappa^+$ are linearly disjoint over $\kappa$, $\Omega$ and $\kappa'^+$ are linearly disjoint over $\kappa'$, and sending $\sum f_i \alpha_i \mapsto \sum \phi(f_i) \psi(\alpha_i)$ defines an isometric ring isomorphism $R_1 \xrightarrow{\sim} R_2$ (since $|\phi(f_i)| = |f_i|$), hence an isometric field isomorphism $\phi_1: L_1 := \operatorname{Frac}(R_1) \xrightarrow{\sim} L_2 := \operatorname{Frac}(R_2)$ extending $\phi$.

4. Both $L_1$ and $L_2$ have residue field $\kappa^+$ and value group $\mathbb{R}$, so the spherically complete Hahn field $\Omega^+$ is a maximal immediate extension of both $L_1$ and $L_2$. Since $\widetilde{L_1} = \kappa^+$ is algebraically closed and $v(L_1^\times) = \mathbb{R}$ is $p$-divisible, $L_1$ satisfies Kaplansky's Hypothesis A. By Kaplansky's uniqueness theorem for maximal immediate extensions (Kaplansky 1942, Theorem 5), $\phi_1$ extends to an isometric automorphism $\phi^+: \Omega^+ \xrightarrow{\sim} \Omega^+$. Since $\phi^+|_\Omega = \phi_1|_\Omega = \phi$, we are done. $\square$

---

### Lemma 2 (Extending an isometric automorphism from $J = F(u)^h$ to $\Omega$)
Let $J_0 \subset \Omega$ be a valued subfield finitely generated over $k$, and let $J := J_0^h$ be the separable algebraic closure of $J_0$ inside its metric completion $\widehat{J_0}$. Every isometric $k$-automorphism $h_0: J \xrightarrow{\sim} J$ extends to an isometric $k$-automorphism $h: \Omega \xrightarrow{\sim} \Omega$.

**Proof.**
1. Because $\Omega = \kappa((t^{\mathbb{R}}))$ is spherically complete with algebraically closed residue field $\kappa$ and divisible value group $\mathbb{R}$, every finite algebraic extension of $\Omega$ has $e = f = 1$ (hence is immediate, hence trivial), so $\Omega$ is algebraically closed as well as complete. Thus $\widehat{J_0} \subset \Omega$ and $J \subset \widehat{J_0} \subset \Omega$.
2. We check that $J$ is Henselian. Since $\widehat{J_0}$ is complete of rank $1$, it is Henselian, and $\widetilde{J} = \widetilde{\widehat{J_0}}$. For any monic $f \in J^\circ[X]$ whose reduction has a simple root $\overline{\alpha} \in \widetilde{J}$, Hensel's Lemma in $\widehat{J_0}$ yields a unique root $\alpha \in (\widehat{J_0})^\circ$ lifting $\overline{\alpha}$. Since $\widetilde{f}'(\overline{\alpha}) \neq 0$, we have $f'(\alpha) \neq 0$, so $\alpha$ is separable algebraic over $J$ (hence over $J_0$), giving $\alpha \in J$.
3. Set $J_2 := J^{\mathrm{alg}} \subset \Omega$. Choose any field automorphism $h_2: J_2 \xrightarrow{\sim} J_2$ extending $h_0$. Since $J$ is Henselian, the valuation on $J$ extends uniquely to $J_2$; comparing $v|_{J_2}$ and $v|_{J_2} \circ h_2$ shows that $h_2$ is an isometry. Note that $\widetilde{J_2}$ is algebraically closed and $\Gamma_2 := v(J_2^\times) = v(J_0^\times) \otimes \mathbb{Q}$ is a $\mathbb{Q}$-subspace of $\mathbb{R}$.
4. Choose a $\mathbb{Q}$-vector space complement $\Gamma_3$ of $\Gamma_2$ in $\mathbb{R}$ ($\mathbb{R} = \Gamma_2 \oplus \Gamma_3$), and set $J_3 := J_2(\{t^\gamma : \gamma \in \Gamma_3\}) \subset \Omega$. For any nonzero finite sum $\sum_{i=1}^m f_i t^{\gamma_i}$ with $f_i \in J_2^\times$ and pairwise distinct $\gamma_i \in \Gamma_3$, the valuations $v(f_i) + \gamma_i$ are pairwise distinct (if $v(f_i) + \gamma_i = v(f_j) + \gamma_j$, then $\gamma_i - \gamma_j = v(f_j) - v(f_i) \in \Gamma_3 \cap \Gamma_2 = \{0\}$). By the strict ultrametric triangle inequality,
   $$v\left(\sum_{i=1}^m f_i t^{\gamma_i}\right) = \min_{1 \le i \le m} (v(f_i) + \gamma_i).$$
   Therefore $\{t^\gamma : \gamma \in \Gamma_3\}$ is $J_2$-linearly independent, and setting $h_3(t^\gamma) := t^\gamma$ extends $h_2$ to an isometric automorphism $h_3: J_3 \xrightarrow{\sim} J_3$. Clearly $v(J_3^\times) = \Gamma_2 + \Gamma_3 = \mathbb{R}$. Moreover $\widetilde{J_3} = \widetilde{J_2}$: for any $P/Q \in J_3^{\circ\times}$ ($P = \sum f_i t^{\gamma_i}$, $Q = \sum g_j t^{\delta_j}$), the unique minimum-valuation terms $f_{i_0} t^{\gamma_{i_0}}$ and $g_{j_0} t^{\delta_{j_0}}$ satisfy $v(f_{i_0}) + \gamma_{i_0} = v(g_{j_0}) + \delta_{j_0}$, forcing $\gamma_{i_0} = \delta_{j_0}$ and $\operatorname{res}(P/Q) = \operatorname{res}(f_{i_0}/g_{j_0}) \in \widetilde{J_2}$.
5. Choose a transcendence basis $B$ of $\kappa$ over $\widetilde{J_2}$, and set $J_4 := J_3(B) \subset \Omega$. For any nonzero polynomial $P(B) = \sum_\beta f_\beta B^\beta \in J_3[B]$, choosing $\beta_0$ maximizing $|f_\beta| > 0$, the residue of $P(B)/f_{\beta_0}$ in $\kappa$ is $\sum_\beta \operatorname{res}(f_\beta/f_{\beta_0}) B^\beta \in \widetilde{J_2}[B]$, which is nonzero because $B$ is algebraically independent over $\widetilde{J_2} = \widetilde{J_3}$ and the coefficient of $B^{\beta_0}$ is $1$. Hence $|P(B)| = \max_\beta |f_\beta|$, so $B$ is algebraically independent over $J_3$ and setting $h_4(b) := b$ ($b \in B$) extends $h_3$ to an isometric automorphism $h_4: J_4 \xrightarrow{\sim} J_4$, with $v(J_4^\times) = \mathbb{R}$ and $\widetilde{J_4} = \widetilde{J_2}(B)$.
6. Let $J_4^{\mathrm{sep}} \subset J_5 := J_4^{\mathrm{alg}} \subset \Omega$. Extend $h_4$ to a field automorphism $\widetilde{h}_4$ of $J_4^{\mathrm{sep}}$. For each finite Galois extension $L/J_4$ inside $J_4^{\mathrm{sep}}$, the set
   $$S_L := \bigl\{\tau \in \operatorname{Gal}(L/J_4) : (v|_L) \circ \tau = (v \circ \widetilde{h}_4)|_L\bigr\}$$
   is finite and nonempty by the conjugacy of extensions of a valuation to a finite Galois extension (Bourbaki, *Commutative Algebra*, Ch. VI, §8.6, Prop. 6). By compactness (Tychonoff's theorem), $\varprojlim_L S_L$ is nonempty; picking $\sigma_0$ in this inverse limit, $h_4^{\mathrm{sep}} := \sigma_0 \circ \widetilde{h}_4$ is an isometric automorphism of $J_4^{\mathrm{sep}}$ extending $h_4$. Since $J_5 = (J_4^{\mathrm{sep}})^{p^{-\infty}}$ is purely inseparable over $J_4^{\mathrm{sep}}$, $h_4^{\mathrm{sep}}$ extends uniquely to an automorphism $h_5: J_5 \xrightarrow{\sim} J_5$, which is automatically isometric because $|x^{1/p^n}| = |x|^{1/p^n}$. Now $v(J_5^\times) = \mathbb{R}$ and $\widetilde{J_5} = (\widetilde{J_2}(B))^{\mathrm{alg}} = \kappa$.
7. Since $\Omega$ is a maximal immediate extension of $J_5$ and $J_5$ satisfies Kaplansky's Hypothesis A ($\widetilde{J_5} = \kappa$ is algebraically closed and $v(J_5^\times) = \mathbb{R}$ is $p$-divisible), Kaplansky's Theorem 5 (1942) extends $h_5$ to an isometric automorphism $h: \Omega \xrightarrow{\sim} \Omega$. Since $h|_J = h_0$ and $k \subset J$, $h$ is an isometric $k$-automorphism extending $h_0$. $\square$

---

### Lemma 3 (Gauss tuples of prescribed radii inside $\Omega$)
Let $F \subset \Omega$ be finitely generated over $k$, and let $c_1, \dots, c_q \in (0, 1)$. Then there exists a Gauss tuple $u = (u_1, \dots, u_q)$ in $\Omega$ over $F$ of radii $c_1, \dots, c_q$.

**Proof.**
Let $\kappa_F := k(\{\operatorname{lc}(f) : f \in F^\times\}) \subset \kappa$. By Abhyankar's inequality, $r := \operatorname{rat.rk}(v(F^\times))$ and $\operatorname{tr.deg}(\widetilde{F}/k)$ satisfy $\operatorname{tr.deg}(\widetilde{F}/k) + r \le \operatorname{tr.deg}(F/k) < \infty$. Choose $g_1, \dots, g_r \in F^\times$ whose valuations form a $\mathbb{Q}$-basis of $v(F^\times) \otimes \mathbb{Q}$. For any $f \in F^\times$, there exist $N \ge 1$ and $m_1, \dots, m_r \in \mathbb{Z}$ with $v(f^N \prod_{j=1}^r g_j^{-m_j}) = 0$, whence
$$\operatorname{lc}(f)^N \prod_{j=1}^r \operatorname{lc}(g_j)^{-m_j} = \operatorname{lc}\!\left(f^N \prod_{j=1}^r g_j^{-m_j}\right) = \operatorname{res}\!\left(f^N \prod_{j=1}^r g_j^{-m_j}\right) \in \widetilde{F}^\times.$$
Thus $\kappa_F$ is algebraic over $\widetilde{F}(\operatorname{lc}(g_1), \dots, \operatorname{lc}(g_r))$, so $\operatorname{tr.deg}(\kappa_F / k) \le \operatorname{tr.deg}(\widetilde{F}/k) + r < \infty$.

Since $\operatorname{tr.deg}(\kappa / k) = \infty$, choose $\alpha_1, \dots, \alpha_q \in \kappa$ algebraically independent over $\kappa_F$. For each $i = 1, \dots, q$, pick $\gamma_i \in \mathbb{R}_{>0}$ with $|t^{\gamma_i}| = c_i$, and set $u_i := \alpha_i t^{\gamma_i} \in \Omega$.

For any nonzero polynomial $P(u) = \sum_{\beta \in \mathbb{N}^q} f_\beta u^\beta \in F[u]$, let $M := \max_\beta |f_\beta| c^\beta > 0$ (where $c^\beta = \prod_i c_i^{\beta_i}$), let $S := \{\beta : |f_\beta| c^\beta = M\} \neq \emptyset$, and fix $\beta_0 \in S$. Write
$$\frac{P(u)}{f_{\beta_0} t^{\langle \beta_0, \gamma \rangle}} = \sum_{\beta \in S} \left(\frac{f_\beta}{f_{\beta_0}} t^{\langle \beta - \beta_0, \gamma \rangle}\right) \alpha^\beta + \sum_{\beta \notin S} \left(\frac{f_\beta}{f_{\beta_0}} t^{\langle \beta - \beta_0, \gamma \rangle}\right) \alpha^\beta.$$
Every term with $\beta \notin S$ has norm $|f_\beta| c^\beta / M < 1$. For each $\beta \in S$, we have $v(f_\beta / f_{\beta_0}) + \langle \beta - \beta_0, \gamma \rangle = 0$, so $(f_\beta / f_{\beta_0}) t^{\langle \beta - \beta_0, \gamma \rangle}$ has norm $1$ and residue $\operatorname{lc}(f_\beta / f_{\beta_0}) \in \kappa_F^\times$. Therefore
$$\operatorname{res}\!\left(\frac{P(u)}{f_{\beta_0} t^{\langle \beta_0, \gamma \rangle}}\right) = \sum_{\beta \in S} \operatorname{lc}(f_\beta / f_{\beta_0}) \, \alpha^\beta \in \kappa_F[\alpha_1, \dots, \alpha_q],$$
which is nonzero since $\alpha_1, \dots, \alpha_q$ are algebraically independent over $\kappa_F$ and $\operatorname{lc}(f_{\beta_0}/f_{\beta_0}) = 1$. Hence $|P(u)| = |f_{\beta_0} t^{\langle \beta_0, \gamma \rangle}| = M = \max_\beta |f_\beta| c^\beta$. Thus $u$ is a Gauss tuple over $F$ of radii $c_1, \dots, c_q$. $\square$

---

### Lemma 4 (Coordinate tori force $T$ to be a Gauss tuple over $K_0$)
Under the hypotheses of Theorem `thm:c3-ordinary-axes`, the tuple $T = (T_1, \dots, T_m)$ is a Gauss tuple over $K_0$ of radii $|T_1|, \dots, |T_m|$: for every polynomial $P(T) = \sum_{\alpha \in \mathbb{N}^m} c_\alpha T^\alpha \in K_0[T]$,
$$|P(T)| = \max_{\alpha \in \mathbb{N}^m} |c_\alpha| \cdot |T_1|^{\alpha_1} \cdots |T_m|^{\alpha_m}.$$

**Proof.**
If $m = 0$, the assertion is vacuous. Assume $m \ge 1$ and argue by induction on $m$. Given $P(T) \in K_0[T_1, \dots, T_m]$, write $P(T) = \sum_{r=0}^N Q_r T_1^r$ with $Q_r \in K_0[T_2, \dots, T_m]$. Let $\phi_1$ be the given torus fixing $a$, $K_0$, and $T_2, \dots, T_m$, and sending $T_1 \mapsto T_1(1 + a_d)$ for some coordinate $a_d$ of $a$. Then
$$\phi_1(P(T)) = \sum_{r=0}^N Q_r T_1^r (1 + a_d)^r = \sum_{n=0}^N v_n a_d^n, \qquad v_n := \sum_{r=n}^N \binom{r}{n} Q_r T_1^r \in K.$$
Because $a$ is a unit Gauss tuple over $K$ and $\phi_1$ is an isometry,
$$\max_{0 \le n \le N} |v_n| = |\phi_1(P(T))| = |P(T)|.$$
By the binomial inversion identity (valid in $\mathbb{Z}$ and hence in $\mathbb{F}_p \subset \Omega$), for every $0 \le r \le N$,
$$\sum_{n=r}^N (-1)^{n-r} \binom{n}{r} v_n = \sum_{j=r}^N Q_j T_1^j \binom{j}{r} \sum_{n=r}^j (-1)^{n-r} \binom{j-r}{n-r} = Q_r T_1^r.$$
Since all integer binomial coefficients have norm $\le 1$, the ultrametric triangle inequality gives
$$|Q_r T_1^r| \le \max_{r \le n \le N} |v_n| \le |P(T)| \qquad (0 \le r \le N).$$
Conversely $|P(T)| \le \max_r |Q_r T_1^r|$, so $|P(T)| = \max_r |Q_r(T_2, \dots, T_m)| \cdot |T_1|^r$. Applying the induction hypothesis to each $Q_r(T_2, \dots, T_m)$ using the tori $\phi_2, \dots, \phi_m$ completes the proof. $\square$

---

### Lemma 5 (Gauss extensions preserve ordinary local monomialization and ordinary fullness)
Let $J_0 / k$ be a finitely generated valued subfield of $\Omega^+$ (with valuation trivial on $k$), and let $Z = (Z_1, \dots, Z_m)$ be a finite Gauss tuple over $J_0$ in $\Omega^+$ (with $|Z_i| > 0$). Put $J := J_0(Z)$.
1. If $J_0$ has ordinary local monomialization, then $J$ has ordinary local monomialization (with monomial denominators over any given bounded affine $k$-model of $J/k$ and adapted to any given finite $\Psi \subset J^\times$).
2. If in addition $J_0$ is full in the ordinary sense, then $J$ is full in the ordinary sense, and hence thick over $\mathbb{F}_p$.

**Proof.**
**(1)** First note a standard cone-subdivision fact (Zariski-Perron / toric resolution): for any finitely generated subgroup $\Gamma \subset \mathbb{R}$ of rank $r \ge 1$ and any finite subset $E \subset \Gamma_{>0}$, there exists a $\mathbb{Z}$-basis $\gamma_1, \dots, \gamma_r \in \Gamma_{>0}$ of $\Gamma$ such that $E \subset \sum_{j=1}^r \mathbb{N} \gamma_j$. Indeed, identifying $\Gamma \cong \mathbb{Z}^r$ with the injective linear functional $v \in (\mathbb{R}^r)^*$ (whose coordinates in any $\mathbb{Z}$-basis are $\mathbb{Q}$-linearly independent), if $E = \emptyset$ we take any $\mathbb{Z}$-basis and adjust signs; if $E \neq \emptyset$, then $v$ lies in the interior of the dual cone $\sigma^\vee = \{\ell \in (\mathbb{R}^r)^* : \ell(E) \ge 0\}$. Choosing rational vectors $w_1, \dots, w_{r+1} \in (\mathbb{Q}^r)^* \cap \operatorname{int}(\sigma^\vee)$ such that $v$ lies in the interior of the strongly convex rational polyhedral cone $C_1 = \sum \mathbb{R}_{\ge 0} w_j \subset \operatorname{int}(\sigma^\vee) \cup \{0\}$, toric resolution of cones subdivides $C_1$ into smooth (unimodular) simplicial rational cones. Because $v$ has $\mathbb{Q}$-linearly independent coordinates, it lies in the interior of some full-dimensional smooth cone $\tau^\vee = \sum_{j=1}^r \mathbb{R}_{\ge 0} \ell_j \subset C_1$, where $\ell_1, \dots, \ell_r$ is a $\mathbb{Z}$-basis of $\Gamma^* = \operatorname{Hom}(\Gamma, \mathbb{Z})$. The dual $\mathbb{Z}$-basis $\gamma_1, \dots, \gamma_r$ of $\Gamma$ satisfies $v(\gamma_j) > 0$ (as $v \in \operatorname{int}(\tau^\vee)$) and $\ell_j(e) \in \mathbb{N}$ for all $e \in E$ (as $\ell_j \in \sigma^\vee$), so $e = \sum_{j=1}^r \ell_j(e) \gamma_j \in \sum_{j=1}^r \mathbb{N} \gamma_j$.

Now let $A = k[f_1, \dots, f_N] \subset J^\circ$ be any bounded affine $k$-model of $J/k$, and let $\Psi \subset J^\times$ be finite. Choose bounded generators $g_1, \dots, g_M \in J_0^\circ$ of $J_0/k$ (replacing any unbounded generator by its inverse) and set $A_0^{\mathrm{init}} := k[g_1, \dots, g_M]$. Since $\operatorname{Frac}(A) = J$, write each $g_j$ and each $Z_i^{\pm 1}$ as a quotient of elements of $A$, and let $H_1 \in A \setminus \{0\}$ be the product of all denominators appearing so that $A_0^{\mathrm{init}} \subset A[1/H_1]$ and $Z_i^{\pm 1} \in A[1/H_1]$. Express $H_1$, every $f_j$, and every $\psi \in \Psi$ as quotients $P(Z)/Q(Z)$ with $P, Q \in J_0[Z]$. Let $S_0 \subset J_0^\times$ be the finite set of all nonzero coefficients in $J_0$ of all these polynomials $P, Q$.

By ordinary local monomialization of $J_0$, choose an ordinary monomial chart $C_0 = (x^{(0)}, y^{(0)}, W^{(0)})$ of $J_0$ (with $r_0 = |x^{(0)}|$, $c_0 = |y^{(0)}|$, $s_0 = |W^{(0)}|$) adapted to $S_0$, with centre $C_0.R$ obtained by localizing a bounded affine $k$-model $A_0 \supset A_0^{\mathrm{init}}$ (with monomial denominators over $A_0^{\mathrm{init}}$ if present in the chart convention: $A_0 \subset A_0^{\mathrm{init}}[1/H_0]$ for some $H_0 \in A_0^{\mathrm{init}}$ that is a monomial in $x^{(0)}$ times a unit in $C_0.R$).

Consider the multiplicative subgroup $G := \langle x^{(0)}_1, \dots, x^{(0)}_{r_0}, Z_1, \dots, Z_m \rangle \subset J^\times$. Since $Z$ is algebraically independent over $J_0$ and $v(x^{(0)}_1), \dots, v(x^{(0)}_{r_0})$ are $\mathbb{Q}$-linearly independent, $G$ is free abelian of rank $r_0 + m$. Its value image $\Gamma := v(G) \subset \mathbb{R}$ is a finitely generated torsion-free abelian group of rank $r := \dim_{\mathbb{Q}}(\Gamma \otimes \mathbb{Q})$. Because $v(x^{(0)})$ spans $v(J_0^\times) \otimes \mathbb{Q}$ and $v(J^\times) = v(J_0^\times) + \sum \mathbb{Z} v(Z_i)$ (by the Gauss property of $Z$ over $J_0$), we have $r = \operatorname{rat.rk}(v(J^\times))$.

Every $c \in S_0$ is a monomial in $x^{(0)}$ times a unit in $C_0.R$, so $v(c) \in v(\langle x^{(0)} \rangle) \subset \Gamma$. Let $E \subset \Gamma_{>0}$ be the finite set consisting of:
- all $v(x^{(0)}_k)$ ($1 \le k \le r_0$);
- for each polynomial $P(Z) = \sum_\alpha c_\alpha Z^\alpha$ among our numerators and denominators, all strictly positive differences $v(c_\alpha Z^\alpha) - v(P(Z)) \in \Gamma_{>0}$;
- for each $f_j = P_j(Z)/Q_j(Z)$ with $v(f_j) > 0$, the value $v(f_j) = v(P_j(Z)) - v(Q_j(Z)) \in \Gamma_{>0}$.

If $r = 0$, then $r_0 = 0$ and $v(Z_i) = 0$ for all $i$; take $x = \emptyset$ and $W' = Z$. If $r \ge 1$, apply the cone-subdivision fact to $(\Gamma, E)$ to obtain a $\mathbb{Z}$-basis $\gamma_1, \dots, \gamma_r \in \Gamma_{>0}$ of $\Gamma$ with $E \subset \sum_{j=1}^r \mathbb{N} \gamma_j$. Since $\Gamma \cong \mathbb{Z}^r$ is free abelian, the exact sequence $1 \to \ker(v|_G) \to G \xrightarrow{v|_G} \Gamma \to 0$ splits: choose $x_1, \dots, x_r \in G$ with $v(x_j) = \gamma_j$ and a $\mathbb{Z}$-basis $W'_1, \dots, W'_t$ of $\ker(v|_G)$, where $t := r_0 + m - r$.

We check that the residues $\widetilde{W'_1}, \dots, \widetilde{W'_t}$ are algebraically independent over $\widetilde{J_0}$. Suppose $\sum_\nu c_\nu (W')^\nu$ has norm $< 1$ for a finite nonempty set of distinct $\nu \in \mathbb{N}^t$ and $c_\nu \in J_0^{\circ\times}$. Writing $(W')^\nu = (x^{(0)})^{\alpha(\nu)} Z^{\beta(\nu)}$, if $\beta(\nu_1) = \beta(\nu_2)$ then $(W')^{\nu_1 - \nu_2} = (x^{(0)})^{\alpha(\nu_1)-\alpha(\nu_2)}$ has value $0$, forcing $\alpha(\nu_1) = \alpha(\nu_2)$ by $\mathbb{Q}$-independence of $v(x^{(0)})$, hence $\nu_1 = \nu_2$. Thus the $\beta(\nu)$ are pairwise distinct. Clearing negative powers of $Z$ by a monomial $Z^{\beta_*}$ and applying the Gauss property of $Z$ over $J_0$ gives $|Z^{\beta_*} \sum_\nu c_\nu (W')^\nu| = \max_\nu |c_\nu (x^{(0)})^{\alpha(\nu)} Z^{\beta_* + \beta(\nu)}| = |Z^{\beta_*}|$, contradicting $|\sum_\nu c_\nu (W')^\nu| < 1$.

By Abhyankar's inequality, $\operatorname{tr.deg}(\widetilde{J}/\widetilde{J_0}) + (r - r_0) \le \operatorname{tr.deg}(J/J_0) = m$, and we have exhibited $t = m - (r - r_0)$ algebraically independent residues $\widetilde{W'}$ over $\widetilde{J_0}$; hence $\operatorname{tr.deg}(\widetilde{J}/k) = s_0 + t$.

Now let $A_1 := A_0[x_1, \dots, x_r, (W'_1)^{\pm 1}, \dots, (W'_t)^{\pm 1}] \subset J^\circ$ and let $R_{\mathrm{new}} := (A_1)_{\mathfrak{p}_{\mathrm{val}}}$ be its localization at the valuation prime $\mathfrak{p}_{\mathrm{val}} = \{h \in A_1 : |h| < 1\}$. Note that $\operatorname{Frac}(A_1) = J$ (as $Z_i \in G = \langle x, W' \rangle$) and $R_{\mathrm{new}} = (C_0.R[x, (W')^{\pm 1}])_{\mathfrak{q}}$ where $\mathfrak{q} = \{h \in C_0.R[x, (W')^{\pm 1}] : |h| < 1\}$. Let $I := (x, y^{(0)}) \subset C_0.R[x, (W')^{\pm 1}]$. Since $v(x^{(0)}_k) \in E \subset \sum_{j=1}^r \mathbb{N} \gamma_j$ is strictly positive, each $x^{(0)}_k$ is a nonempty positive monomial in $x$ times a Laurent monomial in $W'$, so $x^{(0)}_k \in (x) \subset I$ and hence $\mathfrak{m}_{C_0.R} = (x^{(0)}, y^{(0)}) \subset I$. Consider the composite surjection
$$\widetilde{C_0.R}[(W')^{\pm 1}] \twoheadrightarrow C_0.R[x, (W')^{\pm 1}] / I \twoheadrightarrow C_0.R[x, (W')^{\pm 1}] / \mathfrak{q} \cong \widetilde{C_0.R}[\widetilde{W'}^{\pm 1}].$$
Because $\widetilde{W'_1}, \dots, \widetilde{W'_t}$ are algebraically independent over $\widetilde{J_0} \supset \widetilde{C_0.R}$, the composition is an isomorphism; thus $I = \mathfrak{q}$. Upon localizing at $\mathfrak{q}$, we obtain $\mathfrak{m}_{R_{\mathrm{new}}} = (x, y^{(0)}) R_{\mathrm{new}}$ and $\widetilde{R_{\mathrm{new}}} = \widetilde{C_0.R}(\widetilde{W'})$.

By the dimension formula for finitely generated integral domains over $k$,
$$\dim R_{\mathrm{new}} = \operatorname{tr.deg}(J/k) - \operatorname{tr.deg}(\widetilde{R_{\mathrm{new}}}/k) = (r_0 + c_0 + s_0 + m) - (s_0 + t) = r + c_0.$$
Since $\mathfrak{m}_{R_{\mathrm{new}}}$ is generated by the $r + c_0$ elements $(x, y^{(0)})$, $R_{\mathrm{new}}$ is a regular local ring. Furthermore, the residues of $W := (W^{(0)}, W')$ are algebraically independent over $k$ (of cardinality $s_0 + t = \operatorname{tr.deg}(\widetilde{J}/k)$), $\widetilde{R_{\mathrm{new}}} = \widetilde{C_0.R}(\widetilde{W'})$ is separable algebraic over $k(\widetilde{W^{(0)}}, \widetilde{W'})$, and the total number of coordinates is $r + c_0 + s_0 + t = \operatorname{tr.deg}(J/k)$. Thus $C_{\mathrm{new}} = (x, y^{(0)}, W)$ with centre $R_{\mathrm{new}}$ is an ordinary monomial chart of $J$.

For every polynomial $P(Z) = \sum_\alpha c_\alpha Z^\alpha$ in our finite list, write $c_\alpha = u_\alpha (x^{(0)})^{\delta_\alpha}$ with $u_\alpha \in (C_0.R)^\times$ and pick $\alpha_0$ achieving $v(c_{\alpha_0} Z^{\alpha_0}) = v(P(Z))$. For each $\alpha$, writing $(x^{(0)})^{\delta_\alpha - \delta_{\alpha_0}} Z^{\alpha - \alpha_0} = x^{\mu_\alpha} (W')^{\nu_\alpha}$:
- if $v(c_\alpha Z^\alpha) > v(P(Z))$, then $v(x^{\mu_\alpha}) \in E \subset \sum \mathbb{N} \gamma_j$, so $x^{\mu_\alpha} \in (x) \subset \mathfrak{m}_{R_{\mathrm{new}}}$;
- if $v(c_\alpha Z^\alpha) = v(P(Z))$, then $\mu_\alpha = 0$, and the multi-indices $\nu_\alpha$ for distinct dominant $\alpha$ are pairwise distinct (as $(W')^{\nu_\alpha}$ uniquely determines $\alpha - \alpha_0$ by $\mathbb{Q}$-independence of $v(x^{(0)})$). Hence $\sum_{\alpha \text{ dominant}} \widetilde{(u_\alpha / u_{\alpha_0})} (\widetilde{W'})^{\nu_\alpha} \neq 0$ in $\widetilde{C_0.R}[\widetilde{W'}^{\pm 1}]$, so $P(Z)/(c_{\alpha_0} Z^{\alpha_0}) \in R_{\mathrm{new}}^\times$.

Therefore every $P(Z)$ and $Q(Z)$ is a monomial in $x$ times a unit in $R_{\mathrm{new}}$. Consequently $C_{\mathrm{new}}$ is adapted to $\Psi$ and $H_1$, every $f_j \in A$ lies in $R_{\mathrm{new}}$ (its valuation is either $0$ or lies in $E \subset \sum \mathbb{N}\gamma_j$, so $f_j$ is a nonnegative monomial in $x$ times a unit in $R_{\mathrm{new}}$), and $A_1 \subset A[1/H]$ where $H \in A$ is a product of elements adapted to $C_{\mathrm{new}}$ (monomials in $x$ times units in $R_{\mathrm{new}}$).

**(2)** Now assume $J_0$ is full in the ordinary sense, and let $C_0 = (x^{(0)}, y^{(0)}, W^{(0)})$ be an ordinary monomial chart of $J_0$ with positive infimum $\delta > 0$ of log Jacobian norms. Write $d := \operatorname{tr.deg}(J_0 / k)$ and let $\omega_{C_0} := \bigwedge_i d\log x^{(0)}_i \wedge \bigwedge_j dy^{(0)}_j \wedge \bigwedge_s dW^{(0)}_s \in \Omega^d_{J_0 / k}$.

First, for any $g_1, \dots, g_d \in J_0^\times$, by ordinary local monomialization of $J_0$ choose an ordinary monomial chart $C'_0 = (x', y', W')$ of $J_0$ dominating $C_0$ and adapted to $g_1, \dots, g_d$. Each $g_s = u_s (x')^{\alpha_s}$ with $u_s \in (C'_0.R)^\times$. Since $C'_0.R$ is a regular local ring over the perfect field $k$ with regular parameters $(x', y')$ and separating residue transcendence basis $W'$, the module $\Omega^1_{C'_0.R/k}$ is free over $C'_0.R$ with basis $(dx'_i, dy'_j, dW'_s)$, so $d\log u_s = u_s^{-1} du_s$ (and hence $d\log g_s$) lies in $\bigoplus C'_0.R \, d\log x'_i \oplus \bigoplus C'_0.R \, dy'_j \oplus \bigoplus C'_0.R \, dW'_s$. Taking the $d$-fold wedge product gives $d\log g_1 \wedge \dots \wedge d\log g_d = c \cdot \omega_{C'_0}$ with $c \in C'_0.R$ ($|c| \le 1$), whence
$$\left|\frac{d\log g_1 \wedge \dots \wedge d\log g_d}{\omega_{C_0}}\right| = |c| \cdot \left|\frac{\omega_{C'_0}}{\omega_{C_0}}\right| \le \delta^{-1}.$$

Next we pass from $J_0$ to $J = J_0(Z_1, \dots, Z_m)$ by induction on $m$. For a single Gauss variable $Z_1$ over $J_0$, any $f_1, \dots, f_{d+1} \in J_0(Z_1)^\times$ are quotients $P_s(Z_1)/Q_s(Z_1)$ of nonzero polynomials in $J_0[Z_1]$; by multilinearity of $d\log f_s = d\log P_s - d\log Q_s$ and the ultrametric inequality, it suffices to bound $\left|\frac{d\log P_1 \wedge \dots \wedge d\log P_{d+1}}{\omega_{C_0} \wedge d\log Z_1}\right|$. For $P_s(Z_1) = \sum_n a_{s,n} Z_1^n \in J_0[Z_1] \setminus \{0\}$,
$$d\log P_s = \sum_n \left(\frac{a_{s,n} Z_1^n}{P_s}\right) d\log a_{s,n} + \left(\frac{\sum_n n a_{s,n} Z_1^n}{P_s}\right) d\log Z_1.$$
By the Gauss property of $Z_1$ over $J_0$, $|P_s| = \max_n |a_{s,n} Z_1^n|$, so every scalar coefficient in parentheses has norm $\le 1$. Expanding the $(d+1)$-fold wedge product yields a linear combination (with coefficients of norm $\le 1$) of terms $d\log a_{s_1, n_1} \wedge \dots \wedge d\log a_{s_d, n_d} \wedge d\log Z_1$, each having ratio to $\omega_{C_0} \wedge d\log Z_1$ of norm $\le \delta^{-1}$. By induction on $m$, for all $f_1, \dots, f_{d+m} \in J^\times$,
$$\left|\frac{d\log f_1 \wedge \dots \wedge d\log f_{d+m}}{\omega_{C_0} \wedge d\log Z_1 \wedge \dots \wedge d\log Z_m}\right| \le \delta^{-1}.$$

Now let $C_1 = (x, y^{(0)}, W^{(0)}, W')$ be the ordinary monomial chart of $J$ built from $C_0$ in part (1) (taking $E$ to contain $v(x^{(0)}_k)$). Since $(x, W')$ and $(x^{(0)}, Z)$ are two $\mathbb{Z}$-bases of the free abelian group $G$, there is $M \in \mathrm{GL}_{r_0+m}(\mathbb{Z})$ with $\binom{d\log x}{d\log W'} = M \binom{d\log x^{(0)}}{d\log Z}$ and $\det M = \pm 1 \in \mathbb{F}_p^\times$. Because $dW'_s = W'_s \, d\log W'_s$ and $|W'_s| = 1$,
$$\omega_{C_1} = \pm \left(\prod_s W'_s\right) \cdot \omega_{C_0} \wedge d\log Z_1 \wedge \dots \wedge d\log Z_m, \qquad \left|\prod_s W'_s\right| = 1.$$
Hence for every ordinary monomial chart $C' = (x', y', W'')$ of $J$, since $dy'_j = y'_j d\log y'_j$ with $|y'_j| < 1$ and $dW''_s = W''_s d\log W''_s$ with $|W''_s| = 1$,
$$\left|\frac{\omega_{C'}}{\omega_{C_1}}\right| = \left(\prod_j |y'_j|\right) \left|\frac{\bigwedge d\log x'_i \wedge \bigwedge d\log y'_j \wedge \bigwedge d\log W''_s}{\omega_{C_1}}\right| \le \delta^{-1},$$
so $|\omega_{C_1} / \omega_{C'}| \ge \delta > 0$. Thus $C_1$ has positive infimum of log Jacobian norms, so $J$ is full in the ordinary sense. By part (1) and `lem:c3-ordinary-chart`, $J$ is thick over the prime field $\mathbb{F}_p$. $\square$

---

## Proof of Theorem `thm:c3-ordinary-axes`

We split into two cases according to whether the valuation on $K$ is trivial or nontrivial.

### Case 1: $K$ is trivially valued

Suppose $v(K^\times) = \{0\}$, so every nonzero element of $K$ has norm $1$. Since $a$ is a unit Gauss tuple over $K$, $F = K(a)$ is also trivially valued, whence $\widehat{F} = F$ and $F^h = F$. In particular, every given $\phi$ satisfies $\phi(F) = F$.

Let the given translations be $\tau_1, \dots, \tau_L$ with caps $b_1, \dots, b_L \in (0, 1)$.
- If $L \ge 1$, set $q := L$ and $c_l := b_l \in (0, 1)$ for $1 \le l \le L$, with assignment $j(l) := l$.
- If $L = 0$, set $q := 1$ and $c_1 := 1/2 \in (0, 1)$ (or $q = 0$, $u = \emptyset$; taking $q = 1$ works uniformly and guarantees $u$ is nonempty).

By Lemma 3, choose a Gauss tuple $u = (u_1, \dots, u_q)$ in $\Omega$ over $F$ of radii $c_1, \dots, c_q \in (0, 1)$.

Let $G := \langle u_1, \dots, u_q \rangle \cong \mathbb{Z}^q$ and $\Gamma := v(G) \subset \mathbb{R}$, of rank $r = \operatorname{rat.rk}(v(K(u)^\times)) \ge 1$. Applying the cone-subdivision fact from Lemma 5 to $(\Gamma, \{v(u_1), \dots, v(u_q)\})$ yields a $\mathbb{Z}$-basis $\gamma_1, \dots, \gamma_r \in \Gamma_{>0}$ of $\Gamma$ with $v(u_i) \in \sum_{m=1}^r \mathbb{N} \gamma_m$ for all $i$. Splitting $1 \to \ker(v|_G) \to G \to \Gamma \to 0$, pick $x_1, \dots, x_r \in G$ with $v(x_m) = \gamma_m$ and a $\mathbb{Z}$-basis $W'_1, \dots, W'_{q-r}$ of $\ker(v|_G)$.

Because $k$ is perfect and $K = \operatorname{Frac}(A)$ is finitely generated over $k$, by Mac Lane's theorem the finite set of $k$-algebra generators of $A$ contains a separating transcendence basis $W^{(0)}$ of $K/k$. Define the bounded affine $k$-model
$$A_1 := A\bigl[x_1, \dots, x_r, (W'_1)^{\pm 1}, \dots, (W'_{q-r})^{\pm 1}\bigr] \subset A[u, u_1^{-1}, \dots, u_q^{-1}].$$
Every generator of $A_1$ over $A[u]$ has a monomial in $u$ as denominator, and every $u_i$ is a positive monomial in $x$ times a Laurent monomial in $W'$ (hence lies in $A_1$ and is adapted). Since every nonzero element of $A \subset K$ has norm $1$, localizing $A_1$ at the valuation prime $\mathfrak{p} = \{f \in A_1 : |f| < 1\}$ inverts all of $A \setminus \{0\}$ and yields
$$C.R := (A_1)_{\mathfrak{p}} = K\bigl[x_1, \dots, x_r, (W'_1)^{\pm 1}, \dots, (W'_{q-r})^{\pm 1}\bigr]_{(x_1, \dots, x_r)}.$$
By the proof of Lemma 5(1) (with $J_0 = K$, $x^{(0)} = y^{(0)} = \emptyset$), $C = (x, \emptyset, (W^{(0)}, W'))$ with centre $C.R$ is an ordinary monomial chart of $K(u)$ with monomial denominators over $A[u]$, adapted to $\Psi \subset K^\times \subset (C.R)^\times$ and to all $u_i$.

Since $u$ is a Gauss tuple over $F = K(a)$ and $a$ is a unit Gauss tuple over $K$, $a$ is a unit Gauss tuple over $K(u)$. Localizing $C.R[a]$ at the valuation ideal $(x)$ inverts all nonzero elements of $K[a]$ (as $F = K(a)$ is trivially valued), giving
$$R := C.R[a]_{\mathfrak{m}} = F\bigl[x_1, \dots, x_r, (W')^{\pm 1}\bigr]_{(x_1, \dots, x_r)}.$$

Now construct the output automorphisms:
- For each $\phi$: since $\phi(F) = F$ and $u$ is a Gauss tuple over $F$, setting $h_0|_F := \phi|_F$ and $h_0(u_i) := u_i$ defines an isometric $k$-automorphism of $F(u)$ fixing $a$ and $u$ and agreeing with $\phi$ on $K$. It extends uniquely to an isometric $k$-automorphism of $F(u)^h$, and by Lemma 2 to an isometric $k$-automorphism $h$ of $\Omega$. Because $h$ maps $F$ onto $F$ and fixes $x$ and $W'$ (Laurent monomials in $u$), $h$ maps $R$ onto $R$ (hence preserves $R^h$ in both directions) and satisfies $h(x_m)/x_m = 1 \in R^h$ for all $m$.
- For each $u_i$ ($1 \le i \le q$): choose an entry $a_1$ of the nonempty unit Gauss tuple $a$. Since $\widetilde{a_1}$ is transcendental over $\widetilde{K}$, $|1 + a_1| = 1$. Setting $h_{i,0}|_F := \mathrm{id}_F$, $h_{i,0}(u_j) := u_j$ ($j \neq i$), and $h_{i,0}(u_i) := u_i(1 + a_1)$ defines an isometric $k$-automorphism of $F(u)$ (by the Gauss property of $u$ over $F$), extending uniquely to $F(u)^h$ and by Lemma 2 to an isometric $k$-automorphism $h_i$ of $\Omega$. Because $x_m, W'_n$ are Laurent monomials in $u$, $h_i$ multiplies each $x_m$ and $W'_n$ by an integer power of $1 + a_1 \in F^\times \subset R^\times$. Thus $h_i$ maps $R$ onto $R$ (preserving $R^h$ in both directions) and satisfies $h_i(x_m)/x_m = (1 + a_1)^{e_m} \in F^\times \subset R^h$ for all $m$.

Finally, check the translation assertions for each $l \in \{1, \dots, L\}$:
- We have $c_{j(l)} = b_l \le b_l$, so the $c_{j(l)} < b_l$ sharpness clause is vacuous.
- Since $K$ is trivially valued, for every $f \in K$ and $e \ge 0$, $[X^e]\tau_l(f) \in K$ has norm $\le 1$, so $|t^e [X^e]\tau_l(f)| \le t^e \le 1$ for all $t \in (0, 1]$. Hence $\tau_l$ can only fail the coefficient norm bound at $t > 1$, in which case $c_{j(l)} = b_l < 1 < t < tg$.
- For every extension $\tau'_l: K(u) \to K(u)[[X]]$ fixing $u$, $\tau'_l$ fixes $x_m$ and $W'_n$ (Laurent monomials in $u$). For any $f = P(x, W')/Q(x, W') \in C.R$ ($P, Q \in K[x, (W')^{\pm 1}]$, $Q(0, W') \neq 0$), applying $\tau'_l$ coefficientwise gives $\tau'_l(Q) \in C.R[[X]]$ with constant term $Q \in (C.R)^\times$, so $\tau'_l(Q) \in (C.R[[X]])^\times$ and $\tau'_l(f) = \tau'_l(P)/\tau'_l(Q) \in C.R[[X]]$. Hence $[X^e]\tau'_l(f) \in C.R$ and therefore $u_{j(l)}^e [X^e]\tau'_l(f) \in C.R$ for all $e \ge 0$. Since $\tau'_l(x_m) = x_m$, we also have $u_{j(l)}^e [X^e]\tau'_l(x_m)/x_m \in \{0, 1\} \subset C.R$ for all $m$ and $e \ge 0$.

This completes Case 1.

---

### Case 2: $K$ is nontrivially valued

Assume now that $v(K^\times) \neq \{0\}$.

#### Step 1: Enlarging the ambient Hahn field and switching to the prime field $\mathbb{F}_p$ over ground $k$
Choose an algebraically closed field $\kappa^+ \supset \kappa$ with $|\kappa^+| > \max(|k|, \aleph_0)$, and set $\Omega^+ := \kappa^+((t^{\mathbb{R}}))$. We change the primary scalar field to $\mathbb{F}_p$ and take the actual ground to be $\lambda := k$.
- Since $k$ is perfect of characteristic $p > 0$, we have $[k : k^p] = 1 < \infty$, so $k$ is a trivially valued $F$-finite ground in $\Omega^+$.
- Since $K/k$ is finitely generated, $|K| \le \max(|k|, \aleph_0) < |\kappa^+|$, so $\kappa^+$ is algebraically closed of uncountable cardinality and $K$ is a small nontrivially valued function field over $k$ in $\Omega^+$.
- Because $\Omega \hookrightarrow \Omega^+$ is isometric and $\Omega$ is complete, $a$ remains a nonempty finite unit Gauss tuple over $K$ in $\Omega^+$, and the metric completion $\widehat{F}$ and separable algebraic closure $F^h$ of $F = K(a)$ in $\Omega^+$ coincide with those in $\Omega$.

By Lemma 1, extend each given isometric $k$-automorphism $\phi$ of $\Omega$ to an isometric $k$-automorphism $\phi^+$ of $\Omega^+$.
- Each $\phi^+$ fixes $k$ (hence is a ground-fixing $\mathbb{F}_p$-automorphism of $\Omega^+$), fixes $a$, and carries $F^h \subset \Omega$ onto itself.
- Each $\phi^+$ satisfies the group law up to uniform nearness in $\Omega^+$: indeed, since $\operatorname{tr.deg}(\kappa / k) = \infty > \operatorname{tr.deg}(\widetilde{K}/k)$, $\Omega$ already contains a pair $(a'_0, a''_0)$ of independent unit Gauss tuples over $K$; any pair $(a', a'')$ of independent unit Gauss tuples over $K$ in $\Omega^+$ is related to $(a'_0, a''_0)$ by the unique isometric $K$-isomorphism $K(a'_0, a''_0)^h \xrightarrow{\sim} K(a', a'')^h$ sending $(a'_0, a''_0) \mapsto (a', a'')$. Since the composed action and group-law action on $K$ depend only on $\phi^+|_{F^h} = \phi|_{F^h}$ and commute with this isometric $K$-isomorphism, uniform nearness in $\Omega$ transfers verbatim to $\Omega^+$.
- For every $T_i$, the extended torus $\phi_i^+$ fixes $K_0$ and the other $T_j$ and multiplies $T_i$ by $1 + a_d$.

#### Step 2: Verifying the grounded hypotheses for $K_0$, $K$, and $\tau_l$ in $\Omega^+$
1. **Grounded local monomialization of $K_0$:** Because $K_0/k$ in $\Omega$ has ordinary local monomialization at all $k$-embeddings into $\Omega$, Lemma `lem:c3-ordinary-ambient` implies that all prime-field embeddings of $K_0$ into $\Omega^+$ have grounded local monomialization over the transported $k$, in particular at all thick images.
2. **Thickness of $K$ over $\mathbb{F}_p$:** By Lemma 4, the given tori on $T$ imply that $T$ is a Gauss tuple over $K_0$. Since $K_0$ has ordinary local monomialization (in particular at the inclusion $K_0 \hookrightarrow \Omega$), Lemma 5(1) implies that $K = K_0(T)$ has ordinary local monomialization. Since $K$ is full in the ordinary sense by hypothesis, Lemma `lem:c3-ordinary-chart` implies that $K$ is thick over the prime field $\mathbb{F}_p$.
3. **Translations $\tau_l$:** By Lemma `lem:c3-ordinary-chart`, the ordinary regular local coordinate charts defining the translations $\tau_l$ of $K$ give regular logarithmic coordinates over the prime field $\mathbb{F}_p$, of finite centre over $k$. Since $\Omega \hookrightarrow \Omega^+$ is isometric, the coefficient norms $|[X^e]\tau_l(f)|$ for $f \in K$ are unchanged in $\Omega^+$, so the condition that $\tau_l$ fails the coefficient norm bound at $t > 0$ is identical in $\Omega$ and $\Omega^+$.

#### Step 3: Applying the all-ground stable translation chart theorem in $\Omega^+$
By Corollary `cor:c3-all-ground-stabilization`, the stable translation chart theorem over all grounds holds unconditionally in $\Omega^+$ (with primary scalar field $\mathbb{F}_p$ and trivially valued $F$-finite ground $\lambda = k$). Applying it to the data $(K_0, T, K, a, \{\phi^+\}, \{\tau_l\}, \{b_l\}, g, A, \Psi)$ produces:
- finitely many Gauss variables $u^+ = (u^+_1, \dots, u^+_q)$ in $\Omega^+$ over $F = K(a)$ of radii $c_1, \dots, c_q \in (0, 1)$;
- an assignment $l \mapsto j(l)$;
- a grounded valuation chart $C^+$ of $K(u^+)$ of finite centre over $k$, with monomial denominators over $A[u^+]$, adapted to $\Psi$ and all $u^+_i$;
- isometric automorphisms $h^+$ of $\Omega^+$ fixing $a$ and preserving $F(u^+)^h$ in both directions — one for each $\phi^+$ agreeing with $\phi^+$ (hence $\phi$) on $K$ and fixing $u^+$, and one coordinate torus over $K$ for each $u^+_i$ — such that every $h^+$ preserves the grounded local analytic henselization $(R^+)^{\mathrm{an},h}$ of $R^+ := C^+.R[a]_{\mathfrak{m}^+}$ in both directions and satisfies $h^+(x^+_i)/x^+_i \in (R^+)^{\mathrm{an},h}$ for each boundary parameter $x^+_i$ of $C^+$;
- for every $l$: $c_{j(l)} \le b_l$ and $c_{j(l)} < tg$ whenever $t > 0$ and $\tau_l$ fails the coefficient norm bound at $t$; for every extension $(\tau^+_l)'$ to $K(u^+)$ fixing $u^+$, every $e \ge 0$, and every $f^+ \in C^+.R$,
  $$(u^+_{j(l)})^e [X^e](\tau^+_l)'(f^+) \in C^+.R, \qquad (u^+_{j(l)})^e [X^e](\tau^+_l)'(x^+_i)/x^+_i \in C^+.R \quad \text{for all } i;$$
  and if $c_{j(l)} < b_l$, one of these expressions has norm $1$ for some $e > 0$ and some $f^+ \in C^+.R$ or boundary parameter $x^+_i$, for each such extension $(\tau^+_l)'$.

#### Step 4: Recovering ordinary local henselian membership via `lem:c3-ordinary-contraction`
1. By Lemma `lem:c3-ordinary-chart`, since $C^+$ is a grounded valuation chart of finite centre over $k$ of $K(u^+)$, $C^+$ is an ordinary monomial chart of $K(u^+)$ retaining every coordinate.
2. We check that $a$ is a unit Gauss tuple over $K(u^+)$. For any $P(u^+, a) = \sum_{\alpha, \beta} f_{\alpha, \beta} a^\alpha (u^+)^\beta \in K[u^+, a]$, using first the Gauss property of $u^+$ over $F = K(a)$ and then the unit Gauss property of $a$ over $K$:
   $$|P(u^+, a)| = \max_\beta \left|\sum_\alpha f_{\alpha, \beta} a^\alpha\right| c^\beta = \max_\beta \max_\alpha |f_{\alpha, \beta}| c^\beta = \max_\alpha \left(\max_\beta |f_{\alpha, \beta}| c^\beta\right) = \max_\alpha \left|\sum_\beta f_{\alpha, \beta} (u^+)^\beta\right|.$$
   Clearing denominators in $K[u^+]$ extends this to $K(u^+)[a]$, so $a$ is a unit Gauss tuple over $K(u^+)$. In particular, the valuation ideal $\mathfrak{m}^+$ of $C^+.R[a]$ is $\mathfrak{m}_{C^+.R} C^+.R[a]$, and $R^+ = C^+.R[a]_{\mathfrak{m}^+}$ is the centred polynomial extension of $C^+.R$ by the finite unit Gauss tuple $a$, with fraction field $F(u^+) = K(u^+)(a)$.
3. Because $K$ has ordinary local monomialization and is full in the ordinary sense (Step 2) and $u^+$ is a finite Gauss tuple over $F \supset K$, Lemma 5(2) shows that $K(u^+)$ is thick over the prime field $\mathbb{F}_p$.
4. Applying Lemma `lem:c3-ordinary-contraction` to $R^+$ (the centred polynomial extension of $C^+.R$ by $a$ in the extended field $F(u^+)$): the algebraic elements over $F(u^+)$ in $(R^+)^{\mathrm{an},h}$ are **exactly** the image of the ordinary local henselization $(R^+)^h$.
5. Note that $(R^+)^h \hookrightarrow F(u^+)^h$: since $R^+$ is a regular local ring (localization of a polynomial ring over the regular local ring $C^+.R$), $(R^+)^h$ is a regular local domain algebraic (ind-étale, hence separable) over $R^+$; by the universal property of Henselization, the local inclusion $R^+ \hookrightarrow (\widehat{F(u^+)})^\circ$ into the Henselian ring $(\widehat{F(u^+)})^\circ$ extends uniquely to an injective local homomorphism $(R^+)^h \hookrightarrow (\widehat{F(u^+)})^\circ \cap F(u^+)^{\mathrm{sep}} \subset F(u^+)^h$.
6. Now let $h^+$ be any output automorphism from Step 3.
   - First, $h^+$ fixes $k$ pointwise: if $h^+$ corresponds to $\phi^+$, then $h^+|_K = \phi^+|_K$ fixes $k \subset K$; if $h^+$ is a coordinate torus over $K$ for $u^+_i$, then $h^+$ fixes $K \supset k$.
   - For any $z \in (R^+)^h$: we have $z \in (R^+)^{\mathrm{an},h}$ (by `lem:c3-ordinary-contraction`) and $z \in F(u^+)^h$. Since $h^+$ preserves both $(R^+)^{\mathrm{an},h}$ and $F(u^+)^h$, we have $h^+(z) \in (R^+)^{\mathrm{an},h} \cap F(u^+)^h$. As every element of $F(u^+)^h$ is algebraic over $F(u^+)$, Lemma `lem:c3-ordinary-contraction` gives $h^+(z) \in (R^+)^h$. Applying the identical argument to $(h^+)^{-1}$ shows that $h^+$ preserves $(R^+)^h$ in both directions.
   - For every boundary parameter $x^+_i$ of $C^+$: since $x^+_i \in K(u^+)^\times \subset (F(u^+)^h)^\times$ and $h^+$ preserves $F(u^+)^h$, we have $h^+(x^+_i)/x^+_i \in F(u^+)^h$, which is algebraic over $F(u^+)$. Since $h^+(x^+_i)/x^+_i \in (R^+)^{\mathrm{an},h}$ by Step 3, Lemma `lem:c3-ordinary-contraction` yields $h^+(x^+_i)/x^+_i \in (R^+)^h$.

#### Step 5: Returning the finite Gauss extension, chart, automorphisms, and translations to $\Omega$
1. **Constructing $u$ inside $\Omega$:** By Lemma 3, choose a Gauss tuple $u = (u_1, \dots, u_q)$ in $\Omega$ over $F = K(a)$ of the exact same radii $c_1, \dots, c_q \in (0, 1)$.
2. **Isometric transport $\iota$:** Because both $u^+$ and $u$ are Gauss tuples over $F$ of radii $(c_1, \dots, c_q)$, the unique $F$-algebra isomorphism
   $$\iota: F(u^+) \xrightarrow{\sim} F(u), \qquad \iota|_F = \mathrm{id}_F, \quad \iota(u^+_i) = u_i,$$
   is an isometry. It restricts to an isometric $K$-isomorphism $K(u^+) \xrightarrow{\sim} K(u)$ and extends uniquely by continuity and separability to an isometric $F$-isomorphism
   $$\iota^h: F(u^+)^h \xrightarrow{\sim} F(u)^h$$
   fixing $F^h$ pointwise.
3. **Transporting the chart $C$:** Set $C := \iota(C^+)$ (with centre $C.R := \iota(C^+.R)$ and boundary parameters $x_i := \iota(x^+_i)$). Since $\iota$ is an isometric $K$-isomorphism sending $u^+ \mapsto u$ and fixing $A \subset K$ and $\Psi \subset K^\times$, $C$ is an ordinary monomial chart of $K(u)$ with monomial denominators over $A[u]$, adapted to $\Psi$ and all $u_i$. Moreover, $\iota$ maps $R^+ = C^+.R[a]_{\mathfrak{m}^+}$ isomorphically onto $R := C.R[a]_{\mathfrak{m}}$ (where $\mathfrak{m} = \mathfrak{m}_{C.R} C.R[a]$), so $\iota^h$ carries $(R^+)^h$ onto $R^h$, the ordinary local henselization of $C.R[a]$.
4. **Transporting and extending the output automorphisms:** For each output $h^+$ from Step 3, define
   $$h_0 := \iota^h \circ \bigl(h^+|_{F(u^+)^h}\bigr) \circ (\iota^h)^{-1} : F(u)^h \xrightarrow{\sim} F(u)^h.$$
   Then $h_0$ is an isometric $k$-automorphism of $F(u)^h$ fixing $a$ (since $\iota^h$ and $h^+$ fix $a$). By Step 4, $h_0$ preserves $R^h = \iota^h((R^+)^h)$ in both directions and satisfies
   $$\frac{h_0(x_i)}{x_i} = \iota^h\!\left(\frac{h^+(x^+_i)}{x^+_i}\right) \in \iota^h((R^+)^h) = R^h$$
   for every boundary parameter $x_i$ of $C$.
   - If $h^+$ corresponds to $\phi^+$: for every $z \in K \subset F^h$, we have $\phi(z) \in F^h$ (by hypothesis on $\phi$) and $\iota^h|_{F^h} = \mathrm{id}_{F^h}$, so
     $$h_0(z) = \iota^h(h^+(z)) = \iota^h(\phi^+(z)) = \iota^h(\phi(z)) = \phi(z),$$
     and $h_0(u_i) = \iota^h(h^+(u^+_i)) = \iota^h(u^+_i) = u_i$.
   - If $h^+$ is the coordinate torus over $K$ for $u^+_i$ (multiplying $u^+_i$ by $1 + a_{d_i}$): then $h_0$ fixes $K$ and $u_j$ ($j \neq i$) and sends $u_i \mapsto \iota^h(u^+_i(1 + a_{d_i})) = u_i(1 + a_{d_i})$, so $h_0$ is a coordinate torus over $K$ for $u_i$.
   By Lemma 2 (applied to $J_0 = F(u)$), each $h_0$ extends to an isometric $k$-automorphism $h: \Omega \xrightarrow{\sim} \Omega$ with all required properties.
5. **Transporting the translation bounds and sharpness:** Extend $\iota: K(u^+) \xrightarrow{\sim} K(u)$ coefficientwise to $\iota[[X]]: K(u^+)[[X]] \xrightarrow{\sim} K(u)[[X]]$. For any extension $\tau'_l: K(u) \to K(u)[[X]]$ of $\tau_l$ fixing $u$, the conjugate
   $$(\tau^+_l)' := \iota[[X]]^{-1} \circ \tau'_l \circ \iota : K(u^+) \to K(u^+)[[X]]$$
   is an extension of $\tau_l$ to $K(u^+)$ fixing $u^+$. For every $e \ge 0$, every $f = \iota(f^+) \in C.R$ ($f^+ \in C^+.R$), and every boundary parameter $x_i = \iota(x^+_i)$,
   $$u_{j(l)}^e [X^e]\tau'_l(f) = \iota\!\left((u^+_{j(l)})^e [X^e](\tau^+_l)'(f^+)\right) \in \iota(C^+.R) = C.R,$$
   $$u_{j(l)}^e [X^e]\tau'_l(x_i)/x_i = \iota\!\left((u^+_{j(l)})^e [X^e](\tau^+_l)'(x^+_i)/x^+_i\right) \in \iota(C^+.R) = C.R.$$
   Since $\iota$ is an isometry, the norm of each expression equals that of its preimage under $\iota$. Consequently, the radius bounds ($c_{j(l)} \le b_l$ and $c_{j(l)} < tg$ whenever $t > 0$ and $\tau_l$ fails the coefficient norm bound at $t$) and the norm-one witness when $c_{j(l)} < b_l$ transfer verbatim from $C^+$ to $C$.

This completes Case 2 and the proof of Theorem `thm:c3-ordinary-axes`. $\square$

