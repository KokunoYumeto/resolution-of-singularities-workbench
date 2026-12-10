# Mathematical Sanity Check: Book V, Chapter 6 (`ch5_06_integer_windows.tex`)

- **Source audited:** `WB-0165/v0.3/tome/chapters/24_windows.tex` (lines 1--1088, 100% read line by line)
- **Monograph output:** `monograph_v04/books/book5_functorial_resolution/chapters/ch5_06_integer_windows.tex`
- **Mechanism:** `OV-I06` (Integer window ideals, labelled normalized blowups, smooth pullback of integer window towers, Schwarz-length principalization)
- **Overall verdict:** **PASS — mathematically sound.** Zero genuine mathematical errors, reversed inclusions, quantifier slips, or unproved gaps were found in `24_windows.tex`. Several terse transitions (11 subtle points catalogued below) were independently verified from first principles against the exact statements of the 10 Book~IV imports and 2 Book~V imports, and clarified gently in the monograph prose without altering any mathematical claim. One minor cross-volume convention note is flagged for Module~0B (`conv:C2`).

---

## 1. Cross-Volume Convention & Interface Audit

1. **Nonunit $g$ in $F = p - Mg$ (Module~0B `conv:C2` note):**
   - `00B_DEFINITIONS_CONVENTIONS.tex` (line 160) writes `F = p - Mg (with g \in S^\times)` in its summary of Convention~C2.
   - However, both Book~IV (`11_mixed.tex`, lines 18, 59, 114) and Book~V Chapter~6 (`24_windows.tex`, lines 24, 63, 87, 97, 242) allow **arbitrary** $g \in S$ (not necessarily a unit), because the special fibre $p = 0$ may vanish along additional components or with higher multiplicity than $M$.
   - **Verification:** Distinguishedness of $j(F) = p - j(M) j(g)$ still holds unconditionally: since $j(M) = [b_M] u_M$ with $|b_M| = r < 1$, the image of $[b_M]$ in the residue Witt ring $W(k_O)$ is $[0] = 0$, so $j(M) j(g) \mapsto 0$ in $W(k_O)$ for *any* $g \in S$, whence $j(F) \mapsto p$ in $W(k_O)$. Thus $j(F) = [c] + p u$ with $|c| < 1$ and $u \in W(O)^\times$, $|p|_U = |j(M) j(g)|_U \le r$, and characteristic-$p$ untilts ($c = 0$, $(\xi) = (p)$, $U = O$) are handled cleanly throughout.
   - **Action taken:** Documented explicitly in the chapter's `conventionsbox`; no error in `24_windows.tex` (optional minor polish in `00B` to drop `g \in S^\times` in `conv:C2`).

2. **Exact compatibility of all 10 Book~IV imports and 2 Book~V imports:**
   - Every referenced result (`lem:c3-mix-cutoff`, `lem:c3-disc-realize`, `lem:c3-disc-rees`, `lem:c3-disc-approx`, `thm:c3-disc-order`, `thm:c3-disc-chart`, `thm:c3-disc-snc`, `lem:c3-disc-refine`, `lem:c3-disc-map`, `lem:c3-jac-schwarz`, `lem:c3-chain-closure`, `lem:c3-chain-blowup`) was checked directly against its source statement in `11_mixed.tex`, `13_sections.tex`, `16_towers.tex`, and `20_chain.tex`. All hypotheses match.

---

## 2. Detailed Section-by-Section Mathematical Audit

### Section 1: Strict Charts, Tests, Tilt Graphs, Open Covers, and Ball Comparisons

#### Lemma `lem:c3-arith-tests` (The two sets of tests)
- **Check 1 (Correspondence `(C)` and first-component identification):**
  - Given $j \colon S \to W(O)$, $b = j_0$ satisfies $|P(\bar h) - [b(\bar h)]|_U \le |p|_U \le r$, and for log slots $j(x_i) = [c_i] u_i$ dividing $j(x_i) - [b(x_i)] = [c_i](u_i - [(u_i)_0])$ by $[c_i]$ gives the relative bound $r |b(x_i)|$.
  - Conversely, for any pair `(C)`, $|P(x_i) - [b(x_i)]| \le r |b(x_i)| < |b(x_i)|$ forces $|P(x_i)| = |b(x_i)|$, so $|P(M)| = r$ and $|p|_U \le r$. In $W(O)$, $p \in (\xi, [b(M)])$, and writing $\xi = [\xi_0] + p u$ gives $|\xi_0| = |p|_U \le r = |b(M)|$, so $\xi_0 \in b(M) O$; hence $U/([b(M)]) \cong O/b(M)O$ via first components. Sound.
- **Check 2 (Chart lifting of an arbitrary untilt evaluation $P \colon A \to W(O)/(\xi)$):**
  - Sharp surjectivity holds literally for every allowed test ring $O$: since every monic polynomial over $O$ has a root, $\Frac(O)$ and hence $\Frac(U)$ are algebraically closed, so every element of $U$ has compatible $p$-power roots in $U$, giving a preimage in $O = \varprojlim_{z \mapsto z^p} U$ (and for $\xi = pu$, $U = O$ with identity sharp map).
  - For $\xi = [c] + pu$ with $c \neq 0$, setting $H = (p, [c])$ gives $\xi \in H$, so the kernel $((\xi) + H^k)/H^k$ of $W(O)/H^k \to W(O)/((\xi) + H^k)$ satisfies $K_k^k = 0$ (nilpotent!). Formal \'etaleness of $S$ over $\ZZ[x]$ therefore applies legitimately at every step $k$, and $H$-adic closedness of $(\xi)$ (from $|p|_U = |[c]|_U = |c| \in (0,1)$) guarantees the limit $j \colon S \to W(O)$ reduces to $P \bmod \xi$. Reducing $j(F) = w \xi$ to $W(k_O)$ gives $p = \bar w \cdot p \bar u$, forcing $w \in W(O)^\times$, so $(j(F)) = (\xi)$. Sound.
- **Check 3 (Bounded seminorm realization & integral closure):**
  - Extending a bounded seminorm with $|p| \le |M| < 1$ from $R[T_1,\dots,T_k]$ to $\ZZ_p[T_1,\dots,T_k]$ by $p$-adic continuity in coefficients is well-defined and ultrametric (including at $|p| = 0$). Applying `lem:c3-disc-realize` over $\Lambda = \ZZ_p$ realizes it in $U_\xi$, and killing the relations works because $|\cdot|_\xi$ has trivial kernel. Nonvanishing of $M$ holds on $A$ (by $R$-flatness and $p = Mg$) and on $B$ (by flatness over $\FF_p[x]$), so `lem:c3-disc-rees` applies on both sides and on any affine model chart above $A$ (or smooth affine change of $B$, componentwise). Sound.

#### Lemma `lem:c3-arith-graph` (Comparison over a smooth map)
- **Check 4 (Regular parameters, unique label matching, and smoothness of $y$):**
  - At a boundary point, $V(\pi)$ is nowhere dense and nonempty, so $n \ge 1$, $r_0 \ge 2n + 1 \ge 3$, hence $M_k = t_k^{r_0} \in \fm^3 \subseteq \fm^2$. Replacing $p$ by $F_k = p - M_k g_k$ preserves regular parameter systems in $(S_k)_{z_k}$.
  - Normal crossings + \'etale pullback force a bijection between nonunit log coordinates at $z_k$ and labels passing through $z_k$, and $A_k/(M_k) = B_k/(M_k)$ transfers this to every boundary point of $\Spec B_k$.
  - For K\"ahler differentials at $z_k$, $d(M_k g_k) = g_k dM_k + M_k dg_k$ vanishes modulo $\fm_{z_k}$ because $M_k$ has a vanishing factor of exponent $\ge 3$, giving canonical isomorphisms $\Omega^1_{A_k/R} \otimes \kappa(z_k) \cong \Omega^1_{S_k/R} \otimes \kappa(z_k) \cong \Omega^1_{B_k/\FF_p} \otimes \kappa(z_k)$ with coordinate basis $dx_i^{(k)}$. Smoothness of $\Spec A_1 \to \Spec A_2$ implies linear independence of $d(f^\#(x_j^{(2)}))$, hence of $dy_j$ in $\Omega^1_{B_1/\FF_p} \otimes \kappa(z_1)$, proving smoothness of $y \colon \Spec B_1 \to \AAff^{a_2}_{\FF_p}$ at $z_1$.
  - On the fibre product $Z_0$, removing the closed complement of the boundary section over $V(M_1)$ makes $u$ an isomorphism over $V(M_1)$; $O$ is $b_1(M_1)$-adically complete, so Hensel lifting through the section is unique, and multiplication of the unit bound ($\le r$) with the source log relative bound ($\le r |b_1(x_{\sigma(j)}^{(1)})|$) yields the target relative bound of `(C)`. Sound.

#### Lemma `lem:c3-arith-cover` (Open strict charts)
- **Check 5:** $\kappa(z)$ is finitely generated over the perfect field $\FF_p$, hence separably generated. Since $p \in \fm_z^2$, $\Omega^1_{C/R[x]} \otimes_C \kappa(z) = 0$. Inverting the Jacobian determinant of $m$ equations in $m$ extra variables gives standard \'etale $S$ over $R[x]$ with $\dim S_{\fq_z} = 1 + a - \trdeg_{\FF_p} \kappa(z) = h + 1$, so $(S/(F))_{\fq_z} \twoheadrightarrow \cO_{X,z}$ is a surjection of $h$-dimensional regular local domains, hence an isomorphism; Noetherianity yields an affine open isomorphism with both $A$ and $B$ domains after two principal localizations. Sound.

#### Lemma `lem:c3-arith-balls` (Images of mixed balls — key ball-comparison inequalities!)
- **Check 6 (Equivalence with first-component congruences for $r \le c < 1$):**
  - **Subtlety verified (nearness without extra hypothesis):** Unlike Book~IV (`lem:c3-mix-cutoff`), where $S$ is complete and uniform nearness must be assumed, here $S$ is **finitely generated over $R$** and $j, j'$ agree identically on $R = \ZZ_{(p)}$ (since $\ZZ \setminus (p) \subset W(O)^\times$). Equal residue maps on finitely many $R$-algebra generators plus $|p|_{j'(F)} \le r < 1$ give a uniform bound $\delta < 1$ on $|j'(s) - j(s)|_{j'(F)}$ for *all* $s \in S$, placing all differences inside a nilpotent ideal of $U_{j'(F)}/([h])$. Formal \'etaleness of $S/p$ over $\FF_p[x]$ then forces agreement on all of $S$ modulo $[h]$.
  - **Subtlety verified (availability of $h \in O$ with $|h| = c$):** For any real $c \in (0, 1]$, the Gauss seminorm on $\FF_p[T]$ with $|T| = c$ is bounded, real, multiplicative, and ultrametric, so test-ring condition~(2) realizes it in $O$, yielding $h \in O$ with $|h| = c$.
  - **Subtlety verified (dividing by $[b_i]$ before passing to first components):** On a nonunit matched log slot $x_j^{(2)} \mapsto u_j x_{\sigma(j)}^{(1)}$, the exact equality $P_2(x_j^{(2)}) = P_1(u_j) P_1(x_{\sigma(j)}^{(1)})$ in $U$ gives $|[j_{2,0}(x_j^{(2)})] - [j_{1,0}(\tilde u_j) j_{1,0}(x_{\sigma(j)}^{(1)})]|_U \le r |b_1|$. Dividing by $[b_1]$ FIRST yields $|[\alpha] - [\beta]|_U \le r$, which via $|p|_U \le r$ implies $|\alpha - \beta|_O \le r$ and hence $|j_{2,0}(x_j^{(2)}) - j_{1,0}(\tilde u_j) j_{1,0}(x_{\sigma(j)}^{(1)})|_O \le r |b_1| \le c |b_1|$. (Without dividing by $[b_1]$ first, the $p$-tail would only give $O(r)$, not $O(r|b_1|)$.) Both forward projection and reverse lifting (via formal smoothness of $A_2 \to A_1$ modulo $[h]^k$ and $[h]$-adic completeness of $U'$) are completely rigorous.
  - **Equivalence relation:** For $r \le c < 1$, the first-component criterion preserves $|j(x_i)_0|$ (hence $q = |t|$ and $r = |M|$) and is manifestly reflexive, symmetric, and ultrametrically transitive; the open $q$-relation is the directed union over $r \le c < q$, hence also an equivalence relation. Sound.

#### Lemma `lem:c3-arith-centres` (All the centres on a tilted ball)
- **Check 7 (Determinant at $t = 0$ in characteristic $p$):**
  - For $y_i = x_i + t d_i U_i$, $\partial y_i / \partial x_j|_{t=0} = \delta_{ij} + (d_i U_i)(\partial t / \partial x_j)$. By the matrix determinant lemma, $\det = 1 + \sum_i d_i U_i (\partial t / \partial x_i)$. Even if $p \mid \gamma_i$, the polynomial identity $x_i (\partial t / \partial x_i) = \gamma_i t$ holds in $\FF_p[x]$ (both sides vanish mod $p$), so $\det|_{t=0} = 1 + \sum_{i \text{ log}} \gamma_i t U_i|_{t=0} = 1$ unconditionally.
- **Check 8 (Closed-ball extension via Tate algebra and open diagonal):**
  - Uniqueness of the lift $B \to O\langle U \rangle$ specialized at any $u \in O^a$ follows cleanly from openness of the diagonal of the separated \'etale map $\Spec B \to \AAff^a_{\FF_p}$ together with locality of $\Spec O$.
  - Extending $|H| \le |H|_{b_1}$ from $\max_i |U_i| < 1$ to $\max_i |U_i| \le 1$ works because $|O| \supseteq (0, 1]$ allows scaling by any radius $\rho < 1$, and $k_O$ is infinite (algebraically closed), so the reduced polynomial of the normalized max-modulus terms is nonvanishing at some point of $k_O^a$. Reversing $b_1, b_2$ is valid since $|b_2(t)| = |b_1(t)|$. Sound.

---

### Section 2: Norm-Power Transfer, Admissible Constants, Arbitrary-Chart Linkage, and Window Ideals

#### Lemma `lem:c3-arith-power` (Transfer of powers of ideal norms)
- **Check 9:** Passing to the $(p, M)$-adic completion $\widehat{S}$ preserves Noetherianity and $p$-torsion-freeness; $(p, M) = (F, M)$ gives $\widehat{S}/(F) = \widehat{A}_M$, $\widehat{S}/(p) = \widehat{B}_M$; relative Frobenius for the \'etale map $\FF_p[x] \to B$ gives a finite free $p$-box decomposition that commutes with $M$-adic ($= M^p$-adic) completion. Both directions of `lem:c3-disc-approx` apply cleanly; the elementary symmetric function / Newton polygon identity $\max_j |\rho_j| = \max_{i \ge 1} |a_i|^{1/i}$ holds over every algebraically closed valued field $\Frac(U)$. Sound.

#### Theorem `thm:c3-arith-constants` (Admissible constants exist)
- **Check 10 (Segre relative very ampleness and blowup realization of $K_b = f_* L$):**
  - Every stage $Y_i$ is reduced with irreducible dense open $\Spec B \setminus V(M)$, hence integral.
  - Sign check: for $\Bl_I(Y) = \Proj \bigoplus_{k \ge 0} I^k$, the relatively very ample tautological sheaf $\cO(1)$ IS the ideal sheaf $I \cO_{\Bl_I(Y)} \subseteq \cO_{\Bl_I(Y)}$. Thus $L_i \subseteq \cO_{Y_i}$ being relatively very ample over $\Spec B$ makes $C_i L_i^{h-1}$ globally generated for $h \gg 1$ (Serre, Tag~01Q3), giving $Y_{i+1} \hookrightarrow Y_i \times_{\Spec B} \PP^d_B$ with $\cO_{\PP^d}(1)|_{Y_{i+1}} = (C_i L_i^{h-1})\cO_{Y_{i+1}}$, and Segre gives $L_{i+1} = (C_i \cO_{Y_{i+1}})(L_i \cO_{Y_{i+1}})^h$ relatively very ample with strictly positive common weights $A_i \ge 1$ across the finite open cover.
  - Enlarging the closed-immersion sections of $K_b = f_* L \subseteq B$ to a generating set of $K_b$ preserves the closed-immersion property because the rational projection back to the original coordinates is everywhere defined on the image (making the enlarged map an immersion) and $Y_m \to \Spec B$ is proper. Thus $Y_m = \Bl_{K_b}(\Spec B) = \NBl_{K_b}(\Spec B)$ (by regularity of $Y_m$) with $e = 1$. Empty boundary ($D = D' = 1, m = s' = 0$) is handled cleanly. Sound.

#### Lemma `lem:c3-arith-link` & Theorem `thm:c3-arith-window` (Well-definedness, gluing, and ball stability of $K$)
- **Check 11 (Well-definedness across arbitrary strict charts and gluing across open covers):**
  - Descent of $v_\alpha^* J_{b,2}$ along the finite \'etale cover $\{Z_\alpha, \Spec B_1[1/M_1]\}$ of $\Spec B_1$ satisfies the cocycle condition on $Z_\alpha \times_{\Spec B_1} Z_\beta$ via the tilt norm test (`lem:c3-arith-tests`) and smooth pullback of integral closure (`lem:c3-chain-closure`). Faithful flatness preserves integral closure of the descended ideal $J_{b,1}$.
  - Gluing $K_C$ across overlaps $U_\alpha \cap U_\beta$ uses the mixed norm test on every affine open of the overlap, where `lem:c3-arith-tests` explicitly proved seminorm realization on affine opens above $U_\alpha$. Global integral closure is Zariski-local. Arbitrary strict charts are checked by projecting to a witnessing open chart via `lem:c3-arith-graph` and `lem:c3-arith-link`. Ball stability follows from `lem:c3-arith-balls` (first-component test) + `lem:c3-arith-centres`. Sound.

---

### Section 3: Boundary Order Isomorphism, Coloured Regularity, and Smooth Base Change

#### Lemma `lem:c3-arith-order` (Comparing the two boundaries)
- **Check 12 (Dimension bound $2a + 1 \le r_0$):**
  - On a nonempty affine boundary $V(M) = \Spec A/(M)$ of finite type over $\FF_p$, any closed point $z_0$ has finite residue field over $\FF_p$, so $\dim S_{z_0} = a + 1$ and $\dim A_{z_0} = a \le n$, giving $2a + 1 \le 2n + 1 \le r_0$.
- **Check 13 (Extension from $O_{\mathrm{big}}$ to every allowed test ring $O$):**
  - Membership of the approximating elements in $\overline{(K^e)^d}$ and $\overline{(K_b^{D'})^d}$ is algebraic and independent of $O$.
  - Connecting lifts within distance $\le r < r^{1/r_0}$ via coordinate expansion $x_i \mapsto j(x_i) + j(d_i) [y_i]$ converges in $W(O)$ because $W(O)$ is $[z]$-adically complete and separated for every $0 < |z| < 1$ (verified from first principles via Teichm\"uller/Witt components: $c_n(w^{(m)} - w^{(m')}) \in z^k O \implies a_n^{(m)} - a_n^{(m')} \in z^{k p^{-n}} O$).
  - Comparing any pair `(C)` over $O$ with a pair over $O_{\mathrm{big}}$ sharing the same mixed centre $w$ via the $O$-independent reverse-approximation strict tests forces the same tilted centre $\phi(w)$ by `lem:c3-disc-rees`.
- **Check 14 (Uncompleted base $R = \ZZ_{(p)}$ vs $\ZZ_p$ in `thm:c3-disc-snc`):**
  - `lem:c3-disc-refine` refines only the finite-type $\FF_p$-chart $H_s$ of $Y_m$; `lem:c3-disc-map` requires only excellence and normality of $A$; `thm:c3-disc-snc` uses $\ZZ_p$ solely on completed local rings (which automatically have continuous $\ZZ_p$-algebra structures since $p$ lies in their ideals of definition), and separability of the finite injection of completed domains is automatic in characteristic zero (from $R$-flatness and generic density). Also $M' \in \fm^{r_0} \subseteq \fm^3$ on $Y_m$ keeps $p$ and $F'_o = p - M' u \Phi(g)$ congruent modulo $\fm^2$. Sound.

#### Theorem `thm:c3-arith-regular` (Coloured regularity)
- **Check 15:** Properness and finiteness of normalization follow from excellence of finite-type $R$-schemes; flatness over the DVR $R$ follows from $p$ being a non-zero-divisor on the dense complement of the boundary. Window colours on witnessing opens coincide with $\phi^{-1}(B_{m,l})$, transporting closedness, truncation at $s'$, boundary coverage, and distinct regular parameters via the order isomorphism $\phi$. Principality of $J \cO_{W,w}$ follows cleanly from $J^D \cO_{W,w} = (h)$ via the centred discrete-valuation contradiction (from `lem:c3-disc-map` + `lem:c3-arith-tests`) and invertibility $I_0 \cdot (h^{-1} I_0^{D-1}) = \cO_{W,w}$. The dimension bound $\dim \cO_{W,w} \le a \le n$ follows from the dimension formula over the universally catenary DVR $R$. Sound.

#### Theorem `thm:c3-arith-change` (Smooth change and window properties)
- **Check 16 (Single-chart pinning of the exponent $e$):**
  - Crucially, the proof works on an open strict chart $U' = \Spec A_1 \subseteq f^{-1}(U)$ lying over a **single** witnessing open chart $U = \Spec A_2 \subseteq X$. Hence all local tilt graphs $Z_\alpha \to \Spec B_2$ map to the same $K_{b,2}$ with the **same** fixed chart exponent $e$, so descent of $v_\alpha^* \overline{K_{b,2}}$ along $\{Z_\alpha, \Spec B_1[1/M_1]\}$ produces $K_{b,1}$ with $|K_{b,1}| = N_1^e$ without any exponent-matching conflict!
  - Smooth base change of normalized blowups (`lem:c3-chain-blowup`) plus separatedness over the dense open identifies $Y_m^{(1)} \cong \NBl_{K_{b,1}}(\Spec B_1)$ and $W \times_X X' \cong \NBl_{f^* K}(X')$. Window colours pull back exactly by `lem:c3-arith-link` and `thm:c3-arith-regular`. Sound.

---

### Section 4: Supremum Ideals, Smooth Tower Pullback, and Schwarz Principalization

#### Lemma `lem:c3-arith-sup` (The closed supremum)
- **Check 17 (Truncation bound $|\lambda| < r_0 (M+1) e$):**
  - Using $q = r^{1/r_0}$ and $x^\alpha = M = t^{r_0}$, for $|\lambda| \ge r_0(M+1)e$ we have $|b(t^{|\lambda|} c_\lambda)| \le q^{r_0(M+1)e} = r^{(M+1)e} = |b((x^\alpha)^{(M+1)e})|$. Thus truncating at $|\lambda| < r_0(M+1)e$ and adjoining $(x^\alpha)^{(M+1)e}$ computes the exact closed $q$-ball supremum $b_I(P)^e$ on $B$, and `lem:c3-arith-power` transfers a further positive power back to $A$.
  - Smooth pullback of supremum ideals requires NO support hypothesis on $I$, because `lem:c3-arith-balls` gives exact surjectivity of closed $|t|$-balls under maps of window data. Edge case of empty boundary ($I = \cO_X, d = 1, J = \cO_X$) also holds. Sound.

#### Theorem `thm:c3-arith-tower` (Change of the whole tower)
- **Check 18 (Dimension bound $n'$ upstairs):**
  - Maps of window data need not preserve the upper dimension bound $n$, so the upstairs tower preserves the upstairs starting bound $n'$ (with $r_0 \ge 2n' + 1$ already guaranteed by $X'$ being window data with the same $r_0$). Induction on $j$ ($0 \le j \le L$, including $L = 0$) is completely clean and requires no lower norm bound on $I$. Sound.

#### Theorem `thm:c3-arith-length` (Length and principalization)
- **Check 19 (Contraction $s_{j+1} \le b_j \le \max(\eta, q s_j)$ and $L > r_0 M$):**
  - **First inequality $s_{j+1} \le b_j$:** On $X_{j+1}$, $J_j \cO_{X_{j+1}}$ is a boundary monomial times a unit, hence constant on the open logarithmic unit ball at level $j+1$ (which preserves all log norms and the residue map). For any $P'_{j+1}$ in that ball projecting to $P'_j$ on $\Spec A_j$, $|I|_{P'_{j+1}}^{d_j} = |I|_{P'_j}^{d_j} \le |J_j|_{P'_j} = |J_j|_{P'_{j+1}} = |J_j|_{P_{j+1}} = |J_j|_{P_j} = b_j^{d_j}$. Valid without smoothness of $X_{j+1} \to X_j$.
  - **Second inequality $b_j \le \max(\eta, q s_j)$:** Coordinate expansion at $j_{*,j}$ sends $F_j$ to $p - [c] H(Y)$ with $|c| = r = q^{r_0} < 1$, matching `lem:c3-jac-schwarz` verbatim. Sharp tuples with $\rho(y) < 1$ land in the open unit ball (where $|f|_y \le s_j$), and sharp tuples with $\rho(y) \le q < 1$ surject onto the closed $q$-ball by sharp surjectivity and \'etale uniqueness. `lem:c3-jac-schwarz` at $r = 1$ gives $|f|_y \le \max(\eta, q s_j)$ on $\rho(y) \le q$.
  - **Strict bound $L > r_0 M$:** Induction from $s_0 \le 1$ gives $b_j \le \max(\eta, q^{j+1})$ for $0 \le j < L$. Requiring $L > r_0 M$ (strictly!) simultaneously guarantees $L \ge 1$ (even when $M = 0$, so $b_{L-1}$ and $J_{L-1}$ exist!) and $q^L < q^{r_0 M} \le \eta$, forcing $b_{L-1} = \eta$ and hence local principality of $I \cO_{X_L}$ via the centred-valuation argument of `thm:c3-arith-regular`. Sound.

---

## 3. Automated Integrity Verification Summary

Verified by Python script on `ch5_06_integer_windows.tex`:
- **7-bit ASCII purity:** 0 non-ASCII characters (all 27 occurrences of UTF-8 `é`/`É` replaced by `\'e`/`\'E`).
- **Label preservation:** All 15 `\label{...}` keys from `24_windows.tex` preserved verbatim.
- **Cross-references:** Both Book-V-internal refs (`lem:c3-chain-blowup`, `lem:c3-chain-closure`) preserved as `\ref{...}`; all 10 Book-IV refs converted to `\extref{<lbl>}{Book~IV}`; Module~0B conventions referenced via `\extref{conv:...}{...}`.
- **Statement count:** 6 Theorems + 9 Lemmas + 5 Definitions = 20 environments (matching all 6 Theorems and 9 Lemmas of source, plus 5 formal Definitions).
- **Zero local macro hacks / zero chapter-local `thebibliography` / zero raw working-run scaffolding in prose.**
