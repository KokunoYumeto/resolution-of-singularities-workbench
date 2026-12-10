# Independent Mathematical Sanity Check --- Book V, Chapter 3 (`OV-I02`)

- **Source working draft:** `work/WB-0165/v0.3/tome/chapters/21_jets.tex` (1,432 lines; 22 labeled statements: 16 lemmas, 4 theorems, 2 corollaries)
- **Monograph chapter:** `books/book5_functorial_resolution/chapters/ch5_03_jets_resolving_ideals.tex`
- **Cross-checked against upstream Book V chapters:** `19_block.tex` (Chapter 1, especially `thm:c3-block-equivariant`), `20_chain.tex` (Chapter 2, especially `thm:c3-chain-tube`, `lem:c3-chain-fitjet`, `thm:c3-chain-quotient`, and all 17 referenced `lem:c3-chain-*` results), and downstream `22_canonical.tex` / `23_colours.tex` (Chapters 4--5).
- **Overall verdict:** **MATHEMATICALLY SOUND** --- all 22 proofs are valid and complete. **One genuine minor statement ellipsis** was detected (in `lem:c3-jet-pair`, line 728 of `21_jets.tex`, where the hypothesis "integrally closed" is omitted in the statement of the uniqueness/overlap clause although used explicitly on line 770 of its proof). No mathematical errors, reversed inclusions, sign/matrix-order mistakes, or invalid deductions were found.

---

## 1. Flagged Findings (For Verification / Forwarding)

### Finding 1 (Minor Statement Ellipsis --- `lem:c3-jet-pair`, lines 723--730 vs. line 770)
- **Location:** `21_jets.tex`, lines 723--730 (*Ordinary and weighted fitting ideals*).
- **Source wording:**
  > *"For every pair with the stated formal fibre test and every $b \in \mathfrak{b}$, integrally closed ideals $\mathcal{J}, \mathcal{N}$ exist on the first normalized chart with precisely the norm test used in Lemma~\ref{lem:c3-jet-norm}. Both contain $t^{M+h_0+1}$. **Any pairs satisfying this test and containing powers of $t$ agree on overlaps**, also after translation by a varying group element on one side."*
- **Issue:** As written literally, the uniqueness/overlap sentence omits the hypothesis that the compared pairs $(\mathcal{J}_1, \mathcal{N}_1)$ and $(\mathcal{J}_2, \mathcal{N}_2)$ be **integrally closed**. A proper reduction $\mathcal{J}_0 \subsetneq \overline{\mathcal{J}_0} = \mathcal{J}$ that still contains a power of $t$ has the exact same arc norms as $\mathcal{J}$ and therefore satisfies the defining arc test, yet fails to equal $\mathcal{J}$ on overlaps.
- **Proof check:** Line 770 of the proof explicitly invokes integral closedness of both pairs via smooth base change (`lem:c3-chain-closure`): *"Both projections from the translated overlap are smooth... **Both pulled ideals are therefore integrally closed.**"* Clearly the author intended *"Any [such, i.e., integrally closed] pairs"*, echoing *"integrally closed ideals $\mathcal{J}, \mathcal{N}$"* two sentences earlier.
- **Downstream impact:** None. Every downstream invocation (`lem:c3-jet-homogeneous`, lines 844 and 879) applies `lem:c3-jet-pair` exclusively to the integrally closed pairs constructed by `lem:c3-jet-pair` itself.
- **Monograph action:** Clarified explicitly in the statement of `lem:c3-jet-pair` (*"Any integrally closed pairs satisfying this arc test..."*) and flagged here for Lean concordance check.

### Finding 2 (Minor Notation Reuse / Cross-Chapter Symbol Alignment --- No Mathematical Error)
- **`m'` vs. `l` in `lem:c3-jet-near` (line 624):** `21_jets.tex` writes *"Lemma~\ref{lem:c3-chain-fitjet} applies with $m' = M$"*, whereas `20_chain.tex` line 1258 names that precision parameter $l$ ($l \le m$). Clarified in prose as *"with precision exponent $M \le m$"*.
- **Local reuse of `d`:** Used in `lem:c3-jet-parameter` (line 70) for the local codimension of $B_h \subset \mathbb{A}^L$, in Sections 1.1--1.3 (line 103) for the relative dimension of $B_*/k[t]$ away from $t$, and in Section 3 (line 969) for the Veronese power of $\mathcal{L}$ (where the relative dimension becomes $d_*$). Clarified in the chapter conventions box and locally in `lem:c3-jet-parameter`.
- **Local reuse of `n_0` and `Z` and `\lambda`:** `n_0` denotes a selected generator of $\mathcal{K}$ in Section 1.3 (line 350) and the integer quotient exponent in $\ell \mapsto \ell v s^{-n_0}$ in Section 2 (line 497); `Z` denotes the frame space in Section 1 (line 30) and the normal direction variables in `thm:c3-jet-regular` (line 1184); `\lambda` denotes $(\delta/j_0)(t^M\delta/n_0)$ in `lem:c3-jet-restrict` (line 375) and the Hahn-ring precision bound in `lem:c3-jet-near` (line 559). All pairs occur in disjoint scopes with zero ambiguity.

---

## 2. Detailed Technical Verification of Core Mechanisms

### 2.1. Exponent Inequalities and Edge Cases (`lem:c3-jet-parameter` through `thm:c3-jet-chart`)
- **Standing inequalities:** $3h_0 + h_3 + 2 \le b_0 \le M$, $m = 2M \le q = p^e$, $2M + h_0 + 2 \le N$, and $4M + 2h_0 \le N$ with $h_0, h_3 \ge 0$.
  - Verified consequences used throughout the chapter:
    1. $b_0 \ge 2$ and $M \ge 2 \implies m = 2M \ge 4 > 1 \implies e \ge 1$ (required in `lem:c3-chain-fitjet` inside `lem:c3-jet-near`).
    2. $b_0 - h_0 \ge 2h_0 + h_3 + 2 > h_0 \implies \tau^{b_0 - h_0} < \tau^{h_0}$ for $0 < \tau < 1$ (`lem:c3-jet-norm`, `cor:c3-jet-invariant`).
    3. $b_0 - h_0 \le b_0 \le M \implies \tau^M \le \tau^{b_0 - h_0}$, so the precision interval $[\tau^M, \tau^{b_0 - h_0}]$ in `lem:c3-jet-near` is always nonempty.
    4. $h_0 < M \implies \tau^{2M} < \tau^{h_0 + M} \le \psi \tau^M$ (`lem:c3-jet-near`) and $\tau^M < \tau^{h_0} \le \psi$ (`cor:c3-jet-invariant`).
    5. $N \ge 2M + h_0 + 2 > 2M > M + h_0 > h_0$ (`lem:c3-jet-near`, `lem:c3-jet-ideal`, `lem:c3-jet-localize`).
- **Edge case $h \in \mathfrak{a}_B \cap I_B$ in `lem:c3-jet-parameter`:** Because `thm:c3-chain-quotient` defines $\mathfrak{a}_B$ as the preimage of the boundary ideal in $k[c]/I_B$, we have $I_B \subseteq \mathfrak{a}_B$, so a nonzero $h \in \mathfrak{a}_B$ may lie in $I_B$. Checked explicitly: when $0 \ne h \in I_B$, $h(c) = t^M (h(c)/t^M) \in t^M D$ and $h(C + t^M a) \in t^M U$ (since $h(C) = 0$). Inverting $h$ therefore automatically inverts $t$ on both $D$ and $U$, both special fibres over $t = 0$ are empty, and away from $t = 0$ the morphism is simply projection $\Spec(\mathcal{O}(Z) \otimes_k D_h) \to \Spec D_h$, which is smooth and surjective (and $D_h = k[c,t,x,1/(th)]$ is still normal). For $h = 0$, both localizations vanish (vacuous). Hence `lem:c3-jet-parameter` and normality of $D_h$ (`lem:c3-jet-homogeneous`, line 840) hold unconditionally for all $h \in \mathfrak{a}_B$.

### 2.2. Jet Chart Denominators (`lem:c3-jet-first`, `lem:c3-jet-restrict`, `thm:c3-jet-chart`)
- **Invertibility of $f$ along $V(t) \subset \Spec F$ (`lem:c3-jet-first`):** Lifting $\sigma(f)^{-1} \bmod t$ along the surjection $E \twoheadrightarrow B_*/t$ to $v \in E$ gives $fv - 1 \in \ker(E \to B_*/t)$, hence $(fv - 1)^{b_0} \in V_{b_0} \subseteq t^{b_0} F \subseteq \mathfrak{q}$ for every prime $\mathfrak{q} \in V(t)$; primality gives $fv - 1 \in \mathfrak{q}$, so $f \notin \mathfrak{q}$. Completely airtight.
- **Two-stage denominator clearing for $w = f^{e_1} \Psi(h)^{e_2} \Psi(b)^{e_3} \in F$:**
  - $\Psi(h) \in F_f$ and $\Psi(b) = x / \Psi(h)^k \in F_f[1/\Psi(h)]$ with $x \in F_f$.
  - Stage 1: $y = \Psi(h)^{k+1} \Psi(b) = \Psi(h) x \in \Psi(h) F_f$.
  - Stage 2: $w = f^{r+1} y = f (f^r y) \in f F$ (for $r$ clearing $f$-denominators of $y$).
  - Checked: $f \mid w$ in $F \implies F_f \subseteq F_w$; then $\Psi(h) \mid y$ in $F_f \implies \Psi(h) \mid w$ in $F_f \subseteq F_w \implies F_f[1/\Psi(h)] \subseteq F_w$; finally $\Psi(b) = w f^{-(r+1)} \Psi(h)^{-(k+1)} \in F_w^\times$. Moreover, since $f, \Psi(h), \Psi(b)$ are units at $\mathfrak{q}$, $w \notin \mathfrak{q}$.
- **Second-stage denominators $s = w^l \beta \nu' \in w F$ (`thm:c3-jet-chart`):**
  - Because $w \mid s$ in $F$ and $s = w^l \beta \nu'$ is a unit in $F_w[1/(\beta\nu')]$, we get exact equality $F_s = F_w[1/(\beta\nu')]$.
  - Crucially, $w^{-1} \in X \subseteq Y$ because $w = f^{e_1} \Psi(h)^{e_2} \Psi(b)^{e_3}$ with $e_i \ge 0$ and $X$ is constructed by localizing $U$ (which already inverts $f$) at $\Psi(h)$, $\Psi(b)$, and $u_i u_j$. Thus the hypothesis $s = v^l \lambda^{-1}$ with $v^{-1} \in Y$ in `lem:c3-jet-restrict` is satisfied with $v = w$ and $\lambda^{-1} = \beta \nu'$.
- **Normal-domain principal ideal lemma (`lem:c3-jet-restrict`, lines 402--407):** Verified independently: in any normal domain $Y$, $\overline{\mathfrak{c}} = \overline{(z)}$ ($z \ne 0$) implies $\mathfrak{c} = z I$ (dividing monic equations over $(z)$ by $z^{\deg}$ and using normality), and then $z \in \overline{z I}$ yields $z^n + \sum_{k=1}^n z^k c_k z^{n-k} = 0$ ($c_k \in I^k \subseteq I$), so cancelling $z^n$ gives $1 \in I$, hence $\mathfrak{c} = (z)$.

### 2.3. Group Action $(\ast)$, Matrix Conventions, and Two-Precision Transport (`lem:c3-jet-frame` through `cor:c3-jet-invariant`)
- **Consistency of frame scaling with `thm:c3-chain-quotient`:**
  - From `20_chain.tex` lines 1938--1940: $C(x, G, \ell) = \ell v(x, G)$, $v(x, G g^{-1}) = \rho(g, 1, 1) v(x, G)$, $v(x, D(s) G) = s^{n_0} \rho(1, s, 1) v(x, G)$.
  - Hence $C(x, D(s) G g^{-1}, \ell v s^{-n_0}) = (\ell v s^{-n_0}) s^{n_0} \rho(1, s, 1) \rho(g, 1, 1) v(x, G) = \rho(g, s, v) C(x, G, \ell)$. Exact match.
- **Composition law of $(\ast)$ and compatibility with Chapter 1 (`19_block.tex`):**
  - Composing $(g_1, s_1, v_1; A_1, X_1)$ after $(g_2, s_2, v_2; A_2, X_2)$ gives
    $$A_{\mathrm{comp}} = A_1 + s_1^{-M} \rho(g_1, s_1, v_1) A_2, \qquad X_{\mathrm{comp}} = X_1 + s_1^{-M} X_2 g_1^{-1}.$$
  - On the column vector $X^{\mathsf{T}}$, $(X_2 g_1^{-1})^{\mathsf{T}} = (g_1^{-1})^{\mathsf{T}} X_2^{\mathsf{T}}$, and $g \mapsto (g^{-1})^{\mathsf{T}}$ is a left group homomorphism. Thus the vector-extension representation on $(A_0, X_0^{\mathsf{T}})$ is indeed $s^{-M}(\rho(g, s, v) \oplus (g^{-1})^{\mathsf{T}})$, matching `(a,z)(b,t) = (ab, z + \rho(a)t)` and the induced coaction law $\alpha_g(\alpha_h f) = \alpha_{hg} f$ of `19_block.tex` lines 156--158.
- **Matrix order cancellation in `lem:c3-jet-frame`:**
  - $\epsilon = G_2 (D(s) G_1 g^{-1})^{-1} = G_2 g G_1^{-1} D(s)^{-1}$.
  - Rescaling $u_1 \mapsto u_1 D(s)^{-1}$ multiplies the level equation $\sum_l L_{kl} u_{1,l} = t_1 u_{1,k}$ (where $d'_l = d'_k - 1$) by $s^{-(d'_k - 1)} = s \cdot s^{-d'_k}$, changing the parameter from $t_1$ to $s t_1 = t_2$.
  - Transporting by $\epsilon$ via `lem:c3-chain-matrix` gives $u_1 D(s)^{-1} \epsilon^{-1} = u_1 D(s)^{-1} D(s) G_1 g^{-1} G_2^{-1} = x_1 g^{-1} G_2^{-1} = x_2 G_2^{-1} = u_2$. Exact match.
- **Role of the two precisions $b_0$ and $m = 2M$ in `lem:c3-jet-near`:**
  - Precision 1 ($\lambda$, with $\tau^M \le |\lambda| \le \tau^{b_0 - h_0}$): $t^M \in (\lambda)$ kills all offsets and translations modulo $\lambda$, allowing the arrow of the separable groupoid to be constructed over $H_\kappa/(\lambda)$ and lifted to $H_\kappa$ by smoothness of the source projection (`lem:c3-chain-lift`) and $\lambda$-adic completeness of $H_\kappa$.
  - Formal unramifiedness in the non-Noetherian ring $H_\kappa/(\lambda)$: Verified carefully --- the proof avoids claiming $\mathfrak{m}_{H_\kappa}/(\lambda)$ is nilpotent; instead it chooses a *finite* generating set of $R$ over $k[z]$, whose finitely many differences have a positive minimum Hahn order $\alpha_{\min} > 0$, generating a genuinely nilpotent ideal of index $\le \lceil \ord(\lambda)/\alpha_{\min} \rceil$ in $H_\kappa/(\lambda)$.
  - Precision 2 ($2M = m$): Working modulo $t^{2M}$, the twisted point $P_1'$ kills $P^m$ (since $P \subseteq (st)$ and $m = 2M$). Thus `lem:c3-chain-jethom`, `lem:c3-chain-matrix`, and the converse of `lem:c3-jet-fibre` at level $m = 2M$ force $y'(V_{2M}) \subseteq t^{2M} H_\kappa$. Since $N \ge 2M$, $V_N \subseteq V_{2M}$, yielding $|H|_{y'} \le \tau^{2M} < \tau^{h_0} \tau^M \le \psi' \tau^M$, which is what forces the tube approximation $P_2$ to lie within distance $\tau^M$ of $y'$! Then reducing $\epsilon'$ modulo $t^M$ matches $P_1'$ and $P_2$ modulo $t^M$, enabling `lem:c3-chain-fitjet` at precision $M \le m$ (with $e \ge 1$ from $q \ge 2M \ge 4$). Every piece of the two-precision machinery locks together tightly.

### 2.4. Descent, Gluing Compatibility, Torus Homogeneity, and Action Cover (`lem:c3-jet-centre` through `thm:c3-jet-action`)
- **Locally closed subscheme descent (`lem:c3-jet-centre`):** Verified that testing on all local rings recovers a locally closed subscheme (test on the local rings of each subscheme), that schematic closure of a finite union of principal opens commutes with flat base change (finite-product kernel), and that taking the reduced complement commutes with smooth pullback (smooth over reduced is reduced).
- **Fitting ideal descent (`lem:c3-jet-pair`):** Over $D_1$, the cover $\widetilde{V} = V_1[1/t] \times \prod_{(i,j)} V_{1,ij}$ is smooth and faithfully flat. Checked that `lem:c3-chain-equal` does not require the overlap rings to be integral domains (only finite type over $k$ with $t$ a nonzerodivisor), and that integral closedness descends via $\overline{\mathcal{J}} \widetilde{V} = \overline{\mathcal{J} \widetilde{V}} = \mathcal{J} \widetilde{V}$ (`lem:c3-chain-closure`) and faithful flatness.
- **Torus homogeneity over arbitrary (including finite) perfect fields $k$ (`lem:c3-jet-homogeneous`):** Uses the universal Laurent polynomial ring $k[T]$ (coaction associativity and linear independence of distinct Laurent monomials over $K_0$), requiring no $k$-rational torus points. Also verified that stability over $\Gamma$ after inverting the translate $\alpha(u)$ of a homogeneous unit $u$ restricts on $T$ to literal stability in $S \otimes_k k[T]$ because $\alpha_T(u) = \chi_u \cdot u$ is already a unit in $S \otimes_k k[T]$.
- **Identity-section open in the finite action cover (`thm:c3-jet-action`):** Since $m(\{1\} \times \Spec A_i) = \Spec A_i$, the closed complement $Z_{ii} = (\Gamma \times \Spec A_i) \setminus m^{-1}(\Spec A_i)$ is disjoint from $\{1\} \times \Spec A_i = V((z - z(1))_z)$, so $I(Z_{ii}) + (z - z(1))_z = B_i$. Choosing $h_{i,i} = 1 + \sum_z (z - z(1)) c_z \in I(Z_{ii})$ guarantees $D(h_{i,i}) \subseteq m^{-1}(\Spec A_i)$, hence $\alpha(A_i) \subseteq B_i[h_{i,i}^{-1}]$, matching the exact diagonal-triple axiom of `19_block.tex` line 164.

### 2.5. Veronese Realization, Arc-Detected Regularity, Simple Normal Crossings, and Localization (`lem:c3-jet-coherent` through `lem:c3-jet-localize`)
- **Valuation composition for coherence (`lem:c3-jet-coherent`):** Verified for non-dominant arcs ($\ker(y_i) \ne 0$): dominating $R_{\mathrm{gen}} = (A_1)_{\mathfrak{q}_1} = (A_2)_{\mathfrak{q}_2}$ by a valuation ring $V_1$ of $K_0$ and composing with an extension $W_1$ on $\kappa(V_1)$ of the Hahn valuation on $\kappa(R_{\mathrm{gen}}) \hookrightarrow \Frac(H_\kappa)$ produces a valuation ring $V$ of $K_0$ dominating both closed centres $(A_1)_{\mathfrak{m}_1}$ and $(A_2)_{\mathfrak{m}_2}$, which must therefore coincide by separatedness.
- **Veronese identity $(\overline{\mathcal{L}^d})^n = \overline{\mathcal{L}^{dn}}$ (`thm:c3-jet-full`):** Verified that taking $d \ge \max \deg(g_k)$ over homogeneous $\mathcal{R}$-module generators of the finite normalization $\widetilde{\mathcal{R}}$ suffices (divisibility by $\operatorname{lcm}$ is unnecessary): for $0 \le b \le d$ and $n \ge 1$, $\mathcal{L}^{nd - b} = (\mathcal{L}^d)^{n-1} \mathcal{L}^{d-b}$, so $\overline{\mathcal{L}^b} \cdot \mathcal{L}^{nd - b} \subseteq (\overline{\mathcal{L}^d})^{n-1} (\overline{\mathcal{L}^b} \mathcal{L}^{d-b}) \subseteq (\overline{\mathcal{L}^d})^n$. Also checked that $\Proj \widetilde{\mathcal{R}}^{(d)} \cong \Proj \widetilde{\mathcal{R}}$ via the covering $D_+(a^d Z^d) = D_+(a Z)$ for generators $a \in \mathcal{L}$ (since $\sqrt{(a_1^d, \dots, a_s^d)} = \sqrt{\mathcal{L}^d} = \sqrt{\overline{\mathcal{L}^d}}$).
- **Group element in `thm:c3-jet-regular` (lines 1228--1236):** Checked the exact choice $g = G^{-1}$, $s = 1$, $v = \ell$ on $(\kappa(P_* \sigma, 1), t, w(P_*))$:
  - $\rho(G^{-1}, 1, \ell) \kappa(P_* \sigma, 1) = \ell \, \rho(G^{-1}, 1, 1) v(P_* \sigma, 1) = \ell \, v(P_* \sigma, 1 \cdot (G^{-1})^{-1}) = C(P_* \sigma, G, \ell) \equiv C(\eta_F|_R, G, \ell) + t^M a \pmod{t^M}$;
  - $w(P_*) g^{-1} = w(P_*) G \equiv u(\eta_F) G \pmod{t^M}$.
  - Both signs and inverses check out exactly.
- **Simple normal crossings modulo $t^2$ (`lem:c3-jet-square`, `cor:c3-jet-crossings`):** Verified the $t = 0$ edge case: an isomorphism $A/(t^2) \xrightarrow{\sim} B/((t')^2)$ carrying $t \mapsto t'$ forces $t = 0 \iff t' = 0$ (since $t' \in (t')^2 B \implies t'(1 - b t') = 0 \implies t' = 0$ by locality), and for $t = 0$ the sole minimal prime $(0)$ has zero cotangent image, so both the cotangent test and the snc condition fail simultaneously. For $0 \ne t \in \mathfrak{m}$ in a regular local ring, factoriality and Krull's principal ideal theorem validate the cotangent-image criterion; at an evaluation section $Y_i = X_i - c_i$, all minimal primes over $t A$ lie in $\mathfrak{m}_A$ and hence survive localization at $(\mathfrak{m}_A, Y)$ with unchanged cotangent images in the first summand.
- **Localization of weighted Fitting charts (`lem:c3-jet-localize`):** Checked three subtle points:
  1. On $B_{12}$, $e_D B_{12} = 0$ for all $D \ne d_*$ because $t$ is a nonzerodivisor on $B_*$, hence on $B_{12}$ and its direct summands, forcing any nonzero summand to have a point off $t = 0$ where relative differential ranks $D$ and $d_*$ must agree.
  2. Although $B_{12}[1/(tj)] \ne B_{12}[1/j]$, $t$ is a nonzerodivisor on $B_{12}[1/j]$, so $B_{12}[1/j] \hookrightarrow B_{12}[1/(tj)]$ is injective and carries $B_{12}[I B_{12}/j]$ isomorphically onto $B_{12}[I_{\mathrm{wt}}/j_0]$, equating their normalizations (and matching the Rees algebra isomorphism $a Z^n \mapsto t^n a Z^n$).
  3. Because $j$ divides $t^{h_0}$ in $C = \widetilde{B_{12}[I B_{12}/j]}$ and `lem:c3-chain-conormal` ($N > h_0$) expresses $I$ as generated by restricted determinants $\rho_*(\delta)$ plus multiples of $t^{h_0 + 1}$, dividing by $j$ puts all non-determinant terms into $t (t^{h_0}/j) C \subseteq t C \subseteq \mathfrak{q} C$, forcing some $\rho_*(\delta)/j \notin \mathfrak{q} C$. Collapsing the two successive localizations $(a, u)$ via $s = a c = a^{r+1} u$ yields a single principal open on each side avoiding $\mathfrak{q}$ and preserving all bigraded elements and $t$.

---

## 3. Automated Integrity & Build Checks

- **Pure 7-bit ASCII:** `0` non-ASCII characters in `ch5_03_jets_resolving_ideals.tex`.
- **Label preservation:** `22/22` `\label{...}` keys from `21_jets.tex` preserved verbatim; `0` missing, `0` duplicated.
- **Cross-reference preservation:** All `18/18` Book-V-internal external `\ref{...}` keys (plus `lem:c3-chain-matrix` and `thm:c3-chain-quotient` from Chapter 2) and all chapter-internal `\ref{...}` keys verified.
- **Statement completeness:** Exact match (`16` lemmas, `4` theorems, `2` corollaries, `22` complete proofs), plus `5` `proofidea` boxes, `1` `conventionsbox`, and `1` `provenancebox`.
- **LaTeX test compile (`pdflatex` with `monograph_style.sty`):** `EXIT=0`, `0` undefined control sequences, `0` overfull `\hbox` warnings, `0` undefined chapter-internal references.
