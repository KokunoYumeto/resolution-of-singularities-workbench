# Independent Mathematical Sanity Check: Book V, Chapter 4 (`OV-I03`)

- **Source chapter:** `work/WB-0165/v0.3/tome/chapters/22_canonical.tex` (1,257 lines)
- **Monograph output:** `books/book5_functorial_resolution/chapters/ch5_04_canonical_local_centre.tex`
- **Cross-checked against:** `20_chain.tex` (Book V Ch.~2), `21_jets.tex` (Book V Ch.~3), `10_divisors.tex` (Veronese Ordinary-Blowup Lemma), and `23_colours.tex` (Book V Ch.~5 consumer interface).
- **Overall verdict:** **SOUND (0 blocking mathematical errors or logical gaps found).** All 16 statements (11 lemmas, 5 theorems) and their proofs check out line by line, including matrix orientations, exponent inequalities, flat base-change compatibilities, torus-homogeneity descent, and conductor/Veronese conversion to a single ordinary blowup. Four minor expository/hypotheses-precision points are logged below for completeness and editorial clarity (all resolved cleanly in the monograph prose without changing any theorem strength).

---

## 1. Architectural & Logical-Dependency Check

- **Forward references from Section 1 into Section 2:** Section 1 (`sec:ch5-04-three-stages`) forward-references `lem:c3-canonical-image`, `lem:c3-canonical-compose`, `thm:c3-canonical-first`, and `lem:c3-canonical-charts`, all of which live in Section 2 (`sec:ch5-04-ordinary-centre`). Verified that Section 2 makes **zero** references back to Section 1 (it depends only on `lem:c3-chain-*` from Chapter 2 and `lem:c3-ordinary-veronese`). The logical dependency graph is strictly acyclic.
- **Cross-volume reference:** `lem:c3-ordinary-veronese` lives outside Book V (in `10_divisors.tex`). Wrapped as `\extref{lem:c3-ordinary-veronese}{the Veronese Ordinary-Blowup Lemma}` so standalone Book V compiles with zero undefined references while hyperlinking live in `MON0GRAPH_MASTER`. Checked that its proof (`10_divisors.tex` lines 541--580) relies only on excellence, normality, and a finite affine cover---all of which hold for the localized normal scheme $N = \operatorname{Bl}^{\nu}_{\mathfrak{a}} W \times_W \operatorname{Spec} \mathcal{O}_{W,w}$ in Theorem~\ref{thm:c3-canonical-first}.
- **Book-V-internal references:** All 7 references into Chapter 2 (`lem:c3-chain-ordinary`, `lem:c3-chain-blowup`, `lem:c3-chain-equal`, `lem:c3-chain-criterion`, `lem:c3-chain-regular`, `lem:c3-chain-normal`, `lem:c3-chain-closure`) were checked directly against `20_chain.tex` and match hypotheses exactly.

---

## 2. Pillar-by-Pillar Verification

### Pillar 1: Three-Stage Tube Preparation (`lem:c3-tower-old` through `thm:c3-jet-third`)

1. **`lem:c3-tower-old` (Representing the old tower):**
   - *Non-normal base subtlety:* $R$ is reduced, NOT assumed normal, so $R \hookrightarrow \Gamma(H, \mathcal{O}_H)$ can be proper. Embedding $H = \operatorname{Bl}_B W \hookrightarrow \mathbb{P}^{r-1}_R$ and applying Serre vanishing to $\mathcal{I}_H(j)$ gives $R[X_1,\dots,X_r]_j \twoheadrightarrow \Gamma(H, L^j)$ for $j \gg 0$. Under the injection $L^j \hookrightarrow \mathcal{O}_H$, degree-$j$ polynomials map onto $B^j \subseteq R \hookrightarrow \Gamma(H, \mathcal{O}_H)$. Consequently $\Gamma(H, L^j U) \subseteq \Gamma(H, L^j) = B^j \subseteq R$, so $C_j := \ker(R \to \Gamma(H, \mathcal{O}_H/L^j U)) = R \cap \Gamma(H, L^j U) = \Gamma(H, L^j U)$ in both degrees $d-1, d$, giving $C_d = B C_{d-1}$ and $C_d \mathcal{O}_H = L^d U$. **Verified airtight.**
   - *Local generating-product argument on non-normal blowups:* $\operatorname{Bl}_{C_d} W$ is reduced, not necessarily normal, so its local rings need not be domains. Verified algebraically: in *any* local ring $(A, \mathfrak{m})$, if $IJ = (x)$ with $x$ a non-zero-divisor and $I=(a_i)$, $J=(b_j)$, writing $a_i b_j = r_{ij} x$ and $x = \sum c_{ij} a_i b_j = (\sum c_{ij} r_{ij}) x$ lets us cancel the non-zero-divisor $x$ to get $\sum c_{ij} r_{ij} = 1$, forcing some $r_{i_0 j_0} \in A^\times$; thus $a_{i_0} b_{j_0}$ is a non-zero-divisor generating $(x)$, hence both $a_{i_0}$ and $b_{j_0}$ are non-zero-divisors and cancel out to give $I=(a_{i_0})$, $J=(b_{j_0})$. **Verified airtight.**
   - *Smooth-pair invariance:* Because the tower is defined by a smooth-functorial rule on all varieties, any two smooth maps $b_1, b_2: Y \rightrightarrows W$ pull $X(W)$ back to the same canonical tower on $Y$; flat base change for global sections over proper $H \to W$ then equates $b_1^* C_d = b_2^* C_d$. **Verified.**

2. **`lem:c3-tower-pair` (Regular denominators and bi-Rees torsor):**
   - *Regular generators & ratios:* With all components of $W$ containing $w$, prime avoidance gives a regular $z \in \mathfrak{a}P \subseteq P$ whose positive powers are pairwise distinct on every component (cannot be a root of unity since $z \in P$ vanishes at $w$ and is nonzero at each generic point). On $R[\mathfrak{b}/(cc')]$ where $c = a_\lambda p_\mu$ and $c' = a_{\lambda'} p_{\mu'} p_{\nu'}$, changing one factor shows both $a_{\lambda'}/a_\lambda$ and its inverse $a_\lambda/a_{\lambda'}$ (and likewise $p_{\mu'}/p_\mu$ and $p_\mu/p_{\mu'}$) lie in $R[\mathfrak{b}/(cc')]$, so $c'/c = (\text{unit})\cdot p_{\nu'}$ genuinely generates $P$ on $R_i$, and $t = u/v = (c'/c)(cu)/(c'v)$ generates $P\mathcal{O}_{\mathcal{T}}$. **Verified exact.**
   - *Bidegree-$(0,0)$ normalization:* Clearing a homogeneous fraction $(a u^r v^s)/((cu)^r(c'v)^s)$ to $j = \max(r,s)$ multiplies the numerator by $c^{j-r}(c')^{j-s} \in \mathfrak{c}^{j-r}(\mathfrak{c}P)^{j-s}$, yielding total exponent $(r+s)+(j-r)+(j-s) = 2j$ on $\mathfrak{c}$ and $s+(j-s) = j$ on $P$, landing in $\overline{\mathfrak{c}^{2j}P^j} = \overline{\mathfrak{b}^j}$. **Verified exact.**

3. **`lem:c3-tower-jets` & `thm:c3-tower-setup` (Pure charts, jet basis, and frame-groupoid quotient):**
   - *Cotangent homology under \'etale base change:* Checked via the exact diagram with rows $0 \to (I/I^2)\otimes_A B \to I'/(I')^2 \to B^{\oplus r} \to 0$ (using flatness of the lifted \'etale chart over $P/I^2$) and $0 \to \Omega_{P/k[t]}\otimes_P B \to \Omega_{P'/k[t]}\otimes_{P'} B \to \bigoplus B\,dy_j \to 0$. Both squares commute on the nose and the right vertical map is the invertible Jacobian, so the Snake Lemma gives $H_1(L_{B/k[t]}) \cong H_1(L_{A/k[t]})\otimes_A B$. **Verified.**
   - *Numerical inequalities:* $M_4 = M \ge 3h + h_3 + 2$, $m = 2M \le q = p^e$, $N \ge 4M + 2h \implies N \ge 2M + h + 2$ match `20_chain.tex` L837 and `21_jets.tex` L107--108 verbatim.
   - *Rank lower bound $r \ge b$:* Every pure piece $Q_{i,0}$ ($1 \le i \le b$) contains $z^i u^i$, nonzero in $(Q_{i,0})_P$; Nakayama gives $(Q_{i,0})_P/P^m(Q_{i,0})_P \neq 0$, which equals $(Q_{i,0}/P^m Q_{i,0})\otimes_{D_0}\operatorname{Frac}(D_0)$ because inverting $\sigma(D_0\setminus\{0\})$ inverts all elements of $R\setminus P$ modulo $P^m$ (since $a^q \equiv \sigma(\bar a^q) \pmod{P^m}$). Hence $r \ge b \ge \max D$, so $r+s \ge D$. **Verified.**
   - *Localization of separable subgroupoid:* Every defining prime $\mathfrak{p}$ dominant over both factors misses $f_1 f_2 = (f\otimes 1)(1\otimes f)$; elementary localization property $a/(f_1 f_2)^n \in \bigcap S^{-1}\mathfrak{p} \iff a \in \bigcap \mathfrak{p}$ holds without even needing finiteness of the intersection. **Verified.**

4. **`lem:c3-jet-second` (Fitting centre $U$):**
   - *Intrinsic Fitting formula:* On a normal domain component of generic relative rank $D$, $F_d = 0$ for $d < D$ and $F_d \neq 0$ (so $\operatorname{Ann}(F_d) = 0$) for $d \ge D$. Hence $(t)(F_0 + \sum_{d \ge 0}(\operatorname{Ann}(F_d)\cap F_{d+1}))$ selects $(t)F_D$ on every component, including $D=0$.
   - *Bigrading of $\Omega_{A/k[t]}$:* Since $t = (c'/c)XY^{-1}$ is homogeneous of bidegree $(1,-1)$, $A\,dt$ is a homogeneous submodule of $\Omega_{A/k}$, so $\Omega_{A/k[t]}$ is $\mathbb{Z}^2$-graded, minors of a homogeneous presentation matrix are homogeneous, and $H$ extends from its degree-zero part $U = H \cap R_i$. **Verified.**

5. **`lem:c3-jet-orbit` (Equivariance of arc norms — critical orientation & sign check):**
   - Cross-checked against `thm:c3-chain-quotient` in `20_chain.tex` (L1816--1817, L1895--1906, L1938--1939):
     - Two frames $(x,g)$ and $(x',g')$ are equivalent iff $(x,x',g'g^{-1}) \in H$; right translation satisfies $v(x, g g_0^{-1}) = \rho(g_0, 1, 1)v(x,g)$; second-torus weight satisfies $v(x, E(u)g) = u^{n_0}\rho(1,u,1)v(x,g)$.
     - *Part 1:* $u = a/b$, $g^{-1} = D_{\mathrm{tot}}(a)D_j(u^{-1})$ has $(i,j)$-entry $a^{i+j}(b/a)^j = a^i b^j$; $(s, D_{\mathrm{tot}}(a)D_j(u^{-1})) \sim (s, D_j(u^{-1}))$ since $g_2 g_1^{-1} = D_{\mathrm{tot}}(a)$ is a separable arrow from $s$ to $s$; $\rho(g,1,1)C(s,1) = C(s,g^{-1}) = \lambda C(s, D_j(u^{-1})) = \lambda u^{-n_0}\rho(1,u^{-1},1)C(s,1)$; setting $v = \lambda^{-1}u^{n_0}$ gives $\rho(g,u,v)C(s,1) = C(s,1)$. **Every sign and exponent verified exact.**
     - *Part 2:* Arrow $B$ from source $s$ to target $s''$ means $(s,1) \sim (s'', B)$ (since $B\cdot 1^{-1} = B$); taking $g = B^{-1}, u = 1$ gives $\rho(B^{-1},1,1)C(s'',1) = C(s'', B) = \lambda C(s,1)$ and $x' g^{-1} = x' B \equiv x \pmod{T^m}$; taking $v = \lambda^{-1}$ and absorbing $T^m = T^{2M}$ differences into $T^M z, T^M z'$ hits $(C(s,1), T, x)$ on the nose. **Every sign and inverse verified exact.**

6. **`thm:c3-jet-third` (Arc construction and torus descent of $V$):**
   - Gluing of local integrally closed ideals via `lem:c3-jet-orbit` and `lem:c3-chain-equal` (using that $t$ is a non-zero-divisor on every open of $\mathcal{T}_2$ since $\mathcal{T}_2|_{t\neq 0}$ is dense).
   - Torus descent via constant translations $(a,b) \in (\kappa^\times)^2$ (where $\kappa$ is the algebraically closed, hence infinite, coefficient field of $\mathcal{O} = H_\kappa$): linear independence of distinct characters on $(\kappa^\times)^2$ produces an invertible finite evaluation matrix $E$ with entries in $\kappa$; hence $E^{-1}$ has entries in $\kappa \subseteq \mathcal{O}$, all of norm $\le 1$, so the ultrametric inequality bounds every individual monomial term $c_{ij} X^i Y^j$ by $|\mathcal{V}|_\xi$ on every arc $\xi$, forcing $c_{ij} X^i Y^j \in \mathcal{V}$ by `lem:c3-chain-criterion`. **Verified airtight.**

---

### Pillar 2: Smooth-Map Independence (`lem:c3-jet-common` & `thm:c3-jet-chain`)

1. **`lem:c3-jet-common` (Pullback of $V$):**
   - Equal relative smooth dimension $l = \operatorname{trdeg}_k \kappa(y) - \operatorname{trdeg}_k \kappa(w)$ holds because $y$ is a generic point of $V(P')$ mapping to $w$, hence a generic point of an irreducible component of the smooth fibre $V(P')_w$. If $l > 0$ then $\kappa(y)$ is infinite, discharging the exact hypothesis of `lem:c3-chain-common`.
   - Common twisted chart $D' = k[(R'/P')^q, \bar\beta_1,\dots,\bar\beta_l]$ (`lem:c3-chain-twisted`) yields simultaneous isomorphisms $(Q_\nu/P^m Q_\nu)\otimes_{D_0,\alpha_i} D' \simeq Q'_\nu/P'^m Q'_\nu$.
   - Writing $e^{(1)} = e^{(2)} B_0$ matches the arrow orientation from source $\alpha_1$ to target $\alpha_2$ (consistent with composition $h \circ b = h b$ in `20_chain.tex` L1895 and row-vector relation $x_1 \equiv x_2 B \pmod{T^m}$ in `lem:c3-jet-orbit`(2)).
   - $(T)$-adic completeness and separatedness of $\mathcal{O} = H_\kappa$ for $0 < |T| < 1$ holds because $H_\kappa$ has real (Archimedean) value group $\mathbb{R}$ (`20_chain.tex` L494--496; see Observation 2 below). Lifting via the first \'etale structure gives a separable arrow over $\mathcal{O}$ with source $s_1$, target $s'' \equiv s_2 \pmod{T^m}$ (inverting $f$ since $T \in \mathfrak{m}_{\mathcal{O}}$), and matrix $B \equiv B_0 \pmod{T^m}$. **Verified airtight.**

2. **`thm:c3-jet-chain` (Canonical chain assembly):**
   - Diagonal closed immersion for separated reduced models over affine bases identifies the intersection ring of two affine charts containing all generic points with their generated subalgebra inside $F$ (and inside $F'$ after flat smooth pullback, since flat pullback sends regular elements of $R$ to regular elements of $R'$, so $F \otimes_R R' \hookrightarrow F'$).
   - Clearing denominators *and* annihilators in $R' \setminus \mathfrak{p}_y$ properly handles irreducible components of $Y$ not containing $y$ that vanish upon localizing at $\mathfrak{p}_y$. **Verified airtight.**

---

### Pillar 3: Veronese & Conductor Descent to a Single Ordinary Centre (`lem:c3-canonical-image` through `thm:c3-canonical-chain`)

1. **`lem:c3-canonical-image`:** Cartesian square + `lem:c3-chain-regular` + non-emptiness of fibres under field extension + reducedness of smooth extensions via embedding a reduced Noetherian ring into the product of its smooth generic fibres. **Verified.**
2. **`lem:c3-canonical-finite`:** Conductor power $E^s \nu_* \mathcal{O}_N \subseteq \mathcal{O}_X$ ($s \ge 1$) exists since $\nu_* \mathcal{O}_N/\mathcal{O}_X$ is coherent and supported on $V(E)$. For $H = E^s D \subseteq A \subset B$ and any $h \in H$ (even a zero-divisor!), $A[1/h] \hookrightarrow B[1/h]$ is injective and $b = (bh)/h \in A[H/h]$ for every $b \in B$, giving $A[H/h] = B[H/h]$ on the nose inside $B[1/h]$. **Verified.**
3. **`thm:c3-canonical-first`:** On the normalization $N$, $A = \mathfrak{a}\mathcal{O}_N$ is invertible; invariance of $\nu_*(E^s K)$ (which extends back to $E^s K = A^n L$ on $N$) allows cancelling $A_Y^n$ on $N_Y$ to get invariance of $L = E^s K_0$. Invertibility of $E\mathcal{O}_Z$ gives $\operatorname{Bl}^{\nu}_L N = Z$; the Veronese Ordinary-Blowup Lemma gives $D = \overline{L^d}$ with $\operatorname{Bl}_D N = Z$; the local generating-product argument on reduced ordinary blowups gives $\operatorname{Bl}_{E^s D} N = Z$; finally `lem:c3-canonical-finite` gives $\operatorname{Bl}_J X = Z$ for $J = \nu_*(E^s D)$, with invariance commuting through `lem:c3-chain-closure` and flat base change for the finite direct image $\nu_*$. **Verified airtight.**
4. **`lem:c3-canonical-residual`, `lem:c3-canonical-compose`, `lem:c3-canonical-charts`, `thm:c3-canonical-chain`:**
   - Residual ideal extraction $B = A_*^h B_0$ from homogeneous integral dependence equations over $N_*$ (normal) and local unitness of $B_0$ where $\overline{\mathfrak{b}} = \overline{\mathfrak{a}^h}$. **Verified.**
   - Composition $C_d(f,B,U) = f_*((B\mathcal{O}_M)^d U)$: properness + generic density + normality of $H$ give $f_*\mathcal{O}_M = \mathcal{O}_H$, yielding the flat-base-change-compatible kernel description for all $d \ge 0$; relative ampleness of $L = B\mathcal{O}_M$ (finite pullback of tautological ample sheaf) + Serre vanishing give $C_d = B C_{d-1}$ and $C_d\mathcal{O}_M = L^d U$ for $d \gg 0$. **Verified.**
   - Two compositions yield $K_1 = A_*^{hd} H_1$ and $K = A_*^{hdd'} K_0$ by the projection formula, with $H_1, K_0$ unit off $V(P\mathcal{O}_{N_*})$. Flat base change of both composition kernels and contraction kernels along $\nu: N \to X$ gives invariance of the contraction of $E^s K$ for every $s \ge 0$. Stalkwise regularity and non-zero-divisor generation of $P$ on $R_{ilq}$ spread to open neighbourhoods by coherence, discharging all hypotheses of `thm:c3-canonical-first` with $n = hdd'$. **Verified airtight.**

---

## 3. Non-Blocking Micro-Observations & Clarifications Made in the Monograph Edition

1. **Persistence of distinct positive powers of $z \in \mathfrak{a}P$ after the \'etale Frobenius lift (`lem:c3-tower-jets` $\to$ `thm:c3-jet-chain`):**
   - In `lem:c3-tower-pair`, the regular-element generation trick requires that $z \in \mathfrak{a}P$ have pairwise distinct positive powers on *every* irreducible component of $W$ (originally ensured by removing components missing $w$). In `lem:c3-tower-jets` (L222), we replace $R$ by an \'etale neighbourhood $R'$ via `lem:c3-chain-etlift`, which could in principle introduce a component not containing $w'$; yet `thm:c3-jet-chain` (L733) reapplies the regular-element argument on $R_i$ and $R_{il}$ over the final ring.
   - **Check:** This is **completely valid** without extra hypotheses because every subsequent \'etale/localization change $R_0 \to R_{\mathrm{final}}$ is **flat**, so by going-down every minimal prime $\mathfrak{q}$ of $R_{\mathrm{final}}$ contracts to a minimal prime $\mathfrak{p}$ of the initial shrunk ring $R_0$, inducing a field injection $\kappa(\mathfrak{p}) \hookrightarrow \kappa(\mathfrak{q})$. Distinctness of the positive powers $z^1, z^2, \dots$ in $\kappa(\mathfrak{p})$ therefore automatically persists in $\kappa(\mathfrak{q})$ on every component of $R_{\mathrm{final}}$ (and moreover $R_i, R_{il}$ are normal, hence finite products of domains). Made explicit in the proofs of `lem:c3-tower-jets` and `thm:c3-jet-chain`.

2. **Archimedean value group in $(T)$-adic completeness (`lem:c3-jet-common`, L681--686):**
   - For a general Hahn valuation ring of rank $\ge 2$, $\bigcap_{n \ge 1} T^n \mathcal{O}$ can be nonzero even when $v(T) > 0$. Here, per Convention~V1 (`20_chain.tex` L494--496), $\mathcal{O} = H_\kappa$ is specifically the **real-exponent** Hahn ring (value group $\mathbb{R}$, Archimedean), so $0 < |T| < 1$ implies $n v(T) \to \infty$ in $\mathbb{R}$ and guarantees $(T)$-adic completeness and separatedness. Stated explicitly in the Conventions box and in the proof of `lem:c3-jet-common`.

3. **Wording precision on smooth neighbourhoods in the corollary sentence of `thm:c3-canonical-chain` (L1182--1185):**
   - The working draft writes: *"after passing to an affine smooth neighbourhood with a specified point over it"*. Strictly speaking, to apply `thm:c3-canonical-chain` on the smooth neighbourhood $W'$, the specified point $w' \in W'$ lying over $w$ must itself be a **generic point of the singular image of $W'$** (so that $X' = X(W') \times_{W'} \operatorname{Spec} \mathcal{O}_{W',w'}$ is regular off its closed fibre). For an \'etale neighbourhood (which is what `thm:c3-jet-chain` actually supplies), this holds automatically by `lem:c3-canonical-image` and relative dimension zero. Added a brief clarifying parenthetical in the statement of `thm:c3-canonical-chain` while keeping its full meaning intact.

4. **Notation disambiguation ($h$ and $M$):**
   - In the source text, $h$ is used in Section 1 for the Fitting annihilation exponent ($t^h \in \operatorname{Fitt}_D \Omega_{\mathcal{T}/k[t]}$) and in Section 2 for the containment exponent in $\mathfrak{b} \subseteq \mathfrak{a}^h$ (which equals $2$ for the Section 1 chain); similarly $M$ is both the first normalized blowup model and the tube-radius integer exponent. Disambiguated clearly in the opening `conventionsbox`.

---

## 4. Bibliography / Citation Notes for Master Book Wrapper

- This chapter uses **zero** `\cite{...}` keys and contained **no** chapter-local `thebibliography` environment.
- It references the following Stacks Project tags inline (all preserved verbatim): **Tags 01OF, 01Q3, 01VG, 01XO, 02KH, 02O3, 035E, 07QS**.
