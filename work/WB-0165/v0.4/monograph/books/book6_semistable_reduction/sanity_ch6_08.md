# Independent Mathematical Sanity Check: Book VI, Chapter 8 (`ch6_08_d08_tilted_fields.tex`)

- **Source audited:** `v0.3/tome/chapters/34_tilt.tex` (all 832 lines, 15 statements)
- **Monograph target:** `books/book6_semistable_reduction/chapters/ch6_08_d08_tilted_fields.tex`
- **Scope:** OV-D08 (Mixed-characteristic tilting, logarithmic coordinate tower, dense tilted model, nearly optimal equal-characteristic charts, comparison of the two tilted subfields, transfer for broad mixed-characteristic fields; Part 3 \S2.3 & Appendix A.1(iii)).
- **Overall verdict:** **PASS — ZERO MATHEMATICAL ERRORS OR LOGICAL GAPS.** Every single theorem, proposition, lemma, exponent, matrix orientation, and boundary case ($p = 2$, $n = 0$, $r = 0$, non-complete $k$, non-Noetherian $O$) has been independently verified from first principles. Several terse passages and one unstated formal definition ("the tilted datum") were identified and clarified cleanly in prose without adding any unproved assumptions.

---

## 1. Cross-Chapter Interface Verification

| Imported statement / symbol | Source in Book VI / Master | Compatibility check |
|---|---|---|
| `lem:c3-d09-integral` ($\Omega^1_{V/O}$ torsion free over $V$) | `ch6_01_d09_differentials.tex` | **Exact match.** Requires only char~$0$, algebraically closed $k$, real-valued $|\cdot|$ with $|p|<1$; completeness of $k$ or $L$ is not needed. |
| `lem:c3-d09-frob` ($a \in V, da \in \lambda \Omega^1_{V/O} \implies a \in V^p + \lambda V$ for $\alpha \le |\lambda| < 1$) | `ch6_01_d09_differentials.tex` | **Exact match.** In `prop:c3-d08-step`, we explicitly verified $|\lambda| < \rho/|c| \le \rho E^{-2B} \le \rho < 1$ and $|\lambda| > \alpha$, so both bounds $\alpha \le |\lambda| < 1$ hold automatically. |
| `lem:c3-d03-layout` (simple-root / conjugate-separation argument) | `ch6_03` (`29_additive.tex`) | **Exact match.** Used in `thm:c3-d08-model` to perturb a primitive equation of $L/L_0$ into $F^\flat[X]$ and obtain a nearby simple root $z \in L$ still generating $L/L_0$. |
| `lem:c3-d07-sandwich` (henselization sandwich and transfer of $E$-goodness without $A \subseteq B$) | `ch6_06_d06_d07_terminal_pairs.tex` | **Exact match.** Used in `thm:c3-d08-transfer` for both $K' \subset K^h$ (which does *not* contain $K$) and $K_1 \subset K^h$, and then for $K \subset K_1 \subset K^h$ together with $K' \subset K_1 \subset (K')^h$. |
| `lem:c3-wild-scale` (monomial chart standard presentation, dual derivations, rescaling of $x_0, x_i$, denominator composition) | `ch6_07` (`33_wild.tex`) | **Exact match.** Used in `lem:c3-d08-epsilon`, `prop:c3-d08-chart`, and `thm:c3-d08-compare`. |
| `cor:c3-r8` (equal-characteristic local uniformization over algebraically closed $k^\flat$ with nontrivial real valuation and countable value group) | Wrapped as `\extref{cor:c3-r8}{Book~I}` | **Exact match.** Section 2 verifies that $k^\flat = (\widehat{k})^\flat$ is algebraically closed of characteristic~$p$ with the same value group as $k$ (nontrivial, countable). |

---

## 2. Stage-by-Stage Mathematical Audit

### Stage 1: Logarithmic Coordinate Tower (Section 1)

1. **`lem:c3-d08-near` (Choosing coordinates):**
   - Broadness bounds $|\partial_r(u)/u| \le C_r$ uniformly over $u \in K^\times$, giving $S = \sup |\det(v(u_1),\dots,v(u_n))| < \infty$; char~$0$ gives a transcendence basis with invertible logarithmic Jacobian, hence $S > 0$.
   - Choosing $t$ within factor $E > 1$ of $S$ gives $|D_i g / g| \le E$ by Cramer's rule on $(v(t_1),\dots,v(t_n))(D_1 g/g, \dots, D_n g/g)^T = v(g)$.
   - Scaling $t_i$ into $[E^{-1}, 1]$ uses density of $|k^\times|$ (divisible nontrivial subgroup of $\RR_{>0}$) and leaves $v(t_i)$ and $D_i$ invariant.
   - Edge case $n = 0$: empty tuple, empty determinant $= 1$. **Verified.**

2. **`lem:c3-d08-taylor` (The Taylor bound):**
   - For $g \in V = L^\circ$, $dg = \sum_i (D_i g / t_i)\,dt_i$ has coefficients bounded by $E / E^{-1} = E^2$. For $|c| \le E^{-2}$, $c(D_i g / t_i) \in V$; by localization $\Omega^1_{V/O} \otimes_V L \cong \Omega^1_{L/k}$ (since $L = V[1/p]$) and torsion-freeness of $\Omega^1_{V/O}$ (`lem:c3-d09-integral`), the relation lifts to $\Omega^1_{V/O}$, proving $c \cdot \Omega^1_{V/O[t]} = 0$.
   - Induction on $m = |I|$: base $m = 1$ gives $[X_i]\Theta(g) = D_i g$, norm $\le E \le E^2 = E^{4(1)-2}$.
   - Inductive step $m > 1$: every cross term ($J, K \neq 0$, $|J| + |K| = m$) has norm $\le E^{4|J|-2} E^{4|K|-2} = E^{4m-4}$. Hence $g \mapsto [X^I]\Theta(g) \bmod \{|b| \le E^{4m-4}\}$ is an $O[t]$-derivation on $V$ (since $\Theta(t_i) = t_i(1+X_i)$ has degree~$1 < m$), annihilated by $c$ for $|c| \le E^{-2}$. Letting $|c| \uparrow E^{-2}$ yields $E^{4m-2}$ on $V$, and ground scaling transfers to $L$.
   - Falling product: $(1+X_i)\partial_{X_i}\Theta(g) = \Theta(D_i g)$ holds because both sides are $k$-derivations agreeing on $t_j$ and $L/k(t)$ is separable algebraic; comparing $[X_i^r]$ inductively yields $\prod_{a=0}^{p-1}(D_i - a) g = p!\,[X_i^p]\Theta(g)$. Since $|p!| = |p| = \alpha$, norm $\le \alpha E^{4p-2} \le \alpha E^{4p}$. **Verified.**

3. **`prop:c3-d08-step` (One extraction of roots):**
   - Constants: $B = n(p-1)$, $G = 4p + 2B + 1$, hypothesis $\rho E^G < 1$. Note $\alpha E^{2G} = (\rho E^G)^2 < 1$, so $\alpha E^B < \alpha E^{B+1} < \rho E^G < 1$.
   - Box projectors $P_a$: denominators $a_i - b \in \{-(p-1),\dots,p-1\} \setminus \{0\}$ have norm~$1$; derivations $D_i$ commute ($[D_i, D_j](t_l) = 0$); $\sum_a P_a = \mathrm{id}$; $\|P_a\| \le E^B$.
   - **Telescoping check:** On $v = x_b^p t^b$, $|(F_r - \lambda_r)v| = |(D_i - b_i)v| \le \alpha E |v|$, $|\lambda_r| \le 1$, $\|F_r\| \le E$. In $\sum_{s=1}^B (\prod_{r<s} F_r)(\prod_{r>s} \lambda_r)(F_s - \lambda_s)v$, term $s$ has norm $\le E^{s-1} \cdot 1 \cdot \alpha E |v| = \alpha E^s |v| \le \alpha E^B |v|$ (sharp: no extra factor of $E$!).
   - Box bound $M \le E^B |Y|$, multinomial error $|Z^p - Y| \le \alpha M \le \alpha E^B |Y| < |Y|$, hence $|Z|^p = |Y|$ and $\{u^a\}$ is a basis of $L_1/L$.
   - **Approximation of $y \in L^\circ$:** $v_a = P_a y / t^a$ satisfies $|v_a| \le E^B / E^{-B} = E^{2B}$ and $|D_i v_a| = |(D_i - a_i) P_a y / t^a| \le (\alpha E^{4p} \cdot E^{(n-1)(p-1)}) / E^{-B} \le \alpha E^{4p+2B}$, so coefficients of $dv_a$ in $dt_i$ are bounded by $\alpha E^{4p+2B+1} = \alpha E^G < \rho$.
   - **Existence and validity of $c, \lambda \in k$:** Since $2B < G$, $E^{2B} < \rho^{-1} = \rho/\alpha$, so $[E^{2B}, \rho/\alpha)$ is nonempty; then $\max(\alpha, \alpha E^G/|c|) < \rho/|c| \le \rho E^{-2B} \le \rho < 1$, confirming both existence by density and $\alpha \le |\lambda| < 1$ for `lem:c3-d09-frob`.
   - **Derivative comparison $|(D'_i Z)^p - D_i Y| \le \alpha E^{B+1} |Y|$:** With $D'_i Z = A + C$, $|A| \le \alpha E M^{1/p}$, $|C| \le M^{1/p}$. In $(A+C)^p - C^p$, terms $1 \le k < p$ have norm $\le \alpha (\alpha E)^k M \le \alpha^2 E M$, and the $k = p$ term has norm $|A|^p \le (\alpha E)^p M \le \alpha E M$ because $\alpha E < 1$. Cross terms of $C^p$ cost $\le \alpha M$; Fermat's little theorem $|a_i^p - a_i| \le \alpha$ costs $\le \alpha M$; comparing with $D_i(x_a^p t^a)$ costs $\le \alpha E M$. Combined error $\le \alpha E M \le \alpha E^{B+1} |Y|$. Since $\alpha E^B < 1$, $|(D'_i Z)^p| \le E|Y| = E|Z|^p$, so $|D'_i Z| \le E^{1/p}|Z|$, proving $u$ is $E^{1/p}$-good. **Verified.**

---

### Stage 2: Field Recovery from Root Approximations (Section 2)

1. **Tilting foundations & prime $p = 2$ check in~\eqref{eq:c3-d08-tilt-dist}:**
   - For $a, b \in U^\circ$, $|a^p - b^p| \le \max(\alpha |a-b|, |a-b|^p)$.
   - **Edge case $p = 2$:** In $U^\flat$ of char~$2$, $-z' = z'$, so $(-z')_N = z'_N$ rather than $-z'_N$. Because $|z'_N - (-z'_N)| = |2 z'_N| \le \alpha$, the estimate $|(z - z')_N - (z_N - z'_N)| \le \alpha$ holds for *every* prime $p \ge 2$! Since $\alpha \le d < 1$, the ultrametric inequality yields $|z - z'| \le d^{p^N} \iff |(z-z')_N| \le d \iff |z_N - z'_N| \le d$ unconditionally for all $p \ge 2$. **Verified.**
   - Algebraic closedness of $U^\flat$ and $\widehat{k}$, and preservation of value group and residue field for $k^\flat = (\widehat{k})^\flat$: all verified.

2. **`lem:c3-d08-sequences` (Approximate sequences):**
   - Scaling by an exact ground sequence $c = (c_N)$ ($c_N \in k^\times$, $|c_0| \ge A$) satisfies $|c_N| = |c_0|^{1/p^N} \to 1$, so it preserves $\limsup$ of all tail errors identically.
   - Downward approximation from $j \gg N$ to $N$: each step reduces error $\epsilon < 1$ to $\max(\rho, \alpha \epsilon, \epsilon^p) = \max(\rho, \epsilon^p)$ (since $\alpha \epsilon < \alpha < \rho$); starting with $j$ large enough that $d^{p^{j-N}} \le \rho$ gives $\rho$-approximation at every level $N \ge 0$. **Verified.**

3. **`thm:c3-d08-hausdorff` (The tilted field of a good basis):**
   - Field closure (inversion uses $|a_N| = |a|^{1/p^N} \to 1$ dominating strict tail errors), integral criterion, $k^\flat \subseteq L$, closedness via~\eqref{eq:c3-d08-tilt-dist}, and upward converse lifting: all verified.
   - Derivations $D_i^\flat$: checked $|(D_{i,N+1} z'_{N+1})^p - D_{i,N} z'_N| \le \max(\alpha E_N^{B+1}, \rho E_N) = \rho E_N$ (using $\alpha E_N^{B+1} \le \rho$ from $\rho E_N^{B+1} \le \rho E^G < 1$). Checked that arbitrary representatives $(w_N)$ give valid approximate sequences $(D_{i,N} w_N)$ (after scaling by exact ground sequence $c$ to integral with tail distance $\delta < 1$, binomial estimate on $(D_{i,N+1}\tilde{w}_{N+1})^p - (D_{i,N+1}\tilde{z}'_{N+1})^p$ gives $\limsup \le \max(\alpha \delta, \delta^p, \rho, \delta) = \delta < 1$). Tail norm raising to $p^N$ recovers the exact bound $E$.
   - $p$-basis $t^\flat$: checked the delicate exponent arithmetic for $(b_{N,a})$: $|b_{N+1,a}|^p \le E_{N+1}^{2B} \le E_N^{2B}$ gives $c_a \in K_N$ with $|b_{N+1,a}^p - c_a| \le \alpha E_N^B |b_{N+1,a}|^p \le \alpha E_N^{3B}$; box bound at level $N$ on $\sum_a (b_{N,a} - c_a) t_{N+1}^a$ gives $|b_{N,a} - c_a| \le E_N^{2B/p} \max(\rho, \alpha E_N^{3B})$, whose $\limsup$ is $\le \rho < 1$. **Verified.**
   - **Expository note (S1):** The working draft referred to "the tilted datum" in `thm:c3-d08-model`, `prop:c3-d08-coord`, and Section 5 without a formal Definition block. We added `def:c3-d08-datum` right after `thm:c3-d08-hausdorff` stating the exact package of conclusions of `thm:c3-d08-hausdorff`.

---

### Stage 3: Dense Function Field on the Tilt Side (Section 3)

1. **`lem:c3-d08-rational` (Approximating the rational field):**
   - $R = \theta(W(P^\circ)) \subseteq \Omega^\circ$: $\Omega^\circ$ is $p$-adically complete because $|\cdot|$ is real-valued with $0 < |p| < 1$ (so the $p$-adic and valuation-metric topologies coincide). Functoriality of $W(-)$ on the perfect ring $P^\circ$ makes $R$ a subring.
   - Divisibility by $p$ ($x \in R, |x| \le \alpha \implies x/p \in R$) uses $p^\flat \in (k^\flat)^\circ \subseteq P^\circ$ and additivity of $R$. Closedness of $R$ follows from $p$-adic completeness of $W(P^\circ)$ and continuity of $\theta$.
   - Quotient closure ($x, y \in R, |y| \le |x|, x \neq 0 \implies y/x \in R$) gives $k(t_N)^\circ \subseteq R$ for all $N$, and~\eqref{eq:c3-d08-tilt-dist} yields $L_0 \subseteq P$.
   - Descent from $P$ to $\overline{F^\flat}$: conjugating the constant-digit projector $P_0^\flat$ ($\|P_0^\flat\| \le E^B$) by Frobenius$^{-r}$ gives $\Pi_m\colon L_0^{1/p^m} \to L_0$ with norm $\le \prod_{r=1}^m E^{B/p^r} < E^{B/(p-1)}$ independent of $m$, sending $(F^\flat)^{1/p^m}$ into $F^\flat$. **Verified.**

2. **`lem:c3-d08-finite` (Finite rank after passage to the tower):**
   - Complete nontrivially valued $L_0$ gives norm equivalence on $\bigoplus_{i=1}^{d+1} L_0 z_i$; $[K_N : k(t_N)] \le [K : F] = d$ gives normalized relations lifted via converse approximation for $F$, producing $|S| \le \rho^{p^N} < c$, contradiction.
   - Separability: $L = L^p(t^\flat) \subseteq L_0 L^p \implies L = L_0 L^{p^m}$ for all $m$, ruling out any inseparable subextension. **Verified.**

3. **`thm:c3-d08-model` (The tilted model):**
   - Uniqueness of $L$ from the integral criterion via $L = (k^\flat)^\times \cdot L^\circ$.
   - Perturbation of primitive equation of $L/L_0$ via `lem:c3-d03-layout` produces $L_f = F^\flat(z)$ dense in $L$ and finite separable over $F^\flat$; $p$-independence of $t^\flat$ over the perfect field $k^\flat$ gives algebraic independence ($\trdeg = n$); implicit differentiation restricts $D_i^\flat$ to $L_f$, proving broadness.
   - Value group and residue comparison verified in both directions (noting also that unit residues of $L$ already match residues in $K$ at level $N = 0$). **Verified.**

---

### Stage 4: Nearly Optimal Charts and Basis Change (Section 4)

1. **`lem:c3-d08-epsilon` (Approximation of the logarithmic determinant):**
   - Matrix orientation checked: $d'_j = \sum_i (d'_j(z_i)/\nu_i)\,d_i$ makes $A(C, C') = (d'_j(z_i)/\nu_i)_{i,j}$ multiplicative on chains, with entries in $R_{C'}$ (norm $\le 1$) and inverse entries $d_i(z'_j)/\nu'_j$ bounded uniformly by broadness of $F$ since $|z'_j| \le |\nu'_j|$.
   - Rescaling $x_0, x_1, \dots, x_r$ via `lem:c3-wild-scale` to norms $> \delta^{1/(r+1)}$ gives $|\pi| > \delta$ (including $r = 0$, where $x_0 = \pi$) and $j(C', C) = 1$, hence $e(C) > \delta$ and $|x_i| > |\pi| > H^{-1}$ for $1 \le i \le r$.
   - Dominating chart containing any $z \in F^\circ$ plus adjugate bound gives $|d_i z| \le H|z|$ on $F$; unit rescalings $1+y_j$ and $W_l$ give $D_i^f$ with the same bound $H$; Lagrange projectors extend $p$-basis property and bound $H$ to $\widehat{F}$. **Verified.**

2. **`prop:c3-d08-coord` (Comparison of first derivatives):**
   - Verified $\rho < H^{-1} < |f_i^\sharp|$ (from $\rho H^{4G} < 1$), giving $|u_i| = |f_i| > H^{-1}$.
   - Verified $\norm{Dg - (D^\flat z)^\sharp} \le \rho E$ by starting the $\rho$-approximants at $z'_0 = g$ and scaling by an exact ground sequence with $|c_0| \downarrow E$.
   - Verified matrix orientation: $M_{ij} = D_i u_j / u_j$, $(M_f)_{ij} = D_i^\flat f_j / f_j$ satisfy $D^\flat = M_f D^f$ and $D = M D^u$ (no transpose error!).
   - Verified sharp-of-sum error $\le \alpha E H$ by scaling to integral and reducing modulo~$p$, yielding $\norm{Dg - M(D^f z)^\sharp} \le \rho E H^2$.
   - **Exponent check (S3):** Multiplying $\rho E^G < 1$ and $\rho H^{4G} < 1$ and taking square roots gives $\rho E^{G/2} H^{2G} < 1$; since $G = 4p + 2n(p-1) + 1 \ge 9$, both $\rho E^2 H^2 < 1$ and $\rho E H^2 < 1$ hold strictly! Geometric series in $M_n(\Omega)$ gives $M \in GL_n(K)$ with $\norm{M^{-1}} \le H$, hence $\norm{D^u g} \le \max(H, \rho E H^3) = H$, so $u$ is $H$-good (and $H^4$-good). **Verified.**

3. **`prop:c3-d08-chart` (An ordinary chart from the tilted chart):**
   - Relative errors on $x_i$ and $x_0 = \pi/\prod x_i$ are $< \rho H < 1$.
   - **Precision check on $y$-block (S4):** Because $f_j = 1 + y_{f,j}$ in $\Omega^\flat$, $|f_j^\sharp - (1 + y_{f,j}^\sharp)| \le \alpha$ (not $0$), giving $|y_j - y_{f,j}^\sharp| \le \max(\rho, \alpha) = \rho < 1$, so all $y_j$ remain small.
   - Coefficient errors $\le \rho H < \alpha^{1/4}$ (since $\alpha H^{32} < 1 \implies \alpha H^4 < 1 \implies \alpha^{1/2} H < \alpha^{1/4}$).
   - Newton iteration in $\widehat{K}$ gives $\theta \in K^h$ with $|\theta - \theta_f^\sharp| \le \rho H \le \alpha^{1/4}$ and $|G'(\theta)| = 1$.
   - All chart axioms of `thm:c3-d01-chart` (value/residual independence, maximal ideal generation via field localization at the simple root $\overline{\theta}$, simple-root residue property, prescribed ranks $r, s$ via $K' \subseteq K(\theta) \subset K^h$, and $\trdeg_k K' = r + c + s$) verified in full. **Verified.**

---

### Stage 5: Comparing the Two Tilted Subfields and Transfer (Section 5)

1. **`lem:c3-d08-sub` (Substitution in the completed field):**
   - Iterated $q$-digit bound ($q = p^m$): $|b_a|^q |f^a| \le H^{B(q-1)/(p-1)} |z|$.
   - Homomorphism $\Phi_m$ is well-defined because $(f_i + X_i)^q - f_i^q = X_i^q \equiv 0 \pmod{(X_1^q,\dots,X_n^q)}$ in char~$p$.
   - For $I \neq 0$, least $q = p^m > \max_i I_i$ satisfies $p^{m-1} \le \max_i I_i \le |I|$ and $(q-1)/(p-1) < \frac{p}{p-1} p^{m-1} \le 2|I|$ for all $p \ge 2$; dividing by $|f^I| > H^{-|I|}$ gives $|[X^I]\Phi(z)| \le H^{(2B+1)|I|} |z|$. Evaluation at $X = v - f$ ($\norm{v - f} \le \rho$ by~\eqref{eq:c3-d08-tilt-dist}) converges with $|\iota(z) - z| \le \beta |z|$, $\beta = \rho H^{2B+1} < 1$.
   - **Critical exponent cancellation check (S5):** For $H^4$ in place of $H$, $B/(p-1) = n(p-1)/(p-1) = n$ cancels $(p-1)$ exactly, giving $|b_a|^q |v^a| \le (H^4)^{n(q-1)} |w| = H^{4n(q-1)} |w|$! Moreover $2B + 1 + 4n = 2n(p-1) + 4n + 1 \le 8n(p-1) + 1 < 4G$, so $\beta H^{4n} < \rho H^{4G} < 1$, allowing $\beta < \eta < H^{-4n}$ and making $\eta^q H^{4n(q-1)} = H^{-4n}(\eta H^{4n})^q \to 0$. Closedness of $P = \iota(L)$ and $Q = L_1$ forces $P = Q$. **Verified.**

2. **`thm:c3-d08-compare` (Comparison for all the permitted lifts):**
   - $L' \subseteq L_1 = \iota(L)$ and density of $\iota(L_f) = k^\flat(v, \iota(\theta_f))$ reduce equality to $b = \iota(\theta_f) \in L'$.
   - Level-$N$ approximation of $w_N = (\pi_f)_N / \prod_i v_{N,i}$ by approximating $(\pi_f)_N \in (\widehat{k})^\circ$ in $k^\circ$ within $\alpha |\prod_i v_{N,i}|$ before dividing produces $P_N \in (K'_N)^\circ[Z]$ with $|P_N(b_N)| \le \alpha$ and $|P'_N(b_N)| = 1$.
   - Residue check: $c = \overline{b_0} = \overline{\theta} \in \widetilde{K'}$ is separable over $A = \widetilde{k}(\overline{W})$, so $A(c)/A(c^q)$ is both separable and purely inseparable, hence $A(c) = A(c^q)$, whence $c^{1/q} \in A^{1/q}(c) \subseteq \widetilde{K'_N}$ (using perfection of $\widetilde{k}$ and $v_{N,l} \in K'_N$).
   - Newton lifting from a lift $\xi_0 \in (K'_N)^\circ$ of $\overline{b_N} = c^{1/q}$ gives a root $r_N \in (\widehat{K'_N})^\circ$ with $|r_N - b_N| < 1$; Taylor factorization of $P_N(r_N) - P_N(b_N)$ with $|P'_N(b_N)| = 1$ gives $|r_N - b_N| = |P_N(b_N)| \le \alpha < \rho$, placing $b \in L'$ by the integral criterion. **Verified.**

3. **`lem:c3-d08-dense` and `thm:c3-d08-transfer`:**
   - Iterated relative approximation ($d \in (\rho, 1)$) proves density of $A$ in $B$, and algebraicity in char~$0$ gives $B \subseteq A^h$.
   - Assembly in `thm:c3-d08-transfer` chains all five stages cleanly, including edge case $n = 0$ (where $K = K' = k$ and $x_0 = \pi$ gives a valid chart with $r = c = s = 0$). **Verified.**

---

## 3. Summary of Clarifications Applied (Zero Mathematical Changes)

1. Added `def:c3-d08-datum` immediately after `thm:c3-d08-hausdorff` to define "the tilted datum" explicitly before its first use in `thm:c3-d08-model`.
2. Replaced hardcoded `\tag{1}` with a chapter-safe `\label{eq:c3-d08-tilt-dist}` and `\eqref{eq:c3-d08-tilt-dist}` and explicitly verified the $p = 2$ sign congruence.
3. Wrote out the short arithmetic justifications for $\alpha \le |\lambda| < 1$ (`prop:c3-d08-step`), $\rho E^2 H^2 < 1$ (`prop:c3-d08-coord`), $|y_j - y_{f,j}^\sharp| \le \rho$ (`prop:c3-d08-chart`), and $B/(p-1) = n$ together with $\beta < H^{-4n}$ (`lem:c3-d08-sub`).
4. Wrapped `cor:c3-r8` as `\extref{cor:c3-r8}{Book~I}` and `conv:V1` as `\extref{conv:V1}{V1 (Module~0B)}` for clean standalone and master compilation.
5. Scrubbed working-run comment headers into a clean `provenancebox` at the end of the chapter.
