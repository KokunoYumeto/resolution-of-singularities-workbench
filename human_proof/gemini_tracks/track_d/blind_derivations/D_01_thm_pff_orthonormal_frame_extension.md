# Blind Independent Derivation D_01: `thm:pff-orthonormal-frame-extension` (C6 100.1)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `b06861f7412ab029b4150a9cba4c4c03f17ca70fe381b25665867a92effb5a5b`
- Blind derivation SHA-256: `795b4bd1055ee08c5788f80be9a2149ec33063b3c558723efec0498caac98626`
- Verdict: `gap_or_obstruction_found`
- Dependencies used: Packet definitions (ground G, p-independence, thick valuation, small isometric point, T.OrthonormalOverUnitBall, orthonormal flag frame clauses 1-6), Hilbert's Basis Theorem (Noetherianity of polynomial rings over fields), Standard field theory of p-bases in characteristic p (degree multiplicativity of Frobenius, Steinitz exchange for p-independence), Fundamental inequality of valuation theory for finite extensions of complete rank-1 valued fields, Ingleton-Fleischer best-approximation lemma for finite-dimensional orthonormal spaces over spherically complete fields (proved self-contained), Formal inverse function theorem over commutative rings (proved self-contained), Cramer's rule over commutative rings, Deg-lex well-ordering on N^j and Gauss lemma for bounded formal power series (proved self-contained), Weierstrass division over pi-adically complete rings (proved self-contained), Well-ordering of finite sums of well-ordered subsets of R (proved self-contained)

## Obstructions / Notes

The target theorem `thm:pff-orthonormal-frame-extension` cannot be proved strictly from the proof-free packet D_01 + standard published mathematics because the chapter text omits the entire definition of `SettingWithHull` T (citing `GroundFieldApproximation.lean`, lines 87-194, which is unavailable under the strict blind protocol). Only Clauses 3 and 6 (and the p-degree finiteness consequences of a ground G) are unconditional from the packet. We exhibit explicit, self-contained counterexamples proving that: (1) Clause 1 fails without spherical completeness of N (even for a nontrivial thick valuation with complete N and |P_0^x| = |N^x| = |P^x|) and without |P_0^x| covering best-approximation distances; (2) Clause 2 fails even when P_0 <= N <= P are all spherically complete, |P_0^x| = |N^x| = |P^x|, \widetilde{\eta(K)} <= \widetilde{N}, \widetilde{O_A} is finitely generated over \widetilde{N}, and v is Abhyankar thick; (3) `T.OrthonormalOverUnitBall` fails without the omitted compatibility/arity axioms on `tay` and `st` (e.g. for constant `tay`, or for j=1 when `tay` maps into the same single-variable ring P[[Z_1]]); and (4) Clauses 4-5 require the omitted finiteness and p-independence axioms on \kappa_*, T.tb, T.an.ss. Section 4 provides complete, gap-free conditional proofs of all 7 claims under explicit axioms (H1)-(H4) supplying the omitted `SettingWithHull` structure.

## Independent Proof

# Independent Derivation and Obstruction Analysis for `thm:pff-orthonormal-frame-extension` (`D_01`, C6 `100.1`)

## 1. Verdict Summary

**Verdict:** `gap_or_obstruction_found`.

The target statement `thm:pff-orthonormal-frame-extension` **cannot be proved strictly from the proof-free packet plus standard published mathematics**, because of a structural specification gap in the chapter statement: the entire record `SettingWithHull` $T$ (and its underlying `UltrametricSetting`) is omitted from the text and delegated by citation to `GroundFieldApproximation.lean`, lines 87--194. Specifically, the packet leaves undefined:
- the chain of subfields $P_0 \subseteq N = T.K' \subseteq T.KK \subseteq P$ and their completeness / value-group / approximation properties;
- the maps $\operatorname{tay}, \Phi, \operatorname{st}$ (including their domains, codomains, arities, and compatibility with $N, K, u, \varepsilon, t$);
- the tuples $u, \varepsilon, t$, the hull $H$, its lift, the independent integral span, and the ground map and its bounds;
- the objects $\kappa_* = T.\operatorname{an}.\operatorname{kst}$, $T.\operatorname{tb}$, and $T.\operatorname{an}.\operatorname{ss}$;
- the definition of a "big isometric extension $i : P \hookrightarrow Q$".

Below we establish:
1. **Unconditional results (Section 2):** The exact parts of the theorem that hold unconditionally from the packet alone — Clause 3, Clause 6, and the structural $p$-basis finiteness consequences of a ground $G$.
2. **Explicit counterexamples proving that the omitted hypotheses are essential (Section 3):**
   - **Counterexample 1a (to Clause 1):** An explicit small isometric point with a nontrivial **thick** rank-1 valuation $v$ on $K = \mathbb{F}_p(x, y)$ and a **complete** subfield $P_0 = N \subseteq P$ with $|P_0^\times| = |N^\times| = |P^\times|$ for which Clause 1 fails (showing spherical completeness / best-approximation attainment for $N$ is necessary).
   - **Counterexample 1b (to Clause 1):** Failure of Clause 1 when $N$ is spherically complete but $|P_0^\times| \subsetneq |\mathcal{A}^\times|$.
   - **Counterexample 2 (to Clause 2):** An explicit small isometric point with a nontrivial **Abhyankar thick** valuation $v$ on $K = \mathbb{F}_p(u, w)$, where $P_0 \subseteq N \subseteq P$ are **all spherically complete**, $|P_0^\times| = |N^\times| = |P^\times|$, $\widetilde{\eta(K)} = \mathbb{F}_p \subseteq \widetilde{N}$, and $\widetilde{\mathcal{O}_{\mathcal{A}}} = \widetilde{N}[Z, Z^{-1}]$ is finitely generated over $\widetilde{N}$, yet **Clause 2 fails for every finite tuple $h \in K^M$ and every matrix $A \in M_M(N)$**. This proves that Clause 2 genuinely requires a strong analytic hull/approximation hypothesis from the omitted `SettingWithHull` record, not merely spherical completeness, value-group covering, and finite generation of the residue algebra.
   - **Counterexamples 3a and 3b (to `T.OrthonormalOverUnitBall`):** Failure at $d = 2$ if $\operatorname{tay}$ is constant, and failure for all $d > m$ if $j = 1$, $P$ is complete, $\operatorname{tay}$ maps into the same single-variable ring $P[[Z_1]]$, and $\operatorname{st} \in Z_1 \mathcal{O}_P[[Z_1]]$ has nonzero reduction of order $m \ge 1$.
   - **Obstruction 4 (to Clauses 4 and 5):** Necessity of $K/\kappa_*$ being finitely generated, $T.\operatorname{tb}$ being finite and $p$-independent in $K$, and $T.\operatorname{an}.\operatorname{ss}$ being finite in $K$.
3. **Complete conditional proofs of all 7 claims (Section 4):** Assuming explicit, clearly stated axioms (H1)--(H4) filling in the omitted `SettingWithHull` fields, we give complete, self-contained proofs of `T.OrthonormalOverUnitBall` (including arbitrary bounded series over arbitrary isometric extensions via a formal inverse function isometry, Cramer's rule, and a deg-lex Gauss lemma for bounded power series) and of Clauses 1--6 of the complete orthonormal flag frame $F$.

---

## 2. Unconditional Results from the Packet Alone

Throughout, for any nonarchimedean normed field $L$ with multiplicative norm $|\cdot|$, write $\mathcal{O}_L = \{a \in L : |a| \le 1\}$, $\mathfrak{m}_L = \{a \in L : |a| < 1\}$, and $\widetilde{L} = \mathcal{O}_L / \mathfrak{m}_L$ for its valuation ring, maximal ideal, and residue field, with canonical reduction map $a \mapsto \widetilde{a}$.

### Proposition 2.1 (Unconditional proof of Clause 3)
Let $N \subseteq P$ be any normed subfield and let $x = (x_1, \dots, x_M) \in \mathcal{O}_P^M$ be any finite integral tuple. Then there exists an integer $D \ge 0$ such that every integral polynomial $G \in \mathcal{O}_N[Z_1, \dots, Z_M]$ with $|G(x)| < 1$ can be written as
$$G = \sum_{s=1}^q H_s R_s + E,$$
where $H_s, R_s \in \mathcal{O}_N[Z_1, \dots, Z_M]$ are integral, $\deg R_s \le D$, $|R_s(x)| < 1$, and every coefficient of $E \in N[Z_1, \dots, Z_M]$ has norm $< 1$.

*Proof.*
Since $|x_a| \le 1$ for every $a$, the residue tuple $\widetilde{x} = (\widetilde{x}_1, \dots, \widetilde{x}_M) \in \widetilde{P}^M$ is defined, and reduction modulo $\mathfrak{m}_P$ commutes with evaluation of integral polynomials over $N$: for any $G \in \mathcal{O}_N[Z_1, \dots, Z_M]$,
$$|G(x)| < 1 \iff \widetilde{G(x)} = 0 \text{ in } \widetilde{P} \iff \widetilde{G}(\widetilde{x}) = 0.$$
Thus $|G(x)| < 1$ holds if and only if $\widetilde{G}$ lies in the ideal
$$I := \ker\bigl(\operatorname{ev}_{\widetilde{x}} : \widetilde{N}[Z_1, \dots, Z_M] \to \widetilde{P}\bigr).$$
Because $\widetilde{N}$ is a field, $\widetilde{N}[Z_1, \dots, Z_M]$ is Noetherian by Hilbert's Basis Theorem. Hence $I$ is generated by finitely many polynomials $\bar{R}_1, \dots, \bar{R}_q \in \widetilde{N}[Z_1, \dots, Z_M]$.

For each $s \in \{1, \dots, q\}$, lift each nonzero coefficient of $\bar{R}_s$ to an element of $\mathcal{O}_N$ with the same residue in $\widetilde{N}$, and lift zero coefficients to $0$. This produces an integral polynomial $R_s \in \mathcal{O}_N[Z_1, \dots, Z_M]$ with $\widetilde{R}_s = \bar{R}_s$ and the same support (hence the same total degree and per-variable degrees) as $\bar{R}_s$. Set $D := \max(\{0\} \cup \{\deg R_s : 1 \le s \le q\})$. Since $\widetilde{R_s(x)} = \bar{R}_s(\widetilde{x}) = 0$, we have $|R_s(x)| < 1$ for every $s$.

Now let $G \in \mathcal{O}_N[Z_1, \dots, Z_M]$ satisfy $|G(x)| < 1$. Then $\widetilde{G} \in I$, so there exist $\bar{H}_1, \dots, \bar{H}_q \in \widetilde{N}[Z_1, \dots, Z_M]$ with $\widetilde{G} = \sum_{s=1}^q \bar{H}_s \bar{R}_s$. Lifting each $\bar{H}_s$ coefficientwise to an integral polynomial $H_s \in \mathcal{O}_N[Z_1, \dots, Z_M]$ with $\widetilde{H}_s = \bar{H}_s$, the difference $E := G - \sum_{s=1}^q H_s R_s \in \mathcal{O}_N[Z_1, \dots, Z_M]$ satisfies $\widetilde{E} = 0$ in $\widetilde{N}[Z_1, \dots, Z_M]$. Equivalently, every coefficient of $E$ lies in $\mathfrak{m}_N$, i.e. has norm $< 1$. $\square$

### Proposition 2.2 (Unconditional proof of Clause 6)
For any subfield $\kappa_* \subseteq K$ and any finite tuples $h \in K^M$, $h^1 \in K^{M'}$, the kernel of the $\kappa_*$-algebra evaluation homomorphism $\kappa_*[X_0, \dots, X_{M-1}, Y_0, \dots, Y_{M'-1}] \to K$, $(X, Y) \mapsto (h, h^1)$, is generated by finitely many polynomials over $\kappa_*$.

*Proof.*
Immediate from Hilbert's Basis Theorem applied to the polynomial ring $\kappa_*[X, Y]$ over the field $\kappa_*$. $\square$

### Lemma 2.3 (Finiteness of $[K : K^p]$ and invariance under finite algebraic extensions)
Let $K$ be a field of characteristic $p > 0$.
1. If $K / L$ is a finite algebraic extension, then $[K : K^p] = [L : L^p]$ (both finite and equal, or both infinite).
2. If $K$ admits a ground $G$ (a subfield $\kappa \subseteq K$ with a finite absolute $p$-basis and $K / \kappa$ finitely generated), then $[K : K^p] = [\kappa : \kappa^p] \cdot p^{\operatorname{tr.deg}_\kappa K} < \infty$.
3. Consequently, for any subfield $\kappa_* \subseteq K$ over which $K$ is finitely generated, $[\kappa_* : \kappa_*^p] = [K : K^p] / p^{\operatorname{tr.deg}_{\kappa_*} K} < \infty$.
4. If $[K : K^p] < \infty$ and a valuation $v : K \to \mathbb{R}_{\ge 0}$ satisfies the thickness inequality for a single $K^p$-basis $e_1, \dots, e_D$ of $K$, then $v$ is thick (the inequality holds for every finite $p$-independent family in $K$).

*Proof.*
(1) The Frobenius endomorphism $x \mapsto x^p$ is a field isomorphism $K \xrightarrow{\sim} K^p$ carrying $L$ onto $L^p$, so $[K^p : L^p] = [K : L] < \infty$. From the tower $L^p \subseteq L \subseteq K$ and $L^p \subseteq K^p \subseteq K$ we have
$$[K : L] \cdot [L : L^p] = [K : L^p] = [K : K^p] \cdot [K^p : L^p] = [K : K^p] \cdot [K : L].$$
Since $0 < [K : L] < \infty$, cancelling $[K : L]$ yields $[K : K^p] = [L : L^p]$ (if either is infinite, both are infinite).

(2) Let $t_1, \dots, t_s$ be a transcendence basis of $K / \kappa$ ($s < \infty$ since $K / \kappa$ is finitely generated), and let $L = \kappa(t_1, \dots, t_s)$. Then $K / L$ is finite algebraic. If $w_1, \dots, w_a$ is an absolute $p$-basis of $\kappa$, then the $p^{a+s}$ monomials $w^I t^J$ ($I \in \{0, \dots, p-1\}^a$, $J \in \{0, \dots, p-1\}^s$) form a basis of $L = \kappa(t_1, \dots, t_s)$ over $L^p = \kappa^p(t_1^p, \dots, t_s^p)$: indeed, $L^p(w, t) = \kappa(t_1, \dots, t_s) = L$, and any nontrivial $L^p$-linear relation clears denominators to a polynomial relation $\sum_{I, J} f_{I, J}(t_1^p, \dots, t_s^p) w^I t^J = 0$ with $f_{I, J} \in \kappa^p[T_1, \dots, T_s]$; collecting coefficients of each monomial $t^{p\alpha + J}$ gives $\sum_I c_{I, \alpha, J} w^I = 0$ with $c_{I, \alpha, J} \in \kappa^p$, forcing all coefficients to vanish by $p$-independence of $w$ over $\kappa^p$. Thus $[L : L^p] = p^{a+s} = [\kappa : \kappa^p] \cdot p^s$, and (1) gives $[K : K^p] = [\kappa : \kappa^p] \cdot p^s < \infty$.

(3) Apply (1) and the purely transcendental calculation of (2) to $L_* = \kappa_*(u_1, \dots, u_r)$ for a transcendence basis $u_1, \dots, u_r$ of $K / \kappa_*$: $[L_* : L_*^p] = [\kappa_* : \kappa_*^p] \cdot p^r$, and $[L_* : L_*^p] = [K : K^p] < \infty$ by (1) and (2).

(4) Suppose $c > 0$ satisfies $c \, v(u_r)^p \le v(\sum_{r=1}^D e_r u_r^p)$ for all $u \in K^D$ and $r \le D$. Let $b_1, \dots, b_d \in K$ be $p$-independent ($d \le D$), and extend to a $K^p$-basis $b_1, \dots, b_D$ of $K$. There exists an invertible matrix $(\alpha_{rs}) \in \mathrm{GL}_D(K)$ with inverse $(\beta_{sr}) \in \mathrm{GL}_D(K)$ such that $e_r = \sum_{s=1}^D \alpha_{rs}^p b_s$ and $b_s = \sum_{r=1}^D \beta_{sr}^p e_r$. Let $C := \max_{r,s} v(\alpha_{rs}) > 0$. For any $a = (a_1, \dots, a_d, 0, \dots, 0) \in K^D$, setting $u_r := \sum_{s=1}^d \beta_{sr} a_s$ gives $\sum_{s=1}^d b_s a_s^p = \sum_{r=1}^D e_r u_r^p$ and $a_s = \sum_{r=1}^D \alpha_{rs} u_r$. Hence for every $s \le d$,
$$v(a_s)^p \le C^p \max_{1 \le r \le D} v(u_r)^p \le \frac{C^p}{c} \, v\!\left(\sum_{r=1}^D e_r u_r^p\right) = \frac{C^p}{c} \, v\!\left(\sum_{j=1}^d b_j a_j^p\right),$$
so $c' := c \, C^{-p} > 0$ witnesses thickness for $b_1, \dots, b_d$. $\square$

---

## 3. Explicit Counterexamples Demonstrating Essential Missing Hypotheses

Because `SettingWithHull` is omitted from the packet, we test whether the theorem holds for general normed subfields $P_0 \subseteq N \subseteq T.KK \subseteq P$ and maps $\operatorname{tay}, \operatorname{st}$ over a small isometric point. The following counterexamples prove rigorously that each missing structural clause of `SettingWithHull` is genuinely required.

### Counterexample 3.1 (Failure of Clause 1 without spherical completeness of $N$)
Let $p$ be any prime, $k = \mathbb{F}_p$, and $\Omega \supseteq \mathbb{F}_p$ be a field with $|\Omega| > \aleph_0$. Let $P := \Omega((x^{\mathbb{Q}}))$ be the Hahn field with norm $|\sum_{\gamma \in \mathbb{Q}} c_\gamma x^\gamma| = 2^{-\min\{\gamma : c_\gamma \ne 0\}}$, $|0| = 0$. Then $\widetilde{P} = \Omega$ satisfies $|\widetilde{P}| > \aleph_0$.

Let $N = P_0 \subseteq P$ be the Cauchy completion of $\mathbb{F}_p(x^{\mathbb{Q}})$ inside $P$. Then $N$ is a **complete** normed subfield of $P$ with $|P_0^\times| = |N^\times| = 2^{\mathbb{Q}} = |P^\times|$.

Choose primes $q_1 < q_2 < \dots$, all different from $p$, recursively satisfying
$$q_n > n \cdot Q_{n-1}, \qquad Q_{n-1} := \prod_{j=1}^{n-1} q_j \quad (Q_0 := 1).$$
Define
$$y := \sum_{k=1}^\infty x^{1 - 1/q_k} \in \mathbb{F}_p((x^{\mathbb{Q}})) \subseteq P, \qquad a_n := \sum_{k=1}^n x^{1 - 1/q_k} \in L_n := \mathbb{F}_p((x^{1/Q_n})) \subseteq N.$$
Let $F := \mathbb{F}_p((x)) \subseteq N$, let $\overline{F}$ be an algebraic closure of $F$ equipped with the unique extension of $|\cdot|$, and let $r_n := |y - a_n| = 2^{-(1 - 1/q_{n+1})} \searrow 2^{-1}$.

**Step 1: Separation of $(a_n)$ from $\overline{F}$.**
For any $\beta \in \overline{F}$ of degree $d = [F(\beta) : F]$, set $n_0 := d + 1$ and $E := F(\beta, x^{1/Q_{n_0 - 1}})$. Then $[E : F] \le d \cdot Q_{n_0 - 1} < n_0 \cdot Q_{n_0 - 1} < q_{n_0}$. By the fundamental inequality for finite extensions of the complete field $F$, the additive value group $\Gamma_E$ of $E$ satisfies $[\Gamma_E : \mathbb{Z}] \le [E : F] < q_{n_0}$. If $|a_{n_0} - \beta| < 2^{-(1 - 1/q_{n_0})}$, then since $|a_{n_0} - a_{n_0 - 1}| = 2^{-(1 - 1/q_{n_0})}$, we would have $|\beta - a_{n_0 - 1}| = 2^{-(1 - 1/q_{n_0})}$. Because $\beta - a_{n_0 - 1} \in E$, this forces $1 - 1/q_{n_0} \in \Gamma_E$, hence $1/q_{n_0} \in \Gamma_E$ and $q_{n_0} \le [\Gamma_E : \mathbb{Z}]$, contradiction. Therefore $|a_{n_0} - \beta| \ge 2^{-(1 - 1/q_{n_0})}$. Since $|a_n - a_{n_0}| \le 2^{-(1 - 1/q_{n_0 + 1})} < 2^{-(1 - 1/q_{n_0})}$ for all $n \ge n_0$, the ultrametric triangle inequality gives
$$|a_n - \beta| = |a_{n_0} - \beta| \ge 2^{-(1 - 1/q_{n_0})} > 2^{-1} \qquad (\forall n \ge n_0).$$

**Step 2: Disc-norm formula on $F[Y]$.**
Let $P_1(Y) = c \prod_{s=1}^m (Y - \beta_s) \in F[Y]$ be nonzero ($\beta_s \in \overline{F}$). Choose $n \ge 1 + \max_s [F(\beta_s) : F]$. By Step 1, $r_n = 2^{-(1 - 1/q_{n+1})} < 2^{-(1 - 1/q_n)} \le |a_n - \beta_s|$ for all $s$. Expanding $P_1(a_n + Z) = P_1(a_n) \prod_{s=1}^m (1 + Z/(a_n - \beta_s)) = \sum_{j=0}^m c_j Z^j$ (with $c_j \in L_n$), each $c_j / P_1(a_n)$ is the $j$-th elementary symmetric polynomial in $(a_n - \beta_s)^{-1}$, so for every $j \ge 1$,
$$|c_j| r_n^j \le |P_1(a_n)| \left(\frac{r_n}{\min_s |a_n - \beta_s|}\right)^j < |P_1(a_n)|.$$
Setting $Z = y - a_n$ (which has $|y - a_n| = r_n$) gives
$$|P_1(y)| = |P_1(a_n)| = \max_{0 \le j \le m} |c_j| r_n^j =: \|P_1\|_{D(a_n, r_n)} \ne 0.$$
In particular, $y$ is transcendental over $F$, so $K := \mathbb{F}_p(x, y) \subseteq P$ (with $\eta$ the inclusion and $v = |\cdot|_P|_K$) is purely transcendental of degree $2$ over $\kappa := \mathbb{F}_p$. Clearly $G = (\mathbb{F}_p, \emptyset)$ is a ground for $v$, $v$ is nontrivial, and $|\eta(K)| = \aleph_0 < |\widetilde{P}|$, so this is a **small isometric point** once we check thickness.

**Step 3: Proof that $v$ is thick on $K = \mathbb{F}_p(x, y)$.**
The $p^2$ monomials $x^i y^j$ ($0 \le i, j < p$) form a $K^p$-basis of $K$. By Lemma 2.3(4), it suffices to prove the thickness inequality for this basis. Let $g_{ij} \in K$ ($0 \le i, j < p$) be not all zero; write $g_{ij} = A_{ij}(y)/B(y)$ with $A_{ij}, B \in \mathbb{F}_p[x][Y] \subseteq F[Y]$, $B \ne 0$. Let $P_1(Y) := \sum_{i,j=0}^{p-1} x^i Y^j A_{ij}(Y)^p \in F[Y]$ (nonzero since $1, \dots, x^{p-1}$ are $F^p$-linearly independent). Choose $n$ large enough that Step 2 applies simultaneously to $P_1$, $B$, and all nonzero $A_{ij}$. Expand $P_1(a_n + Z) = \sum_{k \ge 0} \gamma_k Z^k \in L_n[Z]$. Because $A_{ij}(a_n + Z)^p = A_{ij}(a_n)^p + O(Z^p)$ in characteristic $p$, for $0 \le \ell < p$ the coefficient of $Z^\ell$ is
$$\gamma_\ell = \sum_{j=\ell}^{p-1} \binom{j}{\ell} a_n^{j-\ell} S_j, \qquad S_j := \sum_{i=0}^{p-1} x^i A_{ij}(a_n)^p \in L_n.$$
By binomial inversion ($\sum_{\ell=j}^r \binom{r}{\ell}\binom{\ell}{j}(-1)^{\ell-j} = \binom{r}{j}(1-1)^{r-j} = \delta_{r,j}$),
$$S_j = \sum_{\ell=j}^{p-1} \binom{\ell}{j} (-a_n)^{\ell-j} \gamma_\ell \qquad (0 \le j < p).$$
Since $|a_n| = 2^{-(1 - 1/q_1)} < 1$ and $2^{-1} < r_n < 1$,
$$\max_{0 \le j < p} |S_j| \le \max_{0 \le \ell < p} |\gamma_\ell| \le 2^{p-1} \max_{0 \le \ell < p} |\gamma_\ell| r_n^\ell \le 2^{p-1} \|P_1\|_{D(a_n, r_n)} = 2^{p-1} |P_1(y)|.$$
In $L_n = \mathbb{F}_p((x^{1/Q_n}))$, the additive value group is $\frac{1}{Q_n}\mathbb{Z}$. Since $\gcd(p, Q_n) = 1$, the values $i + p \, v_x(A_{ij}(a_n))$ for distinct $i \in \{0, \dots, p-1\}$ lie in distinct cosets of $\frac{p}{Q_n}\mathbb{Z}$, so the strict ultrametric triangle inequality gives
$$|S_j| = \max_{0 \le i < p} |x^i| \cdot |A_{ij}(a_n)|^p \ge 2^{-(p-1)} \max_{0 \le i < p} |A_{ij}(a_n)|^p.$$
Dividing by $|B(y)|^p = |B(a_n)|^p$ yields
$$v\!\left(\sum_{i,j=0}^{p-1} x^i y^j g_{ij}^p\right) \ge 2^{-2(p-1)} \max_{0 \le i,j < p} v(g_{ij})^p.$$
Hence $v$ is thick.

**Step 4: Failure of Clause 1.**
For any $c \in N = \overline{\mathbb{F}_p(x^{\mathbb{Q}})}$, pick $c_0 \in \mathbb{F}_p(x^{\mathbb{Q}})$ with $|c - c_0| < 2^{-1}$. Then $c_0 \in \mathbb{F}_p((x^{1/M}))$ for some $M \ge 1$, so $\operatorname{supp}(c_0) \cap (-\infty, 1)$ is finite. Since $\operatorname{supp}(c - c_0) \subseteq (1, \infty)$, there exists $k \ge 1$ with $1 - 1/q_k \notin \operatorname{supp}(c)$, giving $|y - c| \ge 2^{-(1 - 1/q_k)} > 2^{-1}$. Together with $|y - a_n| = 2^{-(1 - 1/q_{n+1})} \searrow 2^{-1}$, this shows
$$\inf_{c \in N} |y - c| = 2^{-1} \quad \text{is strictly unattained in } N.$$
In particular $y \notin N$, so $h^0 := (1, y) \in K^2$ is $N$-linearly independent. Suppose a lower-triangular matrix $A = \begin{pmatrix} 1 & 0 \\ A_{10} & A_{11} \end{pmatrix}$ over $N$ with $A_{11} \ne 0$ gave an integral $N$-orthonormal pair $x_0 = 1$, $x_1 = A_{10} + A_{11} y$. Then $1 \le |x_1| \le 1$ gives $|x_1| = 1$, and for all $\lambda \in N$, $|x_1 + \lambda| \ge 1$, which implies $|y - (-A_{11}^{-1} A_{10})| = |A_{11}|^{-1} \le |y - c|$ for all $c \in N$. Thus $-A_{11}^{-1} A_{10} \in N$ would attain $\inf_{c \in N} |y - c|$, a contradiction. Therefore Clause 1 fails.

### Counterexample 3.2 (Failure of Clause 1 when $|P_0^\times|$ does not cover best-approximation distances)
Even when $N$ is spherically complete, take $K = \mathbb{F}_p(x)$ with $v(x) = 2^{-1/2}$, $P_0 = \mathbb{F}_p((t))$ with $|t| = 2^{-1}$ (value group $2^{\mathbb{Z}}$), $N = \Omega((t))$ ($|\Omega| > \aleph_0$, spherically complete with value group $2^{\mathbb{Z}}$), and $P = \Omega((t^{\mathbb{Q}}))$ with $\eta(x) = t^{1/2}$. Then $h^0 = (1, x)$ is $N$-linearly independent, $\inf_{c \in N} |\eta(x) - c| = 2^{-1/2}$ (attained at $c = 0$), yet $|A_{11}| \cdot 2^{-1/2} \notin \{1\}$ for every $A_{11} \in P_0^\times$ because $|P_0^\times| = 2^{\mathbb{Z}}$. Thus no $A_{11} \in P_0^\times$ yields $|x_1| = 1$ and $N$-orthonormality.

### Counterexample 3.3 (Failure of Clause 2 even with $P_0, N, P$ spherically complete, $|P_0^\times| = |N^\times| = |P^\times|$, $\widetilde{\eta(K)} \subseteq \widetilde{N}$, $\widetilde{\mathcal{O}_{\mathcal{A}}}$ finitely generated, and $v$ Abhyankar thick)
Let $p$ be any prime, $k = \kappa = \mathbb{F}_p$, and $\Omega \supseteq \mathbb{F}_p$ a field with $|\Omega| > \aleph_0$. Let $Z$ be an indeterminate over $\Omega$, and form the Hahn field
$$P := \Omega(Z)((t^{\mathbb{R}})), \qquad \left|\sum_{\gamma \in \mathbb{R}} f_\gamma(Z) t^\gamma\right| = 2^{-\min\{\gamma : f_\gamma \ne 0\}}.$$
Set $P_0 := \mathbb{F}_p((t^{\mathbb{R}})) \subseteq N := \Omega((t^{\mathbb{R}})) \subseteq P$. Then $P_0, N, P$ are all spherically complete, $|P_0^\times| = |N^\times| = |P^\times| = \mathbb{R}_{>0}$, and $|\widetilde{P}| = |\Omega(Z)| > \aleph_0$.

Let $K = \mathbb{F}_p(u, w)$ be purely transcendental of degree $2$ over $\mathbb{F}_p$, and define $\eta : \mathbb{F}_p[u, w] \to P$ by
$$\eta(u) := t^{\sqrt{2}} Z, \qquad \eta(w) := \sum_{k=2}^\infty t^{1 - 1/k} Z^k \in P.$$
**Step 1: Verification of small isometric point, thickness, and residue containment.**
For each $(i, j) \in \mathbb{N}^2$, the leading (minimum-$t$-exponent) term of $\eta(u)^i \eta(w)^j$ is $t^{i\sqrt{2} + j/2} Z^{i + 2j}$. Since $\sqrt{2}$ and $1/2$ are $\mathbb{Q}$-linearly independent, distinct pairs $(i, j)$ yield strictly distinct exponents $i\sqrt{2} + j/2$. Hence every nonzero polynomial $f(u, w) = \sum_{i,j} c_{ij} u^i w^j \in \mathbb{F}_p[u, w]$ has a unique leading term $c_{i_0, j_0} t^{i_0\sqrt{2} + j_0/2} Z^{i_0 + 2 j_0}$, so $|\eta(f)| = 2^{-(i_0\sqrt{2} + j_0/2)} > 0$. Thus $\eta$ extends uniquely to an isometric embedding $\eta : K \hookrightarrow P$ with valuation $v(g) = |\eta(g)|$, value group $v(K^\times) = 2^{-(\mathbb{Z}\sqrt{2} + \frac{1}{2}\mathbb{Z})}$, and residue field $\widetilde{\eta(K)} = \mathbb{F}_p \subseteq \Omega = \widetilde{N}$ (for any $f/g$ of norm $1$, $f$ and $g$ share the same leading $(i_0, j_0)$, so $Z^{i_0 + 2 j_0}$ cancels).

The $K^p$-basis $\{u^i w^j : 0 \le i, j < p\}$ has additive valuations $i\sqrt{2} + j/2$ in pairwise distinct cosets of $p(\mathbb{Z}\sqrt{2} + \frac{1}{2}\mathbb{Z})$, so
$$v\!\left(\sum_{0 \le i,j < p} u^i w^j a_{ij}^p\right) = \max_{i,j} 2^{-(i\sqrt{2} + j/2)} v(a_{ij})^p \ge 2^{-(p-1)(\sqrt{2} + 1/2)} \max_{i,j} v(a_{ij})^p,$$
and by Lemma 2.3(4) $v$ is thick. Since $G = (\mathbb{F}_p, \emptyset)$ is a ground and $|\eta(K)| = \aleph_0 < |\widetilde{P}|$, $\eta$ is a small isometric point.

**Step 2: Asymptotic $t$-exponent lower bound for every $x_a \in \mathcal{O}_{N[\eta(K)]}$.**
Write $\eta(w) = t^{1/2} Z^2 + \eta_0$, where $\eta_0 := \sum_{k=3}^\infty t^{1 - 1/k} Z^k$ has $|\eta_0| = 2^{-2/3}$.
Take any $x_a \in \mathcal{O}_{N[\eta(K)]}$; write $x_a = \sum_{b=1}^s A_b \eta(h_b)$ with $A_b \in N = \Omega((t^{\mathbb{R}}))$ and $h_b = P_b(u, w)/Q_b(u, w) \in K$.
For each $b$, factoring out the unique leading term $c_b t^{i_b\sqrt{2} + j_b/2} Z^{i_b + 2 j_b}$ of $Q_b(t^{\sqrt{2}} Z, \eta(w))$ gives
$$Q_b(t^{\sqrt{2}} Z, t^{1/2} Z^2 + \eta_0) = c_b t^{i_b\sqrt{2} + j_b/2} Z^{i_b + 2 j_b} (1 + \Delta_{b,0} + \Delta_{b,+}),$$
where:
- $\Delta_{b,0} \in \mathbb{F}_p[Z, Z^{-1}][t^{\mathbb{R}_{>0}}]$ is a finite sum of terms with $t$-exponents $\ge \delta_b > 0$ (or $0$);
- $\Delta_{b,+} = \sum_{m=1}^{d_b} \Psi_{b,m}(Z) \eta_0^m$, where each $\Psi_{b,m} \in \mathbb{F}_p[Z, Z^{-1}][t^{\mathbb{R}}]$ is a finite sum of terms with $t$-exponents $\ge -\frac{1}{2} m$ (since $(t^{1/2} Z^2 + \eta_0)^j = \sum_{m=0}^j \binom{j}{m} t^{(j-m)/2} Z^{2(j-m)} \eta_0^m$ and every term of $Q_b$ has $i\sqrt{2} + j/2 \ge i_b\sqrt{2} + j_b/2$).

Hence $|\Delta_{b,0}| \le 2^{-\delta_b} < 1$ and $|\Delta_{b,+}| \le 2^{-1/6} < 1$. Expanding $(1 + \Delta_{b,0} + \Delta_{b,+})^{-1} = (1 + \Delta_{b,0})^{-1} \sum_{r=0}^\infty (-1)^r ((1+\Delta_{b,0})^{-1} \Delta_{b,+})^r$ and collecting powers of $\eta_0$ produces a convergent expansion in $\Omega[Z, Z^{-1}]((t^{\mathbb{R}}))$:
$$x_a = \sum_{n=0}^\infty B_n(Z) \, \eta_0^n, \qquad B_n(Z) = \sum_{b=1}^s A_b \, G_{b, n}(Z) \in \Omega[Z, Z^{-1}]((t^{\mathbb{R}})),$$
where, setting $m_{\min} := \min_b (v_t(A_b) + v_t(\eta(h_b)))$:
1. Every term of $G_{b,n}(Z)$ has $t$-exponent $\ge v_t(\eta(h_b)) - \frac{1}{2} n$, so every term of $B_n(Z) \eta_0^n$ has $t$-exponent $\ge m_{\min} + \frac{1}{6} n$. Choose $N_0 \in \mathbb{N}$ such that $m_{\min} + \frac{1}{6}(N_0 + 1) \ge 1/2$; then $\sum_{n > N_0} B_n(Z) \eta_0^n$ contributes only $t$-exponents $\ge 1/2$.
2. Because $(1 + \Delta_{b,0})^{-1} = \sum_{q=0}^\infty (-\Delta_{b,0})^q$ has $q$-th term of $t$-exponent $\ge q \delta_b \to +\infty$, for each $0 \le n \le N_0$ only **finitely many** terms of $G_{b,n}(Z)$ have $t$-exponent $\le 1/2 - v_t(A_b)$. Since $A_b \in \Omega((t^{\mathbb{R}}))$ is independent of $Z$, there is a finite bound $D_{\max} \in \mathbb{N}$ such that for every $0 \le n \le N_0$, every term of $B_n(Z)$ with $t$-exponent $\le 1/2$ has $Z$-exponent $d \in [-D_{\max}, D_{\max}]$, and the set $S_n \subseteq \mathbb{R}$ of all $t$-exponents $\le 1/2$ occurring in $B_n(Z)$ is a finite union of translates of $\operatorname{supp}(A_b)$ by finite sets, hence **well-ordered**.

Let $U := \{-1/k : k \in \mathbb{Z}_{\ge 3}\} \cup \{0\} \subseteq \mathbb{R}$, which is well-ordered (as $-1/3 < -1/4 < \dots < 0$). Recall the elementary fact that if $X, Y \subseteq \mathbb{R}$ are well-ordered, then $X + Y$ is well-ordered (any strictly decreasing sequence $x_\ell + y_\ell$ admits a subsequence on which $x_\ell$ is nondecreasing, forcing $y_\ell$ to be strictly decreasing, impossible). Hence
$$T := \bigcup_{n=1}^{N_0} \Bigl(S_n + n + \underbrace{U + \dots + U}_{n \text{ times}}\Bigr) \subseteq \mathbb{R}$$
is well-ordered. Set $\varepsilon_a := \min(\{1/2\} \cup (T \cap (0, \infty))) > 0$ and $N_a := D_{\max} + \lceil N_0 / \varepsilon_a \rceil$.

We claim that for every integer $N > N_a$, **every nonzero term $c t^\tau Z^N$ of $x_a$ has $\tau \ge \varepsilon_a$**.
Indeed, since $|x_a| \le 1$, no nonzero term of $x_a$ has $\tau < 0$. Suppose a term $c t^\tau Z^N$ with $0 \le \tau < \varepsilon_a$ occurs in the expansion $x_a = B_0(Z) + \sum_{n=1}^{N_0} B_n(Z) \eta_0^n + \sum_{n > N_0} B_n(Z) \eta_0^n$. It cannot come from $\sum_{n > N_0} B_n(Z)\eta_0^n$ (all $t$-exponents $\ge 1/2 \ge \varepsilon_a$) nor from $B_0(Z)$ (all terms of $B_0(Z)$ with $t$-exponent $\le 1/2$ have $Z$-exponent $\le D_{\max} < N$). Hence it must come from $B_n(Z)\eta_0^n$ for some $1 \le n \le N_0$, with a term of $B_n(Z)$ of $t$-exponent $\gamma$ and $Z$-exponent $d$, and integers $k_1, \dots, k_n \ge 3$, satisfying
$$\tau = \gamma + n - \sum_{i=1}^n \frac{1}{k_i}, \qquad d + k_1 + \dots + k_n = N.$$
Then $\gamma = \tau - \sum_{i=1}^n (1 - 1/k_i) < \varepsilon_a \le 1/2$, so $\gamma \in S_n$ and $|d| \le D_{\max}$. Thus $\tau \in T$. Since $0 \le \tau < \varepsilon_a \le \min(T \cap (0, \infty))$, we must have $\tau = 0$. On the other hand, $k_1 + \dots + k_n = N - d \ge N - D_{\max} > N_0 / \varepsilon_a \ge n / \varepsilon_a$, so some $k_i$ satisfies $k_i > 1/\varepsilon_a$, i.e. $0 < 1/k_i < \varepsilon_a$. Then
$$\mu := \tau + \frac{1}{k_i} = \gamma + n - \sum_{j \ne i} \frac{1}{k_j} \in S_n + n + \underbrace{U + \dots + U}_{n-1 \text{ times}} + \{0\} \subseteq T$$
satisfies $0 < \mu = 1/k_i < \varepsilon_a$, contradicting $\varepsilon_a \le \min(T \cap (0, \infty))$. This proves the claim.

Note also that since every $x_a \in \mathcal{O}_{N[\eta(K)]}$ lies in $\Omega[Z, Z^{-1}]((t^{\mathbb{R}}))$, its residue $\widetilde{x_a}$ lies in $\Omega[Z, Z^{-1}]$, while $Z = t^{-\sqrt{2}} \eta(u)$ and $Z^{-1} = t^{\sqrt{2}} \eta(u^{-1})$ lie in $\mathcal{O}_{\mathcal{A}}$, so $\widetilde{\mathcal{O}_{\mathcal{A}}} = \widetilde{N}[Z, Z^{-1}]$ is finitely generated over $\widetilde{N}$.

**Step 3: Failure of Clause 2 for every finite tuple $x = (x_0, \dots, x_{M-1}) \in \mathcal{O}_{N[\eta(K)]}^M$.**
Let $x = (x_0, \dots, x_{M-1}) \in \mathcal{O}_{N[\eta(K)]}^M$ be any finite tuple of integral elements of $N \cdot \eta(K)$ (in particular any tuple $x_a = \sum_b A_{ab} \eta(h_b)$ from Clause 1). Set
$$\varepsilon := \min_{0 \le a < M} \varepsilon_a > 0, \qquad D := \max_{0 \le a < M} N_a < \infty.$$
Let $f = \sum_I f_I Z^I \in \mathcal{O}_N\langle Z_0, \dots, Z_{M-1}\rangle$ be any restricted power series with $|f_I| \le 1$ for all $I$ and $|f_I| \to 0$ as $|I| \to \infty$. Pick $K_0 \in \mathbb{N}$ such that $|f_I| < 2^{-\varepsilon}$ for all $|I| > K_0$.
- The tail $\sum_{|I| > K_0} f_I x^I$ has norm $< 2^{-\varepsilon}$, so every nonzero term in it has $t$-exponent $> \varepsilon$.
- For any multi-index $I$ with $|I| = r \le K_0$, write $x^I = x_{a_1} \cdots x_{a_r}$. Any product of nonzero terms $(c_1 t^{\tau_1} Z^{n_1}) \cdots (c_r t^{\tau_r} Z^{n_r})$ contributing to $Z^N$ for $N > K_0 D$ satisfies $n_1 + \dots + n_r = N > K_0 D \ge r D$, so $\max_{1 \le j \le r} n_j > D \ge N_{a_j}$. Since $|x_{a_\ell}| \le 1$ forces $\tau_\ell \ge 0$ for all $\ell$, and Step 2 gives $\tau_j \ge \varepsilon_{a_j} \ge \varepsilon$ for that $j$, we obtain $\tau_1 + \dots + \tau_r \ge \varepsilon$.

Thus for every $f \in \mathcal{O}_N\langle Z_0, \dots, Z_{M-1}\rangle$ and every $N > K_0 D$, no nonzero term of $t$-exponent $< \varepsilon$ appears in $[Z^N] f(x)$.

Now choose an integer $m > 1/\varepsilon$ ($m \ge 3$) and consider
$$y_m := t^{-(1 - 1/m)} \left(\eta(w) - \sum_{k=2}^{m-1} t^{1 - 1/k} (t^{-\sqrt{2}} \eta(u))^k\right) = \sum_{k=m}^\infty t^{1/m - 1/k} Z^k.$$
Then $y_m \in N[\eta(K)] \subseteq \mathcal{A}$ and $|y_m| = \max_{k \ge m} 2^{-(1/m - 1/k)} = 1$. Yet for every $N > \max(m, K_0 D)$, $[Z^N] y_m = t^{1/m - 1/N}$ has $t$-exponent $1/m - 1/N < 1/m < \varepsilon$. Therefore $y_m \ne f(x)$ for every $f \in \mathcal{O}_N\langle Z_0, \dots, Z_{M-1}\rangle$, refuting Clause 2.

### Counterexamples 3.4 (Necessity of omitted axioms on $\operatorname{tay}$ and $\operatorname{st}$ for `T.OrthonormalOverUnitBall`)
- **(3a) Constant $\operatorname{tay}$:** If $\operatorname{tay}(y) = y$ (a constant series) and $y_1 = 1$, $y_2 = y \in \mathcal{A} \cap T.KK$ are integral and $N$-orthonormal, take $Q = P$ (or any isometric extension $i : P \hookrightarrow Q$) and constant series $c_1 = -i(y)$, $c_2 = 1 \in Q \subseteq Q[[Z_1, \dots, Z_j]]$. Then $\|c_2\|_{\rm G} = 1 > 0 = \|c_1(\operatorname{st}^{,i}) \operatorname{tay}(1)^{,i} + c_2(\operatorname{st}^{,i}) \operatorname{tay}(y)^{,i}\|_{\rm G}$.
- **(3b) Same-arity $j = 1$ obstruction via Weierstrass division:** Suppose $P$ is complete, $j = 1$, $\operatorname{tay}$ takes values in the same single-variable ring $P[[Z_1]]$ (mapping integral elements into $\mathcal{O}_P[[Z_1]]$), and $\operatorname{st} \in Z_1 \mathcal{O}_P[[Z_1]]$ has nonzero reduction $\widetilde{\operatorname{st}} \in Z_1 \widetilde{P}[[Z_1]]$ of order $m \ge 1$. Write $\operatorname{st}(Z_1) = Z_1^m u(Z_1) + \pi h(Z_1)$, where $u \in \mathcal{O}_P[[Z_1]]^\times$, $h \in \mathcal{O}_P[Z_1]$ has $\deg h < m$, and either $\pi = 0$ or $\pi \in \mathfrak{m}_P$ achieves $|\pi| = \max_{1 \le k < m} |\operatorname{st}_k| =: \theta < 1$.
  - *Self-contained Weierstrass division in $\mathcal{O}_P[[Z_1]]$:* Define $\alpha(\sum_{k \ge 0} f_k Z_1^k) := \sum_{k \ge m} f_k Z_1^{k-m}$ and $\beta(f) := \sum_{k=0}^{m-1} f_k Z_1^k$, so $f = Z_1^m \alpha(f) + \beta(f)$. The $\mathcal{O}_P$-linear operator $T(g) := \alpha(g u^{-1} h)$ preserves $\mathcal{O}_P[[Z_1]]$. Since $P$ is complete and $|\pi| = \theta < 1$, for every $f \in \mathcal{O}_P[[Z_1]]$ the series $g := \sum_{n=0}^\infty (-\pi)^n T^n(\alpha(f))$ converges coefficientwise in $\mathcal{O}_P[[Z_1]]$ and satisfies $(I + \pi T)(g) = \alpha(f)$. Setting $q := g u^{-1} \in \mathcal{O}_P[[Z_1]]$ and $r := \beta(f - q \cdot \operatorname{st}) \in \mathcal{O}_P[Z_1]$ ($\deg r < m$) gives $\alpha(f - q \cdot \operatorname{st}) = \alpha(f) - q u - \pi \alpha(q h) = 0$, hence $f = q \cdot \operatorname{st} + r$.
  - *Finite-rank generation:* Iterating $q_0 = f$, $q_n = q_{n+1} \operatorname{st} + r_n$ ($r_n(Z_1) = \sum_{s=0}^{m-1} c_{s,n} Z_1^s \in \mathcal{O}_P[Z_1]$) yields $f - \sum_{n=0}^{N-1} r_n(Z_1) \operatorname{st}(Z_1)^n = q_N \operatorname{st}(Z_1)^N \in (Z_1^m, \pi)^N \mathcal{O}_P[[Z_1]]$. For each fixed $k \ge 0$, every term of $(Z_1^m, \pi)^N$ of $Z_1$-degree $k$ is divisible by $\pi^{N - \lfloor k/m \rfloor}$ (norm $\le \theta^{N - \lfloor k/m \rfloor} \to 0$). Since $\operatorname{st}(0) = 0$, formal substitution $c_s(\operatorname{st}(Z_1))$ for $c_s(Z_1) := \sum_{n=0}^\infty c_{s,n} Z_1^n \in \mathcal{O}_P[[Z_1]]$ agrees coefficientwise with the limit, giving $f = \sum_{s=0}^{m-1} c_s(\operatorname{st}(Z_1)) Z_1^s$.
  - *Failure for $d = m + 1$:* Thus $\mathcal{O}_P[[Z_1]]$ is generated by $m$ elements over the integral domain $R := \mathcal{O}_P[[\operatorname{st}(Z_1)]]$. Hence any $m + 1$ elements $\operatorname{tay}(y_1), \dots, \operatorname{tay}(y_{m+1}) \in \mathcal{O}_P[[Z_1]]$ are linearly dependent over $\operatorname{Frac}(R)$; clearing denominators yields $c_1, \dots, c_{m+1} \in \mathcal{O}_P[[Z_1]]$, not all zero, with $\sum_{b=1}^{m+1} c_b(\operatorname{st}(Z_1)) \operatorname{tay}(y_b) = 0$. This gives $\max_a \|c_a\|_{\rm G} > 0 = \|\sum_b c_b(\operatorname{st}) \operatorname{tay}(y_b)\|_{\rm G}$, violating `T.OrthonormalOverUnitBall`.

### Obstruction 3.5 (Necessity of omitted axioms on $\kappa_*, T.\operatorname{tb}, T.\operatorname{an}.\operatorname{ss}$ for Clauses 4 and 5)
- If $K$ is not finitely generated over $\kappa_*$ (e.g. $K = \mathbb{F}_p(u_1, u_2, \dots)^{\rm perf}$ with $\kappa_* = \mathbb{F}_p$, where $G = (K, \emptyset)$ is still a ground for a nontrivial valuation!), then $K = \operatorname{Frac}(\langle \kappa_*, h, h^1\rangle_{\rm ring})$ is impossible for finite tuples $h, h^1$.
- If $T.\operatorname{tb}$ is not $p$-independent in $K$ (or not a finite tuple in $K$), then $(T.\operatorname{tb}, v)$ cannot be an absolute $p$-basis of a domain $A_{\rm alg} \subseteq K$ with $\operatorname{Frac}(A_{\rm alg}) = K$: any $p$-dependence $\sum_I (c_I/d)^p b^I = 0$ in $K$ clears denominators to $\sum_I c_I^p b^I = 0$ in $A_{\rm alg}$.
- If $T.\operatorname{an}.\operatorname{ss}$ is not a finite tuple in $K$, Clause 4 is impossible.

---

## 4. Complete Conditional Proofs Under Explicit Clarified Hypotheses for `SettingWithHull`

To isolate the exact mathematics that succeeds once `GroundFieldApproximation.lean` lines 87--194 are restored, we formulate the following explicit hypotheses (H1)--(H4) on the omitted `SettingWithHull` record $T$:

- **(H1) Spherical completeness and value-group covering:** $P$ is complete, $N = T.K'$ is spherically complete, and $|P_0^\times| \supseteq |\mathcal{A}^\times|$ (or at least every nonzero element of $N \cdot \eta(K)$ has norm in $|P_0^\times|$).
- **(H2) Hull / uniform Tate-approximation hypothesis:** There exist a finite tuple $h_{\rm hull} \in K^{M_{\rm hull}}$ (with $\eta(h_{\rm hull})$ linearly independent over $N$ and orthonormalization $x_{\rm hull} \in \mathcal{O}_{\mathcal{A}}^{M_{\rm hull}}$) and a uniform constant $\theta \in (0, 1)$ such that every $z \in N[\eta(K)]$ admits a polynomial $P \in N[W_1, \dots, W_{M_{\rm hull}}]$ with $\|P\|_{\rm G} \le |z|$ and $|z - P(x_{\rm hull})| \le \theta |z|$. *(Remark 4.3 below shows that in the discrete-valuation case, (H2) follows automatically from finite generation of $\widetilde{\mathcal{O}_{\mathcal{A}}}$ over $\widetilde{N}$ plus $|\mathcal{A}^\times| = |N^\times|$.)*
- **(H3) Algebraic finiteness and $p$-basis compatibility:** $\kappa_* = T.\operatorname{an}.\operatorname{kst}$ is a subfield of $K$ over which $K$ is finitely generated, $T.\operatorname{tb}$ is a finite $p$-independent tuple in $K$, and $T.\operatorname{an}.\operatorname{ss}$ is a finite tuple in $K$.
- **(H4) Taylor/substitution compatibility:** $\operatorname{tay} : T.KK \to P[[W_1, \dots, W_s]]$ maps integral elements into $\mathcal{O}_P[[W_1, \dots, W_s]]$; $\operatorname{st} = (\operatorname{st}_1, \dots, \operatorname{st}_j) \in (W_1, \dots, W_s)\mathcal{O}_P[[W_1, \dots, W_s]]^j$ ($j \le s$) has reduced linear Jacobian matrix $\bigl(\widetilde{\partial \operatorname{st}_r / \partial W_a}(0)\bigr) \in M_{j \times s}(\widetilde{P})$ of full rank $j$; and for every finite integral $N$-orthonormal tuple $y \in (\mathcal{A} \cap T.KK)^d$, the reductions $\widetilde{\operatorname{tay}(y_1)}, \dots, \widetilde{\operatorname{tay}(y_d)} \in \widetilde{P}[[W_1, \dots, W_s]]$ are linearly independent over $\widetilde{P}[[\widetilde{\operatorname{st}}_1, \dots, \widetilde{\operatorname{st}}_j]]$.

*(Note that (H2) and the residual linear independence clause in (H4) are substantial analytic assumptions that encapsulate the missing hull and ground-approximation content of `GroundFieldApproximation.lean`; therefore this section is a conditional derivation, not an unconditional proof from the packet.)*

### 4.1 Proof of `T.OrthonormalOverUnitBall` under (H4)

#### Lemma 4.1 (Formal inverse function isometry over $\mathcal{O}_P$)
Let $\phi = (\phi_1, \dots, \phi_s) \in (W_1, \dots, W_s)\mathcal{O}_P[[W_1, \dots, W_s]]^s$ have Jacobian matrix $J = (\frac{\partial \phi_a}{\partial W_b}(0))_{1 \le a,b \le s} \in \mathrm{GL}_s(\mathcal{O}_P)$. Then there exists a unique formal inverse $\psi \in (W_1, \dots, W_s)\mathcal{O}_P[[W_1, \dots, W_s]]^s$ with $\phi \circ \psi = \psi \circ \phi = \mathrm{id}$. Moreover, for every isometric extension $i : P \hookrightarrow Q$ and every bounded formal power series $f \in Q[[W_1, \dots, W_s]]$,
$$\|f(\phi^{,i})\|_{\rm G} = \|f\|_{\rm G} = \|f(\psi^{,i})\|_{\rm G}.$$

*Proof.*
Construct $\psi^{(\le d)} \in \mathcal{O}_P[W_1, \dots, W_s]^s$ inductively on degree $d \ge 1$ such that $\psi^{(\le d)}(0) = 0$, $\psi^{(\le d+1)} \equiv \psi^{(\le d)} \pmod{(W)^{d+1}}$, and $\phi(\psi^{(\le d)}(W)) \equiv W \pmod{(W)^{d+1}}$. For $d = 1$, set $\psi^{(\le 1)} := J^{-1} W \in \mathcal{O}_P[W]^s$. Given $\psi^{(\le d)}$, write $\phi(\psi^{(\le d)}(W)) = W + H_{d+1}(W) + O(W^{d+2})$ where $H_{d+1} \in \mathcal{O}_P[W]^s$ is homogeneous of degree $d+1$, and set $\psi^{(\le d+1)} := \psi^{(\le d)} - J^{-1} H_{d+1}(W)$. Since $\phi(u + v) \equiv \phi(u) + J v \pmod{(W)^{d+2}}$ whenever $u \in (W)$ and $v \in (W)^{d+1}$, we get $\phi(\psi^{(\le d+1)}(W)) \equiv W \pmod{(W)^{d+2}}$. Passing to the $(W)$-adic limit defines $\psi \in (W)\mathcal{O}_P[[W]]^s$ with $\phi \circ \psi = \mathrm{id}$. Because the Jacobian of $\psi$ at $0$ is $J^{-1} \in \mathrm{GL}_s(\mathcal{O}_P)$, the same argument gives a right inverse $\chi$ of $\psi$, and $\chi = (\phi \circ \psi) \circ \chi = \phi \circ (\psi \circ \chi) = \phi$, so $\psi \circ \phi = \mathrm{id}$.

Now let $i : P \hookrightarrow Q$ be any isometric extension and $f \in Q[[W]]$ be bounded. Because $\phi$ has zero constant term and coefficients in $\mathcal{O}_P$, each monomial coefficient of $f(\phi^{,i})$ is a finite $i(\mathcal{O}_P)$-linear combination of coefficients of $f$. By the ultrametric triangle inequality, $\|f(\phi^{,i})\|_{\rm G} \le \|f\|_{\rm G}$. The same holds for $\psi^{,i}$, so
$$\|f\|_{\rm G} = \|(f \circ \phi^{,i}) \circ \psi^{,i}\|_{\rm G} \le \|f(\phi^{,i})\|_{\rm G} \le \|f\|_{\rm G},$$
giving equality; symmetrically $\|f(\psi^{,i})\|_{\rm G} = \|f\|_{\rm G}$. $\square$

#### Lemma 4.2 (Multi-variable Gauss lemma for bounded formal power series)
Let $\Delta \in \mathcal{O}_P[[Z_1, \dots, Z_j]]$ have nonzero reduction $\widetilde{\Delta} \ne 0$ in $\widetilde{P}[[Z_1, \dots, Z_j]]$. Then for every isometric extension $i : P \hookrightarrow Q$ and every bounded formal power series $c \in Q[[Z_1, \dots, Z_j]]$,
$$\|\Delta^{,i} \cdot c\|_{\rm G} = \|c\|_{\rm G}.$$

*Proof.*
If $\|c\|_{\rm G} = 0$ both sides are $0$; assume $M := \|c\|_{\rm G} > 0$. Since $\|\Delta\|_{\rm G} = 1$, clearly $\|\Delta^{,i} \cdot c\|_{\rm G} \le M$.

Equip $\mathbb{N}^j$ with the graded lexicographic order $\prec$: $I \prec I'$ iff $|I| < |I'|$ or ($|I| = |I'|$ and $I <_{\rm lex} I'$). This is a monomial well-ordering ($I \prec I' \implies I + K \prec I' + K$) whose every initial segment $\{K \in \mathbb{N}^j : K \prec K_0\}$ is finite (since $|K| \le |K_0|$).

Since $\widetilde{\Delta} \ne 0$, the set $\{K \in \mathbb{N}^j : |\Delta_K| = 1\}$ is nonempty; let $K_0$ be its $\prec$-minimum. Because $\{K : K \prec K_0\}$ is finite and every $K \prec K_0$ has $|\Delta_K| < 1$,
$$\theta := \max\bigl(\{0\} \cup \{|\Delta_K| : K \prec K_0\}\bigr) < 1.$$
Let $\rho \in (\theta M, M)$ be arbitrary. Since $\sup_I |c_I| = M > \rho$, the set $\{I \in \mathbb{N}^j : |c_I| > \rho\}$ is nonempty; let $I_0$ be its $\prec$-minimum. Examine the $Z^{I_0 + K_0}$-coefficient of $\Delta^{,i} \cdot c$:
$$(\Delta^{,i} \cdot c)_{I_0 + K_0} = i(\Delta_{K_0}) c_{I_0} + \sum_{\substack{I + K = I_0 + K_0 \\ K \prec K_0}} i(\Delta_K) c_I + \sum_{\substack{I + K = I_0 + K_0 \\ K_0 \prec K}} i(\Delta_K) c_I.$$
Here:
- $|i(\Delta_{K_0}) c_{I_0}| = |\Delta_{K_0}| \cdot |c_{I_0}| = |c_{I_0}| > \rho$;
- for $K \prec K_0$, $|i(\Delta_K) c_I| \le \theta M < \rho < |c_{I_0}|$;
- for $K_0 \prec K$ with $I + K = I_0 + K_0$, compatibility of $\prec$ with addition forces $I \prec I_0$ (otherwise $I_0 + K_0 \prec I_0 + K \preceq I + K$), so $|c_I| \le \rho$ by $\prec$-minimality of $I_0$, hence $|i(\Delta_K) c_I| \le \rho < |c_{I_0}|$.

By the strict ultrametric triangle inequality, $|(\Delta^{,i} \cdot c)_{I_0 + K_0}| = |c_{I_0}| > \rho$, so $\|\Delta^{,i} \cdot c\|_{\rm G} > \rho$. Letting $\rho \nearrow M$ yields $\|\Delta^{,i} \cdot c\|_{\rm G} \ge M = \|c\|_{\rm G}$. $\square$

#### Theorem 4.3 (`T.OrthonormalOverUnitBall` under (H4))
Assume (H4). Then for every finite integral $N$-orthonormal tuple $y \in (\mathcal{A} \cap T.KK)^d$, every isometric extension $i : P \hookrightarrow Q$, and every tuple of bounded series $c_1, \dots, c_d \in Q[[Z_1, \dots, Z_j]]$,
$$\|c_a\|_{\rm G} \le \left\|\sum_{b=1}^d c_b(\operatorname{st}^{,i})\, \operatorname{tay}(y_b)^{,i}\right\|_{\rm G} \qquad (1 \le a \le d).$$

*Proof.*
If $d = 0$, the claim is vacuous. Assume $d \ge 1$. Because the reduced $j \times s$ linear Jacobian of $\operatorname{st}$ has full rank $j$ over $\widetilde{P}$, we may select $s - j$ coordinate variables $V_1, \dots, V_{s-j} \in \{W_1, \dots, W_s\}$ such that the $s$-tuple $\phi := (\operatorname{st}_1, \dots, \operatorname{st}_j, V_1, \dots, V_{s-j}) \in (W)\mathcal{O}_P[[W]]^s$ has reduced Jacobian determinant nonzero in $\widetilde{P}$. Hence its Jacobian $J$ satisfies $|\det J| = 1$, so $J \in \mathrm{GL}_s(\mathcal{O}_P)$. Let $\psi \in (W)\mathcal{O}_P[[W]]^s$ be the formal inverse from Lemma 4.1, and write the variables of the domain of $\psi$ as $(Z_1, \dots, Z_j, U_1, \dots, U_{s-j})$. Then $\operatorname{st}_r \circ \psi = Z_r$ for $1 \le r \le j$.

Let $S := \sum_{b=1}^d c_b(\operatorname{st}^{,i})\, \operatorname{tay}(y_b)^{,i} \in Q[[W_1, \dots, W_s]]$, and set $g_b := \operatorname{tay}(y_b) \circ \psi \in \mathcal{O}_P[[Z_1, \dots, Z_j, U_1, \dots, U_{s-j}]]$. By Lemma 4.1,
$$\|S\|_{\rm G} = \|S \circ \psi^{,i}\|_{\rm G} = \left\|\sum_{b=1}^d c_b(Z) \, g_b^{,i}(Z, U)\right\|_{\rm G}.$$
Expand $g_b(Z, U) = \sum_{\alpha \in \mathbb{N}^{s-j}} A_{b, \alpha}(Z) U^\alpha$ with $A_{b, \alpha} \in \mathcal{O}_P[[Z_1, \dots, Z_j]]$. Then $S \circ \psi^{,i} = \sum_{\alpha \in \mathbb{N}^{s-j}} S_\alpha(Z) U^\alpha$, where
$$S_\alpha(Z) = \sum_{b=1}^d A_{b, \alpha}^{,i}(Z) c_b(Z) \in Q[[Z_1, \dots, Z_j]], \qquad \|S_\alpha\|_{\rm G} \le \|S \circ \psi^{,i}\|_{\rm G} = \|S\|_{\rm G}.$$
Since $\widetilde{\psi}$ is an automorphism of $\widetilde{P}[[W]]$ sending $\widetilde{\operatorname{st}}_r \mapsto Z_r$, hypothesis (H4) implies that $\widetilde{g}_1, \dots, \widetilde{g}_d \in \widetilde{P}[[Z, U]]$ are linearly independent over the integral domain $R_0 := \widetilde{P}[[Z_1, \dots, Z_j]]$, hence over its fraction field $L_0 := \operatorname{Frac}(R_0)$. Viewing each $\widetilde{g}_b$ as the sequence $(\widetilde{A}_{b, \alpha}(Z))_{\alpha \in \mathbb{N}^{s-j}} \in L_0^{\mathbb{N}^{s-j}}$, linear independence of these $d$ vectors over the field $L_0$ guarantees the existence of $d$ multi-indices $\alpha_1, \dots, \alpha_d \in \mathbb{N}^{s-j}$ such that the $d \times d$ matrix $(\widetilde{A}_{b, \alpha_r}(Z))_{1 \le b, r \le d}$ is nonsingular over $L_0$. Thus
$$\Delta(Z) := \det\bigl(A_{b, \alpha_r}(Z)\bigr)_{1 \le b, r \le d} \in \mathcal{O}_P[[Z_1, \dots, Z_j]]$$
satisfies $\widetilde{\Delta}(Z) \ne 0$ in $\widetilde{P}[[Z_1, \dots, Z_j]]$.

Applying Cramer's rule over the commutative ring $Q[[Z_1, \dots, Z_j]]$ to the system $\sum_{b=1}^d A_{b, \alpha_r}^{,i}(Z) c_b(Z) = S_{\alpha_r}(Z)$ ($1 \le r \le d$) gives
$$\Delta^{,i}(Z) \cdot c_a(Z) = \sum_{r=1}^d C_{a, r}^{,i}(Z) S_{\alpha_r}(Z) \qquad (1 \le a \le d),$$
where each cofactor $C_{a, r} \in \mathcal{O}_P[[Z_1, \dots, Z_j]]$ satisfies $\|C_{a, r}\|_{\rm G} \le 1$. By Lemma 4.2 and the submultiplicativity and ultrametric inequality for $\|\cdot\|_{\rm G}$,
$$\|c_a\|_{\rm G} = \|\Delta^{,i} \cdot c_a\|_{\rm G} \le \max_{1 \le r \le d} \|C_{a, r}^{,i}\|_{\rm G} \|S_{\alpha_r}\|_{\rm G} \le \max_{1 \le r \le d} \|S_{\alpha_r}\|_{\rm G} \le \|S\|_{\rm G}. \quad \square$$

---

### 4.2 Proof of Existence of the Complete Orthonormal Flag Frame $F$ (Clauses 1--6) under (H1)--(H3)

#### Lemma 4.4 (Best approximation in finite-dimensional orthonormal $N$-subspaces)
Assume $N \subseteq P$ is spherically complete, and let $x_0, \dots, x_{a-1} \in \mathcal{O}_P$ be $N$-orthonormal (i.e., $|\sum_{j=0}^{a-1} c_j x_j| = \max_{0 \le j < a} |c_j|$ for all $c \in N^a$). Set $V := \operatorname{span}_N(x_0, \dots, x_{a-1})$. Then for every $z \in P$, there exists $w^* \in V$ such that $|z - w^*| = \inf_{w \in V} |z - w|$.

*Proof.*
By induction on $a \ge 0$. For $a = 0$, $V = \{0\}$ and $w^* = 0$. For $a \ge 1$, write $V = W \oplus N x_{a-1}$ with $W = \operatorname{span}_N(x_0, \dots, x_{a-2})$, and set $d := \inf_{w \in V} |z - w|$. For every integer $n \ge 1$, set $r_n := d + 1/n$ and
$$S_n := \{\lambda \in N : \exists u \in W,\ |z - \lambda x_{a-1} - u| \le r_n\}.$$
Each $S_n$ is nonempty (as $r_n > d$) and $S_{n+1} \subseteq S_n$. Fix $\lambda_0 \in S_n$ and $u_0 \in W$ with $|z - \lambda_0 x_{a-1} - u_0| \le r_n$.
- If $\lambda \in S_n$ (with $u \in W$, $|z - \lambda x_{a-1} - u| \le r_n$), then $|(\lambda - \lambda_0) x_{a-1} + (u - u_0)| \le r_n$, so $|\lambda - \lambda_0| \le r_n$ by $N$-orthonormality of $(x_0, \dots, x_{a-1})$.
- Conversely, if $|\lambda - \lambda_0| \le r_n$, then $|(\lambda - \lambda_0) x_{a-1}| = |\lambda - \lambda_0| \le r_n$, so $|z - \lambda x_{a-1} - u_0| \le r_n$, hence $\lambda \in S_n$.

Thus $S_n = \{\lambda \in N : |\lambda - \lambda_0| \le r_n\}$ is a closed ball in $N$ of radius $r_n$. Since $N$ is spherically complete, $\bigcap_{n=1}^\infty S_n \ne \emptyset$. Pick $\lambda^* \in \bigcap_{n=1}^\infty S_n$. Then $\inf_{u \in W} |(z - \lambda^* x_{a-1}) - u| \le r_n$ for all $n \ge 1$, hence equals $d$. By the induction hypothesis on $W$, there exists $u^* \in W$ with $|(z - \lambda^* x_{a-1}) - u^*| = d$. Then $w^* := u^* + \lambda^* x_{a-1} \in V$ attains $|z - w^*| = d$. $\square$

#### Proposition 4.5 (Lower-triangular $N$-orthonormalization with diagonal in $P_0^\times$ — Clause 1)
Assume (H1). Let $h = (h_0, \dots, h_{M-1}) \in K^M$ ($M \ge 1$) satisfy $h_0 = 1$ and $\eta(h_0), \dots, \eta(h_{M-1})$ linearly independent over $N$. Then there exists a lower-triangular matrix $A = (A_{ab})_{0 \le a,b < M}$ with $A_{ab} \in N$, $A_{aa} \in P_0^\times$, and $A_{00} = 1$, such that $x_a := \sum_{b=0}^a A_{ab} \eta(h_b)$ ($0 \le a < M$) is integral ($|x_a| = 1$) and $N$-orthonormal: $|c_a| \le |\sum_{b=0}^{M-1} c_b x_b|$ for all $c \in N^M$ and $0 \le a < M$.

*Proof.*
Induct on $a = 0, 1, \dots, M - 1$. For $a = 0$, set $A_{00} = 1 \in P_0^\times$, giving $x_0 = \eta(1) = 1$, which satisfies $|x_0| = 1$ and $|c_0| = |c_0 x_0|$.

Suppose $x_0, \dots, x_{a-1}$ have been constructed with lower-triangular $(A_{jb})_{0 \le j,b < a}$, $A_{jj} \in P_0^\times$, $A_{00} = 1$, integral and $N$-orthonormal. Because $(A_{jb})_{0 \le j,b < a}$ is lower-triangular with invertible diagonal, $V_{a-1} := \operatorname{span}_N(x_0, \dots, x_{a-1}) = \operatorname{span}_N(\eta(h_0), \dots, \eta(h_{a-1}))$. By Lemma 4.4, there exists $w^* \in V_{a-1}$ attaining $d_a := |\eta(h_a) - w^*| = \inf_{w \in V_{a-1}} |\eta(h_a) - w|$. Since $\eta(h_a) \notin V_{a-1}$, $d_a > 0$. Since $\eta(h_a) - w^* \in N \cdot \eta(K) \subseteq \mathcal{A}$, hypothesis (H1) yields $A_{aa} \in P_0^\times$ with $|A_{aa}| = d_a^{-1}$. Write $w^* = \sum_{b=0}^{a-1} \mu_b \eta(h_b)$ ($\mu_b \in N$), set $A_{ab} := -A_{aa} \mu_b \in N$ for $0 \le b < a$, and put $x_a := \sum_{b=0}^a A_{ab} \eta(h_b) = A_{aa}(\eta(h_a) - w^*)$.

Then $|x_a| = |A_{aa}| d_a = 1$, and for all $w \in V_{a-1}$, $|x_a - w| = |A_{aa}| \cdot |\eta(h_a) - (w^* + A_{aa}^{-1} w)| \ge |A_{aa}| d_a = 1$. For any $c_0, \dots, c_a \in N$:
- if $c_a = 0$, $|\sum_{j=0}^a c_j x_j| = \max_{j < a} |c_j|$ by induction;
- if $c_a \ne 0$ and $|c_a| \ge \max_{j < a} |c_j|$, then $|\sum_{j=0}^a c_j x_j| = |c_a| \cdot |x_a + \sum_{j < a} (c_j/c_a) x_j| \ge |c_a| = \max_{j \le a} |c_j|$;
- if $|c_a| < \max_{j < a} |c_j|$, then $|\sum_{j < a} c_j x_j| = \max_{j < a} |c_j| > |c_a| = |c_a x_a|$, so the strict ultrametric triangle inequality gives $|\sum_{j=0}^a c_j x_j| = \max_{j < a} |c_j| = \max_{j \le a} |c_j|$.

Combining with $|\sum_{j=0}^a c_j x_j| \le \max_{j \le a} |c_j| |x_j| = \max_{j \le a} |c_j|$ completes the induction. $\square$

#### Proposition 4.6 (Strict Tate-algebra representation and stability under orthonormal extension — Clause 2)
Assume (H1) and (H2).
1. Every $z \in \mathcal{A} = \overline{\langle N, \eta(K)\rangle_{\rm ring}}$ equals $f(x_{\rm hull})$ for some restricted series $f \in N\langle W_1, \dots, W_{M_{\rm hull}}\rangle$ with $|f_I| \le |z|$ for every coefficient $f_I$.
2. If $x = (x_0, \dots, x_{M-1}) \in \mathcal{O}_{\mathcal{A}}^M$ is any finite integral $N$-orthonormal tuple such that $\operatorname{span}_N(x_{\rm hull}) \subseteq \operatorname{span}_N(x)$, then every $z \in \mathcal{A}$ equals $g(x)$ for some restricted series $g \in N\langle Z_0, \dots, Z_{M-1}\rangle$ with $|g_I| \le |z|$ for every coefficient $g_I$.

*Proof.*
(1) First extend the contraction property of (H2) from $N[\eta(K)]$ to its closure $\mathcal{A}$: given $z \in \mathcal{A} \setminus \{0\}$, pick $z' \in N[\eta(K)]$ with $|z - z'| \le \theta |z|$. Since $\theta < 1$, $|z'| = |z|$. By (H2), there exists $P \in N[W]$ with $\|P\|_{\rm G} \le |z'| = |z|$ and $|z' - P(x_{\rm hull})| \le \theta |z'| = \theta |z|$; hence $|z - P(x_{\rm hull})| \le \max(|z - z'|, |z' - P(x_{\rm hull})|) \le \theta |z|$.

Now let $z \in \mathcal{A}$ be arbitrary (if $z = 0$, take $f = 0$). Set $z_0 := z$. Recursively, given $z_k \in \mathcal{A}$, choose $P_k \in N[W]$ with $\|P_k\|_{\rm G} \le |z_k|$ and $|z_{k+1}| \le \theta |z_k|$, where $z_{k+1} := z_k - P_k(x_{\rm hull})$ (taking $P_k = 0$ if $z_k = 0$). By induction, $|z_k| \le \theta^k |z|$ and $\|P_k\|_{\rm G} \le \theta^k |z| \to 0$. Since $N$ is complete (being spherically complete), the Tate algebra $N\langle W_1, \dots, W_{M_{\rm hull}}\rangle$ is complete in $\|\cdot\|_{\rm G}$, so $f := \sum_{k=0}^\infty P_k$ converges in $N\langle W_1, \dots, W_{M_{\rm hull}}\rangle$ with $\|f\|_{\rm G} \le \sup_{k \ge 0} \|P_k\|_{\rm G} \le |z|$. Since $x_{\rm hull}$ is integral and $P$ is complete, evaluation at $x_{\rm hull}$ is contractive ($|h(x_{\rm hull})| \le \|h\|_{\rm G}$), so
$$|z - f(x_{\rm hull})| = \lim_{n \to \infty} \left|z - \sum_{k=0}^{n-1} P_k(x_{\rm hull})\right| = \lim_{n \to \infty} |z_n| \le \lim_{n \to \infty} \theta^n |z| = 0,$$
hence $f(x_{\rm hull}) = z$.

(2) Since $\operatorname{span}_N(x_{\rm hull}) \subseteq \operatorname{span}_N(x)$, for each $1 \le j \le M_{\rm hull}$ write $x_{{\rm hull}, j} = \sum_{b=0}^{M-1} \lambda_{jb} x_b$ with $\lambda_{jb} \in N$. By $N$-orthonormality of $x$ and integrality of $x_{\rm hull}$,
$$\max_{0 \le b < M} |\lambda_{jb}| = \left|\sum_{b=0}^{M-1} \lambda_{jb} x_b\right| = |x_{{\rm hull}, j}| \le 1,$$
so $\lambda_{jb} \in \mathcal{O}_N$ for all $j, b$. Set $L_j(Z) := \sum_{b=0}^{M-1} \lambda_{jb} Z_b \in \mathcal{O}_N[Z_0, \dots, Z_{M-1}]$. For any $z \in \mathcal{A}$, take $f \in N\langle W\rangle$ from (1) with $f(x_{\rm hull}) = z$ and $\|f\|_{\rm G} \le |z|$. Write $f = \sum_{d=0}^\infty f_d$, where $f_d$ is the homogeneous part of degree $d$. Then $g_d(Z) := f_d(L_1(Z), \dots, L_{M_{\rm hull}}(Z))$ is homogeneous of degree $d$ in $Z_0, \dots, Z_{M-1}$ and satisfies $\|g_d\|_{\rm G} \le \|f_d\|_{\rm G} \to 0$ as $d \to \infty$ (since $|\lambda_{jb}| \le 1$). Because distinct degrees $d$ have disjoint monomial supports, $g := \sum_{d=0}^\infty g_d \in N\langle Z_0, \dots, Z_{M-1}\rangle$ is a restricted series with $\|g\|_{\rm G} = \sup_d \|g_d\|_{\rm G} \le \sup_d \|f_d\|_{\rm G} = \|f\|_{\rm G} \le |z|$, and $g(x) = \sum_{d=0}^\infty g_d(x) = \sum_{d=0}^\infty f_d(x_{\rm hull}) = f(x_{\rm hull}) = z$. $\square$

*Remark 4.3 (Discrete-valuation specialization).* If $|N^\times| = r^{\mathbb{Z}}$ is discrete ($0 < r < 1$), $|\mathcal{A}^\times| = |N^\times|$, and $\widetilde{\mathcal{O}_{\mathcal{A}}} = \widetilde{N}[\widetilde{x}_{\rm hull}]$, then (H2) holds automatically with $\theta = r$: for any $z \in \mathcal{A} \setminus \{0\}$, choose $\lambda \in N^\times$ with $|\lambda| = |z|$, lift $\widetilde{\lambda^{-1} z} \in \widetilde{N}[\widetilde{x}_{\rm hull}]$ to an integral polynomial $P_0 \in \mathcal{O}_N[W]$, and set $P := \lambda P_0$; then $\|P\|_{\rm G} \le |z|$ and $|\lambda^{-1} z - P_0(x_{\rm hull})| < 1 \implies |\lambda^{-1} z - P_0(x_{\rm hull})| \le r$, so $|z - P(x_{\rm hull})| \le r |z|$.

#### Proposition 4.7 (Construction of $A_{\rm alg}$, $v$, $h^1$, and final frame $F$ — Clauses 1--6)
Assume (H1)--(H3). Let $r \ge 0$ and let $h^0 = (h^0_0, \dots, h^0_r) \in K^{r+1}$ satisfy $h^0_0 = 1$ and $\eta(h^0_0), \dots, \eta(h^0_r)$ linearly independent over $N$. Then there exists a complete orthonormal flag frame $F$ satisfying Clauses 1--6 with $r + 1 \le F.M$ and $F.h_s = h^0_s$ for all $0 \le s \le r$ in their prescribed order.

*Proof.*
**Step 1: Extend $h^0$ to cover the hull.**
Starting with the tuple $h^0$, greedily append each entry $u$ of $h_{\rm hull}$ whose image $\eta(u)$ does not lie in the $N$-linear span of the $\eta$-images of the already-selected entries. Call the resulting tuple $h_{\rm init} \in K^{M_0}$. Then $M_0 \ge r + 1$, $h_{{\rm init}, s} = h^0_s$ for $0 \le s \le r$, $\eta(h_{\rm init})$ is $N$-linearly independent, and $\operatorname{span}_N(\eta(h_{\rm hull})) \subseteq \operatorname{span}_N(\eta(h_{\rm init}))$.

**Step 2: Complete $T.\operatorname{tb}$ to an absolute $p$-basis of $K$ and construct $A_{\rm alg}$ (Clause 5).**
By Lemma 2.3(2)--(3) and (H3), $[K : K^p] = p^e < \infty$ and $[\kappa_* : \kappa_*^p] < \infty$. Write $T.\operatorname{tb} = (b_1, \dots, b_q)$, which is $p$-independent in $K$ by (H3). By Steinitz exchange for $p$-independence: if $q < e$, then $K^p(b_1, \dots, b_q) \subsetneq K$; pick $w_1 \in K \setminus K^p(b_1, \dots, b_q)$. Since $w_1^p \in K^p$, the minimal polynomial of $w_1$ over $K^p(b_1, \dots, b_q)$ is $X^p - w_1^p$ of degree $p$, so $(b_1, \dots, b_q, w_1)$ remains $p$-independent. Repeating $e - q$ times yields a finite tuple $w = (w_1, \dots, w_{e-q}) \in K^{e-q}$ such that $B := (T.\operatorname{tb}, w) = (b_1, \dots, b_e)$ is an absolute $p$-basis of $K$:
$$K = \bigoplus_{I \in \{0, \dots, p-1\}^e} K^p \cdot B^I.$$
Choose a finite tuple $g = (g_1, \dots, g_\ell) \in K^\ell$ generating $K$ as a field over $\kappa_*$ (possible by (H3)), and let $A_0 \subseteq K$ be the $\kappa_*$-subalgebra generated by all entries of $h_{\rm init}$, $T.\operatorname{tb}$, $T.\operatorname{an}.\operatorname{ss}$, $w$, and $g$. Then $\operatorname{Frac}(A_0) = K$ and $A_0 = \kappa_*[y_1, \dots, y_L]$ for the finite list $(y_1, \dots, y_L)$ of these generators.

Since $[\kappa_* : \kappa_*^p] < \infty$, let $e_1, \dots, e_c$ be a $\kappa_*^p$-basis of $\kappa_*$. Then $A_0$ is generated as an $A_0^p$-module by the finite set $S := \{e_i y^J : 1 \le i \le c,\ J \in \{0, \dots, p-1\}^L\}$. Consider the $A_0^p$-submodule
$$M_0 := \sum_{I \in \{0, \dots, p-1\}^e} A_0^p \cdot B^I \subseteq A_0.$$
Because $B$ is an absolute $p$-basis of $K = \operatorname{Frac}(A_0)$ and $\operatorname{Frac}(A_0^p) = K^p$, every element $s \in S \subseteq K$ writes as $s = \sum_I (c_{s, I} / d_s)^p B^I$ with $c_{s, I} \in A_0$ and $d_s \in A_0 \setminus \{0\}$ (taking a common denominator $d_s \in A_0 \setminus \{0\}$ over the $p^e$ terms), so $d_s^p s \in M_0$. Set
$$f := \prod_{s \in S} d_s \in A_0 \setminus \{0\}, \qquad A_{\rm alg} := A_0[f^{-1}] \subseteq K.$$
Then $f^p A_0 \subseteq M_0$, $A_{\rm alg}^p = A_0^p[f^{-p}]$, and $A_{\rm alg} = A_0[f^{-p}]$ (since $f^{-1} = f^{p-1} f^{-p}$).
- *Existence of $p$-monomial expansion in $A_{\rm alg}$:* Every $a \in A_{\rm alg}$ has the form $a = a_0 f^{-pm}$ with $a_0 \in A_0$ and $m \ge 0$. Since $f^p a_0 \in M_0$, write $f^p a_0 = \sum_I c_I^p B^I$ with $c_I \in A_0$; then
  $$a = \sum_{I \in \{0, \dots, p-1\}^e} \bigl(c_I f^{-(m+1)}\bigr)^p B^I, \qquad c_I f^{-(m+1)} \in A_{\rm alg}.$$
- *Uniqueness of coefficient $p$-th roots:* If $\sum_I u_I^p B^I = \sum_I u_I'^p B^I$ with $u_I, u_I' \in A_{\rm alg} \subseteq K$, then $K^p$-linear independence of $\{B^I\}$ gives $u_I^p = u_I'^p$, hence $(u_I - u_I')^p = 0$, hence $u_I = u_I'$ since $K$ is a field.

Thus $B = (T.\operatorname{tb}, w)$ is an absolute $p$-basis of $A_{\rm alg}$ (supplying the finite tuple $v := w$ in $A_{\rm alg}$ required by Clause 5), and $\operatorname{Frac}(A_{\rm alg}) = K$.

**Step 3: Assemble $h^1$, $h$, $A$, and $x$ (Clauses 1, 2, 4, 5).**
Let $h^1$ be the finite tuple formed by concatenating $T.\operatorname{tb}$, $T.\operatorname{an}.\operatorname{ss}$, $w$, $g$, and $(f^{-1})$. Greedily extend $h_{\rm init}$ by appending each entry $z$ of $h^1$ whose image $\eta(z)$ is not in the $N$-linear span of the $\eta$-images of the entries already chosen; let $h \in K^M$ be the resulting tuple.
Check every clause:
- **Order and prefix:** $M \ge M_0 \ge r + 1$, $h_s = h_{{\rm init}, s} = h^0_s$ for $0 \le s \le r$ (with $h_0 = 1$), and $\eta(h_0), \dots, \eta(h_{M-1})$ are linearly independent over $N$.
- **Clause 1:** Applying Proposition 4.5 to $h$ produces the lower-triangular matrix $A \in M_M(N)$ with $A_{aa} \in P_0^\times$, $A_{00} = 1$, and integral $N$-orthonormal tuple $x_a = \sum_{b=0}^a A_{ab} \eta(h_b)$.
- **Clause 2:** Because $\operatorname{span}_N(x) = \operatorname{span}_N(\eta(h)) \supseteq \operatorname{span}_N(\eta(h_{\rm init})) \supseteq \operatorname{span}_N(\eta(h_{\rm hull})) = \operatorname{span}_N(x_{\rm hull})$, Proposition 4.6(2) gives that every $z \in \mathcal{A}$ equals $g(x)$ for a restricted series $g \in N\langle Z_0, \dots, Z_{M-1}\rangle$ with $|g_I| \le |z|$ for every coefficient.
- **Clause 3:** Follows unconditionally from Proposition 2.1 applied to $x$.
- **Clause 4:** By the greedy maximality of $h$, for every entry $h^1_r$ of $h^1$ we have $\eta(h^1_r) \in \operatorname{span}_N(\eta(h_0), \dots, \eta(h_{M-1}))$, yielding a matrix $a$ over $N$ with $\eta(h^1_r) = \sum_{b=0}^{M-1} a_{rb} \eta(h_b)$. By definition of $h^1$, every entry of $T.\operatorname{tb}$ occurs in $h^1$, and every entry of $T.\operatorname{an}.\operatorname{ss}$ occurs in $h^1$ (hence in $h$ or $h^1$).
- **Clause 5:** Every entry of $h$ belongs to $h_{\rm init} \cup h^1$, so $\langle \kappa_*, h, h^1\rangle_{\rm ring} = \langle \kappa_*, h_{\rm init}, h^1\rangle_{\rm ring} = A_0[f^{-1}] = A_{\rm alg}$, which has fraction field $K$ and absolute $p$-basis $(T.\operatorname{tb}, w)$ with $w$ in $A_{\rm alg}$.
- **Clause 6:** Follows unconditionally from Proposition 2.2 applied to $\kappa_*$ and $(h, h^1)$, with `gen := True`. $\square$

