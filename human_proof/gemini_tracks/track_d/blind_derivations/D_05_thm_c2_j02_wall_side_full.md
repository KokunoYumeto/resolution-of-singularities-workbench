# Blind Independent Derivation D_05: `thm:c2-j02-wall-side-full` (C6 85.10)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `8055f68c1b5da12ede42eb66e5c13b56212836c593dbb70827a3b74ee8c024f1`
- Blind derivation SHA-256: `c7de823afb35de33a41993b110a4445b65b78d5b5e82b6fe775ce59b3646b2e4`
- Verdict: `proved`
- Dependencies used: def:c2-j02-exact-zigzags, def:c2-j02-snc-record, def:c2-j02-toric-chart, thm:c2-j02-barycentric-full, thm:c2-j02-local-toric-realization-full, Kato (1994), Toric singularities, Amer. J. Math. 116, 1073-1099 (Zariski log regular local rings, divisorial log structures, local charts), Matsumura, Commutative Ring Theory (Theorems 5.6, 8.4, 14.2, 15.1, 23.7, 25.2, 26.9, 28.3, 30.3-30.5), Hartshorne, Algebraic Geometry / EGA II (blowups, normalization, finiteness of integral closure over a field, relative ampleness and Serre global generation, valuative criterion of separatedness), Gordan's Lemma and Farkas' Lemma for rational polyhedral cones

## Obstructions / Notes

No gaps or obstructions found. Note: as throughout the chapter (and forced by `def:c2-j02-toric-chart` and `thm:c2-j02-common-refinement-full`), "$(W,D)$ log regular" is used in its standard Zariski sense (the divisorial Zariski log structure $\mathcal{M}_W = \mathcal{O}_W \cap j_*\mathcal{O}_{W \setminus V(D)}^\times$ is log regular with nontriviality locus $V(D)$). The proof uses only `def:c2-j02-exact-zigzags`, `def:c2-j02-snc-record`, `def:c2-j02-toric-chart`, `thm:c2-j02-barycentric-full`, and `thm:c2-j02-local-toric-realization-full` from the packet, together with standard commutative algebra and algebraic geometry (composition of normalized blowups, Kato's structure of Zariski log regular local rings, and flatness/regularity descent to show that every boundary parameter in a regular toric chart over a log regular ring is a unit multiple of a ratio of boundary monomials from the base).

## Independent Proof

# Independent Proof of Theorem `thm:c2-j02-wall-side-full`

## Preliminaries and Conventions

Throughout, $k$ is a perfect field, $K/k$ is a function field, models are separated finite type integral $k$-varieties identified with their collections of local subalgebras of $K$, and coherent ideals are coherent ideal sheaves locally containing a nonzero generator. For a normal model $W$ and coherent ideal $D$, the condition that $(W,D)$ is log regular means that the Zariski divisorial log structure $\mathcal{M}_W = \mathcal{O}_W \cap j_*\mathcal{O}_{W \setminus V(D)}^\times$ (where $j : W \setminus V(D) \hookrightarrow W$) is a fine saturated (fs) log regular structure in the sense of Kato (1994) whose nontriviality locus is $V(D)$ (equivalently, at every $w \in W$ with $R = \mathcal{O}_{W,w}$, setting $M_R := \{a \in R \setminus \{0\} : V(a) \subseteq V(D_R)\}$ and $P := M_R / R^\times$, the monoid $P$ is sharp, finitely generated, and saturated; the ideal $I_{\mathrm{log}} := (M_R \setminus R^\times)R$ has regular quotient $R/I_{\mathrm{log}}$; $\dim R = \dim(R/I_{\mathrm{log}}) + \operatorname{rank}(P^{\mathrm{gp}})$; and $M_R \to R$ induces a chart of $\mathcal{M}_W|_{\operatorname{Spec} R}$ whose nontriviality locus is $V(D_R)$).

We establish four auxiliary lemmas before proving Theorem `thm:c2-j02-wall-side-full`.

---

## Lemma 1 (Factors of an invertible product of ideals)

Let $(S, \mathfrak{m})$ be a local integral domain with fraction field $K$, and let $I_1, I_2 \subseteq S$ be nonzero ideals such that $I_1 I_2 = cS$ for some $c \in S \setminus \{0\}$. Then both $I_1$ and $I_2$ are principal ideals of $S$.

### Proof
Inside $K$, the fractional ideals $I_1$ and $c^{-1} I_2$ satisfy $I_1 \cdot (c^{-1} I_2) = S$. Hence there exist $a_1, \ldots, a_m \in I_1$ and $b_1, \ldots, b_m \in c^{-1} I_2$ such that $\sum_{j=1}^m a_j b_j = 1$. Every product $a_j b_j$ lies in $I_1 (c^{-1} I_2) = S$. Because $S$ is local and $\sum_{j=1}^m a_j b_j = 1 \notin \mathfrak{m}$, there exists $j_0$ such that $u := a_{j_0} b_{j_0} \in S^\times$. For any $x \in I_1$, we have $x b_{j_0} \in I_1 (c^{-1} I_2) = S$, so
$$x = (u^{-1} x b_{j_0}) a_{j_0} \in a_{j_0} S.$$
Thus $I_1 = a_{j_0} S$ (with $a_{j_0} \neq 0$ since $u \neq 0$). Moreover, $a_{j_0} I_2 = I_1 I_2 = cS$, so $I_2 = (c a_{j_0}^{-1}) S$, where $c a_{j_0}^{-1} = u^{-1} c b_{j_0} \in I_2 \subseteq S$. $\square$

---

## Lemma 2 (Composition of normalized blowups)

Let $Z_0$ be a normal model and let $H \subseteq \mathcal{O}_{Z_0}$ be a coherent ideal. Let $A_0 \subseteq \mathcal{O}_{Z_0}$ be a coherent ideal such that $H_z = \mathcal{O}_{Z_0,z} \Rightarrow (A_0)_z = \mathcal{O}_{Z_0,z}$ for all $z \in Z_0$, and set $Z_1 := \operatorname{nBl}_{A_0}(Z_0)$ with blowup morphism $\pi_0 : Z_1 \to Z_0$. Let $A_1 \subseteq \mathcal{O}_{Z_1}$ be a coherent ideal such that $(H\mathcal{O}_{Z_1})_x = \mathcal{O}_{Z_1,x} \Rightarrow (A_1)_x = \mathcal{O}_{Z_1,x}$ for all $x \in Z_1$, and set $Z_2 := \operatorname{nBl}_{A_1}(Z_1)$ with morphism $\pi_1 : Z_2 \to Z_1$. Then there exists a coherent ideal $A \subseteq \mathcal{O}_{Z_0}$ such that:
1. $Z_2 = \operatorname{nBl}_A(Z_0)$, and
2. $H_z = \mathcal{O}_{Z_0,z} \Rightarrow A_z = \mathcal{O}_{Z_0,z}$ for all $z \in Z_0$.

### Proof
Put $U := Z_0 \setminus V(H) = \{z \in Z_0 : H_z = \mathcal{O}_{Z_0,z}\}$. Over $U$, $A_0|_U = \mathcal{O}_U$, so $\operatorname{Bl}_{A_0}(Z_0) \to Z_0$ is an isomorphism over $U$; since $Z_0$ is normal, the normalization morphism $\nu_0 : Z_1 \to \widetilde{Z}_1 := \operatorname{Bl}_{A_0}(Z_0)$ is also an isomorphism over $U$, so $\pi_0$ maps $\pi_0^{-1}(U)$ isomorphically onto $U$. By hypothesis, $A_1|_{\pi_0^{-1}(U)} = \mathcal{O}_{\pi_0^{-1}(U)}$.

First, recall the universal property of normalized blowups: for any normal model $Z$, coherent ideal $J \subseteq \mathcal{O}_Z$, and normal model $Z'$ equipped with a birational morphism $f : Z' \to Z$ (inducing $\mathrm{id}_K$ on function fields), $f$ factors uniquely through $\operatorname{nBl}_J(Z)$ if and only if $J\mathcal{O}_{Z'}$ is invertible. Indeed, on $\widetilde{Z} = \operatorname{Bl}_J(Z)$, $J\mathcal{O}_{\widetilde{Z}} = \mathcal{O}_{\widetilde{Z}}(1)$ is invertible, and pulling back along the birational morphism $\nu : \operatorname{nBl}_J(Z) \to \widetilde{Z}$ sends any local generator $a \in J$ to the same nonzero element $a \in \mathcal{O}_{\operatorname{nBl}_J(Z)} \subset K$, so $J\mathcal{O}_{\operatorname{nBl}_J(Z)} \cong \nu^* \mathcal{O}_{\widetilde{Z}}(1)$ is invertible; hence any $f$ factoring through $\operatorname{nBl}_J(Z)$ makes $J\mathcal{O}_{Z'}$ invertible. Conversely, if $J\mathcal{O}_{Z'}$ is invertible, $f$ factors uniquely through $\widetilde{Z} = \operatorname{Bl}_J(Z)$ by the universal property of blowups, and since $Z'$ is normal and $Z' \to \widetilde{Z}$ is dominant (inducing $\mathrm{id}_K$), this map factors uniquely through the normalization $\operatorname{nBl}_J(Z) \to \widetilde{Z}$.

Applying this to $\pi_0 : Z_1 \to Z_0$, the coherent ideal $\mathcal{L}_0 := A_0 \mathcal{O}_{Z_1} \subseteq \mathcal{O}_{Z_1}$ is invertible and isomorphic to $\nu_0^* \mathcal{O}_{\widetilde{Z}_1}(1)$. Because $\widetilde{Z}_1$ is of finite type over the field $k$, it is Nagata, so the normalization $\nu_0 : Z_1 \to \widetilde{Z}_1$ is finite. Since $\mathcal{O}_{\widetilde{Z}_1}(1)$ is very ample over $Z_0$ and the pullback of a relatively ample invertible sheaf along a finite morphism is relatively ample (EGA II, Prop. 5.1.12), $\mathcal{L}_0$ is $\pi_0$-ample on $Z_1$, and $\pi_0 : Z_1 \to Z_0$ is proper.

Because $Z_0$ is Noetherian, it is covered by finitely many affine opens $V_1, \ldots, V_r$. Applying Serre's global generation theorem for ample invertible sheaves (Hartshorne, II.5.17 / EGA II, Thm. 4.5.5) to the coherent sheaf $A_1$ and the ample invertible sheaf $\mathcal{L}_0$ on each $\pi_0^{-1}(V_j)$ and taking the maximum of the resulting exponents, we obtain an integer $d \ge 1$ such that the canonical counit map
$$\pi_0^* \pi_{0*}(A_1 \otimes_{\mathcal{O}_{Z_1}} \mathcal{L}_0^{\otimes d}) \longrightarrow A_1 \otimes_{\mathcal{O}_{Z_1}} \mathcal{L}_0^{\otimes d}$$
is surjective. Since $\mathcal{L}_0^{\otimes d} = A_0^d \mathcal{O}_{Z_1}$ is an invertible ideal sheaf on the integral scheme $Z_1$, multiplication identifies $A_1 \otimes_{\mathcal{O}_{Z_1}} \mathcal{L}_0^{\otimes d} \xrightarrow{\sim} A_1 \cdot \mathcal{L}_0^{\otimes d} \subseteq \mathcal{O}_{Z_1}$.

Because $\pi_0 : Z_1 \to Z_0$ is proper and birational between integral finite type $k$-varieties and $Z_0$ is normal, $\pi_{0*}\mathcal{O}_{Z_1}$ is a coherent $\mathcal{O}_{Z_0}$-subalgebra of $K$, hence integral over $\mathcal{O}_{Z_0}$, hence equal to $\mathcal{O}_{Z_0}$. Pushing forward $A_1 \cdot \mathcal{L}_0^{\otimes d} \hookrightarrow \mathcal{O}_{Z_1}$ therefore defines a coherent ideal sheaf
$$A' := \pi_{0*}(A_1 \cdot \mathcal{L}_0^{\otimes d}) \subseteq \pi_{0*}\mathcal{O}_{Z_1} = \mathcal{O}_{Z_0}.$$
By surjectivity of the counit map, the image $A'\mathcal{O}_{Z_1}$ of $\pi_0^* A' \to \mathcal{O}_{Z_1}$ satisfies
$$A' \mathcal{O}_{Z_1} = A_1 \cdot \mathcal{L}_0^{\otimes d}.$$
At the generic point $\eta_0$ of $Z_0$ (with unique preimage $\eta_1 \in Z_1$), flat base change to $\operatorname{Spec} K \to Z_0$ gives $A'_{\eta_0} = (A_1 \cdot \mathcal{L}_0^{\otimes d})_{\eta_1} = K \neq 0$; since $Z_0$ is integral, $A'_z \neq 0$ for every $z \in Z_0$. Over $U$, $\pi_0$ is an isomorphism and $(A_1 \cdot \mathcal{L}_0^{\otimes d})|_{\pi_0^{-1}(U)} = \mathcal{O}_{\pi_0^{-1}(U)}$, so $A'|_U = \mathcal{O}_U$.

Now define the coherent ideal
$$A := A' \cdot A_0 \subseteq \mathcal{O}_{Z_0}.$$
Then $A$ is locally nonzero everywhere on $Z_0$, and $A|_U = \mathcal{O}_U \cdot \mathcal{O}_U = \mathcal{O}_U$, giving (2). To establish (1), put $Z'_2 := \operatorname{nBl}_A(Z_0)$ with morphism $\pi' : Z'_2 \to Z_0$:
- **Factorization $Z_2 \to Z'_2$**: On $Z_1$, we have $A\mathcal{O}_{Z_1} = (A'\mathcal{O}_{Z_1})(A_0\mathcal{O}_{Z_1}) = A_1 \cdot \mathcal{L}_0^{\otimes(d+1)}$. Pulling back to $Z_2 = \operatorname{nBl}_{A_1}(Z_1)$ gives
  $$A\mathcal{O}_{Z_2} = (A_1\mathcal{O}_{Z_2}) \cdot (\mathcal{L}_0\mathcal{O}_{Z_2})^{\otimes(d+1)},$$
  which is a product of invertible ideal sheaves on $Z_2$, hence invertible. Since $Z_2$ is normal, $\pi_0 \circ \pi_1 : Z_2 \to Z_0$ factors uniquely through a birational morphism $g : Z_2 \to Z'_2$ inducing $\mathrm{id}_K$.
- **Factorization $Z'_2 \to Z_2$**: On $Z'_2$, $(A'\mathcal{O}_{Z'_2}) \cdot (A_0\mathcal{O}_{Z'_2}) = A\mathcal{O}_{Z'_2}$ is invertible. Applying Lemma 1 at every stalk $\mathcal{O}_{Z'_2, y}$, both $A'\mathcal{O}_{Z'_2}$ and $A_0\mathcal{O}_{Z'_2}$ are invertible. Since $Z'_2$ is normal and $A_0\mathcal{O}_{Z'_2}$ is invertible, $\pi' : Z'_2 \to Z_0$ factors uniquely through a birational morphism $h_1 : Z'_2 \to Z_1 = \operatorname{nBl}_{A_0}(Z_0)$. Pulling back $A'\mathcal{O}_{Z_1} = A_1 \cdot \mathcal{L}_0^{\otimes d}$ along $h_1$ yields
  $$(A_1\mathcal{O}_{Z'_2}) \cdot (\mathcal{L}_0\mathcal{O}_{Z'_2})^{\otimes d} = A'\mathcal{O}_{Z'_2},$$
  which is invertible. Since $(\mathcal{L}_0\mathcal{O}_{Z'_2})^{\otimes d}$ is invertible, Lemma 1 (or multiplying by the inverse fractional ideal) implies $A_1\mathcal{O}_{Z'_2}$ is invertible. Because $Z'_2$ is normal, $h_1$ factors uniquely through a birational morphism $h : Z'_2 \to Z_2 = \operatorname{nBl}_{A_1}(Z_1)$ inducing $\mathrm{id}_K$.

Since $Z_2$ and $Z'_2$ are separated integral schemes and both $h \circ g$ and $g \circ h$ induce $\mathrm{id}_K$ on the generic point, we have $h \circ g = \mathrm{id}_{Z_2}$ and $g \circ h = \mathrm{id}_{Z'_2}$. Hence $Z_2 = Z'_2 = \operatorname{nBl}_A(Z_0)$ inside $K$. $\square$

### Corollary 2.1 (Transitivity of `IsModel`)
If $\operatorname{IsModel}(Y, I, Z_0)$ holds and $Z_1 = \operatorname{nBl}_C(Z_0)$ for a coherent ideal $C$ on $Z_0$ which is the unit ideal wherever $I\mathcal{O}_{Z_0}$ is the unit ideal, then $\operatorname{IsModel}(Y, I, Z_1)$ holds.

### Proof
By Definition `def:c2-j02-exact-zigzags`, $\operatorname{IsModel}(Y, I, Z_0)$ gives a coherent ideal $A_0$ on $Y$, unit off $I$, with $Z_0 = \operatorname{nBl}_{A_0}(Y)$. Applying Lemma 2 with $(Y, I, A_0, C)$ yields a coherent ideal $A$ on $Y$, unit off $I$, with $Z_1 = \operatorname{nBl}_A(Y)$, i.e., $\operatorname{IsModel}(Y, I, Z_1)$. $\square$

---

## Lemma 3 (Boundary parameters in a regular toric chart over a log regular ring)

Let $(W, D)$ be a normal model with coherent ideal $D$ such that $(W, D)$ is log regular. Let $R = \mathcal{O}_{W,w} \in W$ with $D_R \subsetneq R$, let $M_R := \{a \in R \setminus \{0\} : V(a) \subseteq V(D_R)\}$ be the monoid of nonzero $D$-boundary monomials of $R$, and let $M_R^{\mathrm{gp}} := \{a/b : a,b \in M_R\} \subset K^\times$. Let $X'$ be a finite type model over $k$ and $R' \in X'$ a regular local ring dominating $R$ such that $\operatorname{ToricChartOver}(D, R, R')$ holds.

Then there exist $r \ge 1$ and elements $f_1, \ldots, f_r \in M_R^{\mathrm{gp}} \cap R'$ such that:
1. $(f_1)R', \ldots, (f_r)R'$ are pairwise distinct height-$1$ prime ideals of $R'$, and
2. $\sqrt{D R'} = \bigcap_{j=1}^r (f_j) R'$.

In particular, every boundary parameter $z$ of $D R'$ in $R'$ (a generator of a minimal prime ideal of $D R'$) satisfies $(z) R' = (f_j) R'$ for a unique $j \in \{1, \ldots, r\}$.

### Proof

#### Step 3.1: Reduction to a finite set of ratios $T_0$.
By Definition `def:c2-j02-toric-chart`, there is a subset $T \subseteq M_R^{\mathrm{gp}}$ and a prime ideal $\mathfrak{p} \subset R[T]$ such that $R' = (R[T])_{\mathfrak{p}}$ and $\mathfrak{p} \cap R = \mathfrak{m}_R$. Because $X'$ is a finite type $k$-variety, $R'$ is the localization of a finitely generated $k$-subalgebra $A_{\mathrm{ft}} = k[h_1, \ldots, h_N] \subseteq R'$ at $\mathfrak{m}_{R'} \cap A_{\mathrm{ft}}$. Setting $\mathfrak{q}' := \mathfrak{m}_{R'} \cap R[h_1, \ldots, h_N]$, we have $A_{\mathrm{ft}} \subseteq R[h_1, \ldots, h_N] \subseteq R'$ and $\mathfrak{q}' \cap A_{\mathrm{ft}} = \mathfrak{m}_{R'} \cap A_{\mathrm{ft}}$, so $R' = (R[h_1, \ldots, h_N])_{\mathfrak{q}'}$.

Write each $h_i = F_i / G_i$ with $F_i, G_i \in R[T]$ and $G_i \notin \mathfrak{p}$. Let $T_0 \subseteq T$ be the finite set of elements of $T$ occurring in the expressions of $F_1, \ldots, F_N, G_1, \ldots, G_N$, and put $\mathfrak{p}_0 := \mathfrak{p} \cap R[T_0]$. Clearly $(R[T_0])_{\mathfrak{p}_0} \subseteq (R[T])_{\mathfrak{p}} = R'$. Conversely, for each $i$, $F_i, G_i \in R[T_0]$ and $G_i \notin \mathfrak{p}_0$, so $h_i \in (R[T_0])_{\mathfrak{p}_0}$; hence $R[h_1, \ldots, h_N] \subseteq (R[T_0])_{\mathfrak{p}_0}$. Since $\mathfrak{p}_0 (R[T_0])_{\mathfrak{p}_0} \subseteq \mathfrak{p} (R[T])_{\mathfrak{p}} = \mathfrak{m}_{R'}$, every element of $R[h_1, \ldots, h_N] \setminus \mathfrak{q}'$ is a unit in the local ring $(R[T_0])_{\mathfrak{p}_0}$. Therefore $R' = (R[h_1, \ldots, h_N])_{\mathfrak{q}'} \subseteq (R[T_0])_{\mathfrak{p}_0} \subseteq R'$, so
$$R' = (R[T_0])_{\mathfrak{p}_0}, \qquad \mathfrak{p}_0 = \mathfrak{m}_{R'} \cap R[T_0].$$

#### Step 3.2: Structure of $(R, D_R)$ and flatness of $k[P] \to R$.
Set $P := M_R / R^\times$. Because $(W, D)$ is log regular and $D_R \subsetneq R$, $P$ is a nonzero sharp finitely generated saturated monoid; thus $P^{\mathrm{gp}} = M_R^{\mathrm{gp}} / R^\times \cong \mathbb{Z}^d$ is free abelian of rank $d \ge 1$, the log ideal $I_{\mathrm{log}} := (M_R \setminus R^\times)R$ has regular quotient $R / I_{\mathrm{log}}$ of dimension $s := \dim R - d$, and the nontriviality locus of the chart $M_R \to R$ on $\operatorname{Spec} R$ is $V(D_R)$.

Because $P^{\mathrm{gp}}$ is free abelian, the exact sequence $1 \to R^\times \to M_R^{\mathrm{gp}} \to P^{\mathrm{gp}} \to 0$ splits. Fix a group homomorphism $\sigma : P^{\mathrm{gp}} \to M_R^{\mathrm{gp}}$ right-inverse to the quotient map. For every $p \in P$, since $M_R$ is stable under multiplication by $R^\times$, we have $\sigma(p) \in M_R \subset R$, and $I_{\mathrm{log}} = (\sigma(P^+)) R$ where $P^+ := P \setminus \{0\}$.

Let $p_1, \ldots, p_t$ be a finite generating set of $P$ and set $p_0 := p_1 + \cdots + p_t \in P^+$. Then $P^{\mathrm{gp}} = P + \mathbb{Z}_{\le 0} p_0$, so $k[P^{\mathrm{gp}}] = k[P][X^{-p_0}]$. Moreover, we claim that
$$V(D_R) = V(\sigma(p_0)) \quad \text{in } \operatorname{Spec} R, \qquad\text{hence } \sqrt{D_R} = \sqrt{(\sigma(p_0))}.$$
Indeed, $\sigma(p_0) \in M_R$ gives $V(\sigma(p_0)) \subseteq V(D_R)$. Conversely, for any $\mathfrak{q} \in \operatorname{Spec} R$ with $\sigma(p_0) \notin \mathfrak{q}$, every generator $p_a$ divides $p_0$ in $P$, so $\sigma(p_a) \notin \mathfrak{q}$ for all $a$; hence all elements of $P$ map to units in $R_{\mathfrak{q}}$, so the stalk $\overline{\mathcal{M}}_{W, \mathfrak{q}}$ of the log structure induced by the chart $\sigma : P \to R$ is $0$, whence $\mathfrak{q} \notin V(D_R)$.

Next we show that the $k$-algebra homomorphism $k[P] \to R$, $X^p \mapsto \sigma(p)$, is flat. Let $\widehat{R}$ be the $\mathfrak{m}_R$-adic completion of $R$, with residue field $\kappa = R / \mathfrak{m}_R$. Because $k$ is perfect, the field extension $\kappa / k$ is separable, hence formally smooth over $k$ (Matsumura, Thm. 26.9); thus the identity on $\kappa$ lifts to a $k$-algebra embedding $\kappa \hookrightarrow \widehat{R}$ (a coefficient field containing $k$; Matsumura, Thm. 28.3(iii)). Lift a regular system of parameters of $R / I_{\mathrm{log}}$ to $y_1, \ldots, y_s \in \mathfrak{m}_R$.

Since $P$ is sharp and finitely generated in $P^{\mathrm{gp}} \cong \mathbb{Z}^d$, the cone $\sum_{a=1}^t \mathbb{R}_{\ge 0} p_a$ is strictly convex (a nontrivial nonnegative linear relation over $\mathbb{R}$ implies one over $\mathbb{Q}$, hence over $\mathbb{N}$, contradicting $P \cap (-P) = \{0\}$). Hence its dual cone has nonempty interior and contains an integral linear functional $\ell : P^{\mathrm{gp}} \to \mathbb{Z}$ with $\ell(p) > 0$ for all $p \in P^+$. Consequently, for each $n \ge 1$, $\{p \in P : \ell(p) < n\}$ is finite, the ideal filtration $I_n = \{p \in P : \ell(p) \ge n\} \kappa[P]$ is cofinal with the powers of $\mathfrak{m}_P := (P^+) \kappa[P]$, and the $\mathfrak{m}_P$-adic completion of the Noetherian local ring $\kappa[P]_{\mathfrak{m}_P}$ is the formal monoid power series ring $\kappa[[P]]$. In particular, $A_{\mathrm{comp}} := \kappa[[P]][[y_1, \ldots, y_s]]$ is a Noetherian complete local integral domain (ordering $P \subset \mathbb{Z}^d$ lexicographically compatibly with $\ell$) of Krull dimension
$$\dim A_{\mathrm{comp}} = \dim \kappa[P]_{\mathfrak{m}_P} + s = \operatorname{rank}(P^{\mathrm{gp}}) + s = d + s = \dim R = \dim \widehat{R}.$$
Sending $X^p \mapsto \sigma(p)$ and $y_j \mapsto y_j$ defines a continuous local $k$-algebra homomorphism
$$\psi : A_{\mathrm{comp}} = \kappa[[P]][[y_1, \ldots, y_s]] \longrightarrow \widehat{R}.$$
It induces the identity on residue fields $\kappa$ and satisfies $\psi(\mathfrak{m}_{A_{\mathrm{comp}}}) \widehat{R} = (\sigma(P^+), y_1, \ldots, y_s)\widehat{R} = (I_{\mathrm{log}} + (y_1, \ldots, y_s))\widehat{R} = \mathfrak{m}_R \widehat{R} = \mathfrak{m}_{\widehat{R}}$. Hence $\operatorname{gr}_{\mathfrak{m}}(\psi)$ is surjective, so $\psi$ is surjective by completeness of $A_{\mathrm{comp}}$ and separatedness of $\widehat{R}$ (Matsumura, Thm. 8.4). Because $A_{\mathrm{comp}}$ is a Noetherian integral domain and $\dim A_{\mathrm{comp}} = \dim \widehat{R}$, $\ker(\psi) = 0$, so $\psi$ is an isomorphism of $k$-algebras extending $k[P] \to R \to \widehat{R}$.

Now the composite $k[P] \to \kappa[P] \to \kappa[P]_{\mathfrak{m}_P} \to \kappa[[P]] \to \kappa[[P]][[y_1, \ldots, y_s]] \xrightarrow{\sim} \widehat{R}$ is a composition of flat maps (field extension, localization, completion of a Noetherian local ring, formal power series over a Noetherian ring), hence is flat. Since $R \to \widehat{R}$ is faithfully flat, faithful flat descent implies that $k[P] \to R$ is flat.

#### Step 3.3: Monoid saturation, face localization, and base change.
For each $t \in T_0 \subseteq M_R^{\mathrm{gp}}$, write $t = u_t \sigma(\gamma_t)$ with $u_t \in R^\times$ and $\gamma_t \in P^{\mathrm{gp}}$. Let $Q \subseteq P^{\mathrm{gp}}$ be the finitely generated submonoid generated by $P$ and $\{\gamma_t : t \in T_0\}$. Since $u_t \in R^\times \subset R$ and $\sigma(P) \subset R$, we have $R[T_0] = R[\sigma(Q)]$.

Let $\widetilde{Q} := \{q \in P^{\mathrm{gp}} : \exists n \ge 1,\ n q \in Q\}$ be the saturation of $Q$ in $P^{\mathrm{gp}}$. If $v_1, \ldots, v_l$ generate $Q$, then $\widetilde{Q} = (\sum_{j=1}^l \mathbb{R}_{\ge 0} v_j) \cap P^{\mathrm{gp}}$, which is finitely generated by Gordan's Lemma. For any $q \in \widetilde{Q}$ with $n q \in Q$ ($n \ge 1$), we have $\sigma(q)^n = \sigma(nq) \in R[\sigma(Q)] \subseteq R'$; because $R'$ is regular, hence normal, $\sigma(q) \in R'$.

Define $F := \{q \in \widetilde{Q} : \sigma(q) \notin \mathfrak{m}_{R'}\}$. Then $F$ is a face of $\widetilde{Q}$: $0 \in F$, $F$ is closed under addition, and if $q_1, q_2 \in \widetilde{Q}$ satisfy $q_1 + q_2 \in F$ then $\sigma(q_1)\sigma(q_2) \notin \mathfrak{m}_{R'}$, forcing $q_1, q_2 \in F$. In particular, $F$ is generated by the generators of $\widetilde{Q}$ lying in $F$, hence is finitely generated. Set $\widetilde{Q}_F := \widetilde{Q} + (-F) \subseteq P^{\mathrm{gp}}$. Then:
- $\widetilde{Q}_F$ is finitely generated, and $\sigma(\widetilde{Q}_F) \subseteq R'$ (since $\sigma(f) \in (R')^\times$ for all $f \in F$).
- $\widetilde{Q}_F$ is saturated in $P^{\mathrm{gp}}$: if $n q = \tilde{q} - f$ ($\tilde{q} \in \widetilde{Q}, f \in F, n \ge 1$), then $n(q + f) = \tilde{q} + (n-1)f \in \widetilde{Q}$, so $q + f \in \widetilde{Q}$ and hence $q \in \widetilde{Q}_F$.
- The unit group of $\widetilde{Q}_F$ is $(\widetilde{Q}_F)^\times = F^{\mathrm{gp}} = \{q \in \widetilde{Q}_F : \sigma(q) \notin \mathfrak{m}_{R'}\}$: if $q = \tilde{q} - f \in \widetilde{Q}_F$ satisfies $\sigma(q) \notin \mathfrak{m}_{R'}$, then $\sigma(\tilde{q}) = \sigma(q)\sigma(f) \notin \mathfrak{m}_{R'}$, so $\tilde{q} \in F$ and $q \in F^{\mathrm{gp}}$.
- Consequently, $\overline{Q} := \widetilde{Q}_F / F^{\mathrm{gp}}$ is a sharp finitely generated saturated monoid inside $\overline{Q}^{\mathrm{gp}} = P^{\mathrm{gp}} / F^{\mathrm{gp}}$ (note $P \subseteq \widetilde{Q}_F \subseteq P^{\mathrm{gp}} \Rightarrow \widetilde{Q}_F^{\mathrm{gp}} = P^{\mathrm{gp}}$). Saturation implies that $P^{\mathrm{gp}} / F^{\mathrm{gp}}$ is torsion-free, hence free abelian; choosing a group splitting $\tau : P^{\mathrm{gp}} / F^{\mathrm{gp}} \to P^{\mathrm{gp}}$ gives $\tau(\overline{Q}) \subseteq \widetilde{Q}_F$ and a monoid isomorphism $\widetilde{Q}_F \cong \overline{Q} \oplus F^{\mathrm{gp}}$.

Put $\mathfrak{p}_1 := \mathfrak{m}_{R'} \cap R[\sigma(\widetilde{Q}_F)]$. Since $R[\sigma(Q)] \subseteq R[\sigma(\widetilde{Q}_F)] \subseteq R'$ and $\mathfrak{p}_1 \cap R[\sigma(Q)] = \mathfrak{p}_0$, we have
$$R' = (R[\sigma(Q)])_{\mathfrak{p}_0} \subseteq (R[\sigma(\widetilde{Q}_F)])_{\mathfrak{p}_1} \subseteq R', \qquad\text{so } R' = (R[\sigma(\widetilde{Q}_F)])_{\mathfrak{p}_1}.$$

Now consider the natural surjective $R$-algebra map $\mu : R \otimes_{k[P]} k[\widetilde{Q}_F] \to R[\sigma(\widetilde{Q}_F)] \subset K$. Tensoring the inclusion $k[\widetilde{Q}_F] \hookrightarrow k[P^{\mathrm{gp}}] = k[P][X^{-p_0}]$ with the flat $k[P]$-algebra $R$ yields an injection
$$R \otimes_{k[P]} k[\widetilde{Q}_F] \hookrightarrow R \otimes_{k[P]} k[P][X^{-p_0}] \cong R[\sigma(p_0)^{-1}] \subset K$$
factoring through $\mu$. Hence $\mu$ is an isomorphism:
$$R \otimes_{k[P]} k[\widetilde{Q}_F] \xrightarrow{\sim} R[\sigma(\widetilde{Q}_F)].$$

#### Step 3.4: Descent of regularity and freeness of $\overline{Q}$.
By base change of the flat map $k[P] \to R$, the homomorphism $\varphi : k[\widetilde{Q}_F] \to R \otimes_{k[P]} k[\widetilde{Q}_F] \cong R[\sigma(\widetilde{Q}_F)]$ is flat. Put $\mathfrak{q}_1 := \varphi^{-1}(\mathfrak{p}_1) \subset k[\widetilde{Q}_F]$ and $S_1 := k[\widetilde{Q}_F]_{\mathfrak{q}_1}$. Then the induced local homomorphism
$$\varphi_{\mathrm{loc}} : S_1 \longrightarrow (R[\sigma(\widetilde{Q}_F)])_{\mathfrak{p}_1} = R'$$
is faithfully flat. Because $R'$ is regular, $S_1$ is regular (Matsumura, Thm. 23.7(i)).

Under the identification $k[\widetilde{Q}_F] \cong k[F^{\mathrm{gp}}][\overline{Q}]$, every $\bar{q} \in \overline{Q}^+ := \overline{Q} \setminus \{0\}$ satisfies $\tau(\bar{q}) \in \widetilde{Q}_F \setminus F^{\mathrm{gp}}$, so $\sigma(\tau(\bar{q})) \in \mathfrak{m}_{R'}$ and hence $X^{\tau(\bar{q})} \in \mathfrak{q}_1$. Setting $\mathfrak{r} := \mathfrak{q}_1 \cap k[F^{\mathrm{gp}}]$, any element $g = g_0 + g_+ \in \mathfrak{q}_1$ with $g_0 \in k[F^{\mathrm{gp}}]$ and $g_+ \in (\overline{Q}^+)$ has $g_0 = g - g_+ \in \mathfrak{r}$, so
$$\mathfrak{q}_1 = \mathfrak{r} \cdot k[F^{\mathrm{gp}}][\overline{Q}] + (\overline{Q}^+) \cdot k[F^{\mathrm{gp}}][\overline{Q}].$$
Let $B := k[F^{\mathrm{gp}}]_{\mathfrak{r}}$ with maximal ideal $\mathfrak{m}_B = \mathfrak{r} B$ and residue field $L := B / \mathfrak{m}_B$. Since $k[F^{\mathrm{gp}}]$ is a Laurent polynomial ring over $k$, $B$ is a regular local ring; let $a_1, \ldots, a_t \in \mathfrak{r}$ be a regular system of parameters of $B$. Then $S_1 = (B[\overline{Q}])_{\mathfrak{m}_B + (\overline{Q}^+)}$, and the augmentation $\overline{Q}^+ \mapsto 0$ induces a local retraction $\rho : S_1 \twoheadrightarrow B$ splitting the inclusion $\iota : B \hookrightarrow S_1$. Thus $\mathfrak{m}_B / \mathfrak{m}_B^2 \hookrightarrow \mathfrak{m}_{S_1} / \mathfrak{m}_{S_1}^2$ is injective, so $\iota(a_1), \ldots, \iota(a_t)$ are $L$-linearly independent in $\mathfrak{m}_{S_1} / \mathfrak{m}_{S_1}^2$ and therefore form part of a regular system of parameters of the regular local ring $S_1$. Quotienting by $(a_1, \ldots, a_t) S_1 = \mathfrak{m}_B S_1$ yields a regular local ring (Matsumura, Thm. 14.2):
$$S_1 / \mathfrak{m}_B S_1 \cong L[\overline{Q}]_{(\overline{Q}^+)}.$$

Let $r := \operatorname{rank}(\overline{Q}^{\mathrm{gp}})$. Since $p_0 \in P^+$, $\sigma(p_0) \in I_{\mathrm{log}} \subseteq \mathfrak{m}_R \subseteq \mathfrak{m}_{R'}$, so $p_0 \notin F^{\mathrm{gp}}$ and thus $\overline{Q} \neq \{0\}$, giving $r \ge 1$. Let $q_1, \ldots, q_e \in \overline{Q}^+$ be the irreducible elements of $\overline{Q}$ (elements not expressible as a sum of two elements of $\overline{Q}^+$). Every irreducible element belongs to any generating set of $\overline{Q}$, so $e < \infty$, and by strong induction on a strictly positive linear functional $\bar{\ell} : \overline{Q} \to \mathbb{N}$ (which exists since $\overline{Q}$ is sharp and finitely generated), $\{q_1, \ldots, q_e\}$ generates $\overline{Q}$. In the $\overline{Q}$-graded affine $L$-domain $C := L[\overline{Q}]$ with maximal ideal $\mathfrak{n} := (\overline{Q}^+) C$, we have $\mathfrak{n}^2 = \bigoplus_{q \in \overline{Q}^+ + \overline{Q}^+} L \cdot X^q$, so the images of $X^{q_1}, \ldots, X^{q_e}$ form an $L$-basis of $\mathfrak{n} / \mathfrak{n}^2 \cong \mathfrak{m}_{C_{\mathfrak{n}}} / \mathfrak{m}_{C_{\mathfrak{n}}}^2$. On the other hand, $\dim C_{\mathfrak{n}} = \operatorname{ht}(\mathfrak{n}) = \dim C = \operatorname{tr.deg}_L \operatorname{Frac}(L[\overline{Q}^{\mathrm{gp}}]) = r$ (Matsumura, Thm. 5.6). Regularity of $C_{\mathfrak{n}}$ gives $e = r$. Since $q_1, \ldots, q_r$ generate $\overline{Q}^{\mathrm{gp}} \cong \mathbb{Z}^r$, they form a $\mathbb{Z}$-basis of $\overline{Q}^{\mathrm{gp}}$ and hence a free monoid basis of $\overline{Q}$:
$$\overline{Q} = \mathbb{N} q_1 \oplus \cdots \oplus \mathbb{N} q_r \cong \mathbb{N}^r.$$

#### Step 3.5: Identification of the minimal primes of $D R'$.
Set $\tilde{q}_j := \tau(q_j) \in \widetilde{Q}_F$ and $f_j := \sigma(\tilde{q}_j) \in M_R^{\mathrm{gp}} \cap R'$ for $j = 1, \ldots, r$. Then $k[\widetilde{Q}_F] = k[F^{\mathrm{gp}}][X^{\tilde{q}_1}, \ldots, X^{\tilde{q}_r}]$ is a polynomial ring over $k[F^{\mathrm{gp}}]$, and $\mathfrak{q}_1 = \mathfrak{r} \cdot k[\widetilde{Q}_F] + (X^{\tilde{q}_1}, \ldots, X^{\tilde{q}_r})$. In particular, for each $j \in \{1, \ldots, r\}$, $S_1 / (X^{\tilde{q}_j}) S_1$ is a regular local ring, and for $i \neq j$, $X^{\tilde{q}_i}, X^{\tilde{q}_j}$ is a regular sequence in $S_1$.

We examine the closed fiber of $\varphi_{\mathrm{loc}} : S_1 \to R'$. For every $p \in P^+$, $\sigma(p) \in I_{\mathrm{log}} \subseteq \mathfrak{m}_R \subseteq \mathfrak{m}_{R'}$, so $X^p \in \mathfrak{q}_1$. Because $(P^+) k[P]$ is maximal in $k[P]$ (with quotient $k$) and $1 \notin \mathfrak{q}_1$, we have $\mathfrak{q}_1 \cap k[P] = (P^+) k[P]$. Therefore the closed fiber of $\varphi_{\mathrm{loc}}$ is a localization of
$$(R \otimes_{k[P]} k[\widetilde{Q}_F]) \otimes_{k[\widetilde{Q}_F]} \kappa(\mathfrak{q}_1) \cong R \otimes_{k[P]} \kappa(\mathfrak{q}_1) \cong (R / I_{\mathrm{log}}) \otimes_k \kappa(\mathfrak{q}_1).$$
Now $R / I_{\mathrm{log}}$ is a regular local ring which is a localization of a finitely generated $k$-algebra $B_0$ at a prime ideal $\mathfrak{n}_0$. Because $k$ is perfect, regularity of $(B_0)_{\mathfrak{n}_0}$ implies smoothness of $B_0$ over $k$ on a Zariski open neighborhood $\operatorname{Spec}((B_0)_g)$ of $\mathfrak{n}_0$ (by the Jacobian criterion / separability of $\kappa(\mathfrak{n}_0)/k$; Matsumura, Thms. 25.2, 26.9, 30.3–30.5). Since $\kappa(\mathfrak{q}_1)$ is a finitely generated field extension of $k$, base change along $\operatorname{Spec}(\kappa(\mathfrak{q}_1)) \to \operatorname{Spec}(k)$ gives a smooth, hence regular and Noetherian, $\kappa(\mathfrak{q}_1)$-algebra $(B_0)_g \otimes_k \kappa(\mathfrak{q}_1)$. Localizing yields that the closed fiber $R' / \mathfrak{m}_{S_1} R'$ is a regular local ring.

For each $j \in \{1, \ldots, r\}$, the base change $S_1 / (X^{\tilde{q}_j}) S_1 \to R' / (f_j) R'$ is a flat local homomorphism from a regular local ring whose closed fiber is again $R' / \mathfrak{m}_{S_1} R'$, hence regular. By Matsumura, Thm. 23.7(ii), $R' / (f_j) R'$ is a regular local ring, and in particular an integral domain. Since $0 \neq f_j \in \mathfrak{m}_{R'}$ and $R'$ is a domain, $(f_j) R'$ is a height-$1$ prime ideal of $R'$. For $i \neq j$, flatness of $S_1 \to R'$ implies that $f_i, f_j$ is a regular sequence in $R'$, so $\operatorname{ht}((f_i, f_j) R') = 2$, whence $(f_i) R' \neq (f_j) R'$. This proves (1).

Finally, write $p_0 \in P \subseteq \widetilde{Q}_F = (\bigoplus_{j=1}^r \mathbb{N} \tilde{q}_j) \oplus F^{\mathrm{gp}}$ as
$$p_0 = \sum_{j=1}^r c_j \tilde{q}_j + \gamma, \qquad c_j \in \mathbb{N},\ \gamma \in F^{\mathrm{gp}}.$$
For every $j \in \{1, \ldots, r\}$, since $-\tilde{q}_j \in P^{\mathrm{gp}} = P + \mathbb{Z}_{\le 0} p_0$, there exists an integer $N \ge 1$ such that $N p_0 - \tilde{q}_j \in P \subseteq \widetilde{Q}_F$. Projecting to $\overline{Q} = \bigoplus_{l=1}^r \mathbb{N} q_l$ gives $N c_j - 1 \ge 0$, so $c_j \ge 1$ for all $j = 1, \ldots, r$. Applying $\sigma$ yields
$$\sigma(p_0) = \sigma(\gamma) \prod_{j=1}^r f_j^{c_j} \qquad \text{with } \sigma(\gamma) \in (R')^\times \text{ and } c_1, \ldots, c_r \ge 1.$$
By Step 3.2, $\sqrt{D_R} = \sqrt{(\sigma(p_0))}$ in $R$, hence $\sqrt{D R'} = \sqrt{(\sigma(p_0) R')} = \sqrt{(f_1^{c_1} \cdots f_r^{c_r}) R'} = \bigcap_{j=1}^r (f_j) R'$. This proves (2). Since $(f_1)R', \ldots, (f_r)R'$ are distinct height-$1$ primes, they are precisely the minimal primes of $D R'$ in $R'$; thus any boundary parameter $z$ of $D R'$ in $R'$ satisfies $(z) R' = (f_j) R'$ for a unique $j$. $\square$

---

## Lemma 4 (Preservation of `ToricChartOver` under boundary-parameter blowups)

Let $(W, D)$ be log regular, and let $X_i$ be a regular normal finite type model with a birational morphism $\pi_i : X_i \to W$ such that $D\mathcal{O}_{X_i}$ has snc support and $\operatorname{ToricChartOver}(D, R, R')$ holds for every dominated pair $R \in W$, $R' \in X_i$. Let $C_i$ be a regular centre on $X_i$ which, at every point of its support, is generated by $s \ge 2$ distinct boundary parameters for $D\mathcal{O}_{X_i}$, and set $X_{i+1} := \operatorname{nBl}_{C_i}(X_i)$. Then $\operatorname{ToricChartOver}(D, R, R'')$ holds for every dominated pair $R \in W$, $R'' \in X_{i+1}$.

### Proof
First we verify that $\operatorname{Bl}_{C_i}(X_i)$ is regular, so that $X_{i+1} = \operatorname{nBl}_{C_i}(X_i) = \operatorname{Bl}_{C_i}(X_i)$. Let $R' \in X_i$. If $(C_i)_{R'} = R'$, then $\operatorname{Bl}_{C_i}(\operatorname{Spec} R') = \operatorname{Spec} R'$ is regular. Otherwise, $(C_i)_{R'} = (z_1, \ldots, z_s) R'$ where $z_1, \ldots, z_s$ ($s \ge 2$) are distinct boundary parameters for $D R'$ in the regular local ring $R'$ (in particular, $z_1, \ldots, z_s$ form part of a regular system of parameters of $R'$ and $R'/(z_1, \ldots, z_s)R'$ is regular). For each $j \in \{1, \ldots, s\}$, consider the $R'$-algebra
$$B_j := R'[u_l : l \neq j] / (z_l - z_j u_l : l \neq j).$$
For any prime ideal $\mathfrak{M} \subset B_j$:
- If $z_j \notin \mathfrak{M}$, then $(B_j)_{\mathfrak{M}}$ is a localization of $B_j[z_j^{-1}] \cong R'[z_j^{-1}]$, hence regular.
- If $z_j \in \mathfrak{M}$, then $z_l = z_j u_l \in \mathfrak{M}$ for all $l \neq j$, so $\mathfrak{q} := \mathfrak{M} \cap R'$ contains $(z_1, \ldots, z_s) R'$. Because $R'/(z_1, \ldots, z_s)R'$ is regular, $z_1, \ldots, z_s$ extend to a regular system of parameters $z_1, \ldots, z_s, w_1, \ldots, w_t$ of $R'_{\mathfrak{q}}$. Let $\widetilde{B}_j := R'_{\mathfrak{q}}[u_l : l \neq j]$ and let $\widetilde{\mathfrak{M}}$ be the preimage of $\mathfrak{M}(B_j)_{\mathfrak{M}}$ in $\widetilde{B}_j$. The local homomorphism $R'_{\mathfrak{q}} \to (\widetilde{B}_j)_{\widetilde{\mathfrak{M}}}$ is flat with regular fiber $(\kappa(\mathfrak{q})[u_l : l \neq j])_{\widetilde{\mathfrak{M}}/\mathfrak{q}\widetilde{B}_j}$. Lifting a regular system of parameters $v_1, \ldots, v_h$ of this fiber to $\widetilde{\mathfrak{M}}$, the dimension formula for flat local homomorphisms (Matsumura, Thm. 15.1) shows that $z_1, \ldots, z_s, w_1, \ldots, w_t, v_1, \ldots, v_h$ is a regular system of parameters of the regular local ring $(\widetilde{B}_j)_{\widetilde{\mathfrak{M}}}$. In the cotangent space $\widetilde{\mathfrak{M}} / \widetilde{\mathfrak{M}}^2$ over $\kappa(\widetilde{\mathfrak{M}})$, the images of $z_l - z_j u_l$ ($l \neq j$) are $\overline{z}_l - \alpha_l \overline{z}_j$ (where $\alpha_l \in \kappa(\widetilde{\mathfrak{M}})$ is the residue class of $u_l$). Since $\overline{z}_1, \ldots, \overline{z}_s$ are $\kappa(\widetilde{\mathfrak{M}})$-linearly independent, the elements $\{\overline{z}_l - \alpha_l \overline{z}_j : l \neq j\}$ together with $\overline{z}_j$ are $\kappa(\widetilde{\mathfrak{M}})$-linearly independent. Therefore $z_l - z_j u_l$ ($l \neq j$) form part of a regular system of parameters of $(\widetilde{B}_j)_{\widetilde{\mathfrak{M}}}$, so $(B_j)_{\mathfrak{M}}$ is a regular local ring (hence a domain) in which $z_j \neq 0$.

Thus $B_j$ is regular and $z_j$ is a non-zerodivisor in $B_j$, giving $B_j \hookrightarrow B_j[z_j^{-1}] \cong R'[z_j^{-1}] \subset K$. Its image in $K$ is the affine blowup chart $A_j := R'[z_l / z_j : l \neq j]$, so $B_j \xrightarrow{\sim} A_j$ is regular. Hence $\operatorname{Bl}_{C_i}(X_i)$ is regular, therefore normal, so $X_{i+1} = \operatorname{nBl}_{C_i}(X_i) = \operatorname{Bl}_{C_i}(X_i)$.

Now let $R \in W$ and $R'' \in X_{i+1}$ with $R''$ dominating $R$. Because $\tau_i : X_{i+1} \to X_i$ is a morphism of models, $R''$ dominates a unique point $R' \in X_i$, and $R'$ dominates its image $R_W \in W$ under $\pi_i$. By transitivity of domination, $R''$ dominates both $R$ and $R_W$ in $W$; because $W$ is separated (by the valuative criterion of separatedness, extending $R''$ to a valuation ring of $K$), we must have $R_W = R$. Thus $R'$ dominates $R$, so by hypothesis $\operatorname{ToricChartOver}(D, R, R')$ holds: $R' = (R[T])_{\mathfrak{p}}$ for a subset $T \subseteq M_R^{\mathrm{gp}}$ and a prime $\mathfrak{p} \subset R[T]$ with $\mathfrak{p} \cap R = \mathfrak{m}_R$.

- **Case 1**: $(C_i)_{R'} = R'$ (which includes the case $D_R = R$, since then $D R' = R'$ has no boundary parameters). Then $\tau_i$ is an isomorphism over $\operatorname{Spec} R'$, so $R'' = R'$, and $\operatorname{ToricChartOver}(D, R, R'')$ holds with the same $T$ and $\mathfrak{p}$.
- **Case 2**: $(C_i)_{R'} \subsetneq R'$. Then $D R' \subsetneq R'$, hence $D_R \subsetneq R$. By hypothesis, $(C_i)_{R'} = (z_1, \ldots, z_s) R'$ where $z_1, \ldots, z_s$ ($s \ge 2$) are distinct boundary parameters for $D R'$ in $R'$. By Lemma 3, each $z_l$ satisfies $(z_l) R' = (f_l) R'$ for some $f_l \in M_R^{\mathrm{gp}} \cap R'$. Therefore
  $$(C_i)_{R'} = (f_1, \ldots, f_s) R'.$$
  Since $X_{i+1} = \operatorname{Bl}_{C_i}(X_i)$ and $R''$ dominates $R'$, $R''$ belongs to one of the affine blowup charts $\operatorname{Spec} R'[f_1/f_j, \ldots, f_s/f_j]$ ($j \in \{1, \ldots, s\}$), i.e., there exists a prime ideal $\mathfrak{q}$ of $R'[f_1/f_j, \ldots, f_s/f_j]$ with $\mathfrak{q} \cap R' = \mathfrak{m}_{R'}$ such that
  $$R'' = \left(R'\left[\frac{f_1}{f_j}, \ldots, \frac{f_s}{f_j}\right]\right)_{\mathfrak{q}}.$$
  Set $T' := T \cup \{f_1/f_j, \ldots, f_s/f_j\}$. Since $M_R$ is closed under multiplication, $M_R^{\mathrm{gp}}$ is a subgroup of $K^\times$, so every $f_l / f_j$ is a ratio $a/b$ of nonzero boundary monomials of $R$; hence $T' \subseteq M_R^{\mathrm{gp}}$. Letting $S := R[T] \setminus \mathfrak{p}$, we have $R' = S^{-1} R[T]$ and therefore, inside $K$,
  $$R'\left[\frac{f_1}{f_j}, \ldots, \frac{f_s}{f_j}\right] = (S^{-1} R[T])\left[\frac{f_1}{f_j}, \ldots, \frac{f_s}{f_j}\right] = S^{-1}(R[T']).$$
  Put $\mathfrak{p}' := \mathfrak{q} \cap R[T']$. Then $\mathfrak{p}'$ is a prime ideal of $R[T']$ disjoint from $S$, so transitivity of localization gives
  $$R'' = (S^{-1} R[T'])_{\mathfrak{q}} = (R[T'])_{\mathfrak{p}'},$$
  and $\mathfrak{p}' \cap R = \mathfrak{q} \cap R = (\mathfrak{q} \cap R') \cap R = \mathfrak{m}_{R'} \cap R = \mathfrak{m}_R$. Thus $\operatorname{ToricChartOver}(D, R, R'')$ holds. $\square$

---

## Proof of Theorem `thm:c2-j02-wall-side-full`

### Step 1: Barycentric tower over $(X, D\mathcal{O}_X)$
Since $W$ is a normal finite type model and $J$ is a coherent ideal on $W$, $X = \operatorname{nBl}_J(W)$ is a normal finite type model with blowup morphism $\pi_0 : X \to W$. Since $D$ is a coherent ideal on $W$ (locally containing a nonzero generator) and $\pi_0$ is birational, the pullback $D_X := D\mathcal{O}_X = \operatorname{im}(\pi_0^* D \to \mathcal{O}_X)$ is a coherent ideal on $X$ (locally containing a nonzero generator, as nonzero elements of $\mathcal{O}_{W,w} \subset K$ remain nonzero in $\mathcal{O}_{X,x} \subset K$). By hypothesis, $X$ is regular and $D_X = D\mathcal{O}_X$ has snc support.

Applying Theorem `thm:c2-j02-barycentric-full` to $(X, D_X)$, we obtain an integer $n \ge 0$, models $X_0, \ldots, X_n$ with $X_0 = X$, coherent ideals $C_0, \ldots, C_{n-1}$ on $X_0, \ldots, X_{n-1}$ with
$$X_{i+1} = \operatorname{nBl}_{C_i}(X_i) \qquad (0 \le i < n),$$
an integer $m \ge 0$, and an injective complete listing $\xi : \{1, \ldots, m\} \to X_n$ of the boundary components of $D_X \mathcal{O}_{X_n}$ such that:
- for every $0 \le i < n$, $C_i$ is a regular centre on $X_i$, and at every point of its support it is generated by at least two distinct boundary parameters for $D_X \mathcal{O}_{X_i}$ (in particular, $(D_X \mathcal{O}_{X_i})_x = \mathcal{O}_{X_i,x} \Rightarrow (C_i)_x = \mathcal{O}_{X_i,x}$);
- for every $0 \le i \le n$, $X_i$ is normal and regular, $D_X \mathcal{O}_{X_i}$ is coherent, and its support is snc;
- $\operatorname{SncSimplicial}(X_n, D_X \mathcal{O}_{X_n}, \xi)$ holds.

Let $\tau_i : X_{i+1} \to X_i$ be the blowup morphism ($0 \le i < n$) and $\pi_i := \pi_0 \circ \tau_0 \circ \cdots \circ \tau_{i-1} : X_i \to W$. For any $x \in X_i$ with images $x_0 \in X_0$ and $w = \pi_0(x_0) = \pi_i(x) \in W$,
$$(D_X \mathcal{O}_{X_i})_x = (D_X)_{x_0} \cdot \mathcal{O}_{X_i,x} = (D_w \cdot \mathcal{O}_{X_0, x_0}) \cdot \mathcal{O}_{X_i, x} = D_w \cdot \mathcal{O}_{X_i, x} = (D \mathcal{O}_{X_i})_x,$$
so $D_X \mathcal{O}_{X_i} = D \mathcal{O}_{X_i}$ for every $0 \le i \le n$.

### Step 2: Propagation of the support hypothesis (S3)
By $\operatorname{IsModel}(Y, I, W)$, there is a blowup morphism $\rho : W \to Y$. For any $0 \le i \le n$ and any $x \in X_i$, put $w := \pi_i(x) \in W$ and $y := \rho(w) \in Y$. Then $\mathcal{O}_{X_i, x}$ dominates $\mathcal{O}_{W, w}$, and
$$(I\mathcal{O}_{X_i})_x = I_y \cdot \mathcal{O}_{X_i, x} = (I_y \cdot \mathcal{O}_{W, w}) \cdot \mathcal{O}_{X_i, x} = (I\mathcal{O}_W)_w \cdot \mathcal{O}_{X_i, x}.$$
Suppose $(I\mathcal{O}_{X_i})_x = \mathcal{O}_{X_i, x}$. If $(I\mathcal{O}_W)_w$ were a proper ideal of $\mathcal{O}_{W,w}$, then $(I\mathcal{O}_W)_w \subseteq \mathfrak{m}_{W,w} \subseteq \mathfrak{m}_{X_i,x}$, giving $(I\mathcal{O}_{X_i})_x \subseteq \mathfrak{m}_{X_i,x} \subsetneq \mathcal{O}_{X_i,x}$, a contradiction. Hence $(I\mathcal{O}_W)_w = \mathcal{O}_{W,w}$. By hypothesis (S3), this implies $D_w = \mathcal{O}_{W,w}$, and therefore $(D\mathcal{O}_{X_i})_x = D_w \cdot \mathcal{O}_{X_i,x} = \mathcal{O}_{X_i,x}$. Thus, for every $0 \le i \le n$ and every $x \in X_i$,
$$(I\mathcal{O}_{X_i})_x = \mathcal{O}_{X_i,x} \ \Longrightarrow\ (D\mathcal{O}_{X_i})_x = \mathcal{O}_{X_i,x}. \tag{$\dagger$}$$

### Step 3: Inductive properties along the tower $X_0, \ldots, X_n$
We prove by induction on $i \in \{0, \ldots, n\}$ that:
- **(a)** There exists a coherent ideal $J_i$ on $W$, unit off $D$, such that $X_i = \operatorname{nBl}_{J_i}(W)$.
- **(b)** $\operatorname{IsModel}(Y, I, X_i)$ holds.
- **(c)** For every dominated pair $R \in W$, $R' \in X_i$, $\operatorname{ToricChartOver}(D, R, R')$ holds.

**Base case ($i = 0$):**
- **(a)** Take $J_0 := J$, which by hypothesis is coherent on $W$, unit off $D$, with $X_0 = X = \operatorname{nBl}_J(W)$.
- **(b)** By hypothesis (S3) and the fact that $J$ is unit off $D$, $(I\mathcal{O}_W)_w = \mathcal{O}_{W,w} \Rightarrow D_w = \mathcal{O}_{W,w} \Rightarrow J_w = \mathcal{O}_{W,w}$. Since $\operatorname{IsModel}(Y, I, W)$ holds and $X_0 = \operatorname{nBl}_J(W)$, Corollary 2.1 yields $\operatorname{IsModel}(Y, I, X_0)$.
- **(c)** Holds directly by hypothesis on $X = X_0$.

**Inductive step ($i \to i+1$, for $0 \le i < n$):**
Assume (a), (b), (c) hold for $i$.
- **(a)** We have $X_i = \operatorname{nBl}_{J_i}(W)$ with $J_i$ unit off $D$, and $X_{i+1} = \operatorname{nBl}_{C_i}(X_i)$ with $C_i$ unit off $D\mathcal{O}_{X_i}$. Applying Lemma 2 with $(W, D, J_i, C_i)$ yields a coherent ideal $J_{i+1}$ on $W$, unit off $D$, such that $X_{i+1} = \operatorname{nBl}_{J_{i+1}}(W)$.
- **(b)** By ($\dagger$) and the fact that $C_i$ is unit off $D\mathcal{O}_{X_i}$, $(I\mathcal{O}_{X_i})_x = \mathcal{O}_{X_i,x} \Rightarrow (D\mathcal{O}_{X_i})_x = \mathcal{O}_{X_i,x} \Rightarrow (C_i)_x = \mathcal{O}_{X_i,x}$. Since $\operatorname{IsModel}(Y, I, X_i)$ holds by induction and $X_{i+1} = \operatorname{nBl}_{C_i}(X_i)$, Corollary 2.1 yields $\operatorname{IsModel}(Y, I, X_{i+1})$.
- **(c)** Since $X_i$ is regular with $D\mathcal{O}_{X_i}$ snc, $C_i$ is a regular centre generated at every point of its support by at least two distinct boundary parameters for $D\mathcal{O}_{X_i}$, and (c) holds for $i$, Lemma 4 gives $\operatorname{ToricChartOver}(D, R, R'')$ for every dominated pair $R \in W$, $R'' \in X_{i+1}$.

This completes the induction.

### Step 4: Monomial realization of $X_n$ over $W$
Consider $X_n = \operatorname{nBl}_{J_n}(W)$ from Step 3(a). By hypothesis, $W$ is normal, $D$ is coherent, and $(W, D)$ is log regular. By Step 3(a), $J_n$ is a coherent ideal on $W$ with $D_w = \mathcal{O}_{W,w} \Rightarrow (J_n)_w = \mathcal{O}_{W,w}$. By Step 1, $X_n$ is regular. By Step 3(c), $\operatorname{ToricChartOver}(D, R, R')$ holds for every $R' \in X_n$ dominating $R \in W$.

Therefore Theorem `thm:c2-j02-local-toric-realization-full` applies to $(W, D, J_n, X_n)$ and produces a coherent $D$-monomial ideal $M$ on $W$ such that
$$X_M := \operatorname{nBl}_M(W) = X_n.$$
Define the coherent ideal
$$B := D\mathcal{O}_{X_M} = D\mathcal{O}_{X_n}$$
on $X_M = X_n$, and keep the integer $m \ge 0$ and injective listing $\xi : \{1, \ldots, m\} \to X_M = X_n$ from Step 1.

### Step 5: Verification of Outputs (1)–(7)

1. **$M$ is coherent on $W$ and $D$-monomial**: Directly from Theorem `thm:c2-j02-local-toric-realization-full` in Step 4.
2. **$\operatorname{Zigzag}_{Y,I}(X_M, X)$**: Define the finite sequence $V_k := X_{n-k}$ for $k = 0, 1, \ldots, n$, so $V_0 = X_n = X_M$ and $V_n = X_0 = X$. Every vertex $V_k = X_{n-k}$ is regular (Step 1) and satisfies $\operatorname{IsModel}(Y, I, V_k)$ (Step 3(b)), including when $n = 0$ (length-zero sequence, allowed by Definition `def:c2-j02-exact-zigzags`, with endpoint $X_M = X$ regular and satisfying $\operatorname{IsModel}(Y, I, X)$). For each adjacent pair $(V_k, V_{k+1}) = (X_{n-k}, X_{n-k-1})$ ($0 \le k < n$), we have
   $$V_k = \operatorname{nBl}_{C_{n-k-1}}(V_{k+1}),$$
   where $C_{n-k-1}$ is a regular centre on the lower vertex $V_{k+1} = X_{n-k-1}$ (Step 1) and is the unit ideal wherever $I\mathcal{O}_{V_{k+1}}$ is the unit ideal (by ($\dagger$) in Step 2 and the fact that $C_{n-k-1}$ is unit off $D\mathcal{O}_{V_{k+1}}$). Hence $\operatorname{Zigzag}_{Y,I}(X_M, X)$ holds.
3. **$\operatorname{SncSimplicial}(X_M, B, \xi)$**: Directly from Step 1, since $X_M = X_n$ and $B = D\mathcal{O}_{X_n} = D_X \mathcal{O}_{X_n}$.
4. **$\operatorname{IsModel}(Y, I, X_M)$**: Directly from Step 3(b) at $i = n$, since $X_M = X_n$.
5. **$B$ is the unit ideal wherever $I\mathcal{O}_{X_M}$ is the unit ideal**: Directly from ($\dagger$) in Step 2 at $i = n$, since $B = D\mathcal{O}_{X_M}$.
6. **At every point $R \in X_M$, $B(R) = (D\mathcal{O}_{X_M})(R)$**: Immediate from the definition $B = D\mathcal{O}_{X_M}$.
7. **Double-pullback identity for arbitrary local subalgebras dominating $X_M$**: Let $R \subset K$ be any local subalgebra dominating some point $R_0 \in X_M$. Because $X_M$ is separated, $R_0$ is the unique centre of $R$ on $X_M$ (extending $R$ to a valuation ring of $K$ and applying the valuative criterion of separatedness), so by definition
   $$(\operatorname{pull}_{X_M} B)(R) = B(R_0) \cdot R.$$
   Let $\pi_M : X_M = \operatorname{nBl}_M(W) \to W$ be the blowup morphism, and let $R_W \in W$ be the unique centre of $R_0$ on $W$ (so $R_W \subseteq R_0$ and $\mathfrak{m}_{R_W} = \mathfrak{m}_{R_0} \cap R_W$). Since $R$ dominates $R_0$, we have $R_W \subseteq R_0 \subseteq R$ and $\mathfrak{m}_R \cap R_W = (\mathfrak{m}_R \cap R_0) \cap R_W = \mathfrak{m}_{R_0} \cap R_W = \mathfrak{m}_{R_W}$, so $R$ dominates $R_W$. Because $W$ is separated, $R_W$ is the unique centre of $R$ on $W$, whence
   $$(\operatorname{pull}_W D)(R) = D(R_W) \cdot R.$$
   By (6), $B(R_0) = (D\mathcal{O}_{X_M})(R_0) = D(R_W) \cdot R_0$. Because $R_W \subseteq R_0 \subseteq R$, we have $(D(R_W) \cdot R_0) \cdot R = D(R_W) \cdot R$ (the containment $\supseteq$ is immediate since $1 \in R_0$, and $\subseteq$ holds because $r_0 r \in R$ for all $r_0 \in R_0, r \in R$). Therefore
   $$(\operatorname{pull}_{X_M} B)(R) = B(R_0) \cdot R = (D(R_W) \cdot R_0) \cdot R = D(R_W) \cdot R = (\operatorname{pull}_W D)(R).$$

All seven conclusions hold, completing the proof of Theorem `thm:c2-j02-wall-side-full`. $\blacksquare$

