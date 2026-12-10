# Independent Mathematical Sanity Check: Book IV, Chapter 1 (`ch4_01_adic_monomials.tex`)

- **Source chapter:** `09_adic.tex` (1,691 lines, mechanism `MC-TORIC-ADIC`, corresponding to Part~2c `res-mixed-characteristic-2026-12-08` \S\S2--3)
- **Output chapter:** `books/book4_mixed_characteristic/chapters/ch4_01_adic_monomials.tex`
- **Overall verdict:** **MATHEMATICALLY SOUND.** Every single definition, lemma, theorem, corollary, deformation-lifting step, flatness argument, Tor-vanishing computation, unit-class noncancellation argument, persistence proof, direct-image/composition proof, normal-fan duality step, and star-subdivision termination argument holds rigorously under the stated hypotheses. Zero genuine mathematical errors or broken proofs were found. Nine minor terse omissions / reference imprecisions in the working draft were identified—all nine are genuinely valid consequences of the existing hypotheses and have been explicitly clarified in the monograph prose without altering any theorem statement or adding unproved hypotheses.

---

## 1. Statement-by-Statement Verification Log

1. **Section 1 (`sec:c3-mc-sources`, Literature comparison across Book IV):**
   - Verified all cited comparison theorems and Stacks Project tags (`08QQ`, `0G5X`/`0G5Z`, `08SM`/`08SP`, `0323`, `00MB`, `00MK`, `00UP`, `0EC0`, `07QS`, `07QW`, `0AH2`, `00ON`, `00NU`, `00OF`, `02JU`, `00KQ`, `07NQ`, `00ML`, `00IA`, `00IC`, `01OF`, `035S`, `0806`).
   - **Reference precision check (Item #1 below):** `Tag 0G5X` is Section~92.10 (containing Lemma~92.10.2, `Tag 0G5Z`), and `Tag 08SM` is Section~92.16 (containing Lemma~92.16.1, `Tag 08SP`). Clarified cleanly while preserving all original hyperlinks.

2. **Standing setup `setup:c3-adic-chart` and Lemma `lem:c3-adic-change` (Section 2):**
   - Verified that $S/(d) \simeq \widehat{A}_{(a)}$ from $(p,t)$-adic completeness of Noetherian $S$ (exactness of completion on finite modules, Tag~00MB) and $(p,t) = (t)$ modulo $d = p - tg$.
   - Verified flatness of $B \to S$ from $p$-adic completeness ($p \in \operatorname{Jac}(S)$), $p$-regularity on both $B$ and $S$, flatness mod $p$, and the local flatness criterion (Tag~00MK).
   - **Micro-steps clarified (Item #2 below):**
     - Verified $\beta$ stays interior in any toric enlargement $Q \subset Q' \subset L$: writing $q' = q_1 - q_2$ ($q_1, q_2 \in Q$) and choosing $n\beta - q_1 \in Q$ gives $n\beta - q' = (n\beta - q_1) + q_2 \in Q \subseteq Q'$.
     - Verified $p$-torsion-freeness of $S'$ explicitly: $B' = \ZZ[Q'][Y] \to S \otimes_{\ZZ[Q]} \ZZ[Q'] \to S'$ is flat (base change of flat $B \to S$ followed by Noetherian completion) and $B'$ is $\ZZ$-free.
     - Verified $(p,t)$-adic completeness implies $(p)$-adic completeness via Krull closedness of $(p^n)$, and $(p,t)^n \subseteq (d, t^n)$ via $p = d + tg$.
   - Verified the relative Frobenius isomorphism $\Phi \colon E \otimes_{C, F_C} C \xrightarrow{\sim} E$ ($z \otimes b \mapsto z^p b$) for formally \'etale $C \to E$ with finite Frobenii: formally \'etale (from both sides formally \'etale over the second $C$), finite and Noetherian source (hence \'etale, Tag~00UP), kernel killed by $p$-th powers and target $p$-th powers in image (hence surjective radicial, degree-$1$ geometric fibres $\implies$ isomorphism).
   - Verified passage to completion at $I = (t)$ via finite-module tensor completion over the first $E$ and cofinality of $I^{[p]}$ with $I$, and converse formal \'etaleness modulo $p$ via well-defined $p$-th powers of lifts across square-zero ideals.
   - **Micro-step clarified (Item #3 below):** In lifting formal \'etaleness from mod $p$ to mod $p^n$, verified $p J = 0$ + $p$-torsion-freeness of $\widehat{T}_{(p,t)} \implies J \cap pE' = 0 \implies$ explicit ring fibre-product isomorphism $E' \xrightarrow{\sim} E_n \times_{E_1} (E'/pE')$, which lifts the unique mod-$p$ section $s_1 \colon E_1 \to E'/pE'$ uniquely to a $C_n$-algebra section $E_n \to E'$.
   - Verified orthant removal ($Q = Q_1 \times \NN^b$, $\alpha = (\alpha_1, 0)$, $\beta = (\beta_1, \mathbf{1})$) by absorbing the $\NN^b$ characters into the polynomial variables $Y$.

3. **Lemma `lem:c3-adic-exact` (Section 3):**
   - Verified $G = F^{\mathrm{gp}} = L \cap \Span_\QQ(F)$ (saturation of the face $F$ plus adding multiples of a relative interior point of $F$), freeness of $L/G$, splitting $Q + G \simeq P \oplus G$ with $P$ sharp and saturated.
   - Verified $R \to U/(d)$ is faithfully flat local with maximal ideal $\fm(U/(d))$ and identical residue field, and $B_F = \ZZ[G][P][Y] \to U$ is flat.
   - Verified the finite face-ring filtration of $B_F/J$ (choosing a surviving monomial with maximal annihilator forces the complement of the annihilator in $P$ to be a face $P_0$), injectivity of $d$ on each $M = U \otimes_{B_F} \ZZ[G][P_0][Y]$ (acting as $p$ when $\bar{\alpha} \notin P_0$, and using regularity of $(t, p)$ plus Krull intersection when $\bar{\alpha} \in P_0$), and hence $\operatorname{Tor}_i^{B_F}(B_F/J, U/(d)) = 0$ for all $i > 0$.
   - Verified exact transport of intersections, colons, membership criterion ($q + f \in E$ for $f \in F$), intersection compatibility under localization (adding clearing denominators $f_1 + f_2$), and associated graded ring $\operatorname{gr}_w R \simeq H[P]$.
   - **Micro-step clarified (Item #4 below):** Verified explicitly that base change along $\FF_p[G][P][Y] \to R_0 = \FF_p[G][Y]$ and localization at $\fP$ preserve the relative Frobenius isomorphism $H \otimes_{R_0, F} R_0 \xrightarrow{\sim} H$, giving flatness of $F_H$ and hence regularity of $H$ by Kunz's theorem (Tag~0EC0).
   - Verified dimension formula $\dim R = \rk P^{\mathrm{gp}} + \dim H$ using flat local dimension formula on $(B_F)_\fq \to U$ and its quotient by $(p, I)$, Tag~02JU at primes over $(p)$, regularity of $d \in \fP U$, and field closed fibre of $R \to U/(d)$.
   - Verified primality of face-complement ideals $I(P \setminus P_0)$ via separated weight filtration ($w(b) \ge Mn \implies z^b \in I^n$) with domain associated graded ring $H[P_0]$ (including $P = \{0\}$).

4. **Theorem `thm:c3-adic-mono` and Corollary `cor:c3-adic-good` (Section 3):**
   - Verified existence of reduced expansions (stabilizing finite subintersections below weight cutoffs + Krull intersection + Dickson's lemma), termwise membership via colons, additive weight valuations $v_w(f) = \min_{q \in E} w(q)$.
   - **Micro-step clarified (Item #5 below):** In proving factors of monomials have a single exponent, verified explicitly why a tied minimum on the real open cone $U = \operatorname{int}(\operatorname{Hom}(P, \RR_{\ge 0}))$ cuts out a rational polyhedral cone $C$ whose rational points are dense in $C$, so $U \cap C \neq \varnothing$ would yield a rational tie, contradicting uniqueness of the minimizer for positive rational weights (from units of $H[P^{\mathrm{gp}}]$). Connectedness of $U$ then fixes one minimizer $b_0$, duality + saturation forces $b - b_0 \in P$, collapsing the antichain to $\{b_0\}$ with unit coefficient.
   - Verified the integral closure characterization in $K$ for normal $R$ (including empty ideal $E_0 = \varnothing$, limit $M\lambda + w_0$ for nonnegative weights, rational polyhedral separation + clearing denominators for $(x^q)^N \in I(E_0)^N$, and graded integral closure of the Rees algebra $R[I(E_0) T]$ for ideal closure).
   - Verified Corollary `cor:c3-adic-good` (log coordinates, boundary monoid identification, snc $\iff P$ free $\iff Q$ free modulo $G$).

5. **Lemma `lem:c3-adic-tensor`, Theorem `thm:c3-adic-adjoin`, Theorem `thm:c3-adic-class` (Section 4):**
   - Verified Lemma `lem:c3-adic-tensor`: $\ker(D \to A')$ is $x^\beta$-power torsion; $\chi^\beta$ is regular on $S'$ by flatness over $\ZZ[Q'][Y]$, $d$ is regular modulo $\chi^\beta$ at every maximal ideal of $S'$ (all containing $(p,t)$), so cancellation makes $\chi^\beta$ regular on $S'/(d) = \widehat{D}_{(a)}$; faithful flatness at primes over $a$ kills the kernel locally at $V(a)$, yielding $D/a^n D \xrightarrow{\sim} A'/a^n A' \simeq S'/(d, t^n)$.
   - **Micro-step clarified (Item #6 below):** In Case~(2) of Theorem `thm:c3-adic-adjoin`, verified explicitly that at any $\fq' \in \Spec A'[1/a]$ lying over $\fq = \fq' \cap A$, the relation $1/x^j = x^{\gamma - j}/x^\gamma \in A'_{\fq'}$ puts $x^j \in (A'_{\fq'})^\times \cap A = A \setminus \fq$, hence $x^j \in A_\fq^\times$, so the bound $q' + nj \in Q$ gives $A' \subseteq A_\fq \subseteq A'_{\fq'}$, i.e., $A'_{\fq'} = A_\fq$. Verified normality at primes over $a$ without presupposing normality at the boundary using only the first half of Theorem `thm:c3-adic-mono`.
   - Verified Theorem `thm:c3-adic-class` (no cancellation in a unit class without domination assumption): checked exact tensor isomorphism $R'/I' \simeq \text{loc}(B_1 \otimes_{\ZZ[F_1^{\mathrm{gp}}]} \ZZ[(F')^{\mathrm{gp}}])$, freeness of $(F')^{\mathrm{gp}}/F_1^{\mathrm{gp}}$ (both saturated in $L$), domain property, coset grouping, clearing face denominators $f_q - f_{q'} = q - q'$ preserving the reduced antichain in $R$, non-membership of $x^{f_q}$ in $J$ since $F_0 \subseteq F_1$, and nonvanishing modulo $J$ via Theorem `thm:c3-adic-mono`.

6. **Standing setup `setup:c3-facet-point`, Lemma `lem:c3-adic-unit`, Theorem `thm:c3-adic-comps` (Section 5):**
   - Verified that separatedness makes every point of $V$ containing $R$ a localization of $R$.
   - Verified Lemma `lem:c3-adic-unit`: G-ring / excellence of $A$ (Tags `07QS`, `07QW`, `0AH2`) $\implies$ regularity of $R \to U/(d)$ $\implies$ regularity of $(U/(d))_{\widetilde{\fp}_1}$ (Tag `00ON`) $\implies$ regularity of $U_{\fP_1}$ (since $d \in \fP_1$ is regular) $\implies$ regularity of $B_{\fq_1}$ (Tags `00NU`, `00OF`). Verified $C_{\fq_C}$ is regular (localization of $\ZZ[F_1^{\mathrm{gp}}][Y]$), $\fq_C \cap \ZZ \in \{(0), (p)\}$, dimension excess $\rk P_1^{\mathrm{gp}}$ (Tag `02JU`), embedding dimension excess $\#\operatorname{Indec}(P_1)$ via $(\fq'_1)^2 = \fq_C^2 \oplus (\fq_C I_+ + I_+^2)$, forcing $P_1$ free. Verified lifting of basis $t_i$, primitivity and facet property of $\varphi_i$, uniqueness up to permutation, primality and non-divisibility of $x^{t_i}$ in $R_1$, freeness modulo $R_1^\times$, and boundary radical $\sqrt{(\prod x^{t_i})}$ (including empty list).
   - Verified Theorem `thm:c3-adic-comps`: $\bigcap_\varphi \fp_\varphi = \sqrt{(x^\beta)}$, incomparability of facet primes, DVR structure and uniformizer $x^{t_0}$ (adding multiples of an integral relative interior point of $H_\varphi$), order formula $\ord(x^b) = \varphi(b)$, $\pi$-support criterion $\varphi(\alpha) \neq 0$, and bijection with intrinsic boundary components.

7. **Lemma `lem:c3-adic-first`, Lemma `lem:c3-adic-lift`, Theorem `thm:c3-adic-existence`, Corollary `cor:c3-adic-twelve` (Section 6):**
   - Verified Lemma `lem:c3-adic-first`: finite Frobenius of $C$ and $l$, Hilbert--Samuel growth $n^{r+c}$ (Tag `00KQ`) vs.\ $O(n^{r+c-1})$ quotient bound proving $l[Q][Y] \xrightarrow{\sim} \operatorname{gr} R$.
   - **Micro-step clarified (Item #7 below):** Verified $F_n \cap aR = a F_{n - w(\alpha)}$ (from regularity of initial form $t$ and Krull separatedness) giving $\operatorname{gr}(R/(a)) \simeq l[Q][Y]/(t)$, and verified the explicit $p^h$-box coefficient field construction $\sigma_{n, h}(u) = \sum_I \tilde{c}_I^{p^h} z^I$ (lift independence, additivity, multiplicative carries, box refinement, $\sigma(\bar{z}_j) = z_j$). Verified relative Frobenius isomorphism on $\widehat{R}_1$, descent to a principal open of $C$ by faithful flatness and finite generation of kernel/cokernel, formal \'etaleness, and flatness via Tag `07NQ`.
   - Verified Lemma `lem:c3-adic-lift`:
     - Vanishing $L_{C/B_1} = 0$ from Tag `08QQ` (derived pushout of Frobenius square) and Frobenius homotopy (Tag `0G5X` / `0G5Z`, $d(x^p) = 0$ on simplicial polynomial resolutions).
     - Vanishing $L_{C_n/B_n} = 0$ by flat base change and nilpotency of $J C_n$ (requiring no finite-generation hypothesis on cohomology modules!).
     - Lifting $C_n \mapsto C_{n+1}$ via Tag `08SM` / `08SP` ($\operatorname{Ext}^2 = 0$), Noetherianity, and flatness via $\operatorname{Tor}_1^{B_{n+1}}(B_n, C_{n+1}) = 0$ and Tag `00ML`.
     - Limit $S = \varprojlim C_n$: verified regular sequence $(p, t)$ in $B$ (noting the careful term $b_0 t^h = p(u t) t^{h-1} + v t^{h+1}$ where $ut \in J$!), $\operatorname{gr}_K(S) \simeq C[P, T]$, $K_n = J^n S$, Noetherianity, regularity of $p$ and of $t \bmod p$, and $(p)$-adic completeness.
     - Flatness of $B_0 \to S_0$ along $(t)$ (Tag `00MK`), relative Frobenius isomorphism $S_0 \otimes_{B_0, F} B_0 \xrightarrow{\sim} S_0$ via $t_1 = t_2^p$ (identifying $t_1$- and $t_2$-adic topologies on the finite $S_0$-module and killing $t_1$ mod $t_2$), finiteness of Frobenius on $S_0$, formal \'etaleness mod $p^n$ via Lemma `lem:c3-adic-change`.
     - **Micro-step clarified (Item #8 below):** Clarified index convention in lifting $\psi_{n-1} \colon S \to A/a^{n-1}A$ to $\psi_n \colon S \to A/a^n A$ ($n \ge 2$) using formal \'etaleness mod $p^n$ (since $p^n \in a^n A$ and $2(n-1) \ge n$), surjectivity of $\psi \colon S \to \widehat{A}_{(a)}$ via $(t)$-adic completeness of $S$, choice of $g$ lifting $p/a$, and injectivity of $S/(p-tg) \to \widehat{A}_{(a)}$ from regularity of $a$ on $\widehat{A}_{(a)}$ and $(t)$-adic separatedness of $S/(p - tg)$.
   - Verified Theorem `thm:c3-adic-existence` (intersection-of-centres localization $(\fm_W \cap A) A_\fp = \fm_W \cap A_\fp$, nonvanishing of $\pi$-generator from $(x^\beta)^N \in \pi$, finite number of ideals $I_\lambda$, shrinking by minimal primes missing $\fm$) and Corollary `cor:c3-adic-twelve`.

8. **Standing setup `setup:c3-good-space`, Lemma `lem:c3-star-faces`, Lemma `lem:c3-star-charts` (Section 7):**
   - Verified gluing of normal affine charts, separatedness via valuation centres on $\Spec(A_1 \cdot A_2)$ (Tag `00IA`), and **clarified (Item #9 below)** why every listed DVR $W \in D_i$ containing $R \in V$ is a height-$1$ localization of $R$: $W = (R_X)_\fp \subseteq R_\fq \subseteq W \implies W = R_\fq$ for $\fq = \fm_W \cap R$.
   - Verified Lemma `lem:c3-star-faces` (bijection between faces of $\sigma_R$ and stratum generizations, exact equality $\fp_\tau = \sum_{u \in \tau} \fp_u$ without radicals, finiteness of strata, saturated sublattice $N_{R_1} = N_R \cap \Span_\RR(\sigma_{R_1})$, index characterization of simpliciality and snc).
   - Verified Lemma `lem:c3-star-charts` (Gordan's lemma for finite generation of $Q_j$, verification of both clauses of Theorem `thm:c3-adic-adjoin` Case~(2) using $n\alpha \in \Gamma$, invariance of boundary radical $\sqrt{(x^\beta)}$ tested on primes containing or omitting $\pi$, finiteness of normalization via excellence Tags `07QS`, `07QW`, `035S`).

9. **Theorem `thm:c3-star-persist`, Theorem `thm:c3-star-compose`, Corollary `cor:c3-star-open` (Section 8):**
   - Verified Theorem `thm:c3-star-persist`: separatedness forces the centre of $R' \supseteq R$ on $V$ to be $R_{\fm_{R'} \cap R} \in \Spec A$ (no domination needed!), Theorem `thm:c3-adic-class` prevents cancellation inside each unit class, absorbing non-minimal classes preserves non-membership in $I'$, and Theorem `thm:c3-adic-mono` gives membership of all original monomials (also without the $\pi$-power hypothesis whenever $R' \in V_1(\pi)$).
   - Verified Theorem `thm:c3-star-compose`: $f_* \cO_{V_1} = \cO_V$ via valuation rings (Tags `00IA`, `00IC`), coherence of $f_* H$, pointwise fibre test via properness, preservation of monomiality via persistence, global exponent $n$ for $B_n \cO_{V_1} = (J \cO_{V_1})^n H$, local-domain factor invertibility, universal properties of blowing up (Tag `0806`) and normalization giving $\NBl_{J B_n}(V) \simeq V_2$, and integral-closure valuation test $R[I_R/u]$ showing $f_*(I \cO_{V_1}) = I$.
   - Verified Corollary `cor:c3-star-open` (contraction kernel commutes with localization on finite principal covers, uniform power $\pi^N$ by quasi-compactness, monomiality via persistence for the identity blowup, empty-open case).

10. **Lemma `lem:c3-star-fan`, Theorem `thm:c3-star-dictionary`, Theorem `thm:c3-star-decrease`, Theorem `thm:c3-star-resolution` (Section 9):**
    - Verified Lemma `lem:c3-star-fan`: vertices of $\Pi_1$ lie on extremal rays with $v > 0$, integral polyhedron $\Pi_N = \operatorname{conv}(\Gamma) + \sigma^\vee$ for $N_0 \mid N$, tangent cone and polyhedral duality for $\sigma_j$, $\tau \not\subseteq \sigma \cap j^\perp$, independence of $v_0$ from $\Span_\RR(\sigma \cap j^\perp)$ (since $v_0(j) > 0$), face description (including $v(j) > N$ and nonsharp $Q_j$ when $F' \cap Q = \{0\}$).
    - **Micro-steps clarified (Item #9 / #10 below):** In Theorem `thm:c3-star-dictionary`, verified explicitly (a) $\dim \tau \ge 2$ from $\ge 2$ distinct rays in a strongly convex cone, (b) $F' \cap Q = \{0\}$ automatically forces $v(j) = N$, (c) independence of the content $c$ of $v$ across all $R \subseteq \eta$ because $N_\eta = N_R \cap \Span_\RR(\tau)$ is saturated in $N_R$, (d) $\fp'_\delta \cap R = \fp_\delta$ via the non-$\pi$-power remark of Theorem `thm:c3-star-persist` and $u(F') = 0$ for $u \in \delta$, (e) literal local-ring equality $\rho = R_{\fp_\delta} = R'_{\fp'_\delta}$ via $A[1/x^j] = A_j[1/x^j]$ (including $\delta = \{0\}$, where $\rho = K$), and (f) $\xi' \notin V$ because an extreme ray cannot lie in $\relint(\tau)$ for $\dim \tau \ge 2$.
    - Verified Theorem `thm:c3-star-decrease`:
      - Stage 1 (simplicialization): no changed cone $\cone(\delta, v_0)$ can be minimal nonsimplicial ($v_0 \notin \Span_\RR(\delta)$), unchanged points outside $\overline{\{\eta\}}$ have all generizations unchanged, $\eta \notin V_1$ (else new component $\xi' \notin V$ contradicts unchanged boundary radical of $\eta$), strict decrease of the finite set of minimal nonsimplicial strata.
      - Stage 2 (regularization): transpose-determinant identity $[\ZZ^k : \mathrm{ev}(P_R^{\mathrm{gp}})] = [N_R : N_{R, \mathrm{ray}}]$, face-index divisibility via injection $N_\delta/N_{\delta, \mathrm{ray}} \hookrightarrow N_R/N_{R, \mathrm{ray}}$, fundamental parallelepiped point $v = \sum_{i \in T} w_i u_i$ ($0 < w_i < 1$, $|T| \ge 2$ by primitivity of rays), determinant factor $w_{i_0}/c < 1$ on every maximal replacement cone, preservation of simpliciality on all cones of $V_1$, disappearance of $R_0$, strict decrease of $(\max \operatorname{index}, \#\{\text{maximizers}\})$, and preservation of every snc point in both stages.
    - Verified Theorem `thm:c3-star-resolution`: well-founded termination, composition via Theorem `thm:c3-star-compose`, preservation of old snc / $M$-principal locus, and proof of the divisor-list condition at every final point via $\fq = (z_1, z_2)$ (since $W_1, W_2$ lie off $V(\pi)$, neither $z_1$ nor $z_2$ occurs in the local generator of $\pi$, so $R_{(z_1, z_2)}$ lies off $V(\pi)$ and dominates a point of $X \setminus V(\pi)$ contained in both $W_1$ and $W_2$).

---

## 2. Summary of Minor Imprecisions / Implicit Steps Closed (No Statement Changes)

| # | Location in Source (`09_adic.tex`) | Issue Detected | Resolution in `ch4_01_adic_monomials.tex` |
|---|---|---|---|
| 1 | Section 1 (lines 27, 30) & Lemma `lem:c3-adic-lift` (lines 926, 945) | Cited section tags `0G5X` and `08SM` directly as Lemma~92.10.2 and Lemma~92.16.1 (exact lemma tags are `0G5Z` and `08SP`). | Kept the original verified section links `0G5X` and `08SM` while citing both the section tag and exact lemma tag (`0G5Z`, `08SP`). |
| 2 | Lemma `lem:c3-adic-change` (lines 249--265) | Left implicit why $p$-torsion-freeness holds after toric enlargement $S \otimes_{\ZZ[Q]} \ZZ[Q']$ and why $\beta$ stays interior in $Q'$. | Explicitly deduced $p$-torsion-freeness of $S'$ from flatness over the $\ZZ$-free ring $\ZZ[Q'][Y]$, and checked $n\beta - q' = (n\beta - q_1) + q_2 \in Q \subseteq Q'$. |
| 3 | Lemma `lem:c3-adic-change` (lines 297--303) | Lifting the mod-$p$ section to a $C_n$-algebra section via "adjusting any lift by its unique discrepancy in $J$" left the exact ring-homomorphism compatibility terse. | Made explicit the ring fibre-product isomorphism $E' \xrightarrow{\sim} E_n \times_{E_1} (E'/pE')$ following from $J \cap pE' = 0$. |
| 4 | Lemma `lem:c3-adic-exact` (lines 391--397) | Stated base change and localization preserve the relative Frobenius identity without displaying the identification. | Exhibited ${}_{F_{R_0}} R_0 \simeq ({}_{F_{B_F/pB_F}}(B_F/pB_F)) \otimes_{B_F/pB_F} R_0$ and invariance under localization ($w^p$ vs.\ $w$). |
| 5 | Theorem `thm:c3-adic-mono` (lines 482--484) | Stated briefly that a tied minimum on real weights "is a rational polyhedral condition". | Spelled out that the tie set cuts out a rational polyhedral cone $C$ whose rational points are dense in $C$, so meeting the open cone $U$ would produce a rational tie. |
| 6 | Theorem `thm:c3-adic-adjoin`, Case (2) (lines 593--597) | Brief phrasing "above any such open point $1/x^j = x^{\gamma-j}/x^\gamma$ belongs to the localization" could be misread as inverting in $A_\fq$ before showing $x^j \in A_\fq^\times$. | Made explicit the chain $1/x^j \in A'_{\fq'} \implies x^j \in (A'_{\fq'})^\times \cap A = A \setminus \fq \implies x^j \in A_\fq^\times \implies A' \subseteq A_\fq \subseteq A'_{\fq'} \implies A'_{\fq'} = A_\fq$. |
| 7 | Lemma `lem:c3-adic-first` (lines 869--884) | Left $F_n \cap aR = a F_{n - w(\alpha)}$ and the explicit carry decomposition $I + J = p^h Q_{I,J} + R_{I,J}$ implicit. | Stated both identities explicitly so the graded quotient $l[Q][Y]/(t)$ and coefficient-field multiplicativity are completely transparent. |
| 8 | Lemma `lem:c3-adic-lift` (lines 979--995) | Terse wording "At stage $n$ use formal \'etaleness modulo $p^n$" and "the first $t$ acts as the $p$-th power of the second". | Specified $n \ge 2$ (lifting $\psi_{n-1}$ to $\psi_n$ uses formal \'etaleness mod $p^n$ since $p^n \in a^n A$ and $2(n-1) \ge n$) and displayed $t_1 (s \otimes b) = t_2^p (s \otimes b)$. |
| 9 | Section 7 setup (lines 1145--1148) & Theorem `thm:c3-star-dictionary` (lines 1528, 1561--1571) | Left implicit (a) why a DVR $W$ that is a localization of $R_X$ is also a localization of $R \supseteq R_X$, (b) why $F' \cap Q = \{0\}$ forces $v(j) = N$, and (c) why the content $c$ is independent of $R \subseteq \eta$. | Added the explicit 1-line chain $W = (R_X)_\fp \subseteq R_\fq \subseteq W$, noted $v(j) = N$ from Lemma `lem:c3-star-fan`, and noted saturation of $N_\eta = N_R \cap \Span_\RR(\tau)$ in $N_R$ fixes $c$ globally. |

*(None of these 9 items reflects a Lean error or mathematical defect; all 9 are exact consequences of the stated hypotheses.)*

---

## 3. Bibliographic Entries Exported for Unified Book IV Bibliography

The source chapter `09_adic.tex` contained no chapter-local `thebibliography` environment and instead cited established human literature inline with verified `\href{...}{...}` links (all preserved verbatim in `ch4_01_adic_monomials.tex`). For convenience if the Book~IV wrapper wishes to mirror them in `book4_bib.tex`, here are the complete bibliographic entries referenced in Section~\ref{sec:c3-mc-sources}:

```latex
\bibitem[AT17]{c3-AT17}
D.~Abramovich and M.~Temkin,
\emph{Torification of diagonalizable group actions on toroidal schemes},
Algebra \& Number Theory \textbf{11} (2017); arXiv:1407.2629.

\bibitem[BMS18]{c3-BMS18}
B.~Bhatt, M.~Morrow, and P.~Scholze,
\emph{Integral $p$-adic Hodge theory},
Publ.\ Math.\ Inst.\ Hautes \'Etudes Sci.\ \textbf{128} (2018), 219--397; arXiv:1602.03148.

\bibitem[Bos14]{c3-Bos14}
S.~Bosch,
\emph{Lectures on Formal and Rigid Geometry},
Lecture Notes in Mathematics \textbf{2105}, Springer, 2014.

\bibitem[DI23]{c3-DI23}
D.~Dine and R.~Ishizuka,
\emph{Tilting and untilting for ideals in perfectoid rings},
arXiv:2308.09600 (2023).

\bibitem[Fan14]{c3-Fan14}
L.~Fantini,
\emph{Normalized Berkovich spaces and surface singularities},
arXiv:1412.4676 (2014).

\bibitem[HJ24]{c3-HJ24}
M.~Hochster and J.~Jeffries,
\emph{A Jacobian criterion for nonsingularity in mixed characteristic},
arXiv:2106.01996 (2024).

\bibitem[Kol19]{c3-Kol19}
J.~Koll\'ar,
\emph{Partial resolution by toroidal blow-ups},
Tunisian J.\ Math.\ \textbf{1} (2019), no.~1, 3--12.

\bibitem[Niz06]{c3-Niz06}
W.~Nizio\l{},
\emph{Toric singularities: log-blow-ups and global resolutions},
J.\ Algebraic Geom.\ \textbf{15} (2006), 1--29.

\bibitem[Sai22]{c3-Sai22}
T.~Saito,
\emph{Frobenius--Witt differentials and regularity},
Algebra \& Number Theory \textbf{16} (2022); arXiv:2008.04728.

\bibitem[Sch12]{c3-Sch12}
P.~Scholze,
\emph{Perfectoid spaces},
Publ.\ Math.\ Inst.\ Hautes \'Etudes Sci.\ \textbf{116} (2012), 245--313; arXiv:1111.4914.

\bibitem[SW20]{c3-SW20}
P.~Scholze and J.~Weinstein,
\emph{Berkeley Lectures on $p$-adic Geometry},
Annals of Mathematics Studies \textbf{207}, Princeton University Press, 2020.

\bibitem[Tak26]{c3-Tak26}
R.~Takeuchi,
\emph{A criterion for log regularity via log Frobenius--Witt differentials},
arXiv:2604.17394 (2026).

\bibitem[Tem14]{c3-Tem14}
M.~Temkin,
\emph{Metric uniformization of morphisms of Berkovich curves},
Adv.\ Math.\ \textbf{317} (2017); arXiv:1410.6892.

\bibitem[Tem17]{c3-Tem17}
M.~Temkin,
\emph{Tame distillation and desingularization by $p$-alterations},
Ann.\ of Math.\ (2) \textbf{186} (2017), 97--126; arXiv:1508.06255.

\bibitem[Stacks]{c3-Stacks}
The Stacks Project Authors,
\emph{The Stacks Project}, \url{https://stacks.math.columbia.edu/},
Tags~00IA, 00IC, 00KQ, 00MB, 00MK, 00ML, 00NU, 00OF, 00ON, 00UP, 01OF,
02JU, 0323, 035S, 07NQ, 07QS, 07QW, 0806, 08QQ, 08SM, 08SP, 0AH2, 0EC0,
0G5X, 0G5Z.
```
