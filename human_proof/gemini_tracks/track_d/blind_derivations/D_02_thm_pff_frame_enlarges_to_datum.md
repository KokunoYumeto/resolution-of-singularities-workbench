# Blind Independent Derivation D_02: `thm:pff-frame-enlarges-to-datum` (C6 103.1)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `7e60a5ec01d5468cd11dad3a1c64e5685aab75e49e0dde55c867a4e848274ed7`
- Blind derivation SHA-256: `cf854fe478b4ba942519b4bf600ede1c3b8929b846297b6ace9c0cb89518898e`
- Verdict: `gap_or_obstruction_found`
- Dependencies used: Packet definitions: OrthonormalFlagFrame (clauses 1-8), FrobeniusFiniteFrameDatum (clauses 1-11), DenseModelData, generator series g_i, specialization s_Y, deformed relations r_i^0, ideal R_F, IsReduction, reduced-ideal characterization, Standard mathematics: completions of nonarchimedean valued fields, perfection of metric completion in characteristic p, Gauss norm on Tate algebras E<T> and E<X_0,...,X_{M-1}>, formal power series E[[W]], p-bases in characteristic p, Abhyankar's inequality, Artin-Schreier extensions, Weierstrass division in Tate algebras

## Obstructions / Notes

Two-level obstruction found strictly from the proof-free packet:
1. Missing definitions and unstated inputs: the packet omits the literal definitions of ValuedPBasisFrame, DescentLevel (including quotient kinds top/inv/flat, thickness, hull dimensions, Taylor and ground-coefficient conditions), roughly half of the 41 fields of FFiniteGroundFrame (alpha_T, uniform weighted bounds, weighted convergence, polynomial Frobenius-generation identity, normality, d_g, m_tau), and the statements of both cited accepted inputs FrameValuesProperties(k, p) (6 clauses) and ExistsNormalFrameExtension(p) (quantifier scope and 13 grouped conclusions).
2. Explicit counterexamples: even supplementing the packet with completeness of E and P, perfect norm-surjective P_0 <= E, orthonormal p-basis u in E^j, and all of DenseModelData(p, E, K), Clause 10 of FrobeniusFiniteFrameDatum(F') fails in Counterexample 1 (non-Abhyankar, k=kappa=F_p, j=l=0, n=2) and Counterexample 2 (Abhyankar valuation on K, dim_E(A)=1=n-j, k=kappa=F_p, j=1, l=0, n=2; and also for kappa=F_p(y_2) lifting the full residue field under the Hasse-Schmidt Taylor deformation). Thus the omitted hypotheses in ValuedPBasisFrame/DescentLevel are logically indispensable, and the theorem cannot be proved from the packet alone.

## Independent Proof

# Blind Independent Analysis of `thm:pff-frame-enlarges-to-datum` (`D_02`, C6 `103.1`)

## Verdict: `gap_or_obstruction_found` (Packet-Level Underdetermination + Explicit Counterexamples)

The target theorem `thm:pff-frame-enlarges-to-datum` (`FrameEnlargesToDatum(k, p, \mathfrak q)`) **cannot be proved from the proof-free packet plus standard published mathematics**, for two distinct and independent reasons:

1. **Structural omission of required definitions and accepted inputs in the packet.** The theorem explicitly requires constructing all 30 fields of $F'$, all 41 fields of $\mathfrak F : \operatorname{FFiniteGroundFrame}(p, E, \kappa)$, and all 23 fields of $\operatorname{FrobeniusFiniteFrameDatum}(F')$ under the full quantifier $\operatorname{ForallDescentLevel}(k, p, \mathfrak q)$. However, the packet omits:
   - the definitions of the ambient hypothesis records (`ValuedPBasisFrame`, `DescentLevel`, the ground-field record $G$, and the meaning of $\mathfrak q \in \{\mathsf{top}, \mathsf{inv}, \mathsf{flat}\}$);
   - the exact definitions of roughly half of the 41 fields of the target record `FFiniteGroundFrame(p, E, \kappa)`;
   - the statements of both cited "accepted inputs", `FrameValuesProperties(k, p)` (6 clauses) and `ExistsNormalFrameExtension(p)` (quantifier scope and 13 grouped conclusions).
2. **Logical non-provability of the visible core (explicit counterexamples).** Restricting solely to the explicitly stated fields of `OrthonormalFlagFrame` (clauses 1–8) and `FrobeniusFiniteFrameDatum` (clauses 1, 2, 5, 6, 10) — and even strengthening the ambient setting with completeness of $E$ and $P$, perfect norm-surjective $P_0 \subseteq E$, orthonormal $p$-basis $u \in E^j$, and all clauses of `DenseModelData(p, E, K)` — the conclusion (specifically Clause 10: $\operatorname{ev}_{E\hookrightarrow P, F'.x}(G) = 0 \implies G \in \mathcal R_{\mathfrak F}$) is **false**. We prove two explicit counterexamples below:
   - **Counterexample 1** ($k = \kappa = \mathbb F_p$, $j = \ell = 0$, $n = 2$, non-Abhyankar valuation on $K$, $\dim_E(\mathcal A) = 1 < n - j = 2$).
   - **Counterexample 2** ($k = \kappa = \mathbb F_p$, $j = 1$, $\ell = 0$, $n = 2$, **Abhyankar** valuation on $K$ with $[\widehat K : \widehat K^p] = [K : K^p] = p^2$ and $\dim_E(\mathcal A) = 1 = n - j$). We also show Counterexample 2 persists when $\kappa = \mathbb F_p(y_2)$ lifts the full residue field $\widetilde K = \mathbb F_p(s)$ under the Hasse–Schmidt Taylor deformation $\alpha_T$.

In Section 3 below, we also prove all positive lemmas that *are* derivable directly from the packet, and in Section 4 we give an explicit Artin–Schreier example in the valid Abhyankar $\ell = j = 1$ regime demonstrating why enlarging $F \rightsquigarrow F'$ is genuinely required to separate analytic sheets in the unit polydisc.

---

## 1. Exact Inventory of Missing Definitions and Unstated Inputs

1. **Omitted hypothesis records (`ForallDescentLevel(k, p, \mathfrak q)`):**
   - Ground-field record $G$ (referenced only via $Y.T.\operatorname{an}.\kappa = G.\kappa$).
   - $\operatorname{ValuedPBasisFrame}(k, p, v, G, t, s, e')$ (cited only as `ValuedPBasisFrames.lean`, lines 12 and 22 onwards). In particular, the packet does not state that $t \in K^n$ is a $p$-basis of $K$, nor what $s$ and $e'$ constrain.
   - $\operatorname{DescentLevel}(p, \eta, t, j, \mathfrak q)$ (cited only as `DeckTransformation.lean`, lines 60 and 176–182, and `GroundFieldApproximation.lean`, lines 87–194). The packet explicitly states that the valuation, thickness, cardinality, quotient ($\mathsf{top}, \mathsf{inv}, \mathsf{flat}$), Taylor, hull (dimensions $n, 0, j, n-j$), and ground-coefficient conditions are retained in full, but none of their definitions appear in the packet. In particular, neither the completeness of $E$ or $P$, nor the relation between $T.\ell$, $s$, $j$, $n$, $e_0$, $e''$, nor any topological $p$-independence / hull-dimension condition on $\eta(K)$ over $E$ is stated.

2. **Omitted target fields (`FFiniteGroundFrame(p, E, \kappa)` and `FrobeniusFiniteFrameDatum(F')`):**
   - `FFiniteGroundFrame(p, E, \kappa)` is a 41-field record (`FrameMatrices.lean`, lines 35–80) summarized in one prose sentence plus the formulas for $g_i$, $s_Y$, $r_i^0$, $\mathcal R_{\mathfrak F}$, $\operatorname{IsReduction}$, and the reduced-ideal characterization of $\overline{\mathcal I}$. The packet omits exact definitions of:
     - the deformed coefficient homomorphism $\alpha_T$ (codomain, convergence, and axioms on $\kappa, s^0, s^\sharp$);
     - the "uniform weighted bounds" and "weighted convergence" fields (weights, radii, norms);
     - the "polynomial Frobenius-generation identity" and the integer $\mathfrak F.m_\tau$;
     - the degree bound $\mathfrak F.d_g$ (e.g., whether $\mathfrak F.d_g = F'.N$);
     - the "normality" requirement named after Clause 11 ("normality, the reduced-ideal characterization and the dimension equality are required together");
     - the complete 41-field and 23-field record signatures.

3. **Omitted statements of both accepted inputs:**
   - `FrameValuesProperties(k, p)` ("retains all six clauses for every perfect base of characteristic $p$", citing `thm:pff-frame-values-properties`): none of the six clauses are stated.
   - `ExistsNormalFrameExtension(p)` ("retains its entire quantifier scope and all thirteen grouped conclusions", citing `thm:pff-exists-normal-frame-extension`): neither its quantifier scope nor any of its thirteen conclusions are stated.

---

## 2. Explicit Counterexamples to the Packet-Stated Problem

We construct two settings satisfying every mathematical requirement explicitly stated in the packet — including completeness of $E$ and $P$, perfect norm-surjective $P_0 \subseteq E$, orthonormal $p$-basis $u \in E^j$, isometric $\eta : K \hookrightarrow P$, all clauses of `DenseModelData(p, E, K)`, and all 8 clauses (30 fields) of `OrthonormalFlagFrame` $F$ — for which **no** `OrthonormalFlagFrame` $F'$ enlarging $F$ and **no** $\mathfrak F$ satisfying Clauses 1, 2, 5, 6 of `FrobeniusFiniteFrameDatum(F')` can satisfy Clause 10:
\[
 \operatorname{ev}_{E\hookrightarrow P, F'.x}(G) = 0 \implies G \in \mathcal R_{\mathfrak F}
 \qquad \bigl(G \in E\langle X_0, \dots, X_{F'.M - 1}\rangle\bigr).
\]
In both counterexamples we take $\kappa = \mathbb F_p$, so **any** unital ring homomorphism $\alpha_T : \mathbb F_p \to E[[X', Y']]$ is uniquely forced to be the canonical inclusion $\mathbb F_p \hookrightarrow E \hookrightarrow E[[X', Y']]$ (and if $\alpha_T$ were the zero map, then every $r_i^0 = 0$ and the proof still goes through verbatim). Thus the refutation is completely independent of the omitted definition of $\alpha_T$.

### Preliminary Lemma (Transcendence of the factorial gap series)

**Lemma A.** Let $E$ be any field, and let $Y(W) := \sum_{r=1}^{\infty} W^{r!} \in E[[W]]$. Then $Y(W)$ is transcendental over $E(W)$.

*Proof.* Suppose for contradiction that there exists a nonzero polynomial $P(W, Z) = \sum_{d=0}^D B_d(W) Z^d \in E[W, Z]$ with $P(W, Y(W)) = 0$ in $E[[W]]$. Let $B := \max_{0 \le d \le D} \deg_W B_d$. For each integer $N \ge 1$, put $S_N(W) := \sum_{r=1}^N W^{r!} \in E[W]$. Since $r!$ is strictly increasing for $r \ge 1$, the polynomials $S_N(W)$ have strictly increasing degrees $N!$ and are pairwise distinct. Moreover, $Y(W) - S_N(W) = \sum_{r=N+1}^\infty W^{r!} \in W^{(N+1)!} E[[W]]$, so
\[
 F_N(W) := P(W, S_N(W)) \equiv P(W, Y(W)) = 0 \pmod{W^{(N+1)!}} \quad \text{in } E[[W]].
\]
On the other hand, $F_N(W) \in E[W]$ has degree at most $B + D \cdot N!$. For every integer $N \ge \max(D + 1, B)$, we have
\[
 (N+1)! - D \cdot N! = (N + 1 - D) N! \ge 2 N! > B,
\]
so $\deg_W F_N < (N+1)!$. Together with $W^{(N+1)!} \mid F_N(W)$ in $E[[W]]$, this forces $F_N(W) = 0$ identically in $E[W]$ for all $N \ge \max(D+1, B)$. Hence the nonzero polynomial $P(W, Z) \in E(W)[Z]$ of degree at most $D$ has infinitely many distinct roots $S_N(W)$ in the field $E(W)$, a contradiction. $\square$

---

### Counterexample 1 (Non-Abhyankar, $k = \kappa = \mathbb F_p$, $j = \ell = 0$, $n = 2$)

Fix any prime $p$.

1. **Coefficient field $E = P_0$:** Let $E_0 := \bigcup_{m \ge 0} \mathbb F_p((t^{1/p^m}))$ with the unique nonarchimedean absolute value extending $|t^q| = 2^{-q}$ ($q \in \mathbb Z[1/p]$), and let $E = P_0 := \widehat{E_0}$ be its metric completion.
   - $E$ is a complete nonarchimedean field of characteristic $p$, with residue field $\widetilde E = \mathbb F_p$ and value group $|E^\times| = 2^{\mathbb Z[1/p]}$.
   - $E$ is perfect: $x \mapsto x^p$ is injective with $|x^p| = |x|^p$; for any $a \in E$, choosing $a_m \in E_0$ with $a_m \to a$ and writing $a_m = b_m^p$ ($b_m \in E_0$, since $E_0$ is perfect) gives $|b_m - b_l| = |a_m - a_l|^{1/p} \to 0$, so $b = \lim b_m \in E$ satisfies $b^p = a$.
   - Thus $P_0 = E$ is perfect and norm-surjective ($|P_0| = |E|$), with empty orthonormal $p$-basis $u = ()$ ($j = 0$).

2. **Ambient field $P$ and valued field $K$:** Equip the Tate algebra $E\langle T \rangle = \{\sum_{m \ge 0} c_m T^m : c_m \in E,\, |c_m| \to 0\}$ with the Gauss norm $\|\sum c_m T^m\| = \max_m |c_m|$. Since $\widetilde E[T] = \mathbb F_p[T]$ is an integral domain, the Gauss norm is multiplicative on $E\langle T \rangle$ and therefore extends uniquely to a multiplicative nonarchimedean norm on $\operatorname{Frac}(E\langle T \rangle)$ and on its metric completion $P := \widehat{\operatorname{Frac}(E\langle T \rangle)}$.
   - The closure of $E[T, T^{-1}]$ in $P$ is isometrically isomorphic to the Laurent Tate algebra $E\langle T, T^{-1} \rangle = \{\sum_{m \in \mathbb Z} c_m T^m : c_m \in E,\, \lim_{|m|\to\infty}|c_m| = 0\}$ with norm $\max_m |c_m|$ and residue ring $\mathbb F_p[T, T^{-1}]$.
   - Define
     \[
      y_1 := t T, \qquad y_2 := \sum_{r=1}^{\infty} y_1^{r!} = \sum_{r=1}^{\infty} t^{r!} T^{r!} \in E\langle T \rangle \subseteq P.
     \]
   - Every formal Laurent series $f = \sum_{m \ge m_0} c_m y_1^m \in \mathbb F_p((y_1))$ maps to $\iota(f) = \sum_{m \ge m_0} c_m t^m T^m \in E\langle T, T^{-1} \rangle$; if $c_{m_0} \in \mathbb F_p^\times$, then $|c_{m_0} t^{m_0}| = 2^{-m_0} > 2^{-m} \ge |c_m t^m|$ for all $m > m_0$, so $\|\iota(f)\| = 2^{-m_0}$. Hence $\iota : \mathbb F_p((y_1)) \hookrightarrow E\langle T, T^{-1} \rangle \subseteq P$ is an isometric field embedding.
   - Define $K := \mathbb F_p(y_1, y_2) \subseteq \mathbb F_p((y_1)) \subseteq E\langle T, T^{-1} \rangle \subseteq P$, with $\eta : K \hookrightarrow P$ the inclusion and $v(g) := |\eta(g)|$.

3. **Transcendence and completed compositum:**
   - Suppose $Q(T, y_2) = \sum_{d=0}^D A_d(T) y_2^d = 0$ in $E\langle T \rangle$ with $A_d \in E[T]$. Substituting $T = t^{-1} y_1$ yields polynomials $B_d(W) \in E[W]$ with $A_d(T) = B_d(t T)$. For any fixed $k \ge 0$, pick $N$ with $(N+1)! > k$. Then $y_2 - \sum_{r=1}^N (t T)^{r!}$ has no terms of $T$-degree $\le k$, so the coefficient of $T^k$ in $Q(T, y_2)$ equals $t^k$ times the coefficient of $W^k$ in $\sum_{d=0}^D B_d(W) (\sum_{r=1}^\infty W^{r!})^d \in E[[W]]$. Since $t^k \ne 0$, $Q(T, y_2) = 0$ implies $\sum_{d=0}^D B_d(W) Y(W)^d = 0$ in $E[[W]]$. By Lemma A, every $B_d = 0$, hence every $A_d = 0$.
   - Therefore $y_1 = t T$ and $y_2$ are algebraically independent over $E$ (and in particular over $\mathbb F_p$). Thus $K = \mathbb F_p(y_1, y_2)$ has $p$-basis $t = (y_1, y_2)$ of length $n = 2$.
   - Since $T = t^{-1} y_1$ and $T^{-1} = t y_1^{-1}$ lie in $\langle E, K \rangle_{\rm ring}$ while $E, K \subseteq E\langle T, T^{-1} \rangle$ and $E\langle T, T^{-1} \rangle$ is closed in $P$, we have
     \[
      \mathcal A = \overline{\langle E, \eta(K)\rangle_{\rm ring}} = E\langle T, T^{-1} \rangle.
     \]
   - Set $k = \kappa = \mathbb F_p$, $e_0 = e'' = 0$, $s^0 = s^\sharp = ()$, $t_b = ()$ ($\ell = 0$), $\alpha : \mathbb F_p \hookrightarrow E$ the canonical inclusion, $\rho = \rho_0 = 1/2 < 1$. All clauses of `DenseModelData(p, E, K)` hold immediately.

4. **Verification of all 8 clauses of `OrthonormalFlagFrame` for $F$:**
   Take $M = 4$, $M_1 = 0$, $h = (1, y_1, y_1^{-1}, y_2) \in K^4$, $h^1 = ()$, $N = 2$, $n_f = 2$, $f_0 = Z_0 - 1$, $f_1 = Z_1 Z_2 - 1 \in \mathbb F_p[Z_0, Z_1, Z_2, Z_3]$, and
   \[
    A = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & t^{-1} & 0 & 0 \\ 0 & 0 & t & 0 \\ 0 & -t^{-2} & 0 & t^{-2} \end{pmatrix} \in M_4(E).
   \]
   Then $x = A\eta(h) = (1,\, T,\, T^{-1},\, T^2 + t^4 T^6 + t^{22} T^{24} + \cdots)$.
   - **Clause 1:** $A \in M_4(E)$ is lower triangular, diagonal entries $(1, t^{-1}, t, t^{-2}) \in P_0 \setminus \{0\}$, $h_0 = 1$, $M = 4 > 0$, $A_{00} = 1$.
   - **Clause 2:** $|x_b| = 1 \le 1$ for $b < 4$. For nonzero $c \in E^4$, scale by an entry of maximal norm so $\max_b |c_b| = 1$; then $\widetilde{\sum_b c_b x_b} = \tilde c_0 + \tilde c_1 T + \tilde c_2 T^{-1} + \tilde c_3 T^2 \in \mathbb F_p[T, T^{-1}]$ is nonzero because $1, T, T^{-1}, T^2$ are $\mathbb F_p$-linearly independent. Hence $|\sum_b c_b x_b| = \max_b |c_b| \ge |c_a|$ for all $a < 4$.
   - **Clause 3:** Every $z = \sum_{m \in \mathbb Z} c_m T^m \in \mathcal A = E\langle T, T^{-1} \rangle$ has restricted expansion $z = c_0 + \sum_{m \ge 1} c_m x_1^m + \sum_{m \ge 1} c_{-m} x_2^m$ with $|c_m| \le \max_r |c_r| = |z|$.
   - **Clause 4:** If $H \in E^\circ[X_0, X_1, X_2, X_3]$ has $|H(x)| < 1$, its reduction $\bar H \in \mathbb F_p[X_0, X_1, X_2, X_3]$ lies in $\ker\bigl(\mathbb F_p[X_0, X_1, X_2, X_3] \to \mathbb F_p[T, T^{-1}]\bigr)$ under $(X_0, X_1, X_2, X_3) \mapsto (1, T, T^{-1}, T^2)$, which equals $(X_0 - 1, X_1 X_2 - 1, X_3 - X_1^2)$. Setting $R_0 = X_0 - 1$, $R_1 = X_1 X_2 - 1$, $R_2 = X_3 - X_1^2 \in E^\circ[X]$, we have $\deg R_s \le 2 = N$, $|R_0(x)| = |R_1(x)| = 0 < 1$, and $|R_2(x)| = |t^4 T^6 + \cdots| = 2^{-4} < 1$. Lifting $\bar H = \sum_{s=0}^2 \bar H_s \bar R_s$ to $H_s \in E^\circ[X]$ via $\mathbb F_p \subseteq E^\circ$ yields $\|H - \sum_{s=0}^2 H_s R_s\| < 1$.
   - **Clause 5:** $M_1 = 0$, $t_b = ()$, $s^\sharp = ()$, all conditions hold vacuously.
   - **Clause 6:** $R = \mathbb F_p[1, y_1, y_1^{-1}, y_2] = \mathbb F_p[y_1, y_1^{-1}, y_2]$ has $\operatorname{Frac}(R) = \mathbb F_p(y_1, y_2) = K$.
   - **Clause 7:** With $m_y = 2$ and $y = (y_1, y_2) \in R^2$, since $y_1, y_2$ are algebraically independent over $\mathbb F_p$, every monomial $y_1^a y_2^b$ ($a \in \mathbb Z, b \in \mathbb N$) writes uniquely as $y_1^{i_1} y_2^{i_2} (y_1^{q_1} y_2^{q_2})^p$ ($0 \le i_1, i_2 < p$), giving unique $p$-basis expansions in $R$.
   - **Clause 8:** $\mathbb F_p[Z_0, Z_1, Z_2, Z_3] / (Z_0 - 1, Z_1 Z_2 - 1) \cong \mathbb F_p[Z_1, Z_1^{-1}, Z_3] \xrightarrow{\sim} \mathbb F_p[y_1, y_1^{-1}, y_2] = R$.

5. **Proof that no enlargement $F'$ and datum $\mathfrak F$ can satisfy Clause 10:**
   Suppose for contradiction that there exist an `OrthonormalFlagFrame` $F'$ on this setting, an injection $e : \{0, 1, 2, 3\} \hookrightarrow \{0, \dots, M'-1\}$ ($M' = F'.M$) with $F'.h_{e(l)} = F.h_l$, and a finite ground frame $\mathfrak F$ satisfying Clauses 1, 2, 5, 6, 10 of `FrobeniusFiniteFrameDatum(F')`. Write $h' = F'.h$, $h^{1\prime} = F'.h^1$, $A' = F'.A \in GL_{M'}(E)$, $a' = F'.a \in M_{M'_1, M'}(E)$, $x' = F'.x = A' h'$, $f'_i = F'.f_i \in \mathbb F_p[Z, W]$.
   - By Clauses 1 and 2 of `OrthonormalFlagFrame` for $F'$: $h'_0 = 1$, $A'_{00} = 1$, $A'$ lower triangular, so $x'_0 = 1$; $|x'_b| = 1$ for all $b < M'$; and $|\sum_m c_m x'_m| = \max_m |c_m|$ for all $c \in E^{M'}$ (see Lemma 1 in Section 3).
   - Consider the generator series $g_l(X') = (A^{\prime -1} V)_l = \sum_{m=0}^{M'-1} (A^{\prime -1})_{lm} V_m(X') \in E[X'_1, \dots, X'_{M'-1}]$, where $V_0 = 1$ and $V_m = X'_m$ ($m \ge 1$). Since $V(x') = x' = A' h'$, we have $g_l(x') = h'_l$ for all $l < M'$, and in particular
     \[
      \sum_{m=0}^{M'-1} (A^{\prime -1})_{e(1), m} x'_m = h'_{e(1)} = y_1.
     \]
     By strict $E$-orthonormality of $x'$, $|(A^{\prime -1})_{e(1), m}| \le |y_1| = 1/2$ for every $m < M'$.
   - Consequently, for each $r \ge 1$, every coefficient of the polynomial $(g_{e(1)}(X'))^{r!}$ has norm at most $2^{-r!}$. For each multi-index $I \in \mathbb N^{M'}$, the sum of the $X^{\prime I}$-coefficients of $(g_{e(1)}(X'))^{r!}$ converges in the complete field $E$ to an element $a_I \in E$. Given any $\delta > 0$, choose $R$ with $2^{-R!} < \delta$; for every $I$ of total degree $|I| > (R-1)!$, only terms with $r \ge R$ contribute to $a_I$, so $|a_I| \le 2^{-R!} < \delta$. Hence
     \[
      G(X') := g_{e(3)}(X') - \sum_{r=1}^{\infty} \bigl(g_{e(1)}(X')\bigr)^{r!}
     \]
     is a well-defined restricted power series in $E\langle X'_0, \dots, X'_{M'-1}\rangle$.
   - Moreover, letting $S_N(X') := \sum_{r=1}^N (g_{e(1)}(X'))^{r!}$, every coefficient of $G - (g_{e(3)} - S_N)$ has norm $\le 2^{-(N+1)!}$. Since $|x'_b| \le 1$, evaluating at $x'$ commutes with $N \to \infty$, giving
     \[
      \operatorname{ev}_{E\hookrightarrow P, x'}(G) = g_{e(3)}(x') - \sum_{r=1}^{\infty} \bigl(g_{e(1)}(x')\bigr)^{r!} = y_2 - \sum_{r=1}^{\infty} y_1^{r!} = 0.
     \]
   - Now introduce an indeterminate $U$ over $P$, and let $Q := \widehat{P(U)}$ equipped with the unique multiplicative extension of the Gauss norm on $P[U]$ with $|U| = 1$ (multiplicative because $\widetilde P[U]$ is a domain). Thus $Q$ is a complete nonarchimedean field extending $P$ (hence $E$) isometrically.
   - For any integer $N \ge 1$, set $\varepsilon := t^N \in E^\times$, $\hat y_1 := y_1$, and $\hat y_2 := y_2 + \varepsilon U \in Q$. Because $U$ is transcendental over $P \supseteq E(y_1, y_2)$ and $y_1$ is transcendental over $E$, the pair $(\hat y_1, \hat y_2)$ is algebraically independent over $E$. Since $(y_1, y_2)$ is also algebraically independent over $E$, there is a unique $E$-algebra (field) embedding
     \[
      \psi : E(y_1, y_2) \hookrightarrow Q, \qquad \psi(y_1) = y_1,\quad \psi(y_2) = y_2 + \varepsilon U.
     \]
   - Each $x'_b = \sum_l A'_{bl} h'_l \in E(y_1, y_2)$ ($b < M'$) is a rational function $P_b(y_1, y_2) / Q_b(y_1, y_2)$ with $P_b, Q_b \in E[Y_1, Y_2]$ and $Q_b(y_1, y_2) \ne 0$. Expanding $P_b(y_1, y_2 + \varepsilon U) - P_b(y_1, y_2)$ and $Q_b(y_1, y_2 + \varepsilon U) - Q_b(y_1, y_2)$ in powers of $\varepsilon U$ (zero constant term, $|U| = 1$), both norms tend to $0$ as $|\varepsilon| = 2^{-N} \to 0$. Since $|Q_b(y_1, y_2)| > 0$ for the finitely many indices $b < M'$, choose $N$ sufficiently large that for every $b < M'$,
     \[
      |Q_b(\hat y_1, \hat y_2)| = |Q_b(y_1, y_2)| > 0 \qquad \text{and} \qquad |\psi(x'_b) - x'_b| < 1.
     \]
     Put $\hat x'_b := \psi(x'_b) \in Q$. Then $\hat x'_0 = \psi(1) = 1$, and $|\hat x'_b| = |x'_b| = 1$ for all $b < M'$.
   - Because $Q$ is complete, contains $E$ isometrically, and $|\hat x'_b| \le 1$ for all $b < M'$, evaluation $\operatorname{ev}_{\hat x'} : E\langle X'_0, \dots, X'_{M'-1}\rangle \to Q$ is a well-defined continuous $E$-algebra homomorphism.
   - Since $\psi$ is an $E$-algebra homomorphism on $E(y_1, y_2) \supseteq K$ and $V(\hat x') = \hat x' = \psi(x') = A' \psi(h')$, we obtain
     \[
      g_l(\hat x') = (A^{\prime -1} V(\hat x'))_l = \psi(h'_l) \quad (l < M'), \qquad
      s_Y(g_{M'+r})(\hat x') = \sum_l a'_{rl} \psi(h'_l) = \psi\Bigl(\sum_l a'_{rl} h'_l\Bigr) = \psi(h^{1\prime}_r) \quad (r < M'_1).
     \]
   - Since $\kappa = \mathbb F_p$, any unital ring homomorphism $\alpha_T : \mathbb F_p \to E[[X', Y']]$ is the canonical inclusion $\mathbb F_p \hookrightarrow E \hookrightarrow E[[X', Y']]$ (and if non-unital, $\alpha_T = 0$, giving $r_i^0 = 0$). In the unital case, for every $i < F'.n_f$, $r_i^0 = s_Y(f'_i(\alpha_T, g)) \in E[X']$ satisfies
     \[
      r_i^0(\hat x') = f'_i\bigl(\psi(h'), \psi(h^{1\prime})\bigr) = \psi\bigl(f'_i(h', h^{1\prime})\bigr) = \psi(0) = 0,
     \]
     using Clause 8 of `OrthonormalFlagFrame` ($f'_i(h', h^{1\prime}) = 0$). Also $(\hat x'_0 - 1) = 0$.
   - Therefore, for EVERY $S = \sum_i q_i r_i^0 + q_* (X_0 - 1) \in \mathcal R_{\mathfrak F}$ ($q_i, q_* \in E\langle X'\rangle$), applying the $E$-algebra homomorphism $\operatorname{ev}_{\hat x'}$ gives
     \[
      \operatorname{ev}_{\hat x'}(S) = \sum_i \operatorname{ev}_{\hat x'}(q_i) r_i^0(\hat x') + \operatorname{ev}_{\hat x'}(q_*)(\hat x'_0 - 1) = 0.
     \]
   - On the other hand, evaluating $G(X')$ at $\hat x'$ (using $|\hat x'_b| \le 1$ so evaluation commutes with the uniform limit $N \to \infty$ of $g_{e(3)} - S_N$) yields
     \[
      \operatorname{ev}_{\hat x'}(G) = g_{e(3)}(\hat x') - \sum_{r=1}^{\infty} \bigl(g_{e(1)}(\hat x')\bigr)^{r!}
      = \psi(y_2) - \sum_{r=1}^{\infty} \psi(y_1)^{r!}
      = (y_2 + \varepsilon U) - \sum_{r=1}^{\infty} y_1^{r!} = \varepsilon U \ne 0.
     \]
   - Hence $G \notin \mathcal R_{\mathfrak F}$, contradicting Clause 10 of `FrobeniusFiniteFrameDatum(F')`. $\square$

---

### Counterexample 2 (Abhyankar Valuation on $K$, $\dim_E(\mathcal A) = n - j = 1$, $j = 1$, $\ell = 0$, $n = 2$)

One might suspect Counterexample 1 fails only because the valuation $v$ on $K$ is non-Abhyankar ($e + f = 1 < 2 = n$) and $\dim_E(\mathcal A) = 1 < n - j = 2$. We now show that **even when $v$ on $K$ is Abhyankar (defectless, $[\widehat K : \widehat K^p] = [K : K^p] = p^n$) and $\dim_E(\mathcal A) = n - j$**, Clause 10 still fails under all packet-stated hypotheses (including `DenseModelData`).

Fix any prime $p$.

1. **Fields $P_0, E, P, K$:**
   - Let $P_0 := \widehat{\bigcup_{m \ge 0} \mathbb F_p((t^{1/p^m}))}$ with $|t^q| = 2^{-q}$, and let $E := \widehat{E_1}$ where $E_1 := \bigcup_{m \ge 0} \mathbb F_p(s)((t^{1/p^m}))$ has $|s| = 1$ and $|t^q| = 2^{-q}$ (the Gauss/residue-transcendental extension of $P_0$).
   - Then $P_0 \subseteq E$ is perfect and norm-surjective ($|P_0| = |E| = 2^{\mathbb Z[1/p]}$), $\widetilde E = \mathbb F_p(s)$, and $u = (s)$ ($j = 1$) is a strictly orthonormal $p$-basis of $E$: for $a_0, \dots, a_{p-1} \in E_1$, rescaling so $\max_i |a_i|^p = 1$, the residue of $\sum_{i=0}^{p-1} a_i^p s^i$ is $\sum_{i=0}^{p-1} \tilde a_i^p s^i \in \mathbb F_p(s)$, which is nonzero because $1, s, \dots, s^{p-1}$ are linearly independent over $\mathbb F_p(s^p)$; thus $|\sum a_i^p s^i| = \max_i |a_i|^p$, and passing to completions gives $E = \bigoplus_{i=0}^{p-1} E^p s^i$ strictly orthonormally.
   - Let $P := \widehat{\operatorname{Frac}(E\langle T \rangle)}$ with the Gauss norm $|T| = 1$. Set
     \[
      y_1 := t T, \qquad y_2 := s + \sum_{r=1}^{\infty} y_1^{r!} \in E\langle T \rangle \subseteq P, \qquad K := \mathbb F_p(y_1, y_2) \subseteq P.
     \]

2. **Verification that $K \subseteq E\langle T, T^{-1} \rangle$, $\mathcal A = E\langle T, T^{-1} \rangle$, and $v|_K$ is Abhyankar:**
   - Since $s \in E$, we have $E(y_1, y_2) = E(y_1, y_2 - s)$. By Lemma A (exactly as in Counterexample 1), $y_2 - s = \sum_{r=1}^\infty y_1^{r!}$ is transcendental over $E(y_1)$, so $y_1, y_2$ are algebraically independent over $E$ (and over $\mathbb F_p$). Hence $K = \mathbb F_p(y_1, y_2)$ has $p$-basis $(y_1, y_2)$ of length $n = 2$.
   - Take any nonzero polynomial $Q(y_1, y_2) = \sum_{d \ge d_0} A_d(y_2) y_1^d \in \mathbb F_p[y_1, y_2]$ with $A_d \in \mathbb F_p[Y_2]$ and $A_{d_0} \ne 0$. Since $y_2 - s \in y_1 E\langle T \rangle^\circ$, Taylor expansion gives $A_d(y_2) = A_d(s) + y_1 B_d$ with $B_d \in E\langle T \rangle^\circ$. Since $s$ is transcendental over $\mathbb F_p$ and $A_{d_0} \ne 0$, we have $A_{d_0}(s) \in \mathbb F_p[s] \setminus \{0\} \subseteq E^\times$ with $|A_{d_0}(s)| = 1$. Therefore
     \[
      Q(y_1, y_2) = A_{d_0}(s) t^{d_0} T^{d_0} (1 + w), \qquad w \in E\langle T \rangle,\quad \|w\| \le |y_1| = \tfrac{1}{2} < 1.
     \]
     Since $(1 + w)^{-1} = \sum_{k=0}^\infty (-w)^k \in E\langle T \rangle$, every nonzero $Q(y_1, y_2)$ is a unit in $E\langle T, T^{-1} \rangle$. Thus $K \subseteq E\langle T, T^{-1} \rangle$, and since $T = t^{-1} y_1, T^{-1} = t y_1^{-1} \in \langle E, K \rangle_{\rm ring}$, we obtain $\mathcal A = E\langle T, T^{-1} \rangle$, which has Krull dimension $1 = n - j$.
   - Moreover, the factorization above shows $|Q(y_1, y_2)| = 2^{-d_0}$ and $\widetilde{Q(y_1, y_2) / y_1^{d_0}} = A_{d_0}(s) \in \mathbb F_p(s)$. Hence $|K^\times| = 2^{\mathbb Z}$ (rational rank $e = 1$), $\widetilde K = \mathbb F_p(s) = \widetilde E$ (transcendence degree $f = 1$), $e + f = 2 = \operatorname{tr.deg}(K/\mathbb F_p)$ (Abhyankar), and $\widehat K \cong \mathbb F_p(s)((y_1))$ satisfies $[\widehat K : \widehat K^p] = p^2 = [K : K^p]$.

3. **Initial `OrthonormalFlagFrame` $F$ and disproof of Clause 10:**
   - With $k = \kappa = \mathbb F_p$, $e_0 = e'' = 0$, $t_b = ()$ ($\ell = 0$), $M = 4$, $M_1 = 0$, $h = (1, y_1, y_1^{-1}, y_2)$, and
     \[
      A = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & t^{-1} & 0 & 0 \\ 0 & 0 & t & 0 \\ -s t^{-2} & -t^{-2} & 0 & t^{-2} \end{pmatrix} \in M_4(E),
     \]
     we obtain the exact same tuple $x = A\eta(h) = (1,\, T,\, T^{-1},\, T^2 + t^4 T^6 + t^{22} T^{24} + \cdots)$ as in Counterexample 1, and all 8 clauses of `OrthonormalFlagFrame` (as well as all of `DenseModelData(p, E, K)`) hold by the identical verification (using $\mathbb F_p(s)$-linear independence of $1, T, T^{-1}, T^2$ in $\mathbb F_p(s)[T, T^{-1}]$).
   - For any enlargement $F'$ of $F$ and any $\mathfrak F$ satisfying Clauses 1, 2, 5, 6 of `FrobeniusFiniteFrameDatum(F')`, the restricted series
     \[
      G(X') := g_{e(3)}(X') - s - \sum_{r=1}^{\infty} \bigl(g_{e(1)}(X')\bigr)^{r!} \in E\langle X'_0, \dots, X'_{M'-1} \rangle
     \]
     satisfies $\operatorname{ev}_{x'}(G) = y_2 - s - \sum_{r=1}^\infty y_1^{r!} = 0$. Defining $\psi : E(y_1, y_2) \hookrightarrow Q = \widehat{P(U)}$ exactly as in Counterexample 1 (fixing $E$, $\psi(y_1) = y_1$, $\psi(y_2) = y_2 + \varepsilon U$ with $\varepsilon = t^N$ sufficiently small), every element of $\mathcal R_{\mathfrak F}$ vanishes at $\hat x' = \psi(x')$, whereas $\operatorname{ev}_{\hat x'}(G) = (y_2 + \varepsilon U) - s - \sum_{r=1}^\infty y_1^{r!} = \varepsilon U \ne 0$. Hence $G \notin \mathcal R_{\mathfrak F}$, refuting Clause 10.

4. **Remark (Persistence even when $\kappa$ lifts the full residue field $\widetilde K = \mathbb F_p(s)$):**
   In Counterexample 2, one may alternatively take $\kappa = \mathbb F_p(y_2) \subseteq K$ (trivially valued by $v$), with $p$-basis $s^0 = ()$, $s^\sharp = (y_2)$ ($e_0 = 0, e'' = 1$), and $\alpha : \kappa \to E$ sending $y_2 \mapsto s$. Since $|y_2 - s| = 1/2$, for every $c = P(y_2)/Q(y_2) \in \mathbb F_p(y_2)$ we have $|Q(s)| = 1$ and $|\eta(c) - \alpha(c)| \le 1/2 = \rho_0 < 1$, and all of `DenseModelData` and `OrthonormalFlagFrame` hold (with $f_2 = Z_3 - y_2$). Under the standard Hasse–Schmidt Taylor deformation $\alpha_T(c) = \sum_{\nu \ge 0} \alpha(D_\nu(c)) (g_{\mathrm{idx}} - \alpha(y_2))^\nu$, every $D_\nu(P/Q)(s)$ lies in $\mathbb F_p[s, Q(s)^{-1}] \subseteq E^\circ$, and at $\hat x'$ we have $|g_{\mathrm{idx}}(\hat x') - s| = |(y_2 - s) + \varepsilon U| = 1/2 < 1$ (for $|\varepsilon| < 1/2$), so $\alpha_T(c)(\hat x') = P(y_2 + \varepsilon U)/Q(y_2 + \varepsilon U) = \psi(c)$ for every $c \in \kappa$. Thus $r_i^0(\hat x') = \psi(f'_i(h', h^{1\prime})) = 0$ still holds for all $i$, while $G(\hat x') = \varepsilon U \ne 0$, so Clause 10 still fails. (Conceptually, the quotient $E\langle X' \rangle / \mathcal R_{\mathfrak F}$ has expected dimension $n - \ell = 2$ over $E$, whereas $\dim_E(\mathcal A) = 1 = n - j$, because $\ell = 0 < j = 1$.)

---

## 3. Positive Lemmas Derivable Strictly from the Packet

The following statements are rigorously provable solely from the definitions explicitly present in the packet.

### Lemma 1 (Strict $E$-orthonormality and evaluation of generator series)
Let $F$ be any `OrthonormalFlagFrame` (Clauses 1, 2, 5). Then:
1. $x_0 = 1$, $|x_b| = 1$ for every $b < M$, and $|\sum_{b=0}^{M-1} c_b x_b| = \max_{b < M} |c_b|$ for every $c \in E^M$.
2. $A \in GL_M(E)$, and with $V_0 = 1$, $V_l = X_l$ ($l \ge 1$), $g_l = (A^{-1} V)_l$, $s_Y(g_{M+r}) = \sum_l a_{rl} g_l$, we have
   \[
    g_l(x) = \eta(h_l) \quad (l < M), \qquad s_Y(g_{M+r})(x) = \eta(h^1_r) \quad (r < M_1).
   \]

*Proof.*
(1) By Clause 1, $A$ is lower triangular with $A_{00} = 1$ and $h_0 = 1$, so $x_0 = A_{00}\eta(h_0) = 1$. For any $a < M$, taking $c \in E^M$ with $c_a = 1$ and $c_b = 0$ ($b \ne a$) in Clause 2 gives $1 = |c_a| \le |x_a| \le 1$, hence $|x_a| = 1$. For arbitrary $c \in E^M$, the ultrametric inequality yields $|\sum_b c_b x_b| \le \max_b |c_b||x_b| = \max_b |c_b|$, while Clause 2 gives the reverse inequality.
(2) By Clause 1, $A \in M_M(E)$ is lower triangular with nonzero diagonal entries, hence invertible in $M_M(E)$. Since $x_0 = 1$, we have $V(x) = x = A\eta(h)$, so $g_l(x) = (A^{-1} x)_l = \eta(h_l)$. By Clause 5, $s_Y(g_{M+r})(x) = \sum_l a_{rl} g_l(x) = \sum_l a_{rl} \eta(h_l) = \eta(h^1_r)$. $\square$

### Lemma 2 (Automatic Gauss-norm contraction of $s^\sharp$-deformation linear forms)
Let $F$ be an `OrthonormalFlagFrame`, and suppose $\alpha : \kappa \to E$ satisfies $|\eta(s^\sharp_b) - \alpha(s^\sharp_b)| \le \rho_0 < 1$. By Clause 5, $s^\sharp_b$ occurs as some $h_l$ or $h^1_r$; let $L_b(X) := s_Y(g_{\mathrm{idx}(b)})(X) - \alpha(s^\sharp_b) = d_0 + \sum_{m=1}^{M-1} d_m X_m \in E[X_1, \dots, X_{M-1}]$ be the corresponding affine-linear polynomial. Then
\[
 \|L_b\|_{\mathrm{Gauss}} := \max_{0 \le m < M} |d_m| = |\eta(s^\sharp_b) - \alpha(s^\sharp_b)| \le \rho_0 < 1.
\]

*Proof.* By Lemma 1(1)–(2), $x_0 = 1$ and $d_0 x_0 + \sum_{m=1}^{M-1} d_m x_m = L_b(x) = \eta(s^\sharp_b) - \alpha(s^\sharp_b)$. Strict $E$-orthonormality of $x$ (Lemma 1(1)) gives $\max_{0 \le m < M} |d_m| = |d_0 x_0 + \sum_{m=1}^{M-1} d_m x_m| = |\eta(s^\sharp_b) - \alpha(s^\sharp_b)| \le \rho_0 < 1$. $\square$

### Lemma 3 (Equivalence of the reduced-ideal characterization with the residue kernel under Clause 10)
Let $F'$ be an `OrthonormalFlagFrame` (with $x' = F'.x$) and let $\mathfrak F$ be a finite ground frame with $\mathfrak F.m = F'.M$ such that $\mathcal R_{\mathfrak F} \subseteq \ker(\operatorname{ev}_{E\hookrightarrow P, x'})$ and Clause 10 holds ($\ker(\operatorname{ev}_{E\hookrightarrow P, x'}) \subseteq \mathcal R_{\mathfrak F}$). Then for every polynomial $\bar G \in \widetilde E[X_0, \dots, X_{F'.M - 1}]$ with $\deg \bar G \le \mathfrak F.d_g$,
\[
 \bar G \in \ker\bigl(\widetilde E[X] \to \widetilde{\mathcal A}\bigr)
 \quad\Longleftrightarrow\quad
 \exists G \in E\langle X\rangle^\circ \cap \mathcal R_{\mathfrak F} \text{ such that } \operatorname{IsReduction}(G, \bar G).
\]

*Proof.*
($\Rightarrow$) Let $\bar G \in \ker(\widetilde E[X] \to \widetilde{\mathcal A})$, and pick any polynomial $H \in E^\circ[X]$ with $\operatorname{IsReduction}(H, \bar G)$. Then $|H(x')| < 1$. Since $H(x') \in \mathcal A$, Clause 3 of `OrthonormalFlagFrame` supplies a restricted series $S = \sum_I c_I X^I \in E\langle X\rangle$ with $S(x') = H(x')$ and $|c_I| \le |H(x')| < 1$ for all $I$. Set $G := H - S \in E\langle X\rangle^\circ$. Then $G$ is restricted, every coefficient of $G$ has norm $\le 1$ and the same residue as the corresponding coefficient of $H$ (since $|c_I| < 1$), so $\operatorname{IsReduction}(G, \bar G)$ holds. Furthermore $G(x') = H(x') - S(x') = 0$, so by Clause 10, $G \in \mathcal R_{\mathfrak F}$.

($\Leftarrow$) Suppose $G \in E\langle X\rangle^\circ \cap \mathcal R_{\mathfrak F}$ satisfies $\operatorname{IsReduction}(G, \bar G)$. Pick any polynomial $H \in E^\circ[X]$ lifting $\bar G$. Then $H - G = \sum_I d_I X^I$ is restricted and every coefficient satisfies $|d_I| < 1$. Because $H - G$ is restricted, only finitely many $I$ have $|d_I| \ge 1/2$, whence $\sup_I |d_I| < 1$. Since $G \in \mathcal R_{\mathfrak F} \subseteq \ker(\operatorname{ev}_{x'})$ and $|x'_b| \le 1$, we obtain $|H(x')| = |H(x') - G(x')| = |\sum_I d_I (x')^I| \le \sup_I |d_I| < 1$, i.e., $\bar G \in \ker(\widetilde E[X] \to \widetilde{\mathcal A})$. $\square$

### Lemma 4 (Dimension equality from Clauses 6 and 7)
Let $F'$ be an `OrthonormalFlagFrame`. Then $(t_b, F'.y)$ is a $p$-basis of $K$ over $K^p$, so $[K : K^p] = p^{T.\ell + F'.m_y}$. In particular, whenever $K$ has a $p$-basis $t \in K^n$ (so $[K : K^p] = p^n$) and $\mathfrak F.m_\tau = F'.m_y$, Clause 11 ($T.\ell + \mathfrak F.m_\tau = n$) holds automatically.

*Proof.* Write $R' = F'.R$ and $y = F'.y \in (R')^{m_y}$.
- *Spanning:* By Clause 6, any $z \in K$ is $c/d$ with $c, d \in R'$ and $d \ne 0$. By Clause 7, write $c d^{p-1} = \sum_{I \in \{0,\dots,p-1\}^{\ell + m_y}} (t_b, y)^I r_I^p$ with $r_I \in R'$. Dividing by $d^p$ gives $z = \sum_I (t_b, y)^I (r_I / d)^p$.
- *Linear independence over $K^p$:* Suppose $\sum_I (t_b, y)^I (c_I / d_I)^p = 0$ with $c_I, d_I \in R'$, $d_I \ne 0$. Put $D := \prod_J d_J \in R' \setminus \{0\}$; multiplying by $D^p$ gives $\sum_I (t_b, y)^I (c_I \prod_{J \ne I} d_J)^p = 0$ in $R'$. By uniqueness in Clause 7, $c_I \prod_{J \ne I} d_J = 0$ for every $I$. Since $R' \subseteq K$ is an integral domain and $d_J \ne 0$, $c_I = 0$ for all $I$.

Thus $(t_b, y)$ is a $p$-basis of $K$ of cardinality $T.\ell + F'.m_y$, so $[K : K^p] = p^{T.\ell + F'.m_y}$. Since any two finite $p$-bases of $K$ have the same cardinality $\log_p [K : K^p]$, having $t \in K^n$ a $p$-basis of $K$ yields $T.\ell + F'.m_y = n$. $\square$

---

## 4. Necessity of Enlargement $F \rightsquigarrow F'$ in the Valid Abhyankar $\ell = j$ Regime

Even when all dimensional and valuation-theoretic obstructions of Counterexamples 1–2 are removed (Abhyankar valuation on $K$, $\ell = j$, $t_b$ mapping onto a $p$-basis of $E$, $\dim_E(\mathcal A) = n - j = n - \ell$), an initial `OrthonormalFlagFrame` $F$ can still fail Clause 10 because $E\langle X \rangle / \mathcal R_{\mathfrak F}$ can retain multiple analytic sheets in the unit polydisc; enlarging $F \rightsquigarrow F'$ is genuinely required to separate the sheets.

**Example ($p = 3$, $n = 2$, $j = \ell = 1$).**
Let $P_0, E, P$ be as in Counterexample 2 with $p = 3$ ($E = \widehat{\mathbb F_3(s)((t^{1/3^\infty}))}$, $u = (s)$, $P = \widehat{\operatorname{Frac}(E\langle T \rangle)}$), and $y_1 = t T$. Let $w \in y_1 \mathbb F_3[[y_1]] \subseteq E\langle T \rangle$ be the Artin–Schreier root $w = -y_1 - y_1^3 - y_1^9 - \cdots$ of $w^3 - w = y_1$, set $w_1 := 1 + w \in 1 + y_1 \mathbb F_3[[y_1]]$ (which also satisfies $w_1^3 - w_1 = y_1$), and set $z := y_1^2 w_1 = y_1^2 - y_1^3 - y_1^5 - \cdots \in E\langle T \rangle$.
- Take $K := \mathbb F_3(s, y_1, w_1) \subseteq E\langle T, T^{-1} \rangle$, $t_b = (s)$ ($\ell = j = 1$), $\kappa = \mathbb F_3$, $\mathcal A = E\langle T, T^{-1} \rangle$. Here $K / \mathbb F_3(s, y_1)$ is separable of degree $3$, so $(s, y_1)$ is a $3$-basis of $K$ ($n = 2$), $v|_K$ is Abhyankar, and $\dim_E(\mathcal A) = 1 = n - j = n - \ell$.
- Take $F$ with $h = (1, y_1, y_1^{-1}, z)$ ($M = 4$), $h^1 = (s)$ ($M_1 = 1$), $A = \operatorname{diag}(1, t^{-1}, t, t^{-2})$, $a = (s, 0, 0, 0)$, so $x = (1, T, T^{-1}, T^2 - t T^3 - t^3 T^5 - \cdots)$. Here $R = \mathbb F_3[s, y_1, y_1^{-1}, z] = \mathbb F_3[s, y_1, y_1^{-1}, w_1]$ (since $w_1 = z (y_1^{-1})^2 \in R$), $(s, y_1)$ is a $3$-basis of $R$ over $R^3$ (since $w_1 = w_1^3 - y_1 \in R_0 + R^3$ where $R_0 = \mathbb F_3[s, y_1, y_1^{-1}]$), and the presentation ideal in $\mathbb F_3[Z_0, Z_1, Z_2, Z_3, W_0]$ is $(Z_0 - 1, Z_1 Z_2 - 1, Z_3^3 - Z_1^4 Z_3 - Z_1^7)$.
- All 8 clauses of `OrthonormalFlagFrame` hold for $F$ (with $N = 2$). However, $r_2^0 = (t^2 X_3)^3 - (t X_1)^4(t^2 X_3) - (t X_1)^7 = t^6(X_3^3 - X_1^4 X_3 - t X_1^7)$ factors modulo $t$ as $X_3(X_3 - X_1^2)(X_3 + X_1^2)$, so all three sheets $X_3 = X_1^2(w_1 + c)$ ($c \in \mathbb F_3$) lie in $|X_3| \le 1$. Thus $E\langle X \rangle / \mathcal R_{\mathfrak F} \cong E\langle T, T^{-1} \rangle^3 \not\cong \mathcal A$, and $G(X) = X_3 - X_1^2(1 - t X_1 - t^3 X_1^3 - \cdots) \in \ker(\operatorname{ev}_x) \setminus \mathcal R_{\mathfrak F}$ violates Clause 10.
- Enlarging $F$ to $F'$ with $h' = (1, y_1, y_1^{-1}, y_1^2, z)$ ($e(0)=0, e(1)=1, e(2)=2, e(3)=4$), $h^{1\prime} = (s)$, $x'_3 = t^{-2} y_1^2 = T^2$, and $x'_4 = t^{-3}(z - y_1^2) = -T^3 - t^2 T^5 - \cdots$ adds the relation $Z_3 - Z_1^2 = 0$ ($r_2^{\prime 0} = t^2(X'_3 - X_1^{\prime 2})$). Substituting $g_4 = t^2 X'_3 + t^3 X'_4$ and reducing modulo $X'_3 - X_1^{\prime 2}$ in characteristic $3$ cancels $t^6 X_1^{\prime 6}$:
  \[
   r_3^{\prime 0} \equiv t^7\bigl(t^2 X_4^{\prime 3} - X_1^{\prime 4} X'_4 - X_1^{\prime 7}\bigr) \pmod{r_2^{\prime 0}}.
  \]
  Since $X_1^{\prime -4}(t^2 X_4^{\prime 3} - X_1^{\prime 4} X'_4 - X_1^{\prime 7}) = -X'_4 - X_1^{\prime 3} + t^2 X_1^{\prime -4} X_4^{\prime 3}$ is $X'_4$-distinguished of degree $1$ in $E\langle X'_1, X_1^{\prime -1}, X'_4 \rangle$, Weierstrass division yields $E\langle X' \rangle / \mathcal R_{\mathfrak F'} \cong E\langle X'_1, X_1^{\prime -1} \rangle \xrightarrow{\sim} \mathcal A$, so Clause 10 now holds.

