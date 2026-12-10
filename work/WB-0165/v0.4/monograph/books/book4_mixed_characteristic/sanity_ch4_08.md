# Mathematical Sanity-Check Log: Book IV, Chapter 8 (`MC-INTERPOLATING-IDEALS`)

- **Source chapter:** `WB-0165/v0.3/tome/chapters/17_interpolation.tex` (949 lines; 10 labeled statements; 0 non-ASCII bytes)
- **Monograph chapter:** `monograph_v04/books/book4_mixed_characteristic/chapters/ch4_08_interpolation.tex`
- **Overall mathematical verdict:** **PASS — ZERO GENUINE MATHEMATICAL ERRORS OR LOGICAL GAPS.** Every theorem, proposition, lemma, and corollary in `17_interpolation.tex` is mathematically sound and every proof step has been independently verified against the referenced Book IV statements (Chapters 1, 3--7, and 10). Below we record our mechanism-by-mechanism verification of small-defect estimates, cube interpolation, box filling, the degree-zero cube-tower join, and the transfer from an snc open to the norm sphere, together with one structural LaTeX bug fixed in the source (orphan `\subsection` at line 3) and a verified non-circularity check on the forward reference `lem:c3-compose-centers`.

---

## 1. Focal Mechanism Audit

### 1.1 Small-Defect Estimates over a Level Class (`lem:c3-defect-balls`, `thm:c3-defect`, `lem:c3-defect-chain`)

- **Ball restriction and monomial lifting (`lem:c3-defect-balls`):**
  - *Restriction across different ranks:* Verified that the logarithmic lift $\Phi\colon S\to S'$ preceding `lem:c3-jac-section` (`16_towers.tex`, lines 123--155) extends without modification to cube projections and radius-torsor projections. Because $\mu$ divides $\pi$ on the cube (`lem:c3-germ-cube`) and $T^d$ divides $\pi$ on the radius torsor (`lem:c3-q-torsor`), every upper boundary branch $x'_l$ divides the pulled-back boundary $\pi$, so $\Phi M \equiv 0 \pmod{x'_l}$ and $\Phi F = v F'$ gives $p(1-v)\equiv 0\pmod{x'_l}$. Regularity of $p$ modulo $x'_l$ forces $v$ to be a unit at the centre, so composed lifts realize the restricted evaluations with their own distinguished ideals. Ultrametric telescoping on $\Phi(x_i) = u_i \prod_l (x'_l)^{a_{il}}$ preserves strict chart distance $d < 1$ on both open and closed balls below $1$.
  - *Converse (monomial lifting):* Verified that for the radius torsor (`15_torus.tex`, lines 24--27, $u = T^d/h$ with $h = v\prod x_j^{e_j}$ and $v\in R_0^\times$), setting $u' = vu = T^d/\prod x_j^{e_j}$ yields $R_0[u,u^{-1}] = R_0[u',(u')^{-1}]$ without adjoining any algebraic root of the unit $v$, so normalizing in $K(T)$ coincides literally with lattice saturation $\operatorname{Sat}_L(\NN^k + \ZZ(d e_T - \sum e_j e_j))$. Multiplying and cancelling common nonzero leading Teichm\"uller terms in the tilt fraction field preserves boundedness and residues on all lattice characters, hence forces agreement of localization denominators and geometric centres. Enlarging $c < 1$ above both boundary norms (so $|p|\le |\pi|\le c$) and the norms of first-Witt-component differences of the finitely many chart generators ensures the first-component ring homomorphism to $O/\{|z|\le c\}$ (`thm:c3-disc-unit`) agrees on the full localized chart ring.

- **Small-defect theorem (`thm:c3-defect`):**
  - *Uniform positive lower bound on $a(s) = |J_{X_s/X_0}|_{\eta(w)}$:* In rank zero on the snc base $X_0$, strict moves at level $N$ from an untilt $P$ of $\eta = \eta(w)$ are precisely points of the open logarithmic ball of radius $|\pi|_P^N = e^{-N}$ (`12_window.tex`, line 1066; tube-representative equivalence via `lem:c3-mc-representative`). Stability of $s$ makes $|s|$ constant on this ball, so `lem:c3-jac-section` gives $a(s) \ge e^{-N d_0} > 0$, where $d_0$ is independent of $s$. The unit ideal $\cO_{X_0}$ belongs to the family because $X_0$ has strict normal crossings, ensuring $\inf_s a(s) \ge e^{-N d_0} > 0$.
  - *Boundary-section realization of every $0 \ne f \in A$:* Since $\eta(w)$ is a valuation of $K_0$ (`thm:c3-germ-gauss`), $|f|_\eta > 0$, so $e^{-m} < |f|_\eta$ holds for some $m\ge 1$. Extending $(f,\pi^m)$ by schematic closure and adding $\pi^m$ yields an admissible ideal $I$ restricting to $(f,\pi^m)$ on $\Spec A$. Taking $H$ to be the integral closure of the stable replacement of `thm:c3-germ-stabilize` preserves stability and admissibility ($|\overline{H_0}| = |H_0|$ everywhere on the boundary tube), gives $I^D \subseteq H$ by `lem:c3-mc-integral`, and gives $|H|_\eta = |I|_\eta^D = |f|_\eta^D$ by idempotence $\eta(\eta)=\eta$. Principalizing $\Psi H$ via `cor:c3-q-global` makes $\Psi$ and $H$ separately invertible on $X_{s'}$, giving $X_{s'}\to \Theta$ and $f^D/g \in (R')^\times$ at the centre $R'$ of $\eta$ on $X_{s'}$, so $f$ divides a power of $\pi$ in $R'$.
  - *Jacobian and inverse-radius check:* Multiplicativity (`thm:c3-jac-ideal`) yields $|J_{X_{s'}/\Theta}|_\eta = a(s')/a(\Psi) > e^{-\epsilon}$, so $a^2 > e^{-2\epsilon}$ and `thm:c3-jac-ball` puts every $Q$ in the open $\Theta$-ball of radius $e^{-2\epsilon}$ into the open unit ball of $P$ on $X_{s'}$, where the boundary section $f$ retains its leading Teichm\"uller term. Crucially, $\Psi$, $\Theta$, $\Spec A$, and $e^{-2\epsilon}$ are fixed independently of $f$.

- **Relative Jacobian lower bound on chains (`lem:c3-defect-chain`):**
  - Verified that $\eta(u)$ generizes the centre of $u$ on the equivariant homogeneous open $V'$ while preserving $|J_{V'/V_t}|$ (`thm:c3-germ-gauss`), and restricts to $\eta(w)$ on $X_0$ (`lem:c3-germ-class`).
  - Verified that every nonzero homogeneous generator of $s'$ on a homogeneous affine of $X_{i+1}$ over $\Spec A$ has the form $(f/g)\prod_j \mu_j^{b_j}$ ($f,g\in A\setminus\{0\}$), since dividing by the matching cube character leaves a torus-invariant rational function in $K_0 = \Frac(A)$.
  - Verified that restricting the closed $V_t$-ball of radius $r < e^{-2\epsilon}$ along $V_t\to \Theta$ lands in the open $\Theta$-ball of radius $e^{-2\epsilon}$ (`lem:c3-defect-balls`), keeping $|f|,|g|>0$ and $|\mu_j|>0$ constant and invertible in the support rings, hence making $|s'|$ constant on the open $V_t$-ball of radius $r$. `lem:c3-jac-section` gives $|J_{V'/V_t}|_P \ge r^{d_{i+1}} \ge r^n$ since $d_{i+1} \le n$ and $0 < r < 1$.
  - *Minor clarity note:* In the source statement (line 165), "boundary of the original level" refers to level $i+1$; clarified explicitly in the rewritten text.

---

### 1.2 Interpolation on the Next Cube (`prop:c3-cube-interpolate`, `thm:c3-interpolate`)

- **Indexing check (source line 214):** The source writes $\mu = \mu_{i+1}$ for the extra cube coordinate when passing from level $i+1$ to level $i+2$, reflecting $0$-based indexing ($\mu_0,\ldots,\mu_i$ at level $i+1$). Documented explicitly in the chapter conventions box and section introduction.
- **Two-domain interpolation (`prop:c3-cube-interpolate`):**
  - *Window dimension bound:* Adjoining $\mu$ and $T$ increases $\dim + \log_p[\kappa:\kappa^p]$ by exactly $2$, so $r_0 \ge 4(\delta+2)+1$ satisfies `thm:c3-window-join` on $Y$.
  - *Cut open $V''$ and level-point invariance under open ball moves:* On $V'' = \{\pi \subseteq J_c^{2r_0}\}$, every sphere point of $N_0$ has $|\pi| = e^{-1} < |J_c|^{2r_0}$ and therefore lies in $V''$. For any level point $P$ (with $|\pi|_P = e^{-1}$ and $P_1$ centred on $V''$) and open ball move $P\to Q$ of radius $\tau = |T|_P = e^{-1/r_0}$ on $Y$:
    $$\tau^{r_0} = e^{-1} = |\pi|_{P_1} \le |J_c|_{P_1}^{2r_0} = a^{2r_0} \implies \tau \le a^2 \implies d_{V_t}(P_1,Q_1) < \tau \le a^2.$$
    Strictness holds even at boundary equality $e^{-1} = a^{2r_0}$ because the ball move on $Y$ is *open*. Applying `thm:c3-jac-ball` and then `lem:c3-defect-balls` three times in order ($V''\to V'$, $V_{c,2}\to V''$ with $\mu$, $V_s\to V_{c,2}$ with $T$) puts $(P,Q)$ in one open unit ball on $V_s$, preserving level points and $|J_1|$.
  - *Rescaling from level points to the whole tube of $V_s$:* Raising any boundary-tube seminorm $v$ of $V_s$ to $\lambda = -1/\log|\pi|_v > 0$ fixes its support and centre while moving $|\pi|$ to $e^{-1}$, transferring $|J_2|=|J_1|^D$ from level points to all of $V_s$. Since $J_1^D$ is invertible (hence integrally closed) on normal $V_s$, `lem:c3-mc-integral` gives $H\cO_{V_s} = J_1^D\cO_{V_s}$ for $H = J_2 + J_1^D$, and ratio charts identify $V_s$ with an open of $Y_H$.
  - *Exact exponent and norm-ratio arithmetic for $I_0, b_1, b_2$:* With $\pi^{4M}\subseteq H$, $I_0 = H\pi^{6M}+(\mu^{16M})$, $b_1 = (\mu^{16})\pi^4$, $b_2 = (\mu^{32},\pi^{16})$:
    - On $\{\pi^6 \subseteq (\mu^{16})\}$: $H\pi^{6M} \subseteq \pi^{6M} \subseteq (\mu^{16M}) \implies I_0 = (\mu^{16M})$ (invertible, $Y_{I_0} \cong Y$).
    - On $\{(\mu^{16})\subseteq \pi^{10}\}$: $(\mu^{16M})\subseteq \pi^{10M} = \pi^{4M}\pi^{6M} \subseteq H\pi^{6M} \implies I_0 = H\pi^{6M}$ ($Y_{I_0} \cong Y_H \supset V_s$).
    - At any level point outside both retained opens, $x = |\mu|^{16} \in [e^{-10}, e^{-6}]$, so $x e^{-4} > x^2$ (as $x < e^{-4}$) and $x e^{-4} > e^{-16}$ (as $x > e^{-12}$), yielding $|b_1| > |b_2|$. Contrapositively, $|b_1|\le |b_2| \implies C(I_0)$.
    - Exact piecewise log ratio at $|\pi|=e^{-1}$, $\ell = \log|\mu| \in [-1,0]$:
      $$\log(|b_1|/|b_2|) = (16\ell - 4) - \max(32\ell, -16) = \begin{cases} -16\ell - 4 & (\ell \ge -1/2),\\ 16\ell + 12 & (\ell \le -1/2). \end{cases}$$
      On $\ell > -1/8$, $-16\ell - 4 < -2 < -1$ and $16\ell > -2 > -6$ (inside the first open); on $\ell < -7/8$, $16\ell + 12 < -2 < -1$ and $16\ell < -14 < -10$ (inside the second open). Both strips strictly satisfy the $e^{-1}$ threshold of `thm:c3-mc-wthree`.
  - *Common opens, contraction, and reverse comparisons:* Verified `lem:c3-q-relative`, `thm:c3-germ-common`, `cor:c3-star-open`, `thm:c3-q-log`, `thm:c3-q-ends`, `thm:c3-q-equiv`, `thm:c3-q-model`, `thm:c3-germ-open`, and `lem:c3-germ-test` on both strips.
  - *Forward-reference non-circularity check:* Line 299 invokes `lem:c3-compose-centers`, which in the reordered Book IV resides in Chapter 10 (`10_divisors.tex`, line 912). Independently audited `lem:c3-compose-centers` and its single prerequisite `lem:c3-ordinary-veronese`: both use only general blowup/normality properties of Noetherian schemes (Stacks Project) and have **zero dependence** on Chapter 8. There is no logical circularity.

- **Uniform interpolating ideal (`thm:c3-interpolate`):**
  - Verified explicit constants $c = e^{-1/(4r_0)}$, $r = e^{-1/(8r_0(n+1))}$, $\epsilon = -(\log r)/4$ for all $n \ge 0$ (including $n=0$):
    - $c^{2r_0} = e^{-1/2} > e^{-1}$,
    - $r^n = e^{-n/(8r_0(n+1))} > e^{-1/(8r_0)} > e^{-1/(4r_0)} = c$,
    - $e^{-2\epsilon} = r^{1/2} > r$.
  - Verified that `thm:c3-germ-leaf` applied to $\Psi_{i+1}$ produces $V_t$ directly as a log blowup of the log regular locus of $X_{\Psi_{i+1}}$ (`14_gauss.tex`, line 891), matching the hypothesis of `lem:c3-defect-chain`.
  - Verified the relative-openness intersection for $N = U_0 \cap W_{\mathrm{amb}}$ on the tube of $V'$, and verified the closed endpoint thresholds $\alpha = -15/16 < -7/8$ and $\beta = -1/16 > -1/8$ for passage to interior seeing in the cube germ.

---

### 1.3 Box Filling and Cube-Tower Degree-Zero Join (`thm:c3-fill`, `thm:c3-cube-join`)

- **Box filling (`thm:c3-fill`):**
  - Checked collar geometry for $d < \min_j(b_j - a_j)$, $a_j < a'_j < a_j + d/2$, $b_j - d/2 < b'_j < b_j$, $0 < f < d/2$, and $\psi = \min_j\{x_j - a'_j, b'_j - x_j\}$:
    - $a'_j < (a_j + b_j)/2 < b'_j$,
    - $\psi < 0 < f/3$ on every face of $\partial C$,
    - $\psi \le f \implies \min_j\{x_j - a_j, b_j - x_j\} < f + d/2 < d$, forcing $K_0 = C\cap\{\psi\le f\}$ inside the open common seeing locus of $J,\Psi$ for $\Xi$.
  - Verified the piecewise-linear rational calculus (sums via products, negation via swapping, rational scaling via powers, maxima via common denominator + sum of numerator ideals) and the slicing ramp $m = l + (h-l)\min\{1, \max\{0, 3\psi/f - 1\}\}$:
    - $-1 < l \le m \le h < 0$,
    - $m = l < \alpha$ on $\psi \le f/3$ (containing $\partial C$),
    - $m = h > \beta$ on $\psi \ge 2f/3$.
  - Verified the interior converse of `thm:c3-q-family` on $\partial C$ by auditing `16_towers.tex` lines 966--982: in the interior version of `thm:c3-q-family`, the pointwise implication is applied on an *open* neighbourhood $U_0 \supseteq C$ intersected with the *open* interior seeing locus $\{r\vdash^\circ J\}$, which contains $\partial C$ in its interior, yielding $r\vdash \Xi'$ in the interior sense on $\partial C$ even though $\partial C$ lies on the topological boundary of $C$.

- **Degree-zero join on cube towers (`thm:c3-cube-join`):**
  - *Hilbert--Samuel bound on independent wall rank $k$:* Independently verified the valuation-ideal filtration of $R/\fm_R^{Cn+1}$ on $R = \cO_{X_0,x}/\supp(v)$. Because $v(\pi) = e^{-1} < 1$, $\fm_R \ne 0$ and the minimum positive order $\alpha_{\min}$ of nonzero generators of $\fm_R$ is strictly positive. Taking $C \ge (\sum_{j=1}^h \alpha_j)/\alpha_{\min}$ guarantees every $(n+1)^h$ distinct monomial order $\gamma_q = \sum e_j \alpha_j \le C n \alpha_{\min} < (Cn+1)\alpha_{\min}$, so by the ultrametric inequality no monomial of order $\gamma_q$ lies in $I_{\gamma_{q+1}} + \fm_R^{Cn+1}$, forcing $\operatorname{length}_R(R/\fm_R^{Cn+1}) \ge (n+1)^h$ and hence $k + 1 \le h \le \dim R \le \dim X_0$.
  - *$\operatorname{Ext}(i,k+1) \implies \operatorname{Join}(i,k)$:* Verified the $\QQ$-independent cut $c\in(x,y)$, gluing on $\partial C_{i+1}$ across a transition strictly between the two new end faces (where the overlap meets only the old faces $\partial C_i \times [\alpha_1,\alpha_2]$), thickening by compactness/openness, clipped affine slicing (`thm:c3-slice`), and two-sided gluing preserving upper-model face equivalence throughout the superlevel.
  - *$\operatorname{Join}(i+1,k) \implies \operatorname{Ext}(i,k)$ and asymmetric family-theorem check:*
    - Verified the cutoff ideal $D_{\mathrm{cut}} = D A + B'$ at $f/4 < f/3$ (with $\log|A| - \log|B'| = n(\theta - c)$, $f/4 < c < f/3$, $n(f/3 - c) > \sup(-\log|D|)$): on $\theta < f/4$, $|DA|\le |A| < |B'|$, so $D_{\mathrm{cut}}$ is automatically seen by any good model; on $\theta \ge f/3$ (including the smaller box $\theta \ge f/2$), $|DA| > |B'|$, so seeing $D_{\mathrm{cut}}$ implies seeing $D$.
    - Verified why filling the inner fibre box $C_w \cap \{\theta\ge f/2\}$ with test $\Psi$ (source line 700) is completely sound: we only need a *good* model $s_w$ on $C_w$ equivalent to $\Xi$ on $\partial C_w$, since the single subsequent invocation of `thm:c3-q-family` upgrades every member $s_l$ to see $D$ (containing $J$ and all bump factors $\beta_l$) on the smaller box $\theta \ge f/2$ while making $t_l \sim t_0$ on the inner faces $\theta = f/2$. No comparison between $t_l$ and $s_l$ is ever needed; only the central model $t_0$ uses $t_0 \vdash \Xi$ and ($\Xi\vdash D_{\mathrm{cut}} \implies \Xi \vdash t_0$).
  - *Descending induction on $k$:* Confirmed that $i + 1 \le k \iff (i+1) + 1 \le k + 1$, so descending from $k > \dim X_0$ down to $k = 1$ yields $\operatorname{Ext}(0,1)$ and finally $\operatorname{Join}(0,0)$.

---

### 1.4 Transfer from an SNC Open to the Norm Sphere (`lem:c3-base-lift`, `thm:c3-base-join`, `cor:c3-base-toric`)

- **Auxiliary sphere embedding and model lifting (`lem:c3-base-lift`):**
  - *Closedness of $S_B \subseteq S$ for Zariski open $B \subseteq X_d$:* Verified anti-continuity of the centre map: on each affine open $\Spec A \subseteq B$, $S_{\Spec A} \subseteq [0,1]^A$ is closed (hence compact), so a finite affine cover makes $S_B$ compact; since $S$ is Hausdorff (separated by admissible ideal norms, `lem:c3-germ-class`), the continuous injection $S_B \hookrightarrow S$ is a homeomorphism onto a compact, hence closed, subset of $S$.
  - *Ample twisting lift:* Verified $q = d\cdot f_*(\tilde h \cdot (d\cO_{X_d})^{m-1})$ via normality ($f_*\cO_{X_d}=\cO_X$) and relative ampleness of $d\cO_{X_d}$ on the finite normalization $X_d = \NBl_d X$, giving $q\cO_B = (d\cO_B)^m h$ and $X_q \to X_d$ with $X_q|_B \cong B_h$.
  - *Monomial-bound division check:* Checked the non-trivial reverse comparison $q_1 \vdash_w q_2 \implies h_1 \vdash_w h_2$. On an snc chart with local boundary parameters $x_j$ ($|x_j|_w \le 1$), $g^m = \prod x_j^{\gamma_j}$, and $b = \prod x_j^{\beta_j}$ with $|b|_w \le |g^m|_w |h_2|_w$: because $\max(\beta_j,\gamma_j) \ge \beta_j$ and $|x_j|_w \le 1$, we have
    $$\left|\frac{\operatorname{lcm}(b,g^m)}{g^m}\right|_w = \frac{|\prod x_j^{\max(\beta_j,\gamma_j)}|_w}{|g^m|_w} \le \frac{|b|_w}{|g^m|_w} \le |h_2|_w.$$
    At a merely log regular centre, pulling up to a regular log subdivision and contracting via `lem:c3-germ-test` completes the argument.

- **Joining and prescribing the lower end on $S$ (`thm:c3-base-join`):**
  - *Interior containment of $K_{[x,y_0]}$ in $S_B$:* Confirmed that although $S_B$ is closed in $S$, `thm:c3-germ-leaf`(1)--(2) puts the centres of an entire *open* neighbourhood $U$ of $K_{[x,y_0]}$ (where $s$ sees $J,a,b$) inside the simultaneous principal locus $B$, so $U \subseteq \operatorname{int}_S(S_B)$ and `lem:c3-base-lift` applies cleanly on $W \subset U$.
  - *Saturation of $W$ at high level $N$:* Raising $N$ so that all finitely many ideals defining the closed basic boxes of $W$ and $J,a,b,d,e$ contain $\pi^{N-1}$ makes them stable on $B$ at level $N$ (by the displacement estimate following `lem:c3-germ-centres`, `14_gauss.tex` lines 200--205), so the preimage of $W$ in $S_B$ is compact and saturated.
  - *Removing the hypothesis $t \vdash s$ via $H = sA + B'$:* Checked both dominance regions with $x < u < c < v < y$, $\log|A|-\log|B'| = n(c-\psi)$ (taking $n$ divisible by the denominators of $c$ and $\psi$ so $A,B'$ are integral ideals), and $n(c-u) > \sup_S(-\log|s|) < \infty$:
    - On $\psi > v$: $|sA| \le |A| < |B'|$, so $M_A + M_{B'}$ bounds $H$ with norm $|B'| = |H|$.
    - On $\psi < u$: $|sA| > |B'|$, so seeing $H$ and $A$ bounds $sA$ (by $sA\subseteq H$ and $|sA|=|H|$), and hence bounds $s$ (dividing on a leaf principalizing $A$ and $sA$).
    - Applying the special case to the compact set $K' = K_{[x,u_0]}$ (with $x < u_0 < u$) guarantees $t_1 \vdash s$ on the *entire* upper ray $K'_{\ge x} = K_{[x,u_0]}$, avoiding any need for $t_1 \vdash s$ above $u_0$.
  - *Global model & lower-end prescription:* Confirmed that admissible-ideal logarithms are finite everywhere on $S$ (since every admissible ideal contains $\pi^M$ and $|\pi|=e^{-1}$), that bump functions $\beta_i$ yield a finite cover $\beta_i < b_i < 0$, and that every compact subset of $S$ is saturated by separation of points on the rank-zero sphere.

- **Toric refinement and unlabelled relative assertion (`cor:c3-base-toric`):**
  - Checked the empty-boundary edge case, the DVR construction (`lem:c3-zoom-power`) ensuring every boundary point is a sphere centre, and the relative assertion on the auxiliary frame $X_1 = \NBl_{ab\pi J_1\cdots J_k} X$ (where $-q' < -q$ since $0\le q < q'$, the normalized common graph preserves $U_0$, `thm:c3-germ-common` produces the common open over a neighbourhood of $\{\psi \le -q'\}$, and global twisting by `lem:c3-base-lift` collapses the composite into a single admissible normalized blowup of $X$).

---

## 2. Statement-by-Statement Preservation and Verification Table

| # | Label | Type & Title | Status | Notes |
|---|---|---|---|---|
| 1 | `lem:c3-defect-balls` | Lemma: Pairs under restriction and monomial modification | Verified & preserved | Multi-rank log lift, radius-torsor lattice saturation without unit roots, and first-component congruence verified. |
| 2 | `thm:c3-defect` | Theorem: Small defect | Verified & preserved | Uniform lower bound $e^{-Nd_0}$, integral closure stabilization, boundary-section realization, and quantifier order verified; `proofidea` added. |
| 3 | `lem:c3-defect-chain` | Lemma: Relative bound on a chain | Verified & preserved | Gauss generization, homogeneous generator factorization $(f/g)\prod\mu_j^{b_j}$, and level-$(i+1)$ dimension bound verified. |
| 4 | `prop:c3-cube-interpolate` | Proposition: Interpolation between two domains | Verified & preserved | All exponents ($2r_0, 4(\delta+2)+1, 4M, 6M, 16M, 16, 4, 32, 16, -7/8, -1/8$), strict ball lift at cut equality, and non-circularity of `lem:c3-compose-centers` verified; `proofidea` added. |
| 5 | `thm:c3-interpolate` | Theorem: An interpolating ideal over a level class | Verified & preserved | Explicit constants checked for all $n\ge 0$; tube openness intersection and closed thresholds $-15/16, -1/16$ verified; `proofidea` added. |
| 6 | `thm:c3-fill` | Theorem: Extension from the faces | Verified & preserved | Collar inequalities, piecewise-linear rational calculus, ramp $m(\psi)$, and interior converse of `thm:c3-q-family` on $\partial C$ verified; `proofidea` added. |
| 7 | `thm:c3-cube-join` | Theorem: Joining at degree zero | Verified & preserved | Hilbert--Samuel wall-rank bound, cutoff $D_{\mathrm{cut}}$, asymmetric central/member use of `thm:c3-q-family`, and descending $k$-induction verified; `proofidea` added. |
| 8 | `lem:c3-base-lift` | Lemma: Restriction of a model to the auxiliary sphere | Verified & preserved | Compactness/closedness of $S_B\subseteq S$, ample-twist lift $d^m h$, and snc monomial division $|\operatorname{lcm}(b,g^m)/g^m|\le |h_2|$ verified. |
| 9 | `thm:c3-base-join` | Theorem: Joining and prescribing the lower end | Verified & preserved | Interior containment $U\subseteq\operatorname{int}_S(S_B)$, high-level saturation of $W$, $H=sA+B'$ dominance regions, and cover induction verified; `proofidea` added. |
| 10 | `cor:c3-base-toric` | Corollary: Toric refinement and the relative open | Verified & preserved | DVR sphere-centre surjectivity (`lem:c3-zoom-power`), auxiliary frame $X_1$, common open over $\{\psi\le -q'\}$, and single-blowup collapse verified. |

---

## 3. Structural, Hygiene, Encoding, and Cross-Reference Audit

- **Structural LaTeX fix:** Source line 3 opened the chapter with `\subsection{Small defect over a level class}` before any `\section` (which would render as `8.0.1`). Promoted to `\section{Small defect over a level class}`, giving clean sections 8.1--8.4 (with 8.2.1 `Filling a box over one class`).
- **ASCII check:** Pure 7-bit ASCII (0 characters with code point $> 127$).
- **Label preservation:** All 10 `\label{...}` keys from `17_interpolation.tex` preserved verbatim.
- **Cross-reference audit:** All 44 unique `\ref{...}` targets (8 internal + 36 elsewhere in Book IV, including the verified non-circular forward reference `lem:c3-compose-centers` in Chapter 10) preserved verbatim with `\ref{...}`. Module 0B conventions referenced via `\extref{conv:...}{...}`.
- **Macro & scaffolding hygiene:** Zero local `\def`, `\newcommand`, `\begingroup`, or `\expandafter` hacks; zero chapter-local `thebibliography`; all raw working-run comments (`RES_HUMAN_1_C3`, `TOME_III_B`, `GPT-6 Astra`) scrubbed from the body and formal provenance placed cleanly in the closing `provenancebox`.
- **Bibliography note:** The source chapter contained zero `\cite{...}` keys; it cites the anonymous expositions Part~2c (\S\S10, 13.2--13.5, 15) and the varieties exposition (\S\S8.2--8.3) in prose. No additional entries are required in `book4_bib.tex`.
