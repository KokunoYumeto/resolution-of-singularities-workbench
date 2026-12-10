# Mathematical Sanity Check: Book IV, Chapter 7 (`ch4_07_contraction_towers.tex`)

- **Source audited:** `WB-0165/v0.3/tome/chapters/16_towers.tex` (lines 1--1011, 100% read line by line)
- **Monograph output:** `monograph_v04/books/book4_mixed_characteristic/chapters/ch4_07_contraction_towers.tex`
- **Mechanism:** `MC-TORUS-DESCENT` Part 2 (Evaluated Jacobians on two models, Schwarz contraction of closed-ball suprema on successive windows, and one finite contraction tower for a finite family; aligned with 8 December 2026 Part~2c \S7, \S12.1, \S12.3, and \S13.1; exporting `lem:c3-jac-schwarz` to Book~V Chapters~6--7)
- **Overall verdict:** **PASS — mathematically sound.** Zero genuine mathematical errors, reversed inclusions, sign errors, quantifier slips, or unproved gaps were detected across all 13 statements (8 lemmas, 4 theorems, 1 corollary). Every one of the 26 external Book~IV imports (`09_adic`, `10_divisors`, `11_mixed`, `12_window`, `13_sections`, `14_gauss`, `15_torus`) was audited directly against its source statement and matches with exact hypotheses. Three terse phrasings in the working draft (`lem:c3-jac-schwarz` sharp-multiple decomposition, `thm:c3-jac-ideal` explicit radius $b^{m+1}$, and `thm:c3-q-family` interior-converse witnessing open) were independently verified and clarified cleanly in the monograph prose without altering any claim.

---

## 1. External Interface & Reference Audit

1. **Exact compatibility of all 26 external Book~IV imports:**
   - `09_adic.tex`: `thm:c3-star-resolution`, `thm:c3-star-compose`
   - `10_divisors.tex`: `lem:c3-compose-centers` (now Book~IV Chapter~10 in dependency order; remains internal to Book~IV)
   - `11_mixed.tex`: `lem:c3-mix-cutoff`
   - `12_window.tex`: `lem:c3-mc-fine`, `lem:c3-mc-integral`, `lem:c3-mc-representative`, `thm:c3-mc-majorant`, `thm:c3-mc-wone`, `thm:c3-mc-wthree`, `thm:c3-mc-wfour`
   - `13_sections.tex`: `lem:c3-disc-divide`, `lem:c3-disc-refine`, `thm:c3-disc-chart`, `thm:c3-disc-section`, `cor:c3-disc-det`, `thm:c3-window-join`
   - `14_gauss.tex`: `lem:c3-germ-homogeneous`, `lem:c3-germ-centres`, `lem:c3-germ-faithful`, `lem:c3-germ-test`, `thm:c3-germ-leaf`, `thm:c3-germ-common`, `thm:c3-germ-open`
   - `15_torus.tex`: `lem:c3-q-torsor`, `thm:c3-q-log`, `thm:c3-q-ends`, `thm:c3-q-equiv`, `thm:c3-q-model`
   - Every hypothesis (including normalized mixed points $|\pi|_P = e^{-1}$ in `thm:c3-mc-wthree`, non-snc log-regular contraction in `lem:c3-germ-test`, and arbitrary support rings in `lem:c3-mc-representative`) was checked against the source text and matches verbatim.
2. **External classical reference verified:**
   - Stacks Project, Lemma~10.113.1 (Tag~02IJ): confirmed exact reference for the dimension formula $\htp(\fq) + \trdeg_{\kappa(\fp)}\kappa(\fq) = \htp(\fp) + \trdeg_R(S)$ for finite-type inclusions of Noetherian domains over a universally catenary base $\Lambda$ (satisfied since $\Lambda$ is faithful and complete local).
3. **Cross-volume exports:**
   - `lem:c3-jac-schwarz` is exported to Book~V Chapters~6--7 (`ch5_06_integer_windows.tex`, `ch5_07_witt_lifts.tex`), where it is invoked at $r = 1$ with varying distinguished equations $\xi_y = G([y])$ (including $c = 0$, characteristic $p$). All hypotheses match cleanly.

---

## 2. Detailed Section-by-Section Mathematical Audit

### Section 1: The Evaluated Jacobian on Two Models

#### Standing setup & Lemma `lem:c3-jac-schwarz` (Growth of a series)
- **Check 1 (Unconditional well-definedness of evaluation in $R = W(O)$):**
  - For any $\rho(y) \le |z| < 1$ with $z \neq 0$, each $[y_i] \in ([z]) \subset R$, so $(Y_1,\dots,Y_n)^k$ maps into $([z]^k)$.
  - $[z]$-adic completeness and separatedness of $W(O)$ hold via Witt coordinates: addition carries at Witt index $m$ scale by $|z|^{k p^{-m}} \to 0$ as $k \to \infty$, and $\bigcap_k [z]^k W(O) = 0$. Hence *every* $R$-algebra homomorphism $R[[Y]] \to R$ sending $Y_i \mapsto [y_i]$ gives the identical limit without needing any continuity assumption. Sound.
- **Check 2 ($c = 0$ case and divisibility factorization):**
  - For $0 < |c| < 1$, `lem:c3-disc-divide` directly yields $f([b]Y) = [a]g(Y) + G([b]Y)h(Y)$ for $|b| = r$, $|a| = s \in (0, 1]$ (all radii in $(0,1]$ realized via one-variable Gauss norms over the residue field).
  - For $c = 0$ ($G = p$, $U_{\xi_y} = O$), reducing mod $p$ and applying Gauss testing on closed discs of radius $\rho < 1$ (valid since $k_O$ is infinite / algebraically closed by the monic-root property) gives $|c_\nu| \rho^{|\nu|} \le |a|$ for every coefficient $c_\nu$ of $f([b]Y) \bmod p$; letting $\rho \uparrow 1$ forces $c_\nu \in a O$ for all $\nu$, lifting to $f([b]Y) = [a]g(Y) + p h(Y)$. Sound.
- **Check 3 (Untilt-change estimate on constants — phrasing clarification):**
  - The working draft (lines 57--58) writes "write the element modulo $\xi_0$ as a sharp of its norm and bound the correction in the other quotient." Strictly speaking, not every element of $R/(\xi_0)$ is equal to a single Teichm\"uller lift without a unit factor; rather, any $x \in R$ with $|x|_{\xi_0} = |u|$ ($u \in O$) satisfies $x = [u] v + \xi_0 q$ with $v, q \in R$ (integral multiple of a sharp of its norm). Since $|\xi_0|_{\xi_y} = |\xi_0 - \xi_y|_{\xi_y} = |[c](H([y]) - H(0))|_{\xi_y} \le |c|\rho(y)$, evaluating in $R/(\xi_y)$ yields $|x|_{\xi_y} \le \max(|u|, |c|\rho(y)) = \max(|x|_{\xi_0}, |c|\rho(y))$. Since $|c| < 1$ and $r \le 1$, $s|c|\rho(y) \le s\rho(y)/r$, proving $|f|_y \le \max(|f|_0, s\rho(y)/r)$. Clarified in prose. Sound.
- **Check 4 (Zero-constant representative, $lr \le s$, quadratic bound at $r=1$, and infimum):**
  - Subtracting $\alpha G$ where $f(0) = \alpha \xi_0$ in $R$ makes $f(0) = 0$ without altering $|f|_y$ (and $\alpha$ is unique since $\xi_0 \neq 0$ in the domain $R$).
  - From $[a]g(0) = -\xi_0 h(0)$, since $|[a]|_{\xi_0} = s > 0$ in the valuation domain $R/(\xi_0)$, $g(0) = \xi_0 k$ and (cancelling $\xi_0 \neq 0$ in $R$) $h(0) = -[a]k$. Replacing $(g, h)$ by $(g - k G([b]Y), h + [a]k)$ kills both constant terms and gives $[b]f_i \equiv [a]g_i \pmod{\xi_0}$, hence $lr \le s$.
  - At $r = 1$ ($b = 1$), applying the constant-change estimate to $g_i \in R$ **before** multiplying by $[a]$ is essential: it gives $|g_i|_{\xi_y} \le \max(l/s, |c|\rho(y))$, hence $|[a]g_i|_{\xi_y} \le \max(l, s|c|\rho(y)) \le \max(l, s\rho(y))$, yielding $|f|_y \le \max(l\rho(y), s\rho(y)^2)$ (applying it directly to $f_i$ would lose the factor $s$ in front of $|c|\rho(y)$).
  - Edge cases $s = 0$ (pass to $\varepsilon \downarrow 0$), $s > 1$ (use $s' = 1$ since $f$ is integral), and $n = 0$ (empty maximum $l = 0$, $\rho(y) = 0$) all verify cleanly. For the infimum, $l \le s(r)/r \le \max(l, sr) \to l$ as $r \downarrow 0$. Sound.

#### Lemma `lem:c3-jac-newton` (A lift with a prescribed equation)
- **Check 5 (Determinant norm stability and Banach contraction):**
  - For $a = 0$ the hypothesis $\rho(y) < a^2$ is vacuous; for $a > 0$, $|\xi_0|_{\xi_y} \le |c|\rho(y) < a^2 \le a$. Writing $\det E'(0) = [u_0]v + \xi_0 q$ with $|u_0| = a$ and $v \in R^\times$ (using that $R$ and $R/(\xi_0)$ have the same residue field $k_O$) preserves $|\det E'(0)|_{\xi_y} = a$.
  - Adjugate formula gives $\|L^{-1}\| \le 1/a$. On $B_d$ ($d = \rho(y)/a < a \le 1$), telescoping monomials of degree $m \ge 2$ gives $\|N(x)\| \le d^2 \le \rho(y)$ (strict if $\rho(y) > 0$, equality $0 = 0$ if $\rho(y) = 0$) and Lipschitz constant $\le d$, so $T(x) = L^{-1}([y] - N(x))$ contracts $B_d$ into itself with ratio $d/a < 1$. Completeness of $U = R/(\xi_y)$ yields a fixed point $x_* \in B_d$.
- **Check 6 (Sharp lifting, unit divisor, and uniqueness):**
  - Surjectivity of sharp $O \to U$ follows from the monic-root property (algebraically closed fraction field of $U$, checked in `12_window.tex:131--143`).
  - $u([z]) G'([z]) = G(E([z])) \equiv G([y]) = \xi_y \equiv 0 \pmod{\xi_y}$ (valid in the separated valuation ring $U$ since $\rho(z) < 1$ makes partial sums converge in $U$) and $u([z]) \in R^\times$ give $G'([z]) = w \xi_y$. Reducing to $W(k_O)$ maps both $G'([z])$ and $\xi_y$ to $p \neq 0$, forcing $\bar w = 1$ in $W(k_O)$ and hence $w \in R^\times$, so $(G'([z])) = (\xi_y)$.
  - Uniqueness of $[z] \bmod \xi_y$ for $\rho(z) \le d' < a$ follows from $\|x - x'\| \le (d'/a)\|x - x'\|$ without assuming uniqueness of sharp preimages in $O$. Sound.

#### Lemma `lem:c3-jac-section` (First derivatives and a relative section)
- **Check 7 (Coordinate count $d$ and unit factor $v$):**
  - Verified against `lem:c3-disc-refine` (`13_sections.tex:1049--1100`): $d = \dim R_z + \log_p[\kappa(z):\kappa(z)^p] = \dim \Lambda + \trdeg_{\Frac \Lambda} K + \log_p[\kappa:\kappa^p]$.
  - Modulo a boundary branch parameter $x'_l$ through the centre, $\Phi(F) = v F'$ reduces to $p(1-v) \equiv 0 \pmod{x'_l}$. Permuting the regular sequence $p, x'_l$ in the local ring of $S'$ makes $p$ regular mod $x'_l$, forcing $v \equiv 1 \pmod{x'_l}$, hence $v \in (S')^\times$ after shrinking. Sound.
- **Check 8 (Linear matrix $D_{il}$ and rescaled lower bound $a \ge r^d$):**
  - Log entries satisfy $J'(\Phi x_i)/j(x_i) = (J'(u_i)/j'(u_i))\prod_l (1 + Y'_l)^{a_{il}}$, producing integral zero-constant $E_i$ with linear coefficients $j'(D_{il})$ where $D_{il} = a_{il} + d'_l \partial_l(u_i)/u_i$ (noting $a_{il} = 0$ for non-log $l$); ordinary entries give $D_{il} = d'_l \partial_l(\Phi x_i)$. Uniqueness modulo $p^n$ identifies $J' \bmod (Y')^2$ with $j' \circ (\mathrm{id} + \sum_l d'_l \partial_l Y'_l)$, so $\Delta = \det D \in S'$ is independent of $j'$.
  - Rescaling lower parameters by $[b]$ ($|b| = r$) in `thm:c3-disc-chart` and `thm:c3-disc-section` gives $\sigma \colon S' \to R[[Y]]/(G_b)$. Separatedness of $R[[Y]]/(G_b, (Y)^k)$ for powers of $[\varpi]$ and compatibility across increasing degree hold because $G_b(0) = \xi_0 \neq 0$ in the domain $R$ and $[\varpi]$ is a non-zero-divisor modulo $\xi_0$. Cancelling $j(d_i)$ in the domain $R[[Y]]/(G_b)$ yields $E(\Theta) \equiv [b]Y \pmod{G_b}$, hence $E'(0)\Theta'(0) \equiv [b]I_d \pmod{\xi_0}$, hence $a \ge r^d$.
  - Substituting $\rho(y) < t$ yields $B_V(P, rt) \subseteq B_W(P, t)$. For any support ring $\cO_Q \subset K$ (local subalgebra with maximal ideal $\ker Q$), $Q(f_0) \neq 0$ (by `thm:c3-disc-chart`) makes $f_0 \in \cO_Q^\times$, so the normalized $f_0$-chart $A_1 \subseteq A_0[1/f_0] \subseteq \cO_Q$, and further chart denominators nonzero at the constant centre are units in $\cO_Q$, ensuring the evaluation realizes $Q$ itself. Sound.

#### Theorem `thm:c3-jac-ideal` (The Jacobian ideal) & Theorem `thm:c3-jac-ball` (The inverse radius)
- **Check 9 (Lift-independence linear algebra $\det \widetilde D = (\widetilde v/v)\det D$):**
  - Verified $F' = p - M' g'$ is a non-zero-divisor on $S'$ (from regularity of $p$ on $S'/M'$, regularity of $M'$ on $S'$, and $(p, M')$-adic separatedness).
  - Checked all matrix dimensions and signs in $K_U = \Frac(R/(j'(F')))$: with $z$ column vector ($z_i = j'(\partial(x_i))/j(d_i)$) and $dF, dF'$ row vectors ($(dF)_i = j(d_i \partial_i F)$, $(dF')_l = j'(d'_l \partial_l F')$), we verified $\widetilde D - D = z \, dF'$, $dF \, D = v \, dF'$, and $\widetilde v - v = dF \, z$ (using uniqueness of derivations $S \to U$ via dual numbers modulo $([w])$ where $p$ is nilpotent).
  - Since $v \in (S')^\times$ is invertible regardless of whether $D$ is singular, $\widetilde D = (I + v^{-1} z \, dF) D$, and the matrix determinant lemma gives $\det \widetilde D = (1 + v^{-1} dF \, z)\det D = (\widetilde v/v)\det D$ with $|\widetilde v/v| = 1$ even when $\det D = 0$.
  - Composition multiplicativity and chart-choice independence (using $I = (1), r = 1$ in `lem:c3-jac-section` for same-open comparison) are airtight. Sound.
- **Check 10 (Constancy radius $b^{m+1}$ — phrasing clarification):**
  - The working draft (lines 317--320) writes: "If $b = |h|_P$, all the lower generators of $I$ vary in the target untilt by at most $b^{m+1}$ on the open ball of this radius, by Lemma~\ref{lem:c3-mc-fine}."
  - Here "of this radius" refers to $r = b^{m+1}$ (not $r = b$): on the lower open ball of radius $b^{m+1}$, `lem:c3-mc-fine` bounds generator variations by $b^{m+1} < b^m$ and the equation shift by $b \cdot b^{m+1} = b^{m+2} < b^m$, keeping $|I|$ constant (since $|I|_P \ge b^m$) and yielding $|j'(\Delta)| \ge (b^{m+1})^d = b^{(m+1)d}$. Clarified explicitly as "the lower open ball of radius $b^{m+1}$" in the monograph prose.
  - Divisibility $f \mid h^k$ ($k = (m+1)d$) at every boundary centre $z$ via $R_z[f/h^k]$ and the normalized blowup of its maximal ideal handles both boundary and non-boundary height-one primes simultaneously; factoriality of regular $R_z$ makes $(f)$ a boundary monomial ideal; normality glues $J_{W/V}$ across overlaps; homogeneity (`lem:c3-germ-homogeneous`) and continuity (locally or via `lem:c3-compose-centers`) hold cleanly. Sound.
- **Check 11 (Inverse radius, `thm:c3-jac-ball`):**
  - Direct application of `lem:c3-jac-newton` using $G(E) = J'(v) G'$ ($J'(v)$ a unit) and $|\det E'(0)|_{\xi_0} = a$; support-ring verification matches Check~8; closed-ball bound $\rho(y) \le r$ uses `lem:c3-mc-fine` for $r < 1$ and holds trivially from $\rho(y) < a^2 \le 1 \le r$ for $r \ge 1$. Sound.

---

### Section 2: Contraction of the Supremum on Successive Windows

#### Lemma `lem:c3-zoom-power` (Equality of powers near a centre)
- **Check 12:**
  - Every step of the discrete-valuation contradiction on $R[h/a]_\fq$ works for *any* nonzero $h \in R$ (not requiring $h$ to be a monomial): positive dimension of $R_1$ is guaranteed because $R$ is at a boundary centre (so the nonzero boundary generator lies in $\fm_R \subseteq \fm_{R_1}$), even in the boundary case $h \in R^\times$.
  - $H^d = h L$ with $|L| = 1$ at a valuation dominating the Noetherian local ring $R$ forces $L = R$; invertibility $H \cdot (h^{-1} H^{d-1}) = R$ in local $R$ forces $H$ to be principal. This directly justifies the final assertion for any principal boundary-cosupported ideal. Sound.

#### Theorem `thm:c3-zoom` (Finite contraction on a tower)
- **Check 13 (Contraction recurrence and edge cases):**
  - If $U_L$ has empty boundary tube, $I$ is already the unit ideal everywhere on $U_L$. Otherwise, for any boundary point $P$ on $U_L$, $1 \ge |I|_P \ge |\pi|_P^M$ with $|\pi|_P \in (0, 1)$ forces $M \ge 0$ and $L \ge r_0 M + 1 \ge 1$.
  - `lem:c3-jac-schwarz` at $r = 1$ applied to local generators of $I$ gives $b_i(P) \le \max\{\gamma, \tau s_i\}$ (since $\tau = |T|_P < 1$ puts $\overline B_{U_i}(P, \tau) \subset B_{U_i}(P, 1)$).
  - On $U_{i+1}$, $J_i$ is generated at the centre of $P$ by a boundary monomial, so $|J_i|$—and hence $b_i$ (as $D_i \ge 1$)—is constant on $B_{U_{i+1}}(P, 1)$. Using tube representatives (`lem:c3-mc-representative`) and $Q \in \overline B_{U_i}(Q, |T|_Q)$ gives $|I|_Q \le b_i(Q) = b_i(P)$, whence $s_{i+1} \le b_i(P)$.
  - Starting from $s_0 \le 1$, induction yields $\gamma \le b_i(P) \le \max\{\gamma, \tau^{i+1}\}$ for $0 \le i < L$. At $i = L - 1$, $L \ge r_0 M + 1$ gives $\tau^L < \tau^{r_0 M} = |\pi|_P^M \le \gamma$, forcing $b_{L-1}(P) = \gamma$. `lem:c3-zoom-power` yields principality of $I$ at every boundary centre on $U_L$ (and off the boundary $I$ is the unit ideal). Sound.

---

### Section 3: One Tower for a Finite Family

#### Lemma `lem:c3-q-overlap` (Changing the window on a common open)
- **Check 14 (Invariance of the tube over $O$ and majorant equality):**
  - Because $|T|_P < 1$, open and closed $|T|_P$-balls preserve centres and agree on $O$ via a common strict chart.
  - Equivariance of $V_0$ implies strict frame moves preserve geometric centres (`lem:c3-germ-centres`; `14_gauss.tex:195--197`), so the tube over $O$ is automatically closed under strict frame moves and open radius-ball steps.
  - Extending $A_0|_O$ to $V_1$ by schematic closure keeps it homogeneous and cosupported in the closed boundary $\partial V_1$. `thm:c3-mc-majorant` gives $|A_1^*| = |A_0|^e$ on the tube over $O$; `lem:c3-mc-integral` identifies integral closures and hence normalized blowups over $O$; `lem:c3-zoom-power` transfers principality from $J_0$ to $J_1$ via $|J_1|^{D_0} = |J_0|^{D_1}$. Sound.

#### Lemma `lem:c3-q-relative` (Comparing the ideals of successive models)
- **Check 15 (Unit-ball constancy $\iff$ monomial bound, and model composition):**
  - Forward implication uses `lem:c3-germ-faithful` (confirmed local on any strict crossings chart, independent of cube level).
  - Reverse implication: factoring the Teichm\"uller scalar $[a]$ ($|a| = |A|_w$) directly out of the lifted boundary monomials $J(m_j) = [\alpha_j] u_j \prod(1 + Y_l)^{e_{jl}}$ inside $W(O)[[Y]]$ *before* changing untilts ensures that $J(f)/[a]$ is integral with constant nonzero residue in $k_O$ across the entire open unit ball (valid even if $|a| \ll |p|$!).
  - Global model ideal $t = P Q$ from the proof of `lem:c3-compose-centers` gives $t \cO_V = B A$ with $B = (P \cO_V)^{n+1}$ an invertible boundary ideal on $V$. Principality of $s$ on $V$ gives $t \vdash_w s$, and multiplying a bounding list for $A$ by a local monomial generator of $B$ gives $s \vdash_w t$. Ambient-model replacement preserves seeing by transitivity. Sound.

#### Lemma `lem:c3-q-start` (A common radius and simultaneous starting domains)
- **Check 16 (Radius exponent $r_0$, single lift $\widehat w$, and simultaneous starting windows):**
  - The $+1$ in $r_0 = 4(\dim \Lambda + \trdeg_{\Frac \Lambda} K + 1 + \log_p[\kappa:\kappa^p]) + 1$ matches $\trdeg_{\Frac \Lambda} K(T) = \trdeg_{\Frac \Lambda} K + 1$, giving $r_0 = 4\delta + 1$ everywhere on every model of $Y$ by Stacks Project Lemma~10.113.1 (Tag~02IJ) and additivity of $p$-degree under transcendence degree, matching `thm:c3-window-join`.
  - The single Gauss lift $\widehat w$ with $|T|_{\widehat w} = \exp(-1/r_0)$ satisfies $|T|_{\widehat w}^{r_0} = |\pi|_w$, lies on the torsor over every domain containing $w$'s centre (`lem:c3-q-torsor`), and lifts through every log blowup by properness.
  - Over each common open $O_l$, the two regular log subdivisions (`thm:c3-star-resolution`) of the torsors $C_Y$ and $(L_l)_Y$ are log blowups of the same log regular torsor domain $(O_l)_Y$. By `lem:c3-q-relative`, each global model ideal restricts on $(O_l)_Y$ to an invertible boundary factor times a boundary monomial centre, hence pulls up to a boundary monomial ideal on both strict normal crossings resolutions, giving mutual seeing at every lifted point over $O_l$. `thm:c3-germ-common` and `thm:c3-star-compose` then produce single log blowups $V_0, \dots, V_n$ of the torsors with the required common opens. Sound.

#### Lemma `lem:c3-q-step` (One step with comparison on the smaller sublevel)
- **Check 17 (Ratio exponents, mutual seeing of global model ideals, and central bound propagation):**
  - Verified the exponent pairing in `thm:c3-mc-wthree`: $|(a_0^\uparrow)^{d_b}| \le \exp(d_a d_b x) |(b_0^\uparrow)^{d_a}| \iff d_a^{-1} \log|a_0| - d_b^{-1} \log|b_0| \le x \iff \psi \le x$ on normalized sphere lifts ($|\pi| = e^{-1}$, matching `12_window.tex:1448`).
  - For $\psi(w) \le x' < x$, both open unit balls of $\widehat w$ in $W_0$ and $W_l$ remain over $O_l$, where $(V_l)_{A_l^*} = W_0$, $|A_l^*| = |A_0|^e$, and the invertible boundary factors $B_0, B_l$ of `lem:c3-q-relative` have constant norms. Thus the global model ideals $t_0, t_l$ have constant norms on each other's open unit balls, giving $t_0 \sim_{\widehat w} t_l$ by `lem:c3-q-relative`, feeding `thm:c3-germ-common`.
  - For central bound propagation: if $I^\uparrow$ has a monomial bound at $\widehat w$ in $V_0$, then $|I^\uparrow|$ is constant on $B_{V_0}(\widehat w, 1)$. For any $P \in B_{V_0}(\widehat w, 1)$, ultrametricity and $|T|_P < 1$ give $\overline B_{V_0}(P, |T|_P) \subseteq B_{V_0}(\widehat w, 1)$, making $|J_0|$ constant on $B_{V_0}(\widehat w, 1)$. `thm:c3-mc-wfour` makes $|A_0|$ constant there, `lem:c3-q-relative` gives mutual seeing before and after the final regular log modification, and `lem:c3-germ-test` pulls up the monomial bound for $I^\uparrow$. Sound.

#### Theorem `thm:c3-q-family` (Extension of a finite family) & Corollary `cor:c3-q-global` (Global stable principalization)
- **Check 18 (Empty-set reductions, contraction tower, and torus descent):**
  - Discarding empty $U_l$ and reducing $U_0 = \emptyset$ (which forces $\{w \in U_l : \psi(w) \le a\} = \emptyset$) to the no-members case ensures every remaining $U_i$ is nonempty so `thm:c3-germ-leaf` applies cleanly.
  - Choosing $\pi^M \subseteq I$ ($M \ge 0$), $L = r_0 M + 1$, and $x_j = a - (a-a')j/L$ feeds `thm:c3-zoom` to make $I^\uparrow$ principal everywhere on all final windows.
  - Including the initial central window $V_0^{(0)}$ as an extra member in the final application of `thm:c3-germ-common` couples the final central window simultaneously to the final member windows (on $\psi \le a'$) and to $V_0^{(0)}$ (where $s_0 \vdash_w I$).
  - Descent via `thm:c3-q-log`, `thm:c3-q-ends`, `thm:c3-q-equiv` (case~(2)), `thm:c3-germ-open`, and `thm:c3-q-model` yields stable models $t_i$ on $X$ with all principalities and sublevel comparisons. The endpoint clause of `thm:c3-q-ends` puts the descended extra common open in a log blowup of $C$ with log regular boundary; `lem:c3-germ-test` (verified to apply at arbitrary log regular centres in `14_gauss.tex`) contracts the monomial bound of $t_0$ to $C$ and hence to the good locus of $s_0$, proving $s_0 \vdash_w t_0$. Sound.
- **Check 19 (Interior version — phrasing clarification on central converse):**
  - The working draft (lines 978--980) writes: "For the central converse intersect $U_0$ with the interior where $s_0$ sees $I$."
  - Checked carefully: $U_0$ must **not** be shrunk before applying the pointwise theorem (otherwise $K_0 \subseteq U_0$ would fail); rather, *after* applying the pointwise theorem to $U_0 = \{s_0 \vdash^\circ a_0\} \cap \{s_0 \vdash^\circ b_0\}$ and $U_l$ at $b < c$ (with $a' < b < c < a$), the three witnessing open neighbourhoods for the interior conclusions are: (i)~$U_0$ and $U_l$ for $t_0 \vdash^\circ I, s_0$ and $t_l \vdash^\circ I$; (ii)~$U_l \cap \{\psi < b\}$ for $t_l \sim^\circ t_0$ on $K_l \cap \{\psi \le a'\}$; and (iii)~$U_0 \cap \{s_0 \vdash^\circ I\}$ for the central converse $s_0 \vdash^\circ t_0$. Clarified unambiguously in the monograph prose.
  - Also verified why the leafless case uses the interior good locus of $s_0$ (being centred in a Zariski open is a closed norm condition $|I_Z| = 1$ on the norm sphere, not automatically open). Sound.
- **Check 20 (Global stable principalization, `cor:c3-q-global`):**
  - Verified both the empty-sphere case (forces empty boundary, so $X_s = X$ and unit model suffices) and the nonempty-sphere case (`thm:c3-q-family` with $n = 0$, target $sJ$, followed by `thm:c3-germ-leaf`, discrete-valuation covering of all boundary points of $X_{s'}$, invertibility of nonzero factors of a principal product in a local domain, and universal property of blowup + normality). Verified that the $n = 0$ argument invokes only W1 and W4 (`thm:c3-mc-wone`, `thm:c3-mc-wfour`). Sound.

---

## 3. Summary Table of Findings

| Item | Location | Severity | Finding |
|------|----------|----------|---------|
| 1 | `lem:c3-jac-schwarz` | Editorial clarity | Clarified "write modulo $\xi_0$ as a sharp" to integral multiple $x = [u]v + \xi_0 q$; mathematics 100% sound. |
| 2 | `thm:c3-jac-ideal` | Editorial clarity | Clarified "open ball of this radius" to "lower open ball of radius $b^{m+1}$" (matching $(b^{m+1})^d = b^{(m+1)d}$); mathematics 100% sound. |
| 3 | `thm:c3-q-family` | Editorial clarity | Clarified that $U_0 \cap \{s_0 \vdash^\circ I\}$ is the witnessing open set for the interior central converse *after* applying the pointwise theorem to $U_0$; mathematics 100% sound. |
| — | All 13 statements | **PASS** | **0 mathematical errors, 0 reversed inclusions, 0 missing hypotheses, 0 gaps.** |
