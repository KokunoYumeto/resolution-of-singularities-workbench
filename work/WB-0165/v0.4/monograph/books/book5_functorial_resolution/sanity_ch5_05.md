# Mathematical Sanity-Check Log: Book V, Chapter 5 (`OV-I05`)

- **Source chapter:** `WB-0165/v0.3/tome/chapters/23_colours.tex` (1,608 lines; 17 labeled statements: 10 Lemmas, 5 Theorems, 2 Corollaries; 9 Stacks Project tags + 5 literature/archival citations)
- **Monograph chapter:** `monograph_v04/books/book5_functorial_resolution/chapters/ch5_05_coloured_boundaries_equivariance.tex`
- **Overall mathematical verdict:** **PASS — ZERO GENUINE MATHEMATICAL ERRORS OR LOGICAL GAPS.** Every theorem, lemma, and corollary in the source chapter is mathematically sound and its proof holds in full generality (including characteristic~$2$, reducible/disconnected inputs, empty colours, zero-dimensional/empty inputs, and non-quasi-projective separated bases). Below we audit each of the four focal mechanisms in detail, document three subtle exposition points clarified transparently in prose (most notably the $\mathfrak{b}P$-product-chart clarification in `lem:c3-laurent-middle` and the Serre-vanishing ideal-factor check in `lem:c3-colour-ideals`), verify all 9 Stacks Project citations independently, and provide a statement-by-statement preservation table plus unified bibliography entries.

---

## 1. Focal Mechanism Audits

### 1.1 Laurent Charts, Branch Separation, and Weight Removal (`lem:c3-colour-ideals` through `thm:c3-colour-local`)

1. **Auxiliary ideals and the ideal-factor claim (`lem:c3-colour-ideals`):**
   - Verified both edge cases: $j = 0$ ($\mathfrak{a} = A$, $L = \cO_N$, $d = 0$ works trivially) and empty colours $D$ in the selected finite list ($\cI_D = \cO_N$, $\mathfrak{d}_D = f_*(L^d)$ remains nonzero, and $l_D$ is a unit off $P$, hence omitted from the nonunit parameter list).
   - **Clarified subtle point (ideal factor $\mathfrak{a} \mid \mathfrak{b}$, source line 154):** Source asserts without elaboration that $\mathfrak{b} = f_*(L^n T)$ *"has $\mathfrak{a}$ as a factor"* for large $n$. Independently verified via Serre vanishing (the same argument as `lem:c3-canonical-compose`): fixing generators of $\mathfrak{a}$ gives a surjection $\cO_N^{\oplus m} \twoheadrightarrow L = \mathfrak{a}\cO_N$ whose kernel $\mathcal{K}$ twisted by $L^{n-1} T$ has $H^1(N, \mathcal{K} \otimes L^{n-1} T) = 0$ for all sufficiently large $n$ (since $L$ is $f$-ample and $W = \Spec A$ is affine), yielding $\mathfrak{b} = \Gamma(N, L^n T) = \mathfrak{a} \cdot \Gamma(N, L^{n-1} T)$. Made explicit in prose.
   - Verified the trace-ideal principalization trick $T_J = J J^*$ and product-cancellation lemma in local domains (clearing fractional denominators $c J^* \subseteq \cO_N$ so $J \cdot (c J^*) = c T_J$ becomes principal, forcing $J$ principal) as well as the valuative proof of $\mathfrak{b} \subseteq \overline{\mathfrak{a}^n P}$.

2. **The four-term module $\mathcal{E}$ and characteristic-$2$ smoothness (`lem:c3-colour-polynomial` & `thm:c3-colour-homogeneous`):**
   - Verified scaling: substituting $\mathfrak{a} = (a)$ and $\mathfrak{d}_D = (a^d l_D)$ into $\mathfrak{a}^{2d} + \mathfrak{a}^{2d} X_D + \mathfrak{a}^d \mathfrak{d}_D X_D^3 + \mathfrak{d}_D^2 X_D^4$ and cancelling $a^{2d}$ yields $(1, X_D, l_D X_D^3, l_D^2 X_D^4)$.
   - Verified symmetry of Charts 3--4 under $\tilde{X} = 1/(lX)$: dividing by $l^2 X^4$ sends $(1, X, lX^3, l^2 X^4) \mapsto (l^2 \tilde{X}^4, l \tilde{X}^3, \tilde{X}, 1)$.
   - Verified smoothness of $z^2 w - l_D = 0$ **in characteristic~$2$**: where $l_D$ is a unit, $z$ is invertible and $w = l_D/z^2$ is eliminated; where $l_D$ is a nonunit regular parameter of the smooth base, $\partial(z^2 w - l_D)/\partial l_D = -1$, so the Jacobian matrix has full rank even though $\partial/\partial z = 2zw = 0$.
   - Verified free monomial basis $\{z^a : a \ge 0\} \cup \{w^j, zw^j : j \ge 1\}$ embedding injectively into $K(X)$ (mapping bijectively, up to nonzero scalar powers of $l_D$, onto all integer powers $X^n$, $n \in \ZZ$).
   - Verified $t = u/v = (e_2/e_1) p_0 (cu)/(c'v)$ generates $P$ even when $e_1 \neq e_2$ (since both $e_2/e_1$ and $e_1/e_2$ lie in the degree-zero chart of $\mathcal{E}^2 P$), and off $P$ is one of two Laurent coordinates, giving relative dimension $(\dim A + r + 2) - 1 = \dim A + r + 1$ over $k[t]$.
   - Verified homogeneity of the third ideal $V$ in `thm:c3-colour-homogeneous`: diagonal torus scaling $B(\Lambda)$ over $D_0[\Lambda^{\pm 1}]$ has smooth dominant endpoints over $D_0$ (hence lies in the separable subgroupoid before specialization), fixes $t$, and combines `lem:c3-jet-orbit`(2) with Vandermonde interpolation on arcs over algebraically closed extension fields and `lem:c3-chain-criterion`.

3. **Squaring descent $H \mapsto J(H)$ (`lem:c3-laurent-square`) — characteristic-$2$ check:**
   - Verified flat base change $J(H \otimes_O O') = J(H) O'$ via
     \[
       s\Bigl(\sum_k c_k g_k\Bigr) = \sum_k c_k^2 s(g_k) + \sum_{k<\ell} c_k c_\ell \bigl(s(g_k + g_\ell) - s(g_k) - s(g_\ell)\bigr) \in J(H) O',
     \]
     which uses $(g_k + g_\ell)^2 - g_k^2 - g_\ell^2 = 2 g_k g_\ell$ with $g_k + g_\ell \in H_\lambda$ and requires **zero division by~$2$**.
   - Verified integral equivalence $\overline{R[H/g]} = \overline{O[J(H)/s(g)][W_D^{\pm 1}]} = \overline{O'[W_D^{\pm 1}]}$, degree-zero intersection $O'$, covering by the finitely many $g_i$ (since $h^2 \in (g_i^2)_i R$), and full-inverse-image gluing via $(g_j/g_i)^2 = (s(g_j)/s(g_i)) W^{\deg g_j - \deg g_i}$.

4. **Middle-monomial charts (`lem:c3-laurent-middle`) — subtle clarification recorded:**
   - **Subtle exposition slip clarified (source lines 542--548):** Source wrote *"start with the chosen $\mathfrak{b}$-chart and invert the ratios requiring the selected $\mathfrak{a}, P$ generators there."* On a bare $\mathfrak{b}$-chart $\overline{A[\mathfrak{b}/b]}$, $\mathfrak{a}$ and $P$ are only locally principal, not necessarily globally generated by fixed elements $a_0, p_0$, so *"the ratios requiring the selected $\mathfrak{a}, P$ generators"* need not be regular elements of $\overline{A[\mathfrak{b}/b]}$. In fact, because $\mathcal{E} = \mathfrak{b} P \prod_D(\dots)$ and $\mathfrak{b} = \mathfrak{a}\mathfrak{b}'$, the actual base factor of the pure-product chart of $\mathcal{E}^2 P$ is the $\mathfrak{b}P$-chart $\overline{A[\mathfrak{b}P / (a_0 b'_0 p_0)]}$ using a product generator $b = a_0 b'_0$ of $\mathfrak{b} = \mathfrak{a}\mathfrak{b}'$ and a generator $p_0 \in P$; on *that* chart, $\mathfrak{a} = (a_0)$, $\mathfrak{b} = (b)$, and $P = (p_0)$ **are** globally principal, so the ratios $a_1/a_0$, $p_1/p_0$, and $b_2/b$ are genuine regular elements and combine with further principal localizations into a single principal open! Clarified cleanly in prose.

5. **Branch separation, trace blowup, and weight removal (`lem:c3-parity-label`, `lem:c3-parity-odd`, `lem:c3-parity-one`, `thm:c3-parity-chain`):**
   - Verified `lem:c3-parity-label`: the branch-count bound $h$ is chosen once across the finite cover of $W$ before pulling back along a smooth pair $b_1, b_2\colon Y \to W$, and pointwise branch multiplicity is preserved under smooth pullback, so the loop $b = h, h-1, \dots, 2$ commutes strictly with smooth pairs.
   - Verified the key non-obvious mechanism of `lem:c3-parity-odd`: because $H R[1/\pi] = (Z_D) R[1/\pi]$, we have $H \subseteq D_D$ globally. Consequently, at **any** homogeneous prime $Q \supseteq D_D$ (of arbitrary height!), choosing a height-$1$ minimal prime $\fP$ of $D_D$ inside $Q$ forces $H R_Q \subseteq \fP R_Q$; since a height-$1$ prime cannot contain two independent regular parameters, $H R_Q$ is generated by **precisely one** odd parameter and equals $D_D R_Q$, whence $T R_Q = R_Q$ (so $V(T)$ is completely disjoint from $V(D_D)$!). Where $H R_Q = (y_1, \dots, y_k)$ has $k \ge 2$ odd parameters (which can occur inside $V(\pi) \setminus V(D_D)$, corresponding to quotient singularities downstairs such as $A_1$), regularity of the sequence $(y_1, y_2)$ forces $H^{-1} R_Q = R_Q$, so $T R_Q = H R_Q = (y_1, \dots, y_k)$. Blowing up $T$ makes all ratios $y_j/y_i$ even, forcing the new odd ideal to be locally principal $(y_i)$ on every standard chart and hence (by homogeneous localization at $y_i/g$) on every arbitrary homogeneous chart.
   - Verified `lem:c3-parity-one` in **characteristic~$2$**: with $E = B[W_D^{\pm 1}]$ and $H = (y)$ shifted to $D$-degree~$1$, parity projection gives $R = E \oplus y E$ (free of rank~$2$) and $q E = Q \cap E = (y^2, u_i)_i$ with **zero division by~$2$**. Checked uniqueness of $Q$ over $qE$ (giving $R_Q = R \otimes_E E_{qE}$ free finite over $E_{qE}$, hence $\dim E_{qE} = \dim R_Q$ and regularity of $E_{qE}$), checked the case $D_D \not\subseteq Q$ when an exceptional label equals $(y)$ (no clash since $D_D \cap B \not\subseteq q$ is absent at $q$), and verified $(I \cap B)_q = I R_Q \cap B_q$ via $g \mapsto g^2 W_D^{-\deg_D g} \in B \setminus q$.
   - Verified `thm:c3-parity-chain`: processed old ideals remain exact strict closures from off $P$ across all subsequent trace blowups because a locally principal parameter ideal in a regular ring is unmixed of height~$1$, so saturation by the exceptional denominator removes any component over $V(g)$ while preserving avoidance of $V(\pi)$. Also verified the $F = \varnothing$ (no-variable) case.

6. **Single invariant ordinary blowup with full closed-fibre support (`thm:c3-colour-local`):**
   - Verified why `thm:c3-colour-local` needs the extra factor of $E$ in $J = \nu_*(E^{s'} D) \subseteq E$ (with $E^{s'-1} \nu_* \cO_N \subseteq \cO_X$): it forces $\supp(J)$ to equal the **entire** closed fibre $V(E)$ rather than a proper closed subset, which is essential so that strict transforms of old colours off the centre coincide literally with the closures from off $P$ constructed in `thm:c3-parity-chain`, and so that the new exceptional labels cover the entire inverse image of the centre.
   - Avoided a minor notational clash in the source (which reused $K$ for the composed ideal on $N$ after using $K = \Frac A$, and reused $s$ for the conductor exponent after fixing $s$ initial colours) by writing $K_N$ and $s'$ locally inside the proof of `thm:c3-colour-local`.
   - Wrapped `\ref{lem:c3-ordinary-veronese}` as `\extref{lem:c3-ordinary-veronese}{the Veronese Ordinary-Blowup Lemma}`.

---

### 1.2 Gluing Local Blowups into the Global Smooth-Functorial Rule (`lem:c3-rule-choice`, `lem:c3-rule-global`, `thm:c3-rule-tower`)

- **Simultaneous generic-point choice (`lem:c3-rule-choice`):**
  - Verified that for any smooth marked morphism $(Y, y) \to (V, \xi)$ between generic points of unresolved images, $y$ is minimal in the smooth fibre $Y_\xi \subseteq S(Y)$, so $B/\fm_A B = \cO_{Y_\xi, y}$ is a field, giving $\fm_A B = \fm_B$.
  - Verified the equivalence relation and common refinements via minimal primes of the nonzero reduced Noetherian ring $\kappa(w_1) \otimes_{\kappa(\xi_2)} \kappa(w_2)$, and verified set-theoretic smallness of isomorphism classes of finite-type marked inputs.
  - Verified the filtration injectivity $M \otimes_B C \hookrightarrow \prod_{\eta} (M \otimes_B C)_\eta$ for any $\fm_B$-torsion $B$-module $M$ (finitely many minimal primes $\eta$ of $C/\fm_A C$ by essential finite type; $\fm_B C = \fm_A C$; finite products commute with arbitrary direct sums of $\kappa(y)$), and verified that the same descent descends both centre ideals and reduced exceptional ideals via `lem:c3-chain-descent`.
  - Verified independence of common source via $Y_1 \times_V Y_2$ (whose two projections to $V$ agree while its two maps to $V_0$ trigger invariance at $(V_0, \xi_0)$).
- **Global centre and slot zero (`lem:c3-rule-global`):**
  - **Clarified subtle phrasing (source lines 1272--1274):** Source wrote *"On an affine missing $\xi$ the kernel is the unit ideal, since that open contains no specialization of $\xi$."* Although an affine open $U$ missing $\xi$ can intersect $\Spec \cO_{V,\xi}$ (at strict generizations of $\xi$), the quotient $\cO_{Z_{V,\xi}}/J_\xi$ is supported purely in the closed fibre over $\xi$, so its pushforward is supported on $\pi^{-1}(\overline{\{\xi\}})$ and vanishes on $X(V) \times_V U$ because $U \cap \overline{\{\xi\}} = \varnothing$; furthermore, on a principal restriction $D(a)$ missing $\xi$, $a \in \fp_\xi$ implies $a^N \in J_\xi \cap R$, verifying coherence across overlaps. Made explicit in prose.
  - Verified smooth base change of the global centre (including the empty-fibre edge case where $\fp B_0 = B_0 \implies M \otimes_{A_0} B_0 = 0$) preserving nonreduced centre scheme structures.
  - Verified reducedness and open-density of $\Bl_{\mathcal{J}} X(V)$ even when a blowup generator $g \in \mathcal{J}(R)$ is a zero-divisor in the reducible ring $R$: the Rees chart $(\bigoplus \mathcal{J}^n T^n)_{(gT)}$ embeds injectively in $R[1/g]$ because $(a T^n)/(gT)^n = 0 \iff g^k a = 0$ for some $k \ge 0$.
  - Verified smooth compatibility of **slot zero** (exceptional components whose generic points do not map to $\Max(S(V))$) via flat going down and flatness of the fibre projection $E'_\eta = V'_\xi \times_{\kappa(\xi)} \kappa(\eta) \to V'_\xi$, and verified that slot zero is completely empty over $\Spec \cO_{V,\xi}$ for every $\xi \in \Max(S(V))$.
- **Global tower and dimension bound (`thm:c3-rule-tower`):**
  - Verified the first-step support condition $V(\mathcal{J}_0) = S_0(V)$ (at $j = 0$, $Z_{V,\xi} = \Spec \cO_{V,\xi}$ has unique closed point $\xi$, which must lie in $\supp(J_\xi)$).
  - Verified the sharp bound $j = \dim V$: for any reduced finite-type scheme $V$ over $k$ or $\Spec \ZZ$, every generic point has local ring a field (and in the labelled case $\Delta$ is nowhere dense), so $S_0(V)$ misses all generic points of $V$ ($\dim S_0(V) \le \dim V - 1$ when nonempty), and each step drops $\dim S_j(V)$ by at least~$1$, giving $S_{\dim V}(V) = \varnothing$ (including $\dim V = 0$ and $V = \varnothing$).

---

### 1.3 Smooth Group Equivariance and Brion Comparison (`cor:c3-rule-equivariant`)

- Verified smoothness of both $s$ and $a$ (via the shear isomorphism $(g,x)\mapsto (g,gx)$ with inverse $(g,x)\mapsto (g,g^{-1}x)$), admissibility of the common pullback input on $G \times_k X$, identification $(G \times_k X)_i \cong G \times_k X_i$ via the Cartesian square for $s$, lift $a_i\colon G \times_k X_i \to X_i$ via $a$, and invariance of both centres (as closed subschemes) and colours.
- Verified how the proof bypasses non-smoothness of the unit section $e \times \mathrm{id}_X$: $U$ (regular locus or $X \setminus \Delta$) is $G$-invariant, its isomorphic preimage $U_i \subseteq X_i$ is dense in $X_i$, and by openness of the smooth projections $G \times_k X_i \to X_i$ and $G \times_k G \times_k X_i \to X_i$ the preimages $G \times_k U_i$ and $G \times_k G \times_k U_i$ are dense in the reduced schemes $G \times_k X_i$ and $G \times_k G \times_k X_i$. Unit, associativity, and uniqueness extend from these dense opens by reducedness of the sources and separatedness of $X_i$.
- Verified the comparison with `sabrebooth` MathOverflow~248065 (reduced affine algebraic groups over algebraically closed fields are smooth by Stacks Tag `047P`, Lemma~39.8.4; blowup centres are not asserted to be regular), with Brion (2026) Prop.~2.5.4(iii) (cohomogeneity two), and verified every line of Brion's threefold $\alpha_p$-obstruction on $X = V(y^p - x^{p+1}) \subset \AAff^4_k$:
  - Geometrically integral ($\gcd(p, p+1) = 1 \implies x^{p+1} \notin \overline{k}(x,z,w)^p$); singular along $x = y = 0$.
  - $\alpha_p$-action $y \mapsto y + \varepsilon$ ($\varepsilon^p = 0$) preserves $y^p - x^{p+1} = 0$.
  - On any normal (in particular regular) integral proper birational model $Y \to X$, $t = y/x$ satisfies $t^p = x \in \cO_Y$, so $t \in \cO_Y$; an equivariant lift induces a derivation $D$ with $Dx = 0$, $Dy = 1$, forcing $1 = D(y) = D(xt) = x Dt$, impossible at any point of $Y$ lying over $V(x,y) \neq \varnothing$ (which exists by properness and dominance).

---

### 1.4 Grothendieck Radicial Descent and the Reduction Proviso (`cor:c3-radicial`)

- Verified geometric reduction at a finite purely inseparable stage $E \subset P = K^{\mathrm{perf}}$ (Stacks Tag `04KT`, Lemma~33.6.11) and stability $((X_E)_{\mathrm{red}})_L = (X_L)_{\mathrm{red}}$ for all extensions $L/E$ (including $L = P$ and $L = K'$).
- Verified descending each of the finitely many blowup centres from $P$ to a finite subextension $E_{i+1}/E_i$ inside $P$ on a finite affine cover, gluing on intersections by faithful flatness of $E_{i+1} \hookrightarrow P$, and flat base change of blowups (Stacks Tag `0805`, Lemma~31.33.3).
- Verified projectivity of the composite over a general (not necessarily quasi-projective) separated finite-type $K'$-scheme $Z$: each blowup is projective (Stacks Tag `02NS`, Lemma~31.33.13) and compositions of projective morphisms over a quasi-compact quasi-separated base are projective (Stacks Tag `0C4P`, Lemma~29.44.14) in the EGA/Stacks sense of embedding into a projective bundle of a coherent sheaf (explicitly stated in the proof!).
- Verified fpqc descent of smoothness (`02VL`) and isomorphism over the smooth locus (`02L4`), compatibility of the smooth locus with field extension (`02V4`), density of $U$ and $Y \times_Z U$ by surjectivity of base change from $P$ to $K'$, birationality, and surjectivity by properness.
- Verified the reduction counterexample $\Spec K[T]/(T^p - a)$ ($a \in K \setminus K^p$): over any $L/K$, either irreducible purely inseparable (not smooth) or $(T-b)^p$ nonreduced (not smooth), whereas its reduction in the second case is $\Spec L$ (smooth).

---

## 2. Independent Verification of All 9 Stacks Project Citations

All 9 Stacks Project tags appearing in `23_colours.tex` were verified independently against the Stacks Project:

| Tag | Cited Lemma / Section | Mathematical Statement Used | Verified Status |
|---|---|---|---|
| `047P` | Lemma 39.8.4 | Reduced locally algebraic group scheme over a perfect field is smooth | **Verified exact** |
| `04KT` | Lemma 33.6.11 | Finite purely inseparable $E/K$ making $(X_E)_{\mathrm{red}}$ geometrically reduced | **Verified exact** |
| `038S` | Section 33.12 (Lemmas 33.12.2, 33.12.6) | Over a perfect field, regularity $\iff$ smoothness | **Verified exact** |
| `0805` | Lemma 31.33.3 | Blowing up commutes with flat base change | **Verified exact** |
| `02NS` | Lemma 31.33.13 | Blowing up a finite-type quasi-coherent ideal is projective | **Verified exact** |
| `0C4P` | Lemma 29.44.14 | Composition of projective morphisms over qcqs base is projective | **Verified exact** |
| `02VL` | Lemma 35.23.29 | Smoothness is fpqc local on the base | **Verified exact** |
| `02L4` | Lemma 35.23.19 | Being an isomorphism is fpqc local on the base | **Verified exact** |
| `02V4` | Lemma 29.35.15 | Smooth locus pulls back under arbitrary base change / field extension | **Verified exact** |

---

## 3. Statement-by-Statement Preservation & Verification Table

All 17 source labels and theorem-like environments (10 Lemmas, 5 Theorems, 2 Corollaries) are preserved verbatim:

1. `lem:c3-colour-open` (Lemma) — Verified in full; fixed non-ASCII `\'etale`.
2. `lem:c3-colour-ideals` (Lemma) — Verified in full; made Serre vanishing for $\mathfrak{a}\mid\mathfrak{b}$ and empty-colour / $j=0$ cases explicit; fixed non-ASCII `\'etale`.
3. `lem:c3-colour-polynomial` (Lemma) — Verified in full (incl. char~$2$ Jacobian, free monomial basis, relative dimension $\dim A+r+1$, $t=u/v$ generating $P$ when $e_1\neq e_2$); fixed non-ASCII `\'etale`.
4. `thm:c3-colour-homogeneous` (Theorem) — Verified in full (incl. separable diagonal scaling and Vandermonde arc interpolation for homogeneity of the third ideal).
5. `lem:c3-laurent-square` (Lemma) — Verified in full (incl. char-$2$-safe cross-term identity with zero division by~$2$ and full-inverse-image gluing).
6. `lem:c3-laurent-middle` (Lemma) — Verified; clarified that the base factor of the pure-product chart is the $\mathfrak{b}P$-chart $\overline{A[\mathfrak{b}P/(a_0 b'_0 p_0)]}$ where $\mathfrak{a},\mathfrak{b},P$ are globally principal.
7. `thm:c3-laurent` (Theorem) — Verified in full; preceded by `proofidea`.
8. `lem:c3-parity-label` (Lemma) — Verified in full (incl. fixed branch-count bound $h$ under smooth pairs); fixed non-ASCII `\'etale`.
9. `lem:c3-parity-odd` (Lemma) — Verified in full (incl. disjointness of $V(T)$ from $V(D_D)$ via height-$1$ minimal primes $\fP$ of $D_D$, and arbitrary homogeneous denominators).
10. `lem:c3-parity-one` (Lemma) — Verified in full (char-$2$-safe free rank-$2$ decomposition $R=E\oplus yE$ and $qE=(y^2,u_i)_i$ with zero division by~$2$).
11. `thm:c3-parity-chain` (Theorem) — Verified in full (incl. persistence of strict-closure property across trace blowups and $F=\varnothing$ edge case); preceded by `proofidea`.
12. `thm:c3-colour-local` (Theorem) — Verified in full (incl. extra factor of $E$ ensuring full closed-fibre support $\supp(J)=V(E)$, local notation $K_N, s'$ avoiding clash, and `\extref{lem:c3-ordinary-veronese}{...}`); preceded by `proofidea`.
13. `lem:c3-rule-choice` (Lemma) — Verified in full.
14. `lem:c3-rule-global` (Lemma) — Verified in full (incl. coherence across opens missing $\xi$, zero-divisor blowup chart embedding, and smooth compatibility + local emptiness of slot zero).
15. `thm:c3-rule-tower` (Theorem) — Verified in full (incl. sharp dimension bound $\le \dim V$ and conditional $\Spec\ZZ$ clause); preceded by `proofidea`.
16. `cor:c3-rule-equivariant` (Corollary) — Verified in full together with the `sabrebooth`/MO~248065 and Brion (2026) cohomogeneity-$2$ and $\alpha_p$-obstruction comparisons; preceded by `proofidea`.
17. `cor:c3-radicial` (Corollary) — Verified in full together with the Grothendieck SGA~7 \S9.5 context and $\Spec K[T]/(T^p-a)$ reduction example; preceded by `proofidea`.

---

## 4. Literature & Archival References (For Optional Unified Book V Bibliography)

The source chapter uses inline `\href` citations (zero `\cite` commands); all inline `\href` citations were preserved cleanly in `ch5_05_coloured_boundaries_equivariance.tex` so `BOOK_5.tex` compiles with zero undefined citations. For a unified Book V bibliography, the complete list of works cited in Chapter~5 is:

- M.~Temkin, *Functorial desingularization of quasi-excellent schemes in characteristic zero: the non-embedded case*, arXiv:0904.1592v2 (2011), Theorem~5.1.1, pp.~31--32.
- M.~Temkin, *Functorial desingularization over $\mathbb{Q}$: boundaries and the embedded case*, arXiv:0912.2570v3 (2017), Theorem~1.1.13(iii), p.~4.
- `sabrebooth`, *Equivariant resolution of singularities in positive characteristic*, MathOverflow question no.~248065 (23~August 2016), `https://mathoverflow.net/questions/248065`.
- M.~Brion, *Equivariantly normal varieties* (2026), Definitions~2.1.1 and~2.5.1, Example~2.1.10, and Proposition~2.5.4(iii), pp.~9, 12, 22--24, `https://www-fourier.univ-grenoble-alpes.fr/~mbrion/env.pdf`.
- A.~Grothendieck, *G\'en\'eralit\'es, le th\'eor\`eme de monodromie par voie arithm\'etique*, SGA~7, Expos\'e~I, \S9.5, Montpellier manuscript cote~34, p.~47 (scan~49).
- The Stacks Project Authors, *The Stacks Project*: Tags `047P` (Lemma~39.8.4), `04KT` (Lemma~33.6.11), `038S` (Section~33.12, Lemmas~33.12.2 and~33.12.6), `0805` (Lemma~31.33.3), `02NS` (Lemma~31.33.13), `0C4P` (Lemma~29.44.14), `02VL` (Lemma~35.23.29), `02L4` (Lemma~35.23.19), `02V4` (Lemma~29.35.15).
