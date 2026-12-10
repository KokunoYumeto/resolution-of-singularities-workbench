# Mathematical Sanity Check: Book V, Chapter 7 (`ch5_07_witt_lifts.tex`)

- **Source chapter:** `work/WB-0165/v0.3/tome/chapters/25_lifts.tex` (853 lines, 13 statements)
- **Monograph output:** `books/book5_functorial_resolution/chapters/ch5_07_witt_lifts.tex`
- **Target discharged:** `OV-I07` (`PointLiftExistence`, `lift_existence`)
- **Overall verdict:** **PASS — zero genuine mathematical errors or logical gaps found.** Every Witt-vector valuation bound, base-displacement correspondence, jet-minor perturbation estimate, and rescaling argument checks out rigorously across all edge cases (including $b=0$, characteristic-$p$ untilts $\xi = p$, non-closed centre points, $N = h + 3$, $c = 1$, and empty column selections). Two minor expository/citation clarifications from the working draft are recorded below.

---

## 1. Statement-by-Statement Audit

### 1.1 Standing Setup and `lem:c3-witt-normal` (Normality before truncation)
- **Standing valuation assumptions:** $O$ is a perfect complete rank-one valuation ring of characteristic $p$, real-valued norm attaining all values in $(0,1]$ on $O \setminus \{0\}$, infinite residue field, with the root (monic polynomials split) and seminorm (bounded multiplicative ultrametric seminorms on finite-variable $\FF_p$-polynomial rings realized in $O$) hypotheses.
  - *Minor wording clarification (source line 6):* The working draft wrote "all values in $(0,1]$"; obviously $|0|=0$, and the intended property (compare Book IV, `13_sections.tex` line 6: "all values in $(0,1]$ occur") is surjectivity of $|\cdot|\colon O \setminus \{0\} \to (0,1]$. Clarified explicitly in the monograph `conventionsbox`.
  - *Sharp surjectivity verification:* Because monic polynomials split in $O$, $\Frac(O)$ is algebraically closed, so by the tilting equivalence $\Frac(U_\xi)$ is algebraically closed and every element of $U_\xi$ admits a $p$-power-compatible sequence of roots in $U_\xi$, giving genuine surjectivity of $a \mapsto [a] \bmod \xi \colon O \to U_\xi$ (and trivially the identity for $\xi = p$).
- **Normality proof (`lem:c3-witt-normal`):**
  - $W = W(O)$ is a local domain with maximal ideal $\fm_W = \{w : |w_0| < 1\}$, so $A = W[[Y_1,\dots,Y_n]]$ is local; since $\xi$ is distinguished ($\xi_0 \in \fm_O$, $\xi_1 \in O^\times$), $\Phi \in \fm_A$ and $D = A/(\Phi)$ is local.
  - $\ord_Y(\Phi f) = \ord_Y(f)$ holds because $W$ is a domain and $\xi \neq 0$, whence $(\Phi)$ is $(Y)$-adically closed, $(Y)^m \cap (\Phi) = \Phi(Y)^m$, $D$ is $(\cl{Y})$-adically separated and complete, and $\operatorname{gr}_{(\cl{Y})}(D) \cong U_\xi[Y]$ is a domain.
  - Integrality of $z \in \Frac(D)^\times$ gives $0 \neq c \in D$ with $cz^j \in D$ for all $j \ge 0$, hence $\operatorname{in}(c)\operatorname{in}(z)^j \in U_\xi[Y]$. UFD factorization in $\Frac(U_\xi)[Y]$ eliminates denominators in $\operatorname{in}(z)$ (so $\ord(z) \ge 0$), and the **real-valuedness** (rank one) of $|\cdot|_\xi$ ensures $\|\operatorname{in}(c)\|_{\mathrm{G}} > 0$ so $\|\operatorname{in}(c)\|_{\mathrm{G}} \|\operatorname{in}(z)\|_{\mathrm{G}}^j \le 1$ ($j \to \infty$) forces $\|\operatorname{in}(z)\|_{\mathrm{G}} \le 1$, i.e., $\operatorname{in}(z) \in U_\xi[Y]$.
  - Iterative lifting, $(\cl{Y})$-adic convergence of $s = \sum a_k \in D$, and checking $v(z-s) \in \bigcap_m (\cl{Y})^m = 0$ for a fixed denominator $v \in D \setminus \{0\}$ are completely airtight. (Edge case $n = 0$: $D = U_\xi$ is a valuation ring, hence normal local.)

### 1.2 `lem:c3-witt-centre` (A centre ideal and a divisor)
- **Case $b = 0$:** Replacing $H$ by $0$ and $b$ by any $b' \in O$ with $0 < |b'| < 1$ preserves $\Phi = p = p - [b']\cdot 0$ while satisfying $0 < |b'| < 1$ required by `lem:c3-disc-divide` (Book IV). Valid.
- **Part (1):** Every $f' = \sum c_j g_j \in K$ obeys $|f'(0)| \le \max_j |g_j(0)| = |f_*(0)| > 0$ because $|c_j(0)| \le 1$ in $U_{\Phi(0)}$. Thus $\|f\| \le |f_*(0)| = |a|$ for all $f \in K$, giving $K \subseteq [a]D$ and $f_* \in [a]D^\times$ by `lem:c3-disc-divide`, hence $K = [a]D$ together with lifted multipliers in $W$ for both specialized congruences.
- **Part (2):** For $uv = [a]$ ($a \neq 0$, $u$ nonunit), multiplicativity of $\|\cdot\|$ rules out $\|u\| = 1$ (which would force $\|v\| = |a| \implies v \in [a]D \implies u \in D^\times$ by cancellation in the domain $D$). Since $u \neq 0$, $0 < \|u\| < 1$, and surjectivity of $|\cdot|$ onto $(0,1]$ yields $d \in O$ with $\|u\| \le |d| < 1$, giving $u \in [d]D$.

### 1.3 `lem:c3-witt-testing` (Testing over the integers)
- **Hahn valuation ring $O = k[[t^{\RR_{\ge 0}}]]$:** Algebraically closed residue field $k$ of characteristic $p$ and divisible value group $\RR$ ensure $O$ is complete (in fact maximally complete), perfect, attains all values in $(0,1]$, has infinite residue field, and has algebraically closed fraction field (including Artin--Schreier roots via well-ordered series $\sum_{n\ge 1} t^{-1/p^n}$). Thus monic polynomials over $O$ split by integrality.
- **Mixed tests:** Pulling back a bounded multiplicative seminorm with $|p| < 1$ to $\ZZ_{(p)}[x]$, extending continuously to $\ZZ_p[x]$ (and to its $p$-adic completion $\ZZ_p[x]^{\wedge}_{(p)}$, including when $|p|=0$), and applying `lem:c3-disc-realize` (Book IV) with $\kappa = \FF_p$ realizes the seminorm in an untilt $U_\xi$; killing relations and inverting denominators (which have norm~$1$) descends to essentially finite-type $\ZZ_{(p)}$-algebras. Exceptional divisorial valuations of a normalized blowup centred on $V(M)$ satisfy $0 < |M| < 1$, so `lem:c3-disc-rees` (Book IV) characterizes integral closures.
- **Witt representatives over the given $O$:** Formal \'etaleness of $S$ over $\ZZ[x_1,\dots,x_n]$ lifts $S \to U_\xi$ modulo $H^m$ for $H = (p, [b])$ with $\max(|\xi_0|, 0) < |b| < 1$ (or $|\xi_0| \le |b| < 1, |b| > 0$). Critically, $\xi \in H$ ensures that $\ker(W/H^m \to W/((\xi)+H^m))$ is nilpotent, while $|p|_\xi, |[b]|_\xi \le |b| < 1$ ensures $(\xi)$ is $H$-adically closed.
- **Degenerate characteristic-$p$ check ($\xi = p$):** Even if $P(g) = 0$ and $U_\xi = O$ ($\xi = p$), writing $j(g) = pw$ gives $j(F) = p(1 - j(M)w)$ with $1 - j(M)w \in W^\times$ (since $|j(M)| = r < 1$), so $j(F)$ remains distinguished and $(jF) = (p) = (\xi)$.
- **Taylor expansion $J$:** Lifting modulo $(Y)^m$ gives a unique $J\colon S \to W[[Y]]$, and after any integral scaling $Y_i \mapsto c_i Y_i$ ($c_i \in W$), $J(F) = p - [b']H(Y)$ with $|b'| = r \in (0,1)$, matching `lem:c3-disc-divide` and `lem:c3-jac-schwarz` (Book IV).

### 1.4 `lem:c3-witt-chart` (Open charts and their distances) and `cor:c3-witt-image`
- **Existence of open coloured charts:** Because $r_0 \ge 3$ and $x$ is on the boundary, $M \in \fm^3 \subseteq \fm^2$ while $p \in \fm \setminus \fm^2$, so $p - Mg \equiv p \not\equiv 0 \pmod{\fm^2}$ can be included in a minimal regular-parameter generating set of the defining ideal in polynomial space over $\ZZ_{(p)}$. Killing the other generators leaves a regular ambient ring flat over $\ZZ_{(p)}$ with smooth mod-$p$ fibre over the perfect field $\FF_p$; the cotangent sequence for this smooth fibre shows that parameter lifts plus separating transcendence-basis lifts give \'etale coordinates.
- **Chart-independence and symmetry of distance:**
  - $W/I$ is local since $I \subseteq \fm_W$ (both for $D < s \le 1$ and $D \le s < 1$).
  - Openness of the diagonal of an \'etale morphism forces $j \equiv k \pmod{I}$ on all of $S$ (even when $I$ is not nilpotent or not finitely generated, e.g. $s = 1$, $I = \fm_W$!).
  - $D(j,k) < 1$ preserves log norms and gives $v_i \equiv u_i \pmod{I}$ for normalized log units, hence $kF - jF \in [a]I$ with $|a| = r < 1$.
  - Moving $[a]c_1 kF$ across and dividing by the unit $1 - [a]c_1 \in W^\times$ proves $(kF, [b]) = (jF, [b])$ for closed precision $|b| = s < 1$, and taking the union over $s' \in (D(j,k), s)$ proves symmetry for strict precision $s \le 1$.
  - Nonunit log axes are regular parameters (since $A/(x_\mu) = S/(p, x_\mu)$ is regular), hence unique prime factors of $\pi \cO_{X,x}$ in the UFD $\cO_{X,x}$; cancelling the common Teichm\"uller factor $[a_\mu]$ in the untilt domains $U_{jF}, U_{kF}$ transfers relative congruences modulo $I$ across charts and representatives cleanly.
- **Ball-move image (`cor:c3-witt-image`):** Even for an *arbitrary* lift $T_l$ of $T$ (not assumed monomial), writing $T_l = uM + vF$ locally with $u$ a unit and using $|jF|_{kF} \le rs < r$ (from $s < 1$ and the equation estimate of `lem:c3-witt-chart`) locks $|jT_l|_{kF} = r$ via the ultrametric inequality, giving $s = r^N \max_i |y_i| < r^N$. At a boundary point, $\dim \cO_{X_0, x} \ge 1$ so the window inequality $r_0 \ge 2n+1$ automatically guarantees $r_0 \ge 3$.

### 1.5 `lem:c3-witt-motion` (Local correspondence for a moving base)
- **Ambient lift $\Phi \colon S_B \to S$:** Clopen section of an affine \'etale map modulo $F$ keeps $S/(F)$ an open chart of $X$ while refining $S/p$ \'etale-locally; linear-part-$p$ argument ($M \in \fm^2$) makes the equation multiplier $w$ a unit.
- **Displaced equation $F_* = w^{-1}\psi(F_B)$:** Verified explicitly:
  - $\psi(y_i) = \Phi(y_i)(1 + \Phi(M_B)^N b_i)$ on log axes $\implies \psi(M_B) - \Phi(M_B) \in \Phi(M_B)^{N+1}(b) S_1 = M^{N+1}(b) S_1$.
  - $\psi(g_B) - \Phi(g_B) \in M^N(b) S_1$ (by keeping the sheet of $\Phi$ modulo $M^N(b)$).
  - Multiplying by $\Phi(M_B) = uM$ gives $\psi(F_B) - \Phi(F_B) \in M^{N+1}(b) S_1$, hence $F_* - F \in M^{N+1}(b) S_1$.
- **Regularity of $t$ and $t(x_i)/x_i, x_i/t(x_i)$:**
  - *Minor citation refinement (source line 373):* The source cites "Stacks Project, Tag 00P7", which is Section 10.119 (*Discrete valuation rings*). The specific dominating-DVR lemma inside Section 10.119 is Lemma 10.119.13 (**Tag 00PH**), whose positive-dimension hypothesis holds automatically because $1/f$ is a nonzero nonunit in $C[1/f]_{\mathfrak{n}}$. Both tags are cited explicitly in the monograph edition.
  - Because $R \to U_\xi$ is injective and $\Frac(A) = \Frac(A_B)$, clearing a single nonzero denominator in $A_B$ identifies the lifted point $P_2 \colon A \to U_\xi$ with $t \colon A \to \Frac(R) \hookrightarrow \Frac(U_\xi)$ directly, bounding $t(A)$ and locking $|t(x_i)/x_i|_V = 1$.
  - Because $t \colon A \to \Frac(R)$ is injective and $x_i \neq 0$, $t(x_i) \neq 0$ so $x_i / t(x_i)$ is well-defined.
  - Specializing the cleared-denominator relations modulo $(b)$ and cancelling in the domain $R/(b)$ proves $t|_{b=0} = \mathrm{id}$ and $U_i|_{b=0} = 1$.
- **Smooth characteristic-$p$ projections $a, b^*$:**
  - Gluing the sections over $V(M)$ and $V(b)$ along their scheme-theoretic intersection $V(M, b)$ is valid by $B_0/((M)\cap(b)) \xrightarrow{\sim} B_0/(M) \times_{B_0/(M,b)} B_0/(b)$.
  - Smoothness of $b^*$ holds even when the marked centre $x$ is **non-closed**: the section at $b = 0$ gives a left inverse to $(b^*)^*\Omega^1_{(S/p)/\FF_p} \otimes \kappa(q_0) \to \Omega^1_{W_0/\FF_p} \otimes \kappa(q_0)$, which by the Jacobian criterion between smooth $\FF_p$-schemes (EGA IV$_4$ 17.11.1 / Stacks Tag 02G1) implies smoothness near $q_0$ at any point.

### 1.6 `lem:c3-witt-eval` (Evaluating the correspondence)
- Henselianity of $W = W(O)$ ($p$-adically complete with Henselian quotient $O$) lifts representatives to the chosen \'etale sheets uniquely.
- Sharp preimages $\delta_i$ in $U_{kF_B}$ have $|\delta_i| \le D(j\Phi, k)/r^N < 1$ because $|j\Phi(M_B)|_{kF_B} = r$.
- At precision $q \in \{s, r\}$, $|p| \le r \le q < 1$ gives $(J_1 F_*, [h]) = (p, [h])$ for $|h| = q$, so `lem:c3-mix-cutoff` (Book IV) identifies closed $q$-balls via first Witt components modulo $hO$ and relative unit reductions on log coordinates.
- Both Part (1) (closed $s$-ball preservation, including passage to arbitrary open strict charts via `lem:c3-witt-chart`) and Part (2) (bi-directional correspondence between $O$-points of $W_0$ specializing to $V(M, b)$ and small base moves upstairs) check out without gaps.

### 1.7 `lem:c3-witt-window` (Two passages of stability)
- Closed $s$-ball equivalence (from `lem:c3-witt-eval`) gives ball stability of $J$; fixed-parameter pairing (`lem:c3-witt-eval`(1)) plus symmetry of base moves (`lem:c3-witt-chart`) gives move invariance of $|J|$; window properties (Chapter 6) give ball stability of $K$.
- Smooth pullback preserves integral closure of ideals via smooth base change of the finite birational normal Rees algebra.
- **Subtle quantifier check (two valuation rings):** The proof uses a *large* valuation ring $O_{\mathrm{big}}$ (from `lem:c3-witt-testing`) to realize centred discrete valuations on the normalized blowup of $(b^*)^* J^\flat$ over $\Spec \cO_{W_0, w_0}$, deducing the scheme-theoretic equality $a^* J^\flat = (b^*)^* J^\flat$ near $w_0$ (valid because the induction condition holds over *all* $O$ satisfying the point hypotheses, including $O_{\mathrm{big}}$). It then uses smooth functoriality of the characteristic-$p$ rule on $W_1$ and evaluates at an $O$-point over the *original* $O$ supplied by `lem:c3-witt-eval`(2) to conclude $|K|_{P_1} = |K|_{P_2}$. Completely sound.

### 1.8 `lem:c3-witt-jets` (The input norms)
- **Valuation-bound audit ($N \ge h + 3$, $d = [a]$ with $|a| = r$):**
  - $k(f) - j(f) \in d^N W$ and $k(F_B) - j(F_B) \in d^{N+1} W \implies (jF_B, [e]) = (kF_B, [e])$ for all $|e| \ge r^{N+1}$, so $\max(r^{N+1}, |w|_{jF_B}) = \max(r^{N+1}, |w|_{kF_B})$ for every fixed $w \in W$.
  - First input $I + (T^{N-1})$: since $r^{N-1} > r^N > r^{N+1}$, switching $k(g)$ to $j(g)$ costs $\le r^N < r^{N-1}$ and switching untilts is exact above floor $r^{N+1} < r^{N-1}$.
  - Same indexing set $(g_i, b_i)$: $(k(g_i) - b_i k(F_B)) - (j(g_i) - b_i j(F_B)) \in d^N W + d^{N+1} W \subseteq d^{N-1} W$, so admissibility of $b_i$ is identical at $j$ and $k$.
  - Perturbation formulas: $\widetilde{P} - P \in d^N \operatorname{Mat}(W)$ and $\widetilde{v} - v = P\Delta + e$ with $e_i \in d^{2N} W$ (exact Taylor expansion holding $b_i$ fixed).
  - First jet norm $A = \max(r^{h+1}, \sup |\det P|)$: since $N \ge h + 3$, $r^N \le r^{h+3} < r^{h+1}$ and $r^{N+1} \le r^{h+4} < r^{h+1}$, so $A$ is invariant.
  - Second jet norm $B' = \max(r^N A, \sup |\det(v, P_*)|)$: dividing the first column by $d^{N-1}$ yields integral vectors $w, \widetilde{w} \in W^c$ with $\widetilde{w} - w = P(\Delta/d^{N-1}) + e/d^{N-1}$, where $\Delta_\ell/d^{N-1} \in dW$ and $e_i/d^{N-1} \in d^{N+1}W$, and new floor $rA \ge r^{h+2}$.
    - Error (1) from $\widetilde{P}_* \to P_*$: $\le r^N \le r^{h+3} < r^{h+2} \le rA$.
    - Error (2) from $e/d^{N-1}$: $\le r^{N+1} \le r^{h+4} < r^{h+2} \le rA$.
    - Error (3) from $P(\Delta/d^{N-1})$: linear combination of $c$-minors of $P$ (each of norm $\le A$ in $U_{kF_B}$ by the clipped comparison for $A$) with coefficients in $dW$ (norm $\le r$), giving total norm $\le rA$ (sufficient for ultrametric preservation of $\max(rA, \cdot)$!).
    - Clipped untilt switch for $\det(w, P_*)$: valid since $rA \ge r^{h+2} > r^{N+1}$ (as $h + 2 \le N - 1 < N + 1$ for $N \ge h + 3$).
  - Edge cases $N = h + 3$, $c = 1$, and fewer than $c$ (or $c-1$) columns all hold identically.

### 1.9 `thm:c3-witt-stable` (Stability in both towers)
- Strengthening the induction hypothesis with the universal lift $\lambda \colon \Spec D \to X$ over $D = W[[Y]]/(JF(j(M)^N Y))$ propagates cleanly:
  - Pullback of $K$ to $D$ is finitely generated, nonzero at $0$, and constant on open-ball specializations, hence equals $[a]D$ ($a \neq 0$) by `lem:c3-witt-centre`(1).
  - Universal property of blowing up plus normality of $D$ (`lem:c3-witt-normal`) lifts $\Spec D$ to $X' = \NBl_K(X)$ (verified: generic point of $\Spec D$ is off $V(T)$, blowup chart on the regular component is a domain, and $R_0^\nu \subseteq R_0[M_B^{-1}]$ is integral over $R_0$).
  - **Boundary-parameter norm preservation:** Every local boundary parameter $z$ at the centre on $X'$ divides $M_B$; in $D$, $\lambda'(M_B) = j(M_B)\prod(1 + j(M_B)^N Y_i)^{\alpha_i^B} \in [a] D^\times$ has $|(\lambda' M_B)(0)| = \|\lambda' M_B\|$. Multiplicativity of both $|\cdot(0)|$ and $\|\cdot\|$ together with $|\cdot(0)| \le \|\cdot\|$ forces $|(\lambda' z)(0)| = \|\lambda' z\|$, so `lem:c3-disc-divide` makes $\lambda'(z)$ a Teichm\"uller element times a unit in $D$, hence constant in norm across all specializations $Y = [\delta]$.
  - Passing to the equality open $U \subseteq X_L$ preserves both induction hypotheses (locality of $D$ and $X_L \setminus V(T) \subseteq U$), allowing the exact same induction through level $L'$ of the second tower.

### 1.10 `lem:c3-witt-bound`, `lem:c3-witt-colour`, and `thm:c3-witt-lift`
- **Rescaled ring $D = W[[Y_1,\dots,Y_n]]/(G)$:** With $\rho = (jT_l)^N$, $G = J_\rho(F) = p - [b]H$ with $|b| = |T|_{\varphi_0} \in (0,1)$, so `lem:c3-witt-normal` applies.
- **`lem:c3-witt-bound`:** For an arbitrary stage map $l \colon \Spec D \to X_i$ over $P_D$, the $Y = [y]$ specialization $l|_{Y=[y]}$ is automatically identified with the unique move lift of `thm:c3-witt-stable` because $X_i \to X_0$ is separated and an isomorphism off the boundary (clarified explicitly in the monograph proof). Thus $|K_i|_{l|_{Y=[y]}} = |K_i|_{l|_{Y=0}}$, and `lem:c3-witt-centre`(1) yields a uniform generator $f_*$ and Teichm\"uller principality of $l^{-1} K_i \cdot D$.
- **`lem:c3-witt-colour`:** Regular parameter $z$ cutting out a colour through $x$ divides both $T$ and $a$ in $\cO_{X_f, x}$. Since $T_l = x_k^e v$ with $x_k$ logarithmic, $\lambda(T) = (jx_k)^e(1 + \rho Y_k)^e J_\rho(v) \bmod G$ is a nonzero Teichm\"uller element times a unit in $D$, while $\lambda(z)$ is a nonunit by locality of $\lambda$; `lem:c3-witt-centre`(2) yields $\lambda(z) \in [d]D$ ($0 < |d| < 1$), hence $\lambda(a) \in [d]D$.
- **`thm:c3-witt-lift`:** Lifting $P_D$ stage by stage through both towers via `lem:c3-witt-bound` and `lem:c3-witt-normal` (tracking $Y = 0$ via separatedness and landing in $U$ via locality of $D$) yields $\lambda \colon \cO_{X_f, x} \to D$ reducing modulo $(Y)$ to $\varphi_0$. Truncating modulo $(Y)^2$ gives $D/(Y)^2 D \cong Q = (W \oplus W^n)/((jF, \rho\,\ell(F)))$ with $(W^n)^2 = 0$, chart formula $f \mapsto (jf, \rho\,\ell(f)) \bmod (jF, \rho\,\ell(F))$, and colour nonunit representatives via multiplying truncated representatives of $\lambda(a)/[d]$ by $([d], 0)$. The final paragraph applying the theorem to pinned generators on the saturated strict transform $Y$ and verifying uniqueness of local reductions matching on the base chart is completely rigorous.

---

## 2. Summary of Findings for `RES_HUMAN_1_C3`

No genuine mathematical errors, reversed inequalities, or unpatched gaps were found. Two minor expository improvements were made cleanly in the monograph edition:
1. **Standing setup (source line 6):** Clarified "all values in $(0,1]$" as "$|\cdot|\colon O \to [0,1]$ attaining every value in $(0,1]$ on $O \setminus \{0\}$" (avoiding misreading $|0| \in (0,1]$).
2. **Stacks Project tag (source line 373):** Refined the section-level citation "Tag 00P7" (Section 10.119) to "Section 10.119 (Tag 00P7; specifically Lemma 10.119.13, Tag 00PH)" and explicitly noted that $1/f \in \fm_{C[1/f]_{\mathfrak{n}}} \setminus \{0\}$ guarantees $\dim \ge 1$.
3. **Explicit logical transitions:** Made explicit (a) the real-valuedness of $|\cdot|_\xi$ in the $j \to \infty$ Gauss-norm step of `lem:c3-witt-normal`, (b) both steps (perturbation and clipped untilt switch) in the first-input proof of `lem:c3-witt-jets`, and (c) separatedness/birationality identifying $l|_{Y=[y]}$ with the move lift of `thm:c3-witt-stable` in `lem:c3-witt-bound`.
