# Blind Independent Derivation D_04: `thm:c2-j03-convert` (C6 86.19)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `36fd1f236c073f3eb93905dfd52e72614e2db1b405d56549ac8880df9a5c5d20`
- Blind derivation SHA-256: `b753622c5aabde782a67a6c72c2a9b60603ce39b23f0da5a1569c0614c66f7bf`
- Verdict: `proved`
- Dependencies used: def:c2-j03-weak-record, lem:c2-j03-ideal-transport, lem:c2-j03-unique-center, lem:c2-j03-cartier, prop:c2-j03-scheme-model, prop:c2-j03-arbitrary-pivot, thm:c2-j03-step, lem:c2-j03-log-snc, prop:c2-j03-boundary-interfaces, prop:c2-j03-snc-step, lem:c2-j03-product, Background algebra: blowup construction and universal property, properness of blowups and composition of proper morphisms, finiteness of normalization over a field, gradedness of integral closure of a graded domain, normality of regular local rings and polynomial rings over normal domains, valuative criterion of separatedness, Standard commutative algebra (used only in the optional support-upgrade lemma for the weaker reading of the boundary premise): Auslander-Buchsbaum (regular local rings are UFDs) and Krull's intersection theorem for Noetherian normal domains

## Obstructions / Notes

No gaps or obstructions found. Note one minor expositional nuance in the boundary version: in the phrase "regular normalized blowups snc for its pullback are joined by such a chain with every center permissible for that pullback and supported in the pullback of the product ideal ID", the natural reading of "such a chain" (matching prop:c2-j03-snc-step with P = ID) is that each intermediate normalized blowup M_i = nBl_{K_i}(M) is defined by a coherent model ideal K_i trivial outside supp(ID) = B (or outside supp(I), which implies triviality outside B). Even under the strictly weaker reading where K_i is not assumed a priori to be trivial outside B (only that the edge centers are trivial off the pullback of ID), Lemma C in the proof shows via divisor twisting on the regular scheme Y that each M_i is automatically re-presented as a normalized blowup supported in B, so the theorem holds unconditionally under either reading. Edge cases (l = 0, I = O_Y, V_2 = Y, dim Y = 0; and impossibility of V_2 = empty since Y is integral) were also verified.

## Independent Proof

# Independent Proof of `thm:c2-j03-convert`

## 1. Base Setup and Preliminary Lemmas

Let $k$ be a perfect field of prime positive characteristic, let $Y$ be an integral, regular, separated scheme of finite type over $k$, and let $K := K(Y)$ be its function field (with the tautological identification). Let $M = \{\mathcal{O}_{Y,y} \subset K : y \in Y\}$ be the stalk model of $Y$.

Because $Y$ is integral, regular, separated, and of finite type over $k$:
- Every local ring $\mathcal{O}_{Y,y}$ is regular, hence a normal domain; thus every affine open subscheme of $Y$ is normal, and quasi-compactness supplies a finite normal affine cover of $Y$.
- By separatedness of $Y$, every valuation ring of $K$ dominates at most one stalk of $Y$.

Therefore $M$ is a regular normal model in $K$.

For any nonzero coherent ideal sheaf $I_0 \subseteq \mathcal{O}_Y$, define the model ideal $J_0$ on $M$ by $J_0(\mathcal{O}_{Y,y}) := (I_0)_y$. On any affine open $U = \operatorname{Spec} A \subseteq Y$ of a finite affine cover of $Y$, $A$ is a Noetherian integral domain with fraction field $K$ and $I_0(U)$ is finitely generated. Moreover $I_0(U) \neq 0$: if $I_0(U) = 0$, then at the generic point $\eta \in U$ one would have $(I_0)_\eta = 0$, and since $A' \hookrightarrow \mathcal{O}_{Y,\eta} = K$ is injective for every affine open $U' = \operatorname{Spec} A' \subseteq Y$, this would force $I_0(U') \subseteq (I_0)_\eta = 0$ for all $U'$, contradicting $I_0 \neq 0$. Hence $J_0$ is a coherent (generically nonzero) model ideal on $M$ matching $I_0$ at every stalk.

In particular, the given nonzero coherent ideal $I \subseteq \mathcal{O}_Y$ determines a coherent nonzero model ideal $J$ on $M$ with $J(\mathcal{O}_{Y,y}) = I_y$.

Note also that normalization-finiteness for finitely generated $k$-algebras holds over any field $k$ (stated in the chapter's Background algebra and explicitly noted in `prop:c2-j03-scheme-model`).

---

### Lemma A (Regular ordinary blowups coincide with normalized blowups)
Let $I_0 \subseteq \mathcal{O}_Y$ be a nonzero coherent ideal sheaf with associated coherent model ideal $J_0$ on $M$, and suppose $\phi_0 : X = \operatorname{Bl}_{I_0} Y \to Y$ has regular source $X$. Then:
1. $X$ is an integral, regular, separated scheme of finite type over $k$, $\phi_0$ is proper, and $\phi_0$ induces an identification of $K(X)$ with $K$ under which every embedded stalk $\mathcal{O}_{X,x} \subset K$ dominates $\mathcal{O}_{Y,\phi_0(x)}$.
2. The normalization morphism from the normalized blowup of $I_0$ to $X = \operatorname{Bl}_{I_0} Y$ is an isomorphism over $Y$.
3. The stalk model of $X$ in $K$ is equal to $\operatorname{nBl}_{J_0}(M)$. In particular, $\operatorname{nBl}_{J_0}(M)$ is a regular normal model.
4. For every coherent ideal $B_0 \subseteq \mathcal{O}_Y$ with $\operatorname{supp}(I_0) \subseteq \operatorname{supp}(B_0)$, the data $(X, I_0, \phi_0)$ form a weak blowup realization of $\operatorname{nBl}_{J_0}(M)$ in the sense of `def:c2-j03-weak-record` (with support ideal $B_0$).

#### Proof of Lemma A
**(1)** For each nonempty affine open $U = \operatorname{Spec} A \subseteq Y$, $A$ is a finitely generated $k$-domain with $\operatorname{Frac}(A) = K$ and $I_0(U) \subseteq A$ is a nonzero finitely generated ideal. The Rees algebra $R_U := \bigoplus_{n \ge 0} I_0(U)^n t^n \subseteq A[t]$ is a finitely generated graded $A$-algebra and an integral domain. Therefore $X_U := \operatorname{Bl}_{I_0(U)} U = \operatorname{Proj} R_U \to U$ is projective (hence proper, separated, and of finite type). Gluing over an affine cover of $Y$, $\phi_0 : X \to Y$ is proper, separated, and of finite type; since $Y$ is separated and of finite type over $k$, so is $X$.

For each $0 \neq a \in I_0(U)$, the standard affine open chart $D_+(at) \subseteq \operatorname{Proj} R_U$ has coordinate ring
\[
  (R_U)_{(at)} = \{c/a^n \in K : n \ge 0,\ c \in I_0(U)^n\} = A[I_0(U)/a] \subseteq K,
\]
which is an integral domain with fraction field $K$. Because $(I_0)_\eta = K = \mathcal{O}_{Y,\eta}$ at the generic point $\eta \in Y$, the open set $U_0 := Y \setminus \operatorname{supp}(I_0)$ is nonempty and $\phi_0^{-1}(U_0) \xrightarrow{\sim} U_0$ is an isomorphism; in particular $\phi_0^{-1}(\eta) = \{\eta_X\}$ is a single point. For every chart $D_+(at) = \operatorname{Spec} A[I_0(U)/a]$, the localization at $(0)$ is $K = \mathcal{O}_{Y,\eta}$, so its generic point maps to $\eta$ and therefore equals $\eta_X$. Thus $X$ is nonempty and covered by integral affine opens all containing $\eta_X$ as a dense point, so $X$ is irreducible and reduced, i.e., integral. The isomorphism $\phi_0^* : \mathcal{O}_{Y,\eta} \xrightarrow{\sim} \mathcal{O}_{X,\eta_X}$ identifies $K(X)$ with $K$ compatibly with $\phi_0$. For every $x \in X$, the local homomorphism $\mathcal{O}_{Y,\phi_0(x)} \to \mathcal{O}_{X,x}$ commutes with the inclusions into $K$ and is therefore injective, so $\mathcal{O}_{X,x} \subset K$ dominates $\mathcal{O}_{Y,\phi_0(x)}$.

**(2)** Fix an affine open $U = \operatorname{Spec} A \subseteq Y$. Since $Y$ is regular, every localization $A_{\mathfrak{p}}$ is regular, hence a normal domain, so $A = \bigcap_{\mathfrak{p}} A_{\mathfrak{p}}$ is integrally closed in $K$. Therefore $A[t]$ is integrally closed in $K(t)$. Let $\widetilde{R}_U$ be the integral closure of $R_U$ in $\operatorname{Frac}(R_U) = K(t)$. Since $R_U \subseteq A[t]$ and $A[t]$ is normal, $\widetilde{R}_U \subseteq A[t]$. By gradedness of the integral closure of a graded domain, $\widetilde{R}_U = \bigoplus_{n \ge 0} \widetilde{R}_{U,n} t^n$ with $\widetilde{R}_{U,0} = A$.

For any homogeneous element $f t^n \in \widetilde{R}_U$ of degree $n \ge 1$, integrality over $R_U$ yields an equation $(ft^n)^d + \sum_{j=1}^d r_j (ft^n)^{d-j} = 0$ with $r_j \in R_U$. Taking the homogeneous component of degree $nd$, we may assume $r_j \in (R_U)_{nj} = I_0(U)^{nj} t^{nj}$. Since $nj \ge 1$ for every $j \ge 1$, each $r_j \in I_0(U)t \cdot R_U \subseteq I_0(U)t \cdot \widetilde{R}_U$, whence $(ft^n)^d \in I_0(U)t \cdot \widetilde{R}_U$. Thus the radical of $I_0(U)t \cdot \widetilde{R}_U$ contains $(\widetilde{R}_U)_+$, so the open sets $D_+(at)$ ($0 \neq a \in I_0(U)$) cover all of $\operatorname{Proj} \widetilde{R}_U$.

For every $0 \neq a \in I_0(U)$, we verify that $(\widetilde{R}_U)_{(at)}$ is the integral closure of $(R_U)_{(at)} = A[I_0(U)/a]$ in $K$:
- If $u = (ft^n)/(at)^n \in (\widetilde{R}_U)_{(at)}$ with $ft^n \in \widetilde{R}_{U,n} t^n$, dividing the homogeneous integral equation above by $(at)^{nd}$ gives $u^d + \sum_{j=1}^d (r_j/(at)^{nj}) u^{d-j} = 0$ with $r_j/(at)^{nj} \in (R_U)_{(at)}$, so $u$ is integral over $A[I_0(U)/a]$.
- Conversely, if $u \in K$ satisfies $u^d + \sum_{j=1}^d c_j u^{d-j} = 0$ with $c_j \in A[I_0(U)/a]$, choose $m \ge 1$ with $a^m c_j \in I_0(U)^m$ for all $j$. Since $a \in I_0(U)$, $a^{jm} c_j = a^{(j-1)m}(a^m c_j) \in I_0(U)^{jm}$, so multiplying by $(a^m t^m)^d$ yields $(u a^m t^m)^d + \sum_{j=1}^d (a^{jm} c_j t^{jm})(u a^m t^m)^{d-j} = 0$ over $R_U$. Hence $u a^m t^m \in \widetilde{R}_{U,m} t^m$, so $u = (u a^m t^m)/(at)^m \in (\widetilde{R}_U)_{(at)}$.

Because $X = \operatorname{Bl}_{I_0} Y$ is regular, every open affine chart $\operatorname{Spec} A[I_0(U)/a] \subseteq X$ is regular, so every localization of $A[I_0(U)/a]$ at a prime ideal is regular, hence a normal domain; thus $A[I_0(U)/a] = \bigcap_{\mathfrak{p}} A[I_0(U)/a]_{\mathfrak{p}}$ is already integrally closed in $K$. Therefore the inclusion $(R_U)_{(at)} \hookrightarrow (\widetilde{R}_U)_{(at)}$ is an equality for every $0 \neq a \in I_0(U)$. Since these charts cover both $\operatorname{Proj} \widetilde{R}_U$ and $\operatorname{Proj} R_U$, the normalization morphism $\operatorname{Proj} \widetilde{R}_U \to \operatorname{Proj} R_U$ is an isomorphism over $U$. Gluing over an affine cover of $Y$, the normalization morphism from the normalized blowup of $I_0$ to $X$ is an isomorphism over $Y$.

**(3)** Applying `prop:c2-j03-scheme-model` to $(Y, M, I_0, J_0)$ produces a scheme $W = \operatorname{Bl}_{\mathfrak{a}} Y \to Y$ which is the normalized blowup of $I_0$, is compatible with $K$, and has stalk model exactly $\operatorname{nBl}_{J_0}(M)$. By (2), there is an isomorphism $\psi : W \xrightarrow{\sim} X$ over $Y$. Since $\phi_0 \circ \psi$ equals the structure morphism $W \to Y$ and both morphisms commute with the identifications of function fields with $K$, $\psi^*$ is the identity on $K$, and hence $\mathcal{O}_{W,w} = \mathcal{O}_{X,\psi(w)}$ as subrings of $K$ for all $w \in W$. Thus the stalk model of $X$ is $\operatorname{nBl}_{J_0}(M)$. Because $X$ is integral, regular (hence normal), separated, and of finite type over $k$, every ring of $\operatorname{nBl}_{J_0}(M)$ is regular, and $\operatorname{nBl}_{J_0}(M)$ is a regular normal model.

**(4)** We check the five conditions of `def:c2-j03-weak-record` for $(X, I_0, \phi_0)$ relative to $B_0$ and $\operatorname{nBl}_{J_0}(M)$:
1. $\phi_0$ is the ordinary blowup of $I_0$, and $\operatorname{supp}(I_0) \subseteq \operatorname{supp}(B_0)$ by assumption.
2. Function-field compatibility and stalk domination hold by (1).
3. Every stalk of $X$ belongs to (and equals) $\operatorname{nBl}_{J_0}(M)$ by (3).
4. For every $R \in \operatorname{nBl}_{J_0}(M)$, $R = \mathcal{O}_{X,x}$ for some $x \in X$ by (3). Since $R$ dominates $\mathcal{O}_{Y,\phi_0(x)} \in M$ and $M$ is normal, `lem:c2-j03-unique-center` (and the remark following it) implies that the model pullback of $I_0$ at $R$ equals the stalkwise pullback $(I_0)_{\phi_0(x)}\mathcal{O}_{X,x} = (I_0\mathcal{O}_X)_x$. Because $X = \operatorname{Bl}_{I_0} Y$, the ideal sheaf $I_0\mathcal{O}_X$ is invertible on the integral scheme $X$, so $(I_0\mathcal{O}_X)_x = f R$ for some $0 \neq f \in R \subseteq K$.
5. $\phi_0$ is proper by (1). $\square$

---

### Lemma B (Uniqueness of weak blowup realizations over $Y$)
1. Let $g_1 : W_1 = \operatorname{Bl}_{\mathfrak{a}_1} Y \to Y$ and $g_2 : W_2 = \operatorname{Bl}_{\mathfrak{a}_2} Y \to Y$ be two weak blowup realizations (`def:c2-j03-weak-record`) of the same model $X$ in $K$. Then there is a unique morphism $e : W_1 \to W_2$ with $g_2 \circ e = g_1$, and $e$ is an isomorphism.
2. If $g : W = \operatorname{Bl}_{\mathfrak{a}} Y \to Y$ is a weak blowup realization of the base stalk model $M$, then $g$ is an isomorphism.

#### Proof of Lemma B
**(1)** By `def:c2-j03-weak-record`(2)--(3), $g_1$ is compatible with $K$, every stalk $\mathcal{O}_{W_1, w}$ belongs to $X$ and dominates $\mathcal{O}_{Y, g_1(w)} \in M$. By `def:c2-j03-weak-record`(4) for $g_2$, for every $R \in X$, the model pullback of $\mathfrak{a}_2$ at $R$ is generated by a nonzero element of $K$. By `lem:c2-j03-unique-center` and the remark following it (since $M$ is normal), the stalkwise pullback $(\mathfrak{a}_2 \mathcal{O}_{W_1})_w$ equals the model pullback of $\mathfrak{a}_2$ at $\mathcal{O}_{W_1,w} \in X$, hence is generated by a nonzero element of $K$ for every $w \in W_1$. By `lem:c2-j03-cartier` applied to $g_1 : W_1 \to Y$, $\mathfrak{a}_2 \mathcal{O}_{W_1}$ is locally generated on affine neighborhoods by a nonzerodivisor (i.e., is an invertible ideal sheaf / effective Cartier divisor on $W_1$).

By the universal property of the ordinary blowup $g_2 : W_2 = \operatorname{Bl}_{\mathfrak{a}_2} Y \to Y$, there exists a unique morphism $e : W_1 \to W_2$ with $g_2 \circ e = g_1$. Symmetrically, $\mathfrak{a}_1 \mathcal{O}_{W_2}$ is locally generated by a nonzerodivisor, so by the universal property of $g_1 : W_1 = \operatorname{Bl}_{\mathfrak{a}_1} Y \to Y$, there exists a unique morphism $e' : W_2 \to W_1$ with $g_1 \circ e' = g_2$.

Now $g_1 \circ (e' \circ e) = g_2 \circ e = g_1 = g_1 \circ \operatorname{id}_{W_1}$. Since $\mathfrak{a}_1 \mathcal{O}_{W_1}$ is invertible on $W_1 = \operatorname{Bl}_{\mathfrak{a}_1} Y$, the uniqueness clause of the universal property of $g_1$ applied to $g_1 : W_1 \to Y$ forces $e' \circ e = \operatorname{id}_{W_1}$. Symmetrically, $g_2 \circ (e \circ e') = g_2 = g_2 \circ \operatorname{id}_{W_2}$ forces $e \circ e' = \operatorname{id}_{W_2}$. Thus $e$ is an isomorphism.

**(2)** Every stalk $\mathcal{O}_{Y,y}$ of $Y$ belongs to $M$ and dominates itself uniquely in $M$ (`lem:c2-j03-unique-center`). By `def:c2-j03-weak-record`(4) for $g : W = \operatorname{Bl}_{\mathfrak{a}} Y \to Y$, the stalk $\mathfrak{a}_y = (\mathfrak{a}\mathcal{O}_Y)_y$ coincides with the model pullback of $\mathfrak{a}$ at $\mathcal{O}_{Y,y} \in M$ and is therefore generated by a nonzero element of $K$ for every $y \in Y$. By `lem:c2-j03-cartier` applied to $\operatorname{id}_Y : Y \to Y$, $\mathfrak{a}$ is locally generated by a nonzerodivisor on $Y$. By the universal property of the blowup $g : W = \operatorname{Bl}_{\mathfrak{a}} Y \to Y$ applied to $\operatorname{id}_Y : Y \to Y$, there exists a unique morphism $s : Y \to W$ with $g \circ s = \operatorname{id}_Y$. Then $g \circ (s \circ g) = g = g \circ \operatorname{id}_W$, and since $\mathfrak{a}\mathcal{O}_W$ is invertible on $W = \operatorname{Bl}_{\mathfrak{a}} Y$, uniqueness in the universal property of $g$ implies $s \circ g = \operatorname{id}_W$. Hence $g$ is an isomorphism. $\square$

---

## 2. Proof of the No-Boundary Version

1. **Verifying the model premise hypotheses.**
   We have already shown that $M$ is a regular normal model and $J$ is a coherent nonzero model ideal on $M$. Since $\phi : X_0 = \operatorname{Bl}_I Y \to Y$ has regular source, Lemma A(3)--(4) shows that $\operatorname{nBl}_J(M)$ is regular and that $(X_0, I, \phi)$ is a weak blowup realization of $M_0 := \operatorname{nBl}_J(M)$ with support ideal $I$.

2. **Obtaining the model chain.**
   By the no-boundary model weak-factorization premise applied to $(M, J)$, there exist an integer $l \ge 0$ and a finite chain of regular models
   \[
     M_0, M_1, \ldots, M_l
   \]
   (reversing indexing if necessary so that $M_0 = \operatorname{nBl}_J(M)$ and $M_l = M$) such that:
   - Each $M_i$ ($0 \le i \le l$) is a normalized blowup $M_i = \operatorname{nBl}_{K_i}(M)$ of a coherent model ideal $K_i$ on $M$ supported in $J$, i.e., $K_i(R) = R$ at every $R \in M$ outside $\operatorname{supp}(I)$. (Note that at $i=l$, $M = \operatorname{nBl}_{\mathcal{O}_M}(M)$ is trivially such a normalized blowup for the unit model ideal $\mathcal{O}_M$.)
   - For each $0 \le i < l$, in one of the two orientations $(X, X') = (M_i, M_{i+1})$ or $(X, X') = (M_{i+1}, M_i)$, we have $X' = \operatorname{Bl}_{C_i}(X)$ for a coherent regular center $C_i$ on $X$ such that $C_i(R) = R$ whenever the model pullback of $J$ to $R \in X$ is $R$.

3. **Realizing each vertex $M_i$ as a single ordinary blowup of $Y$.**
   Fix $i \in \{0, \ldots, l\}$.
   - By `lem:c2-j03-ideal-transport` applied to the normal scheme $Y$ with stalk model $M$ (taking $X = M$), the coherent model ideal $K_i$ on $M$ determines a coherent ideal sheaf $\mathcal{K}_i \subseteq \mathcal{O}_Y$ whose stalk at each $y \in Y$ is $K_i(\mathcal{O}_{Y,y})$. It is generically nonzero (hence nonzero since $Y$ is integral), and because $K_i(\mathcal{O}_{Y,y}) = \mathcal{O}_{Y,y}$ for every $y$ in the open set $Y \setminus \operatorname{supp}(I)$, $\mathcal{K}_i$ is the unit ideal on $Y \setminus \operatorname{supp}(I)$.
   - Apply `prop:c2-j03-scheme-model` to $Y$, $I_0 = \mathcal{K}_i$, $J_{\mathrm{prop}} = K_i$, and $B = I$ (which is nonzero coherent on $Y$, with $K_i$ equal to the unit ideal outside $\operatorname{supp}(I)$). Since $\operatorname{nBl}_{K_i}(M) = M_i$ is regular, `prop:c2-j03-scheme-model` produces a nonzero coherent ideal sheaf $J_i \subseteq \mathcal{O}_Y$ with $\operatorname{supp}(J_i) \subseteq \operatorname{supp}(I)$ such that
     \[
       g_i : V_i := \operatorname{Bl}_{J_i} Y \to Y
     \]
     satisfies:
     - $V_i$ is an integral, regular, separated scheme of finite type over $k$;
     - $g_i$ is proper, compatible with $K$, and dominates base stalks;
     - the stalk model of $V_i$ in $K$ is exactly $M_i$;
     - $(V_i, J_i, g_i)$ is a weak blowup realization of $M_i$ in the sense of `def:c2-j03-weak-record` (with support ideal $I$).
   - Because $V_i$ is integral, regular (hence normal), separated, and of finite type over $k$, its stalk model $M_i$ has a finite normal affine cover and unique valuation centers, so **$M_i$ is a regular normal model** for every $0 \le i \le l$.

   This establishes conclusion (1) ($\operatorname{supp}(J_i) \subseteq \operatorname{supp}(I)$) and properness of every $g_i$. Moreover, if $Y$ is proper over $k$, then since $g_i : V_i \to Y$ is proper and properness is stable under composition, every $V_i$ is proper over $k$.

4. **Endpoints ($i = 0$ and $i = l$).**
   - At $i = 0$, both $(V_0, J_0, g_0)$ and $(X_0, I, \phi)$ are weak blowup realizations of $M_0 = \operatorname{nBl}_J(M)$. By Lemma B(1), there is a unique isomorphism $e : V_0 \xrightarrow{\sim} X_0$ satisfying $\phi \circ e = g_0$.
   - At $i = l$, $(V_l, J_l, g_l)$ is a weak blowup realization of $M_l = M$. By Lemma B(2), $g_l : V_l \to Y$ is an isomorphism.

   This establishes conclusion (2) (including when $l = 0$, where $V_0 = V_l$).

5. **Edges ($0 \le i < l$).**
   Fix $0 \le i < l$, and let $(W, W', g, g', \mathfrak{a}, \mathfrak{a}', X, X', C)$ denote either $(V_i, V_{i+1}, g_i, g_{i+1}, J_i, J_{i+1}, M_i, M_{i+1}, C_i)$ or $(V_{i+1}, V_i, g_{i+1}, g_i, J_{i+1}, J_i, M_{i+1}, M_i, C_i)$ according to the orientation in which $X' = \operatorname{Bl}_C(X)$.
   - Since $X$ is a regular normal model (Step 3) and $C$ is a coherent regular center on $X$, `prop:c2-j03-arbitrary-pivot` gives $\operatorname{Bl}_C(X) = \operatorname{nBl}_C(X)$, so $X' = \operatorname{nBl}_C(X)$ (which is regular).
   - Now verify all hypotheses of `thm:c2-j03-step` with $B_{\mathrm{step}} := I$:
     - $k$ is perfect;
     - $Y, W, W'$ are integral, separated, finite-type $k$-schemes with compatible function fields identified with $K$;
     - the stalk model $M$ of $Y$ is normal;
     - $I \subseteq \mathcal{O}_Y$ is coherent;
     - $X$ is a regular normal model, $C$ is a coherent regular center on $X$, and $X' = \operatorname{nBl}_C(X)$ is regular;
     - $C(R) = R$ whenever the pullback of $I$ to $R \in X$ is $R$;
     - $g : W \to Y$ and $g' : W' \to Y$ are weak blowup realization records for $X$ and $X'$ along $\mathfrak{a}$ and $\mathfrak{a}'$ (with support ideal $I$).
   - By `thm:c2-j03-step`, there exists a coherent ideal sheaf $\mathcal{C} \subseteq \mathcal{O}_W$ with stalk values $C(R)$ whose closed subscheme $V(\mathcal{C}) \subseteq W$ is regular and satisfies $\operatorname{supp}(\mathcal{C}) \subseteq g^{-1}\operatorname{supp}(I)$, together with a unique morphism $\pi : W' \to W$ satisfying $g \circ \pi = g'$ such that $\pi$ is the ordinary blowup of $\mathcal{C}$ (i.e., of the regular closed subscheme $V(\mathcal{C})$ contained in $g^{-1}\operatorname{supp}(I)$).

   This establishes conclusion (3) and completes the proof of the no-boundary version.

---

## 3. Proof of the Boundary Version

Now assume that $V_2 \subseteq Y$ is an open subset whose complement $Y \setminus V_2$ is an snc complement on $Y$, that $X_0 \setminus \phi^{-1}V_2$ is an snc complement on $X_0$, and assume the boundary model weak-factorization premise.

1. **Boundary ideal $D$ and product ideal $ID$.**
   Give $Y \setminus V_2$ its reduced closed subscheme structure and let $D := \mathcal{I}_{Y \setminus V_2} \subseteq \mathcal{O}_Y$ be its defining ideal sheaf. Because $Y$ is Noetherian, $D$ is coherent, and $\operatorname{supp}(D) = Y \setminus V_2$.
   - By `prop:c2-j03-boundary-interfaces`(1), the associated model ideal $D_M$ of $D$ on $M$ is coherent, nonzero principal at every stalk, and has orthant log coordinates at every stalk $R \in M$ (equivalently `IsRegularWithNormalCrossings`, by `lem:c2-j03-log-snc`). In particular, $D$ is nonzero (at the generic point $\eta \in Y$, $D_\eta$ is nonzero principal, hence $D_\eta = K = \mathcal{O}_{Y,\eta}$, so $\eta \in V_2$).
   - Because $I \neq 0$ and $D \neq 0$ on the integral scheme $Y$, we have $I_\eta = D_\eta = K$, whence $(ID)_\eta = I_\eta D_\eta = K \neq 0$. Thus $ID \subseteq \mathcal{O}_Y$ is a nonzero coherent ideal sheaf.
   - By `lem:c2-j03-product`, the coherent model ideal $P$ of $ID$ on $M$ is the product model ideal (`IdealOfMul`) of $J$ and $D_M$, and
     \[
       \operatorname{supp}(ID) = \operatorname{supp}(I) \cup \operatorname{supp}(D) = \operatorname{supp}(I) \cup (Y \setminus V_2) = B.
     \]

2. **SNC condition on $M_0 = \operatorname{nBl}_J(M)$.**
   By Lemma A(3)--(4), $M_0 = \operatorname{nBl}_J(M)$ is regular, equals the stalk model of $X_0 = \operatorname{Bl}_I Y$, and $(X_0, I, \phi)$ is a weak blowup realization of $M_0$ (with support ideal $ID$, since $\operatorname{supp}(I) \subseteq \operatorname{supp}(ID) = B$). Since $X_0 \setminus \phi^{-1} V_2$ is an snc complement on $X_0$, `prop:c2-j03-boundary-interfaces`(2) implies that the model pullback of $D$ has orthant log coordinates at every embedded stalk of $X_0$, i.e., at every $R \in M_0 = \operatorname{nBl}_J(M)$.

3. **Obtaining the boundary model chain.**
   We have verified that $M$ is a regular normal model, $D_M$ is a stalkwise nonzero principal snc base ideal on $M$, $J$ is a coherent nonzero model ideal on $M$, and $M_0 = \operatorname{nBl}_J(M)$ is a regular normalized blowup of $M$ which is snc for the pullback of $D_M$ (by `lem:c2-j03-log-snc`). By the boundary model weak-factorization premise, there exist $l \ge 0$ and a finite chain of regular models
   \[
     M_0, M_1, \ldots, M_l
   \]
   with $M_0 = \operatorname{nBl}_J(M)$ and $M_l = M$ such that:
   - Each $M_i = \operatorname{nBl}_{K_i}(M)$ ($0 \le i \le l$) is a regular normalized blowup of a coherent model ideal $K_i$ on $M$ supported in $ID$ (i.e., $K_i(R) = R$ whenever $P(R) = R$, i.e., outside $B = \operatorname{supp}(ID)$; note that if $K_i$ is supported in $I$, this holds a fortiori since $\operatorname{supp}(I) \subseteq \operatorname{supp}(ID) = B$).
     *(If the boundary premise is read in the weaker sense where $K_i$ is only an arbitrary coherent model ideal on $M$ without assuming $K_i(R) = R$ outside $B$, Lemma C below upgrades each $K_i$ automatically using only regularity of $Y$ and the support condition on the edge centers.)*
   - For each $0 \le i < l$, in one of the two orientations $(X, X') = (M_i, M_{i+1})$ or $(M_{i+1}, M_i)$, we have $X' = \operatorname{Bl}_{C_i}(X)$ for a coherent regular center $C_i$ on $X$ which is permissible for the model pullback of $D_M$ and satisfies $C_i(R) = R$ whenever the model pullback of $P$ (i.e., of $ID$) to $R \in X$ is $R$.

4. **Realizing each vertex $M_i$ with support in $B$ and checking endpoints.**
   For each $0 \le i \le l$:
   - By `lem:c2-j03-ideal-transport` applied to $Y$ (with $X = M$), $K_i$ determines a nonzero coherent ideal sheaf $\mathcal{K}_i \subseteq \mathcal{O}_Y$ matching $K_i$ at every stalk and equal to $\mathcal{O}_Y$ on the open set $Y \setminus B = Y \setminus \operatorname{supp}(ID)$.
   - Applying `prop:c2-j03-scheme-model` to $(Y, M, I_0 = \mathcal{K}_i, J_{\mathrm{prop}} = K_i)$ with nonzero coherent ideal $B_{\mathrm{prop}} := ID$ (since $M_i = \operatorname{nBl}_{K_i}(M)$ is regular and $K_i$ is the unit ideal outside $\operatorname{supp}(ID)$) yields a nonzero coherent ideal sheaf $J_i \subseteq \mathcal{O}_Y$ with
     \[
       \operatorname{supp}(J_i) \subseteq \operatorname{supp}(ID) = B,
     \]
     and an integral, regular, separated, finite-type $k$-scheme $V_i := \operatorname{Bl}_{J_i} Y$ with proper morphism $g_i : V_i \to Y$ whose stalk model is exactly $M_i$, giving a weak blowup realization of $M_i$ (with support ideal $ID$).
   - Consequently, each $M_i$ is a regular normal model, all $g_i$ are proper, and all $V_i$ are proper over $k$ whenever $Y$ is proper over $k$.
   - By Lemma B(1), at $i = 0$ there is a unique isomorphism $e : V_0 \xrightarrow{\sim} X_0$ with $\phi \circ e = g_0$; by Lemma B(2), at $i = l$, $g_l : V_l \to Y$ is an isomorphism.

   *(The following Lemma C shows that the same conclusion of Step 4 — namely $V_i = \operatorname{Bl}_{J_i} Y$ with $\operatorname{supp}(J_i) \subseteq B$ and $M_i = \operatorname{nBl}_{(J_i)_M}(M)$ with $(J_i)_M$ trivial outside $B$ — holds even if $K_i$ was not assumed trivial outside $B$ in Step 3.)*

---

### Lemma C (Automatic support upgrade on regular $Y$, under the weaker reading of the boundary premise)
Suppose in Step 3 each $M_i = \operatorname{nBl}_{K_i}(M)$ ($0 \le i \le l$) is known only to be a regular normalized blowup of some coherent ideal $K_i$ on $M$, while every edge center $C_i$ is trivial wherever the pullback of $ID$ is the unit ideal. Then for every $0 \le i \le l$, there exists a nonzero coherent ideal sheaf $J_i \subseteq \mathcal{O}_Y$ with $\operatorname{supp}(J_i) \subseteq B = \operatorname{supp}(ID)$ such that $g_i : V_i := \operatorname{Bl}_{J_i} Y \to Y$ is a weak blowup realization of $M_i$ (with support ideal $ID$) having exact stalk model $M_i$, and $M_i = \operatorname{nBl}_{(J_i)_M}(M)$ where $(J_i)_M$ is the unit ideal outside $B$.

#### Proof of Lemma C
First apply `lem:c2-j03-ideal-transport` and `prop:c2-j03-scheme-model` (without the $B$-support clause) to each $K_i$, obtaining nonzero coherent ideal sheaves $\widetilde{J}_i \subseteq \mathcal{O}_Y$ and integral, regular, separated, finite-type $k$-schemes $V_i := \operatorname{Bl}_{\widetilde{J}_i} Y$ with proper morphisms $g_i : V_i \to Y$ having exact stalk model $M_i$ (so every $M_i$ is a regular normal model). By Lemma B(2), $g_l : V_l \to Y$ is an isomorphism.

For each $0 \le i < l$, in the orientation $(W, W', g, g', \widetilde{\mathfrak{a}}, \widetilde{\mathfrak{a}}', X, X', C)$ where $X' = \operatorname{Bl}_C(X)$, `prop:c2-j03-arbitrary-pivot` gives $X' = \operatorname{nBl}_C(X)$. Let $\widetilde{B} := \widetilde{\mathfrak{a}} \cdot \widetilde{\mathfrak{a}}' \cdot ID \subseteq \mathcal{O}_Y$; it is nonzero coherent with $\operatorname{supp}(\widetilde{\mathfrak{a}}), \operatorname{supp}(\widetilde{\mathfrak{a}}') \subseteq \operatorname{supp}(\widetilde{B})$ (`lem:c2-j03-product`), so $g$ and $g'$ are weak blowup realizations of $X$ and $X'$ with support ideal $\widetilde{B}$. Since $\widetilde{B} \subseteq ID$, whenever the pullback of $\widetilde{B}$ to $R \in X$ is $R$, the pullback of $ID$ to $R$ is also $R$, hence $C(R) = R$. Applying `thm:c2-j03-step` (with $\widetilde{B}$) gives a coherent ideal sheaf $\mathcal{C}$ on $W$ with stalk values $C(R)$ and a morphism $\pi : W' \to W$ over $Y$ ($g \circ \pi = g'$) which is the ordinary blowup of $\mathcal{C}$. Set $U := Y \setminus B = Y \setminus \operatorname{supp}(ID)$. For every $w \in g^{-1}(U)$, $(ID)_{g(w)} = \mathcal{O}_{Y,g(w)}$, so the model pullback of $ID$ at $\mathcal{O}_{W,w}$ is $\mathcal{O}_{W,w}$, whence $\mathcal{C}_w = C(\mathcal{O}_{W,w}) = \mathcal{O}_{W,w}$. Thus $\mathcal{C}|_{g^{-1}(U)} = \mathcal{O}_{g^{-1}(U)}$, so $\pi$ restricts to an isomorphism $g'^{-1}(U) \xrightarrow{\sim} g^{-1}(U)$ over $U$.

Since $g_l$ is an isomorphism over $U$ and every edge morphism is an isomorphism over $U$, downward induction from $i = l$ to $i = 0$ shows that $g_i|_{g_i^{-1}(U)} : g_i^{-1}(U) \xrightarrow{\sim} U$ is an isomorphism for every $0 \le i \le l$.

Fix $0 \le i \le l$. Since $g_i$ is an isomorphism over $U$ and $\widetilde{J}_i \mathcal{O}_{V_i}$ is invertible on $V_i$, the restriction $\widetilde{J}_i|_U$ is an invertible ideal sheaf on $U$. Let $U^{(1)}$ be the set of codimension-$1$ points of $Y$ lying in $U$. For each $\xi \in U^{(1)}$, $\mathcal{O}_{Y,\xi}$ is a discrete valuation ring with valuation $v_\xi$, and $(\widetilde{J}_i)_\xi = \mathfrak{m}_\xi^{n_\xi}$ for a unique integer $n_\xi \ge 0$, with $n_\xi = 0$ for all but finitely many $\xi \in U^{(1)}$ (since $Y$ is Noetherian and $\widetilde{J}_i \neq 0$). Define an ideal sheaf $\mathcal{M} \subseteq \mathcal{O}_Y$ by
\[
  \mathcal{M}(W) := \{f \in \mathcal{O}_Y(W) : v_\xi(f) \ge n_\xi \text{ for all } \xi \in U^{(1)} \cap W\}.
\]
On each affine open $W = \operatorname{Spec} A$, $\mathcal{M}(W) = \bigcap_{\xi \in U^{(1)} \cap W} (\mathfrak{m}_\xi^{n_\xi} \cap A)$ is a finite intersection of ideals, hence commutes with localization; thus $\mathcal{M}$ is coherent on the Noetherian scheme $Y$. At each $y \in Y$, $\mathcal{O}_{Y,y}$ is a regular local ring, hence a unique factorization domain (Auslander--Buchsbaum), so every height-$1$ prime $\mathfrak{p}_{\xi,y} \subset \mathcal{O}_{Y,y}$ ($\xi \in U^{(1)}$, $y \in \overline{\{\xi\}}$, $n_\xi > 0$) is principal $(\pi_\xi)$, its symbolic power is $(\pi_\xi^{n_\xi})$, and
\[
  \mathcal{M}_y = \bigcap_{\xi} (\pi_\xi^{n_\xi}) = \Bigl(\prod_\xi \pi_\xi^{n_\xi}\Bigr)
\]
is principal generated by a nonzero element. Since $\mathcal{M}$ is coherent on the integral scheme $Y$, $\mathcal{M}$ is an invertible ideal sheaf on $Y$.

Clearly $\widetilde{J}_i \subseteq \mathcal{M}$. Moreover, for every $y \in U$, both $(\widetilde{J}_i)_y = (a)$ and $\mathcal{M}_y = (b)$ are nonzero principal ideals of the Noetherian normal local domain $\mathcal{O}_{Y,y}$. Every height-$1$ prime of $\mathcal{O}_{Y,y}$ corresponds to a generization $\xi$ of $y$, which lies in $U^{(1)}$ because $U$ is open, and satisfies $v_\xi(a) = n_\xi = v_\xi(b)$. Hence $a/b, b/a \in \bigcap_{\operatorname{ht}\mathfrak{p} = 1} (\mathcal{O}_{Y,y})_{\mathfrak{p}} = \mathcal{O}_{Y,y}$, so $(\widetilde{J}_i)_y = \mathcal{M}_y$, i.e., $\widetilde{J}_i|_U = \mathcal{M}|_U$.

Set $J_i := \widetilde{J}_i \cdot \mathcal{M}^{-1} \subseteq \mathcal{O}_Y$ (locally $t^{-1}\widetilde{J}_i$ wherever $\mathcal{M} = t\mathcal{O}_Y$). Then $J_i$ is a nonzero coherent ideal sheaf on $Y$ with $\widetilde{J}_i = J_i \cdot \mathcal{M}$ and $J_i|_U = \mathcal{O}_U$, hence $\operatorname{supp}(J_i) \subseteq Y \setminus U = B$. Because $\mathcal{M}$ is invertible on $Y$, for any scheme morphism $h : T \to Y$, $J_i \mathcal{O}_T$ is invertible if and only if $\widetilde{J}_i \mathcal{O}_T = (J_i \mathcal{O}_T)(\mathcal{M}\mathcal{O}_T)$ is invertible; by the universal property of blowups, there is a unique isomorphism $\operatorname{Bl}_{J_i} Y \xrightarrow{\sim} \operatorname{Bl}_{\widetilde{J}_i} Y = V_i$ over $Y$. Thus $g_i : V_i \to Y$ is the ordinary blowup of $J_i$ with $\operatorname{supp}(J_i) \subseteq B$. Finally, since $V_i = \operatorname{Bl}_{J_i} Y$ is regular, Lemma A(3)--(4) shows that its stalk model $M_i$ equals $\operatorname{nBl}_{(J_i)_M}(M)$ (where $(J_i)_M$ is the unit ideal outside $B$) and $(V_i, J_i, g_i)$ is a weak blowup realization of $M_i$ with support ideal $ID$. $\square$

---

5. **Propagating orthant snc log coordinates along the chain.**
   For each $0 \le i < l$, in the orientation $(X, X') \in \{(M_i, M_{i+1}), (M_{i+1}, M_i)\}$ with $X' = \operatorname{Bl}_{C_i}(X)$, since $X$ is a regular normal model (Step 4) and $C_i$ is a coherent regular center on $X$, `prop:c2-j03-arbitrary-pivot` gives $X' = \operatorname{nBl}_{C_i}(X)$.

   Apply `prop:c2-j03-snc-step` with base regular normal model $M$, coherent model ideals $P$ (of $ID$) and $D_M$ (of $D$, principal at every point), regular models $M_i$ and $M_{i+1}$ (each a normalized blowup of a coherent ideal on $M$ equal to the unit ideal wherever $P$ is the unit ideal), and coherent center $C_i$ (permissible for the pullback of $D_M$, equal to the unit ideal wherever the pullback of $P$ is the unit ideal). This yields the equivalence
   \[
     \bigl(\text{pullback of } D_M \text{ has orthant snc log coordinates at every } R \in M_i\bigr)
     \iff
     \bigl(\text{pullback of } D_M \text{ has orthant snc log coordinates at every } R' \in M_{i+1}\bigr).
   \]
   Since the pullback of $D_M$ has orthant log coordinates at every $R \in M_0$ (Step 2; and likewise at every $R \in M_l = M$ by Step 1), finite induction on $i = 0, 1, \ldots, l$ implies that **for every $0 \le i \le l$, the model pullback of $D$ has orthant log coordinates at every $R \in M_i$**.

6. **SNC complements on every $V_i$.**
   For every $0 \le i \le l$, $g_i : V_i \to Y$ is a weak blowup realization of $M_i$ (Step 4), and the model pullback of $D = \mathcal{I}_{Y \setminus V_2}$ has orthant log coordinates at every $R \in M_i$ (Step 5). Therefore `prop:c2-j03-boundary-interfaces`(3) implies that **$V_i \setminus g_i^{-1} V_2$ is an snc complement on $V_i$** for every $0 \le i \le l$.

7. **Edge blowups and snc compatibility of every edge center.**
   Fix $0 \le i < l$, and let $(W, W', g, g', \mathfrak{a}, \mathfrak{a}', X, X', C)$ denote either $(V_i, V_{i+1}, g_i, g_{i+1}, J_i, J_{i+1}, M_i, M_{i+1}, C_i)$ or $(V_{i+1}, V_i, g_{i+1}, g_i, J_{i+1}, J_i, M_{i+1}, M_i, C_i)$ according to the orientation in which $X' = \operatorname{Bl}_C(X) = \operatorname{nBl}_C(X)$.
   - Apply `thm:c2-j03-step` with $B_{\mathrm{step}} := ID$: all hypotheses hold (since $X$ is a regular normal model, $C$ is a coherent regular center on $X$, $X' = \operatorname{nBl}_C(X)$ is regular, $C(R) = R$ whenever the pullback of $ID$ to $R \in X$ is $R$, and $g, g'$ are weak blowup realizations of $X, X'$ with support ideal $ID$). This produces a coherent ideal sheaf $\mathcal{C} \subseteq \mathcal{O}_W$ with stalk values $C(R)$ whose closed subscheme $V(\mathcal{C}) \subseteq W$ is regular and satisfies
     \[
       \operatorname{supp}(\mathcal{C}) \subseteq g^{-1}\operatorname{supp}(ID) = g^{-1}(B),
     \]
     together with a unique morphism $\pi : W' \to W$ over $Y$ ($g \circ \pi = g'$) which is the ordinary blowup of $\mathcal{C}$.
   - Apply `prop:c2-j03-boundary-interfaces`(4) to $(Y, W, V_2, D = \mathcal{I}_{Y \setminus V_2}, g : W \to Y, X, C, \mathcal{C})$:
     - $Y, W$ are integral, separated, finite-type $k$-schemes with function fields identified with $K$;
     - $V_2 \subseteq Y$ is open and $D = \mathcal{I}_{Y \setminus V_2}$;
     - $X$ is normal, each stalk of $W$ belongs to $X$ and dominates the stalk of $Y$ at its image;
     - $C$ is permissible for the model pullback of $D$;
     - $\mathcal{C}$ has precisely the stalk ideals $C(R)$.
     Hence $\mathcal{C}$ is compatible with the snc complement $W \setminus g^{-1} V_2$ in the sense of `def:c2-j03-weak-record`.

All assertions of `thm:c2-j03-convert` (both no-boundary and boundary versions, including properness of all $g_i$ and properness of all $V_i$ over $k$ when $Y$ is proper over $k$) are proved. $\blacksquare$

