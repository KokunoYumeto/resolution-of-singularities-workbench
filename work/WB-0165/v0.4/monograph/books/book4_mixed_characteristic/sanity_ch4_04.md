# Independent Mathematical Sanity Check: Book IV, Chapter 4 (`ch4_04_polydisc_sections.tex`)

- **Source chapter:** `work/WB-0165/v0.3/tome/chapters/13_sections.tex` (1,463 lines; mechanism `MC-POLYDISC-SECTIONS` / `WB-0165.013` plus window-input join for `MC-WINDOW-DICTIONARY` / `WB-0165.012`; aligned with Part~2c `res-mixed-characteristic-2026-12-08`, \S6, Theorem~B and Lemmas~6.12, 6.15, and overview \S6.3.2 (T1)--(T4))
- **Output chapter:** `books/book4_mixed_characteristic/chapters/ch4_04_polydisc_sections.tex`
- **Overall verdict:** **MATHEMATICALLY SOUND.** Every theorem, lemma, corollary, nonarchimedean estimate, contraction mapping, formal-\'etaleness lifting step, valuation-theoretic completion descent, Teichm\"uller approximation, and snc transfer proof holds rigorously under the stated hypotheses. Twelve terse or implicit transitions in the working draft were audited and verified to be genuine consequences of the stated hypotheses; each was made explicit in the monograph prose without changing any theorem statement or adding unproved assumptions. Zero genuine mathematical errors or broken proofs were found.

---

## 1. Automated Verification Metrics

- **Encoding:** Pure 7-bit ASCII (`0` characters with code point `> 127`).
- **Label preservation:** `18 / 18` source `\label{...}` keys preserved verbatim (`8` structural chapter/section/subsection labels added).
- **Reference preservation:** `32 / 32` source `\ref{...}` keys preserved verbatim, with cross-volume references wrapped via `\extref`:
  - `\extref{thm:c3-pff}{Book~I}`
  - `\extref{cor:c3-all-ground-stabilization}{Book~II}`
  - `\extref{thm:c3-translation-of-stabilization}{Book~II}`
  - Module~0B convention anchors `\extref{conv:V1}{V1 (Module~0B)}` and `\extref{conv:C2}{C2 (Module~0B)}`.
- **Statement inventory:** `9` theorems, `8` lemmas, `1` corollary (exact 1:1 match with source).
- **Hygiene:** Zero local macro hacks (`\expandafter`, `\begingroup`, `\protected\def`), zero chapter-local `thebibliography`, zero working-run scaffolding (`RES_HUMAN`, `TOME_III`, `GPT-6`, `CP09`), zero raw unescaped underscores outside math.
- **Standalone LaTeX compile check (`pdflatex` against `monograph_style.sty`, 2 passes):** `23` pages, `0` errors, `0` undefined control sequences, `0` overfull hboxes, `0` underfull hboxes; the only undefined-ref warnings in the single-chapter compile are the expected internal Book~IV Chapter~2--3 references (`thm:c3-mc-*`, `lem:c3-mc-*`, `thm:c3-atlas-frame`, `lem:c3-atlas-commute`, `thm:c3-mix-*`).

---

## 2. Statement-by-Statement Independent Verification Log

### Section 1: Polydisc Sections, Log Jacobian Bound, and Normalized Charts

1. **Lemma `lem:c3-disc-divide` (Divisibility tested on the open polydisc):**
   - Verified $[t]$-adic completeness and separation of $W = W(O)$ and $A = W[[Y_1,\ldots,Y_n]]$: writing $w = \sum_{m \ge 0} [c_m] p^m$ in its unique $p$-adic **Teichm\"uller expansion** ($c_m = w_m^{p^{-m}} \in O$, distinct from raw Witt coordinates $w_m$), $[t]^k w = \sum_{m \ge 0} [t^k c_m] p^m$, so divisibility by $[t]^k$ holds iff $t^k \mid c_m$ for every $m \ge 0$. Continuity of finite Witt operations on Teichm\"uller digits and closedness of $t^k O$ in $O$ preserve the simultaneous divisibility bounds in the limit.
   - Verified evaluation at $Y_i = [y_i]$ ($|y_i| < 1$) and distinguishedness of $G([y]) = p - [\varpi]H([y]) = [-\varpi h_0] + p(1 - [\varpi]H_1)$: its $p$-coefficient lies in $1 + [\varpi]W \subseteq W^\times$, and the boundary case $h_0 = 0$ cleanly yields the characteristic-$p$ untilt $U_y = O$ with $|p|_{U_y} = 0 \le r$.
   - Verified $[\varpi]$-adic closedness of $(G)$ in $A$, injectivity of multiplication by $[\varpi]$ on $B = A/(G)$, and $[\varpi]$-adic completeness and separation of $B$ (and of every truncation $B/(Y)^m$), using shift-injectivity of multiplication by $p$ on $A/[\varpi]A$.
   - Verified the divisibility equivalence $\|a\| \le |d| \iff a \in [d]B$ across all three regimes: $r \le |d| < 1$ (residue polynomial reduction at radius $c = |s| < 1$ over infinite $k_O$, plus $p = [\varpi]H \in [d]B$ since $|\varpi| = r \le |d|$; edge case $n = 0$ also holds), $0 < |d| < r$ (repeated division by $[\varpi]$), and $|d| = 1$.
   - Verified definiteness, completeness, simultaneous attainment of strict lower bounds for finitely many nonzero elements (product of nonzero residue polynomials over the field $k_O$), multiplicativity of $\|\cdot\|$, and the unit criterion ($|a(0)| = |d|,\ \|a\| \le |d| \Rightarrow a \in [d]B^\times$).

2. **Open polydisc parametrization (lines 93--140 of source):**
   - Verified existence and uniqueness of the formal expansion $J\colon S \to W[[Z_1,\ldots,Z_n]]$ via formal \'etaleness of $S/p^a$ over $(\ZZ/p^a)[x_1,\ldots,x_n]$ modulo $(Z)^m$ and passage to $\varprojlim_m$ and $\varprojlim_a$.
   - Verified both directions of the parametrization of the open polydisc about $j$: every evaluation $\mathrm{ev}_{[y]} \circ J_\rho$ ($|y_i| < 1$) shifts log factors by units $1 + [\rho_i y_i] \in W^\times$ and keeps all differences $\le \max_i |y_i| < 1$; conversely, sharp preimages $y_i \in O$ of $(j_1(x_i) - j(x_i))/(j(d_i)[\rho_i]) \in U_1$ yield equality $\mathrm{ev}_{[y]} \circ J_\rho = j_1$ in $U_1$ modulo every positive valuation precision $\epsilon \in (0,1)$, whence $G([y]) \in (j_1(F))W$.
   - Verified why $(G([y])) = (j_1(F))$: both reduce modulo $[\fm_O]W$ to $p$ in the domain $W(k_O)$, forcing the quotient $G([y])/j_1(F) \in W$ to have residue $1 \in k_O^\times$ and hence to lie in $W^\times$.

3. **Theorem `thm:c3-disc-section` (The section with prescribed centre):**
   - Verified $|j(f_0)|_{U_0} = b$ (since $\Phi(f_0)$ generates $\Phi(\mathcal T)$ modulo $F'$), $|k(a_1)(0)| = b^m$ (since $u$ is a unit modulo $F'$), well-definedness of $q_N(v) = k(a)/k(a_1) \in B$ via Lemma `lem:c3-disc-divide`, and the Cauchy/independence bound $\|q_N(v) - \widetilde q_{N'}(v)\| \le r^{\min(N, N')}$ using Condition~(2) and constancy of $|k(a_1)| = b^m$ throughout the polydisc.
   - Verified ring homomorphism axioms (sum, product, $1$, $\Phi(e)$, $F'$) and specialization at $Y = 0$ equal to $j' \bmod j'(F')$.
   - Verified the log-coordinate bound $\|\sigma(x'_l) - j'(x'_l)\| \le |j'(x'_l)|$: every log index $l \in L'$ has $\alpha'_l > 0$ (Convention~C2) and $\|\sigma(x'_l)\| \ge |\sigma(x'_l)(0)| = |j'(x'_l)| > 0$, so $\prod_{l \in L'} \|\sigma(x'_l)\|^{\alpha'_l} = r = \prod_{l \in L'} |j'(x'_l)|^{\alpha'_l}$ forces $\|\sigma(x'_l)\| = |j'(x'_l)|$, and the ultrametric inequality gives the bound.

4. **Corollary `cor:c3-disc-det` (The lower bound for the log Jacobian):**
   - Verified existence of $E_i \in (Z')W[[Z']]$ on both log and non-log indices, construction of $\Theta_l \in (Y)A$ with $\Theta_l(0) = 0$ (subtracting a $W$-multiple of $G$ using $(G(0)) = (j'(F'))$), and congruence $\sigma \equiv J'(\Theta) \pmod{(Y)^2}$ in $B/(Y)^2$ via reduction modulo $[\varpi]^a$ (where $p^a = 0$ and $(Y)^2 = 0$) and $[\varpi]$-adic separation of $B/(Y)^2$.
   - Verified the linear-form membership lemma: $L(Y) = Q(Y)G(Y) + R(Y) \in (G, (Y)^2)A$ gives $Q(0)G(0) = 0$ in the domain $W$, forcing $Q(0) = 0$ (as $G(0) \neq 0$) and hence all linear coefficients of $L$ lie in $G(0)W$.
   - Verified $DP = \operatorname{diag}([\rho_i])$ in $M_n(W/(G(0)))$, determinant bound $R^{|I|} \le |j'(\Delta)|_{j'(F')}$, strict inequality $r = R^{r_0} \le R^{2|I|+1} < R^{2|I|} \le |j'(\Delta)|_{j'(F')}^2$ for $\alpha = r_0\gamma$ and $2|I|+1 \le r_0$, and both edge cases ($R = 0$ with $I \neq \varnothing$, and $I = \varnothing$).

5. **Theorem `thm:c3-disc-chart` (Constancy and the centre):**
   - Verified $A_1 \subset A_0[1/f_0]$ by normality of $A_0$, ensuring evaluations extend to $A_1$ even when they have a nontrivial kernel on $A_0$ (because $|f_0| = b > 0$), and reversing the argument when a normalized generator chart contains the centre.
   - Verified $k(f_0) = [d] u_0$ ($|d| = b$, $u_0 \in B^\times$), extension $k_1\colon A_1 \to B$ via monic integral equations and Lemma `lem:c3-disc-divide`, constancy of residues on $A_1$ (hence constancy of the centre $\fq \subset A_1$), extension to $(A_1)_\fq \to B$ and to the boundary completion $S'/(F') \to B$ of any normal affine open $\Spec C \subseteq \Spec A_1$ containing $\fq$, and full uniqueness of $\sigma\colon S' \to B$ (clearing denominators in $A_1 \setminus \fq$ on $C \subseteq (A_1)_\fq$ and using $\sigma'(M') \in [\varpi]B$ with $[\varpi]$-adic separation).
   - Verified non-circularity of both algebraic inputs of Theorem `thm:c3-disc-section` on a principal open $A_1[1/h]$ (including the uniform monic equation in $A_0$ valid even where $f_0 = 0$) and existence of Witt lifts via sharp surjectivity.

---

### Section 2: Equation-Switching Uniqueness and Passing to Completions

6. **Lemma `lem:c3-disc-support` (The determinant at the boundary):**
   - Verified construction of $\Delta \in S'$ from the universal expansion $J'_{\mathrm{univ}}\colon S' \to S'[[U]]$ and commutation of specialization $j'$ with $J'_{\mathrm{univ}}$ (using $j(d_i) \neq 0$ in $W$).
   - Verified equality and strict bound $|j'(\Delta)|^2 > r$ in both untilts $W/(j'(F'_s))$ and $W/(j'(F'_o))$: since $|j'(\Delta)|_{j'(F'_s)} \ge r^{k/r_0} > \sqrt{r} > r \ge |p|$ in both untilts (including $k = 0$), both norms equal the norm of the $0$-th Teichm\"uller digit of $j'(\Delta)$.
   - Verified the monomial-factorization conclusion at a regular snc local ring $R_{\mathrm{loc}}$ of $S'/(F'_s)$ over $M' = 0$: any prime containing $\Delta$ and avoiding $M'$ gives a positive-dimensional local domain $Q$, dominated by a DVR via Stacks Project Tag `00PH`, whose lifted Witt lift contradicts $|j'(\Delta)|^2 > r$; thus $(M')^N \in (\Delta)$, and successive cancellation of the prime elements (regular parameters) dividing $M'$ writes $\Delta \bmod F'_s$ locally as a unit times a log monomial.

7. **Approximation condition on side~$s$ (lines 438--462 of source):**
   - Verified on a principal open $A_1[1/h]$ of a normalized $f_0$-chart: $\pi^e \in (T) \Rightarrow \pi^e \in f_0 A_1 \Rightarrow u = f_0^m h^l \mid \pi^{em}$ in $A_1[1/h]$, giving $N = 0$, $D = em$, and all three congruences modulo $F'_s$.

8. **Lemma `lem:c3-disc-correct` (Correcting the image of a log lift):**
   - Verified for an arbitrary complete untilt valuation ring $U$ of $O$ (not required to kill $j'(F')$): $d = |\det L|_U \le 1$, Lipschitz estimate $\|H(t) - H(t')\| \le b\|t - t'\|$ and $\|H(t)\| \le b^2$ on $B(0, b)$ ($0 \le b < 1$), $\|L^{-1}\| \le d^{-1}$ via adjugate, preservation and $b/d$-contraction of $T(t) = L^{-1}(c - H(t))$ on $B(0, r/d)$ (including degenerate $r = 0$), and uniqueness on the open ball $\|t\| < d$.
   - Verified that $\eta'(v) = J'(v)(t^*)$ extends $\eta$ (by formal \'etaleness modulo every positive valuation precision $\epsilon \in (0,1)$, where $|p|_U < 1$ makes $p$ nilpotent) and is unique among extensions uniformly close to $j'$ with normalized increments of norm $< d$.

9. **Theorem `thm:c3-disc-unique` (Two extensions on the other side):**
   - Verified direct uniqueness on side~$s$ in any single untilt $U_*$ (cancelling the common nonzero image of $\Phi(a_1)$ and letting $K \to \infty$).
   - Verified lifting $\eta_1, \eta_2\colon S' \to U$ to Witt lifts $j_1, j_2\colon S' \to W$, switching to $U_* = W/(j_1(F'_s))$, invariance of $d = |j_2(\Delta)| > \sqrt{r}$ between $U$ and $U_*$, ordinary and relative $r$-bounds between $j_1\Phi$ and $j_2\Phi$ in $U_*$ (using a common nonzero Teichm\"uller factor $[b_i]$ on log coordinates), identification of the Lemma `lem:c3-disc-correct` extension at $j_2$ in $U_*$ with $j_1$ via side-$s$ uniqueness, transfer of both the ordinary $r/d$-bound and the relative log $r/d$-bound back from $U_*$ to $U$ (using $r \le r/d < d$ and a common Teichm\"uller factor on $x'_l$ justified by $|j_1(x'_l)|_{U_*} = |j_2(x'_l)|_{U_*}$), and final identification $\eta_1 = \eta_2$ via the uniqueness clause of Lemma `lem:c3-disc-correct` at $j_2$ in $U$ with $c = 0$.

10. **Theorem `thm:c3-disc-embeddings` (Uniqueness of centred field embeddings):**
    - Verified that $D$ is Noetherian local with completion $A'$, so $D \to A'$ is faithfully flat (keeping log coordinates nonzero) and $\fm_D A' = \fm_{A'}$.
    - Verified agreement on $\Phi(S)$ via $M$-adic approximation from $R$, application of Theorem `thm:c3-disc-unique`, localization to $D$, and $\fm_D$-adic approximation from $D$ to $A'$ with error $\le c^a \to 0$ ($c < 1$ by centredness, $c = 0$ if $\fm_D = 0$).

11. **Theorem `thm:c3-disc-completion` (Recovering the complete local ring) and char-$p$ separability criterion:**
    - Verified complete Nakayama generation of $A'$ over $A$ (finiteness of closed fibre $A'/\fm A'$ over $A/\fm$, $\fm$-adic completeness of $A$, and Krull intersection in $A'$).
    - Verified $\dim R/(a) = \dim R - 1$ for nonzero nonunits in Noetherian local domains, whence $\dim A = \dim A'$ and injectivity of $A \to A'$ by Going Up, Lying Over, and Incomparability.
    - Verified that integrality plus $(\fm')^k \subseteq \fm A'$ forces *every* extension of the fixed embedding $\Frac(A) \hookrightarrow \Omega$ to $\Frac(A')$ to be centred on $A'$, so separability plus uniqueness forces $[\Frac(A') : \Frac(A)] = 1$ and normality of $A$ gives $A' = A$.
    - Verified the post-theorem char-$p$ separability criterion: spanning of $\Omega^1_{L/\FF_p}$ by $dK$ gives $\Omega^1_{L/K} = 0$, killing any putative $p$-basis of $L$ over $K L^p$ via partial derivations, forcing $L = K L^p = K L^{p^a}$ for all $a \ge 1$, hence separability of finite $L/K$.

---

### Section 3: Boundary Order Comparison and Homeomorphism (T4)

12. **Lemma `lem:c3-disc-approx` (Approximation in both directions):**
    - Verified the forward iterated Teichm\"uller recursion $H_i = [a_i] + p B_i$, $H_{i+1} = [a_i] + [M]\iota(g) B_i$ in $W((S/p)^{\mathrm{perf}})$: $\iota(M) = [M]$ gives $H_i - H_{i+1} = \iota(F) B_i$, so all $H_i$ have the same norm $b$ in $U_z$; the Teichm\"uller-digit supremum $v_*$ satisfies $v_*(B_i) \le v_*(H_i)$ and $v_*(H_i) \le \max(b, r^i)$; at $i = m - 1$ (valid for all $m \ge 1$, including $m = 1$), $|p W(\widetilde z)(B_{m-1})|_{U_z} \le \max(rb, r^m)$ forces $\max(|\widetilde z(a_{m-1})|, r^m) = \max(b, r^m)$; choosing $s \ge 0$ with $a_{m-1}^{p^s}$ lifting to $c \in S$ concludes.
    - Verified the reverse characteristic polynomial $P \in S[T]$ of $L = (\sum_{J < q} c_J Z^J)^q$ on $S[Z_1,\ldots,Z_n]/(Z_i^q - x_i)$ ($q = p^s$, $s + 1 \ge m$, valid for all $m \ge 1$ and even $n = 0$): splitting over $U$, exact root set $\{L(\theta) : \theta_i^q = \eta(x_i)\}$ via local-factor nilpotent filtrations, bijection between root tuples and exact tilt representatives via sharp preimages $\beta_i \in O$ and perfection $\beta_i = z(x_i)^{1/q}$, and $p$-power error amplification $|u - v| \le r^a \Rightarrow |u^p - v^p| \le \max(r^{a+1}, r^{pa}) = r^{a+1}$ ($a \ge 1$), yielding $|L(\theta) - [z(c)]|_U \le r^{s+1} \le r^m$.

13. **Lemma `lem:c3-disc-rees` (Strict inequalities on the normalized blowup):**
    - Verified exact chart description $R_f = \{h/f^d : d \ge 0,\, h \in \cl{J^d}\}$ (using normality of $A$ so $R_f \subseteq A[1/f]$), characterization of $\fp_w$ by $|h|_w < b^d$, and both directions of the specialization criterion (via contrapositive on a generator $f \in J$ maximal at $w_2$).
    - Verified the integral-closure criterion via height-one boundary divisorial valuations, normality on charts giving $h \in J^d \cO_Y$, properness of $Y = \NBl_J(\Spec A) \to \Spec A$ (from excellence of $A$), and the direct valuative-criterion proof via properness of $(J^d/h)$ in $A[J^d/h]$.

14. **Theorem `thm:c3-disc-order` (Transfer of boundary centres — (T4)):**
    - Verified that $r_0 \ge 2|I| + 1$ puts the closed correspondence radius $r$ strictly below all open polydisc radii ($r < r^{1/r_0}$ for $I \neq \varnothing$ as $r_0 \ge 3$, and $r < 1$ outside $I$), and verified transitivity of the correspondence on the tilt side via $|[z_1(f)] - [z_2(f)]|_U \le r$ and $|p|_U \le r$.
    - Verified forward translation of mixed strict tests to single tilt strict tests and reverse translation of tilt strict tests to conjunctions of $D$ mixed strict tests via elementary symmetric coefficients of the split polynomial $P$ (checking the ultrametric contradiction when a root has norm $b^d$ while all $|a_i| < b^{di}$).
    - Verified surjectivity via Tag `00PH` and bounded-seminorm lifting, uniqueness and order-isomorphism property, Noetherian closed-set homeomorphism deduction, and gluing on a compatible atlas.

---

### Section 4: SNC Transfer (T1)--(T3)

15. **Lemma `lem:c3-disc-realize` (Testing complete rings):**
    - Verified lifting $\Lambda \to \kappa \to D/I$ to $\Lambda \to D$ killing $t_1,\ldots,t_e$ (since $p \in I$ makes $p^n = 0$ and $I/I^n$ nilpotent in $D/I^n$), realization on the finitely generated $\Lambda$-subalgebra $D_0$ via the frame lifting theorem on a regular polynomial ring over $\Lambda$ (rank-zero frame, unit boundary, tube point since $|p| < 1$ and $|t_i| = 0 < 1$), extension to $D_1 = (D_0 \cap D^\times)^{-1} D_0$ (which surjects onto $D/I$ since $I$ lies in the Jacobson radical of $I$-adically complete $D$), and $I$-adic Cauchy completion to $D \to U$ realizing the exact seminorm on $D$.
    - Verified injectivity on a complete local domain (dominating DVR from Tag `00PH` is positive on all nonzero elements) and continuity extension for an uncompleted local domain.

16. **Lemma `lem:c3-disc-refine` (Two equations on a single chart):**
    - Verified factorial decomposition of $f_s$ and old log coordinates in $R_s$, toric chart construction yielding $S'$, $D_s = S'/(F'_s) = \widehat{H_s}_{(M')}$, and $F'_s = p - M' g'_s$.
    - Verified exact coordinate-count preservation $n' = \dim R_s + \operatorname{prk} \kappa(R_s) = \dim R_{\mathrm{old}} + \operatorname{prk} \kappa(R_{\mathrm{old}}) = n$: dimension formula over universally catenary base $B_s$, $\operatorname{prk} L = \trdeg_\kappa L + \operatorname{prk}\kappa$, nonzerodivisor property of $M$ on $S/p$ (since $S/p$ is the completion of the Noetherian domain on the tilt side, hence flat over it), Kunz's criterion (Tag `0EC0`) for regularity of $Q = (S/p)_{\fq_{\mathrm{old}}}$, and length computation $p^n = p^d [k_0 : k_0^p]$ on $F_*(Q/\fm_Q^{[p]})$.
    - Verified lifting $\Phi\colon S \to S'$, $\Phi(M) = u M'$ ($u \in (S')^\times$), $\Phi(F_s) = v F'_s$ with $v \equiv 1 \pmod y$ via permuting the regular sequence $(p, y)$ in $S'_{\fp_z}$ (using $p$-basis partial derivations to show $y$ is a regular parameter modulo $p$), compatible inversion of any finite list outside $\fp_z$ preserving $p$-torsion-freeness (flatness of completion of Noetherian $S'_{\widetilde h}$), $p$-basis, and truncations.
    - Verified $F'_o = p$ (tilt) or $p - M' u \Phi(g_o)$ (mixed), $\Phi(F_o) = F'_o$, common boundary $D_o/(M') = D_s/(M') = H_s/(M')$, and regularity of both $(D_s)_z$ and $(D_o)_z$ with $y_1,\ldots,y_k$ part of a regular system of parameters (unitriangular cotangent transition matrix from $(p, y, w)$ to $(F'_i, y, w)$ even when $M'$ has degree~$1$).

17. **Lemma `lem:c3-disc-map` (The map into the other chart):**
    - Verified $\max_{f \in T_o} |\psi(f)| = |m|$ for every rank-one valuation of $\Frac B$ centred on $B = (D_o)_z$ via Lemma `lem:c3-disc-realize` (using $p = M' g'_o \in (M')$ in $D_o$), lifting to $j'\colon S' \to W$, reading in both untilts, and matching $|j'(m)|_{U_s} = |j'(m)|_{U_o} = |m|$.
    - Verified $\psi(f)/m \in B$ via normality of $B$ and Tag `00PH` on $B[x^{-1}]$, existence of $f_o \in T_o$ with $\psi(f_o)/m \in B^\times$, extension to $H_o \to B$ **without requiring injectivity of $\psi$** (since $H_o \subset A_o[1/f_o]$ and $\psi(f_o) \neq 0$ in $B$), and descent to $H_o \to D_o$ via finite presentation (excellence) and compatible inversion.
    - Verified finite type of $H_o/(\pi_o) \to D_o/(M')$, regularity of $(D_o)_\fq$ at every boundary prime $\fq \supseteq (M')$, injectivity of $\Spec D_o/(M') \to \Spec H_o/(\pi_o)$, identification $z \mapsto R_o$, and the local boundary order isomorphism $\Spec (D_o)_z/(M') \xrightarrow{\sim} \Spec R_o/(\pi_o)$.

18. **Theorem `thm:c3-disc-snc` (Transfer of strict crossings and their norms — (T1) and (T2)):**
    - Verified every hypothesis of Theorem `thm:c3-disc-completion` for $A = \widehat{R_o} \to \widehat{B} = A'$: singleton finite-type closed fibre $B/\fm_{R_o} B$ (hence Artin local with finite residue extension), $\dim A/(\pi_o) = \dim A'/(\pi_o)$ from the local boundary order isomorphism, normality of $\widehat{R_o}$ (excellence) and regularity of $\widehat{B}$, injective centred embedding $\Frac(A) \hookrightarrow \Frac(U)$ from Lemma `lem:c3-disc-realize`, and uniqueness of centred extensions from Theorem `thm:c3-disc-embeddings`.
    - Verified separability of $\Frac(A')/\Frac(A)$: when $o$ is mixed, faithfulness of the $\Lambda$-action ensures $p \neq 0$ in $A_o \hookrightarrow A \hookrightarrow A'$ (characteristic~$0$); when $o$ is tilt, persistence of the $p$-basis $x'_1,\ldots,x'_n$ to $\Frac(A')$, exact identity $\det(L)\prod_j d'_j = \Delta \prod_i \Phi(d_i)$ in $D_o = S'/p$, nonvanishing $\det(L) \neq 0$ in $B$, characteristic-$p$ differentiation invariance modulo $\psi(\pi_o)^{ph} D_o$, and Krull intersection in $B$ giving a nonsingular Jacobian from $A_o$.
    - Verified descent of regularity, radicality of $(q_l)A'$ (excellence of $R_o/(q_l)$), distinctness of contractions $(y_l) \cap R_o$, faithful flatness giving $q_l = u_l y_l$ ($u_l \in B^\times$) already in $B$, descent of cotangent independence and multiplicities (proving (T1)), residue equality, and $\fm_{R_o} B = \fm_B$.
    - Verified (T2) at all boundary generizations: lifting $P_s$ to $j'\colon S' \to W$, applying Lemma `lem:c3-disc-correct` in $U_o$ to obtain $\widetilde\eta_o\colon S' \to U_o$ within $r/d < 1$, agreement with $P_o$ on $H_o \subset A_o[1/f_o]$, preservation of the boundary centre $\fq \subseteq z$ (so $\widetilde\eta_o$ extends to $B = (D_o)_z$ with $|\widetilde\eta_o(u_l)| = 1$), and exact norm equality $|P_o(q_l)|_{U_o} = |P_s(y_l)|_{U_s}$ (including unit coordinates at generizations).

19. **Theorem `thm:c3-disc-unit` (The open unit ball — (T3)):**
    - Verified well-definedness of $\rho_c\colon U \to O/I_c$ for $|p|_U \le c < 1$ with $\ker(\rho_c) = \{|x|_U \le c\}$, and multiplicativity, transitivity, and cancellation of the common-leading-term relation across arbitrary untilts (via $b_2/b_1 \equiv 1 \pmod{\fm_O}$).
    - Verified equivalence of the intrinsic open log unit-ball test on $R_i$, $B_i = (D_i)_z$, and $S'$ (using residue isomorphism and $\fm_{R_i} B_i = \fm_{B_i}$), invariance under the $r^{(m)}/d^{(m)}$-correction between $j'_m$ and $\widetilde\eta_{o,m}$ after enlarging $c < 1$, and equality of value sets of any further matched pair of ideals on a coherent atlas.

---

### Section 5: Unconditional Window Proposition Assembly

20. **Theorem `thm:c3-window-join` (Windows over a base and torus windows):**
    - Verified every single interface match against Chapters~2 and~3 (`thm:c3-mc-window`, `thm:c3-mc-dict`, `thm:c3-mc-majorant`, `lem:c3-mc-controlled`, `thm:c3-mc-transfer`, `lem:c3-mc-count`, `lem:c3-mc-fixed`, `lem:c3-mc-representative`, `thm:c3-mc-wone`, `thm:c3-atlas-frame`, `lem:c3-atlas-commute`, `thm:c3-mix-steps`, `thm:c3-mix-fibre`, `thm:c3-mix-expansion`), Books~I--II (`thm:c3-pff`, `cor:c3-all-ground-stabilization`, `thm:c3-translation-of-stabilization`), and Chapter~4 (`thm:c3-disc-order`, `thm:c3-disc-snc`, `thm:c3-disc-unit`). All hypotheses align with zero gaps: $2(2\delta) + 1 = 4\delta + 1 \le r_0$ feeds `lem:c3-mc-count` into (T1)--(T4) for both matched pairs and their product.

---

## 3. Summary of Terse / Implicit Steps Made Explicit (No Statement Changes)

| # | Location in Source (`13_sections.tex`) | Subtlety / Implicit Step Identified | Clarification Applied in `ch4_04_polydisc_sections.tex` |
|---|---|---|---|
| 1 | `lem:c3-disc-divide`, lines 32--34 & 42--43 | "Teichm\"uller digits" could be misread as raw Witt coordinates $w_m$ (which scale by $t^{p^m k}$); boundary case $h_0 = 0$ gives char-$p$ untilt $U_y = O$. | Defined Teichm\"uller expansion $w = \sum_{m \ge 0} [c_m]p^m$ explicitly in the Conventions box and proof; explicitly noted $h_0 = 0 \Rightarrow U_y = O$ with $|p|_{U_y} = 0 \le r$. |
| 2 | `lem:c3-disc-divide`, line 71 | "$f \in ([d], p)$ and $a \in [d]B$" relies on $p = [\varpi]H$ in $B$ and $|\varpi| = r \le |d| \Rightarrow [\varpi] \in [d]W$. | Spelled out this 1-line deduction explicitly. |
| 3 | Polydisc parametrization, line 140 | "Both distinguished equations then generate the same ideal" omits why the quotient $G([y])/j_1(F) \in W$ is a unit. | Added 2-line reduction modulo $[\fm_O]W$ into the domain $W(k_O)$, showing residue~$1 \in k_O^\times$. |
| 4 | `thm:c3-disc-section`, lines 200--205 & `cor:c3-disc-det`, lines 208--246 | Equality of every log factor requires $\alpha'_l > 0$ for all $l \in L'$; `cor:c3-disc-det` implicitly carries the hypotheses of `thm:c3-disc-section` and uses $G(0) \neq 0$ in the domain $W$. | Stated $\alpha'_l > 0$, ultrametric step, inherited hypotheses of `thm:c3-disc-section`, and nonvanishing of $G(0)$ in $W$ explicitly. |
| 5 | `lem:c3-disc-support`, lines 103, 385 & `thm:c3-disc-snc`, line 1298 | Module~0B Convention~C2 writes $b_i \in O^{\circ\circ} \setminus \{0\}$ for log lifts, whereas on boundary generizations unit log coordinates have $|b_i| = 1$ (while still $0 < |j'(M')| < 1$). | Recorded the exact unit-log-coordinate convention explicitly in the chapter Conventions box. |
| 6 | `lem:c3-disc-correct`, lines 466--495 | $U$ is an arbitrary complete untilt (not required to kill $j'(F')$); $d \le 1$ and degenerate $r = 0$ also work. | Made both points explicit in the opening of the proof. |
| 7 | `thm:c3-disc-unique`, lines 564--565 | Transferring relative log bounds $r/d$ back from $U_*$ to $U$ needs a common Teichm\"uller factor for $j_1(x'_l)$ and $j_2(x'_l)$ in $W$. | Noted explicitly that $|(j_1(x'_l) - j_2(x'_l))/j_2(x'_l)|_{U_*} \le r/d < 1$ forces $|j_1(x'_l)|_{U_*} = |j_2(x'_l)|_{U_*}$, supplying the common Teichm\"uller factor. |
| 8 | `thm:c3-disc-embeddings`, lines 576--577 | Faithful flatness $D \to A'$ and $\fm_D A' = \fm_{A'}$ require $D$ itself to be Noetherian (implicit in "its Noetherian local completion"). | Phrased "$D$ be the Noetherian local ring of $S'/(F'_o)$" cleanly. |
| 9 | `thm:c3-disc-order`, lines 870--876 | Transitivity of correspondence between two tilt representatives $z_1, z_2$ of one mixed point $\eta$ uses $[z_1(f)] - [z_2(f)] \equiv [z_1(f) - z_2(f)] \pmod{pW}$ and $|p|_U \le r$. | Added this 1-line verification explicitly. |
| 10 | `lem:c3-disc-refine`, lines 1067 & 1108--1112 | Nonzerodivisor property of $M$ on $S/p$ uses flatness of tilt completion $S/p = \widehat{A^\flat}_{(\pi^\flat)}$ over the domain $A^\flat$; regularity of $S'_{\fp_z}/(F'_i)$ holds even when $\deg M' = 1$. | Stated both reasons explicitly (flatness over tilt domain; unitriangular cotangent transition matrix from $(p, y, w)$ to $(F'_i, y, w)$). |
| 11 | `lem:c3-disc-map`, lines 1139--1140 | Applying `lem:c3-disc-realize` to $D_o$ with $I = (M')$ requires $p \in (M')$ in $D_o$. | Noted explicitly that $F'_o = p - M' g'_o = 0$ gives $p = M' g'_o \in (M')$ in $D_o$. |
| 12 | `thm:c3-disc-snc`, lines 1234 & 1296--1298 | Automatic separability when $o$ is mixed uses faithfulness of the $\Lambda$-action ($p \neq 0$ in $A \hookrightarrow A'$); in (T2), $u_l \in B^\times$ has norm~$1$ at generizations because the centre $\fq$ satisfies $\fq \subseteq z$. | Made both justifications explicit in 1 sentence each. |

*(None of these twelve items indicates a mathematical defect or Lean discrepancy; all are valid consequences of the stated hypotheses.)*

---

## 4. External Literature Referenced (for Unified Book IV Bibliography)

No chapter-local `thebibliography` block existed in `13_sections.tex` and none was introduced in `ch4_04_polydisc_sections.tex`. For completeness in the unified Book~IV / Master bibliography, the chapter cites in prose:

- **The Stacks Project Authors**, *The Stacks Project*, \url{https://stacks.math.columbia.edu/}, Tags~`00PH` (dominating DVR for positive-dimensional Noetherian local rings) and `0EC0` (Kunz's regularity criterion via flat Frobenius).
- **S. Bosch**, *Lectures on Formal and Rigid Geometry*, Lecture Notes in Mathematics~2105, Springer (2014), \S2.2, Propositions~3--5 (maximum modulus and polynomial reduction on Tate polydiscs; classical parallel for Lemma~\ref{lem:c3-disc-divide}).
- **Anonymous**, *Resolution of singularities over $F$-finite fields* (Part~2b, revised 7~December 2026), Corollary~2.8 and Corollary~9.2 (pp.~56--57).
- **Anonymous**, *Local log principalization in mixed characteristic* (Part~2c, `res-mixed-characteristic-2026-12-08.pdf`), \S6, Theorem~B and Lemmas~6.12, 6.15.
