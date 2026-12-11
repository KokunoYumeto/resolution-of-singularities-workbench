# Blind Independent Derivation D_15: `thm:c3-simultaneous-successor` (C6 11.25)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `a9cc68f77ea38ba8cacd4b2fb1d3618e947b07ce68da2472f92dde268961290c`
- Blind derivation SHA-256: `20529fe59b387f279d3c401b620a4818ba78f32679ac7fc244a39f8816846ae7`
- Verdict: `proved`
- Dependencies used: lem:c3-initial-model, prop:c3-first-tail, cor:c3-special-resolution, thm:c3-conductor-step, thm:c3-component-gluing, lem:c3-enlarged-ratio, lem:c3-restore-labels, lem:c3-scheme-models, prop:c3-trace-frame, prop:c3-residue-point, thm:c3-star-compose, cor:c3-star-open, Cohen structure theorem for complete Noetherian local domains, Existence of a divisorial valuation dominating a Noetherian local domain of dimension >= 1, Kato fan monoid ideal extension for Zariski log regular schemes

## Obstructions / Notes

No gap or obstruction found. Note: the earlier chapter prefix defining Theorem `thm:c3-scalar-induction` ($\mathrm P_m$) and stating the log blowup calculus (`thm:c3-star-compose`, `cor:c3-star-open`, `thm:c3-star-resolution`) was truncated in the input packet; their exact content is unambiguously determined by Lemma `lem:c3-initial-model`, Proposition `prop:c3-first-tail`, Lemma `lem:c3-enlarged-ratio`, and the opening paragraph of "The simultaneous divisor induction". In addition to citing `cor:c3-star-open`, the proof includes a self-contained monoid-ideal verification on the Kato fan of $V_s^1$ for extending the log blowup $N''' \to N$ to $V_s^* \to V_s^1$, as well as an explicit Cohen-structure-theorem verification for characteristic-zero branches $E \in D_0$ with $\ker(\Lambda \to K_H) \neq 0$.

## Independent Proof

## Proof of Theorem `thm:c3-simultaneous-successor`

We prove first that if $\mathrm P_m$ holds over all Cohen power series bases, then $\mathrm P_{m+1}$ holds over all Cohen power series bases, and then deduce the relative and absolute assertions for every finite number of labels from the unlabeled assertion $\mathrm P_0$.

---

### Part 1: Proof of $\mathrm P_m \implies \mathrm P_{m+1}$

Assume that $\mathrm P_m$ holds over all Cohen power series bases. Let $F = (X, \pi)$ be an admissible frame over a Cohen power series base $\Lambda$ (with $\Lambda \hookrightarrow K = \operatorname{Frac}(\mathcal O_X)$), equipped with $m+1$ labels $D_0, D_1, \dots, D_m$ (finite sets of prime divisors off $V(\pi)$ whose reduced union is snc off $V(\pi)$ with at most one branch per label at each point off $V(\pi)$, allowing a prime divisor to belong to multiple labels), a finite list of admissible ideals $I_i$ on $X$, admissible ratio ideals $a, b$ on $X$, two levels, and a prescribed open $V_s$ (of a model of $X$, with principal boundary and log regular/snc with all $m+1$ labels and the label condition) whose tube contains a neighborhood of the outer ratio region. Write $D_0$ for the first label and $D_1, \dots, D_m$ for the tail.

#### Step 1. Initial reduction and first application to the tail
By **Lemma `lem:c3-initial-model`** applied for $m+1$ labels, to prove $\mathrm P_{m+1}$ we may assume that $a, b, \pi$ and every ideal $I_i$ in the given list are principal on $X$, and that the two levels are $n_0/r$ and $n'/r$ for integers
$$
r \ge 1, \qquad 0 \le n_0 < n_1 < n_2 < n_3 < n'.
$$
Write $C_n = \{|a| \le \exp(-n/r)|b|\}$ on the sphere of $(X, \pi)$, so that
$$
C_{n'} \subset C_{n_3} \subset C_{n_2} \subset C_{n_1} \subset C_{n_0},
$$
and the tube of $V_s$ contains a neighborhood of $C_{n_0}$. Note that because $\pi$ and every $I_i$ are principal on $X$, their pullbacks are automatically principal on every model of $X$ dominating $X$.

Since $\mathrm P_m$ holds, **Proposition `prop:c3-first-tail`** yields:
1. a log blowup $V_s^0 \to V_s$ with all $m+1$ labels that is snc and principalizes $a^r + b^r \pi^{n_2}$;
2. a log blowup $V_s^1 \to V_s^0$ for the tail $D_1, \dots, D_m$;
3. a global model $W_a \to X$ that is snc with the tail $D_1, \dots, D_m$ (with principal boundary $\pi$, since $W_a$ dominates $X$) and separates all branches of $D_0$ (i.e., the strict transforms of distinct members of $D_0$ are disjoint on $W_a$);
4. a common open $V$ of $V_s^1$ and $W_a$ that is snc with all $m+1$ labels (with the label condition), principalizes the level ideal $a^r + b^r \pi^{n_2}$, and has tube containing a neighborhood of $C_{n_1}$;
5. the open subset $N = V[n_2] \subset V$, whose tube contains a neighborhood of $C_{n_3}$.

#### Step 2. Simultaneous lifting along $D_0$
We verify all hypotheses of **Theorem `thm:c3-component-gluing`** for $W = W_a$ and $N = V[n_2]$:
- *Hypotheses on $W_a$*: The strict transforms of distinct members of $D_0$ are disjoint on $W_a$, the boundary $\pi$ is principal on $W_a$, and the tail labels $D_1, \dots, D_m$ are snc with the boundary at boundary points of $W_a$ (by Step 1).
- *Component data of **Theorem `thm:c3-conductor-step`***:
  - $W_a \to X$ and $V \subset W_a$ satisfy the hypotheses of Proposition `prop:c3-trace-frame` ($V$ has principal boundary and is snc with all $m+1$ labels at boundary points), $a, b, \pi$ are principal on $X$ with $a, b$ admissible, $r > 0$, $0 \le n_1 < n_2$, $a^r + b^r \pi^{n_2}$ is principal on $V$, and $\operatorname{tube}(V)$ contains a neighborhood of $C_{n_1} = \{|a| \le \exp(-n_1/r)|b|\}$.
  - *Characteristic-$p$ branch resolution (condition 2 of Theorem `thm:c3-conductor-step`)*: Holds unconditionally by **Corollary `cor:c3-special-resolution`**.
  - *Characteristic-$0$ branch resolution (condition 1 of Theorem `thm:c3-conductor-step`)*: Let $E \in D_0$ be a branch whose residue field $K_H$ has characteristic $0$, with closure $H \subset W_a$ and normalization $\widetilde H$. By **Proposition `prop:c3-trace-frame`**, $(\widetilde H, \pi_{\widetilde H})$ is a realized admissible frame over $\Lambda$ with the $m$ trace labels. Let $\mathfrak q = \ker(\Lambda \to K_H)$. If $\mathfrak q = (0)$, then $\Lambda \hookrightarrow K_H$ is already a Cohen power series base. If $\mathfrak q \neq (0)$, then $A = \Lambda / \mathfrak q$ is a complete Noetherian local domain of characteristic $0$ with the same residue field $k$ as $\Lambda$ (hence finite $p$-degree if $\operatorname{char} k = p$). By the Cohen structure theorem for complete Noetherian local domains:
    - if $\operatorname{char} k = p$, extending $p \in \mathfrak m_A \setminus \{0\}$ to a system of parameters $p, u_1, \dots, u_e$ of $A$ and choosing a Cohen ring $C$ for $k$ gives a finite local injection $\Lambda' = C[[U_1, \dots, U_e]] \hookrightarrow A$;
    - if $\operatorname{char} k = 0$, choosing a coefficient field $k \hookrightarrow A$ and a system of parameters $u_1, \dots, u_e$ of $A$ gives a finite local injection $\Lambda' = k[[U_1, \dots, U_e]] \hookrightarrow A$.
    In either case, $\widetilde H$ is of finite type over the Cohen power series base $\Lambda' \hookrightarrow A \hookrightarrow K_H$, and $\mathfrak m_{\Lambda'} \mathcal O_{\widetilde H} \subset \mathfrak m_A \mathcal O_{\widetilde H} \subset \pi_{\widetilde H}$, so $(\widetilde H, \pi_{\widetilde H})$ is a realized admissible frame over the Cohen power series base $\Lambda'$. Since $\mathrm P_m$ holds over all Cohen power series bases, condition 1 of Theorem `thm:c3-conductor-step` holds for every characteristic-$0$ branch.

Therefore **Theorem `thm:c3-component-gluing`** applies to $W = W_a$ and $N = V[n_2]$, yielding:
- a model $W_b \to W_a$ dominating $W_a$ whose restriction above $N$ is a log blowup $N_b \to N$ with all $m+1$ labels (where $N_b \subset W_b$ denotes the full inverse image of $N$);
- an open $V_b \subset W_b$ containing $N_b$ and all boundary points on the strict transforms of $D_0$, such that the boundary is principal on $V_b$ and at every boundary point of $V_b$, either the union with all $m+1$ labels is snc with the label condition or the point lies over $N$.

#### Step 3. Enlarged ratio region and second application of $\mathrm P_m$ to the tail
Applying **Lemma `lem:c3-enlarged-ratio`** to $W_b, V_b$ yields:
- admissible ideals $a', b'$ on $X$;
- an snc log blowup $V'' \to V_b$ for all $m+1$ labels, which is open in a model of $X$, principalizes $a'$ and $b'$, and has tube containing a neighborhood of $\{|a'| \le |b'|\}$;
- moreover, $\{|a'| \le \exp(-1/2)|b'|\}$ contains both $C_{n'}$ and every sphere point of $X$ whose support is the generic point of a member of $D_0$.

We check that $V''$ satisfies the snc and label conditions for all $m+1$ labels (and hence for the tail $D_1, \dots, D_m$):
- By Lemma `lem:c3-enlarged-ratio`, $V''$ is snc with all $m+1$ labels (in particular every irreducible component of each label is regular, so no single prime divisor has multiple branches at any point), and the boundary $\pi$ is principal on $V''$ (as $V''$ is open in a model dominating $X$, where $\pi$ is principal).
- For any label $D_i$ ($0 \le i \le m$) and any two distinct members $E, E' \in D_i$, we verify that their strict transforms in $V''$ do not meet at any point $y'' \in V''$. Let $y \in V_b$ be the image of $y''$ under $V'' \to V_b$.
  - If $y \notin V(\pi)$, then $y \in X \setminus V(\pi)$, where $E$ and $E'$ are disjoint by the standing hypothesis off $V(\pi)$.
  - If $y \in V(\pi) \cap (V_b \setminus N_b)$, then by Theorem `thm:c3-component-gluing` the label condition holds at $y$, so the closures of $E$ and $E'$ in $V_b$ cannot both contain $y$.
  - If $y \in N_b$, let $y_0 \in N \subset V$ be the image of $y$ in $W_a$; since $V$ is snc with all $m+1$ labels and the label condition, the closures of $E$ and $E'$ in $W_a$ cannot both contain $y_0$.
  In every case the strict transforms of $E$ and $E'$ in $V''$ are disjoint. Thus $V''$ is snc with all $m+1$ labels and the label condition. Omitting the label $D_0$ (preserving all other labels on any shared prime divisor), $V''$ is also snc with the tail $D_1, \dots, D_m$ and its label condition.

We now apply the induction hypothesis **$\mathrm P_m$** a second time, on the frame $(X, \pi)$ over $\Lambda$ with:
- the $m$ tail labels $D_1, \dots, D_m$,
- the given list of admissible ideals $I_i$ (already principal on $X$, hence principal on $V''$),
- the admissible ratio ideals $a', b'$ on $X$ (principalized on $V''$),
- the levels $0 < 1/2$,
- the open $V''$ (open in a model of $X$, with principal boundary, snc with $D_1, \dots, D_m$ and the label condition, whose tube contains a neighborhood of $\{|a'| \le |b'|\}$).

(Remark: if one prefers to have $a', b'$ principal on the base model as well, replacing $X$ by the normalized blowup $X' = \widetilde{\operatorname{Bl}}_{a'b'}(X)$ leaves $V''$ unchanged as an open of a model of $X'$ since $a', b'$ are already principal on $V''$, and any model of $X'$ is a model of $X$ by Lemma `lem:c3-compose-centers`.)

This second application of $\mathrm P_m$ yields:
1. a log blowup $V''' \to V''$ for the tail $D_1, \dots, D_m$;
2. a global model $W_c \to X$ that is snc with the tail $D_1, \dots, D_m$ (with principal boundary and the label condition, and principalizing all $I_i$ since $W_c$ dominates $X$);
3. a common open $U$ of $V'''$ and $W_c$ whose tube contains an open neighborhood $O_2$ of $\{|a'| \le \exp(-1/2)|b'|\}$.

#### Step 4. Verification that $W_c$ is snc with all $m+1$ labels everywhere
Off the boundary $V(\pi_{W_c})$, $W_c$ agrees with $X \setminus V(\pi)$, where the reduced union of all $m+1$ labels is snc with the label condition by hypothesis. Moreover, $\pi$ and all $I_i$ are principal on $W_c$ since $W_c$ dominates $X$. It therefore suffices to check that at every boundary point $x \in V(\pi_{W_c}) \subset W_c$, the union of the boundary with all $m+1$ labels $D_0, D_1, \dots, D_m$ is snc with the label condition.

We split into two cases:

- **Case 1: $x \in U$.**
  Since $U$ is a common open of $V'''$ and $W_c$, we view $x$ as a point of $V'''$. On $V''$, the boundary is principal and the union with all $m+1$ labels is snc with the label condition (Step 3). The morphism $V''' \to V''$ is a log blowup for the boundary with the subset of labels $D_1, \dots, D_m$. Since $x \in U \subset W_c$ and $W_c$ is snc with the boundary and $D_1, \dots, D_m$ (with the label condition), **Lemma `lem:c3-restore-labels`** implies that at $x$ the full union of the boundary with all $m+1$ labels $D_0, D_1, \dots, D_m$ is snc with its label condition.

- **Case 2: $x \in V(\pi_{W_c}) \setminus U$.**
  We claim that $x$ does not lie on the closure in $W_c$ of any member $E \in D_0$ (whether or not $E$ is also shared with some tail label $D_j$, $j \ge 1$).

  Suppose for contradiction that $x$ belongs to the reduced closure $H_c \subset W_c$ of some $E \in D_0$. Let $R = \mathcal O_{W_c, x}$. Then $R \subset O_E$, and the local ring of $H_c$ at $x$ is $S = \rho R$. Let $\nu_c: \widetilde H_c \to H_c$ be the normalization of $H_c$. By **Lemma `lem:c3-scheme-models`**, $W_c$ is an integral normal separated scheme of finite type over the complete Noetherian local base $\Lambda$. Since $\Lambda$ is complete Noetherian local, it is excellent; hence $W_c$ and $H_c$ are excellent, and the normalization $\nu_c: \widetilde H_c \to H_c$ is finite and surjective. Choose a point $\tilde x \in \widetilde H_c$ lying over $x$, and set $\tilde S = \mathcal O_{\widetilde H_c, \tilde x}$; then $\tilde S$ is an excellent normal local domain dominating $S = \rho R$.

  Since $x \in V(\pi_{W_c})$, we have $\pi R \subset \mathfrak m_R$, hence $\pi_{\widetilde H_c} \tilde S \subset \mathfrak m_{\tilde S}$. Since $E$ has generic point off $V(\pi)$, $\pi O_E = O_E$, so $\rho(\pi) \neq 0$ in $K_H$; moreover $\pi$ is principal on $W_c$, so $\pi_{\widetilde H_c} \tilde S = (g)$ for a nonzero nonunit $g \in \mathfrak m_{\tilde S}$. In particular, $\dim \tilde S \ge 1$.

  Consider the normalized blowup $B = \widetilde{\operatorname{Bl}}_{\mathfrak m_{\tilde S}}(\operatorname{Spec} \tilde S) \to \operatorname{Spec} \tilde S$. Because $\dim \tilde S \ge 1$ and $\tilde S$ is excellent, the blowup $\operatorname{Bl}_{\mathfrak m_{\tilde S}}(\operatorname{Spec} \tilde S)$ has nonempty closed fiber $\operatorname{Proj}(\operatorname{gr}_{\mathfrak m_{\tilde S}} \tilde S)$, its normalization $B$ is finite over it, and $\mathfrak m_{\tilde S} \mathcal O_B$ is locally principal and nonzero. By Krull's principal ideal theorem, any minimal prime over $\mathfrak m_{\tilde S} \mathcal O_B$ has height $1$, and since $B$ is normal, its local ring $(V, \mathfrak m_V)$ is a discrete valuation ring of $K_H = \operatorname{Frac}(\tilde S)$ dominating $(\tilde S, \mathfrak m_{\tilde S})$. Let $v: K_H^\times \to \mathbb Z$ be the corresponding discrete valuation. Since $0 \neq g \in \mathfrak m_{\tilde S} \subset \mathfrak m_V$, we have $0 < v(g) < \infty$. Setting
  $$
  |f|_{w'} = \exp\!\left(-\frac{v(f)}{v(g)}\right) \quad (f \in K_H^\times), \qquad |0|_{w'} = 0,
  $$
  defines a non-archimedean multiplicative valuation on $K_H$ satisfying $|\pi_{\widetilde H_c}|_{w'} = |g|_{w'} = e^{-1}$, $|f|_{w'} \le 1$ for $f \in \tilde S$, and $|f|_{w'} < 1$ for $f \in \mathfrak m_{\tilde S}$ (in particular $|c|_{w'} \le e^{-1} < 1$ on $\mathfrak m_\Lambda$). Thus $w'$ is a sphere point of the realized admissible frame $(\widetilde H_c, \pi_{\widetilde H_c})$ (Proposition `prop:c3-trace-frame`) with support local ring $S' = K_H$ and center $\tilde S$ on $\widetilde H_c$.

  By **Proposition `prop:c3-residue-point`** applied to the model $W_c \to X$ and $E \in D_0$, $w'$ lies over a unique sphere point $w$ of $X$ such that:
  1. its support local ring $R_0 = \mathcal O_{X, y}$ satisfies $R_0 \subset O_E$ and $\rho R_0 = S' = K_H$. By the characterization of points on the closure $H_X \subset X$ of $E$ (paragraph following Lemma `lem:c3-scheme-models`), $R_0 \subset O_E$ implies $y \in H_X$ and $\mathcal O_{H_X, y} = \rho R_0 = K_H$. Since $H_X$ is integral with function field $K_H$, $y$ must be the generic point of $H_X$, i.e., the generic point of $E$ (so $R_0 = O_E$);
  2. since the center $\tilde S$ of $w'$ on $\widetilde H_c$ dominates $\rho R$ (with $R \in W_c$, $R \subset O_E$), the center of $w$ on $W_c$ is $R = \mathcal O_{W_c, x}$.

  By **Lemma `lem:c3-enlarged-ratio`**, the region $\{|a'| \le \exp(-1/2)|b'|\}$ contains every sphere point of $X$ whose support is the generic point of a member of $D_0$. Hence $w \in \{|a'| \le \exp(-1/2)|b'|\} \subset \operatorname{tube}(U)$, so the center of $w$ on $W_c$ lies in $U$. By separatedness of $W_c$, this center is uniquely $x$, giving $x \in U$, a contradiction.

  This proves the claim: no boundary point $x \in V(\pi_{W_c}) \setminus U$ lies on the strict transform of any member of $D_0$. Consequently, in a Zariski neighborhood of $x$ in $W_c$, no branch of $D_0$ passes through $x$, so the reduced union of the boundary with all $m+1$ labels $D_0, D_1, \dots, D_m$ coincides with the reduced union of the boundary with the tail $D_1, \dots, D_m$, and the label condition for $D_0$ holds vacuously at $x$. Because $W_c$ is snc with the tail $D_1, \dots, D_m$ and its label condition at $x$, it is snc with all $m+1$ labels $D_0, D_1, \dots, D_m$ and the label condition at $x$.

Combining Cases 1 and 2, $W_c$ is a global model of $X$ that is snc with all $m+1$ labels (with the label condition), has principal boundary, and principalizes all $I_i$.

#### Step 5. Construction of the log blowup $V_s^* \to V_s$ and common open $U^*$
We now verify the faithfulness condition over $V_s$ near $C_{n'}$.

1. *Upgrading the two tail log blowups to log blowups with all $m+1$ labels*:
   On $V_s^0$ (Step 1) and on $V''$ (Step 3), the space is snc with all $m+1$ labels and has principal boundary. At every point of an snc space, the reduced union of the boundary with all $m+1$ labels is cut out by part of a regular system of parameters $x_1, \dots, x_k$, and the reduced union of the boundary with the tail $D_1, \dots, D_m$ is cut out by a sub-product of these parameters. Thus any coherent boundary-cosupported ideal that is locally monomial in the boundary and the tail is a fortiori locally monomial in the boundary and all $m+1$ labels. Therefore both $V_s^1 \to V_s^0$ and $V''' \to V''$ are log blowups with all $m+1$ labels. In particular, $V_s^1$ has principal boundary, is log regular with all $m+1$ labels, and is snc off the boundary with the label condition; and by **Theorem `thm:c3-star-compose`**, $V_s^1 \to V_s$ is a log blowup with all $m+1$ labels.

2. *Composition of the log blowups over $N$*:
   Recall that $N = V[n_2]$ is a common open of $V_s^1$ and $W_a$ (and is snc with all $m+1$ labels and principal boundary), and $N_b \subset V_b \subset W_b$ is the full preimage of $N$ under $W_b \to W_a$. Let $N'' \subset V''$ be the full preimage of $N_b$ under $V'' \to V_b$, and let $N''' \subset V'''$ be the full preimage of $N''$ under $V''' \to V''$.
   - $N_b \to N$ is a log blowup with all $m+1$ labels (Theorem `thm:c3-component-gluing`).
   - Since blowing up and normalization commute with restriction to open subsets, $N'' \to N_b$ (the restriction of the log blowup $V'' \to V_b$ to $N_b$) and $N''' \to N''$ (the restriction of the log blowup $V''' \to V''$ to $N''$) are both log blowups with all $m+1$ labels.
   Each of $N, N_b, N''$ is an open space with principal boundary, log regular with all $m+1$ labels, and snc off the boundary with the label condition. Applying **Theorem `thm:c3-star-compose`** twice, the composite
   $$
   N''' \longrightarrow N'' \longrightarrow N_b \longrightarrow N
   $$
   is a log blowup of $N$ with all $m+1$ labels.

3. *Extension from the open $N \subset V_s^1$ to $V_s^1$ and composition to $V_s$*:
   Since $N$ is an open subset of $V_s^1$, **Corollary `cor:c3-star-open`** extends the log blowup $N''' \to N$ to a log blowup $V_s^* \to V_s^1$ with all $m+1$ labels whose restriction over $N$ is $N''' \to N$ (so $N'''$ is identified with the full preimage of $N$ in $V_s^*$, an open subset of $V_s^*$).

   *(Self-contained verification of the open extension on the Kato fan)*: If $N = \emptyset$, take $V_s^* = V_s^1$ (the identity). Otherwise, because $V_s^0$ is snc with all $m+1$ labels, $V_s^0$ and its log blowup $V_s^1$ are Noetherian Zariski log regular schemes with finite Kato fan $F = F(V_s^1)$ and characteristic monoid sheaf $P_y = \overline M_{V_s^1, y}$. The open subset $N$ determines an open (generalization-closed) subfan $F_0 = F \cap N \subset F$ (containing the generic point of $V_s^1$), and $N''' \to N$ is the normalized blowup of a coherent boundary-cosupported monoid ideal sheaf $\mathcal J$ on $F_0$. For each $\mathfrak q \in F_0$, every prime of $P_{\mathfrak q}$ containing $\mathcal J_{\mathfrak q}$ contains $\pi$ (as $\mathcal J$ is cosupported in $V(\pi) \cap N$), so by the monoid radical property $k_{\mathfrak q} \cdot \pi \in \mathcal J_{\mathfrak q}$ for some $k_{\mathfrak q} \ge 1$; setting $k = \max_{\mathfrak q \in F_0} k_{\mathfrak q}$ gives $k \cdot \pi \in \mathcal J_{\mathfrak q}$ for all $\mathfrak q \in F_0$. For each $x \in F$, let $F_0(x) = \{\mathfrak p \in \operatorname{Spec}(P_x) : y(\mathfrak p) \in F_0\}$ and define
   $$
   \widetilde{\mathcal J}_x = \left(\bigcap_{\mathfrak p \in F_0(x)} (\mathcal J_{\mathfrak p} \cap P_x)\right) \cup (k\pi + P_x) \subset P_x.
   $$
   For any generalization $y$ of $x$ in $F$, corresponding to $\mathfrak q \in \operatorname{Spec}(P_x)$ with face $G = P_x \setminus \mathfrak q$, finiteness of $F_0(x)$ implies localization at $G$ commutes with the intersection. For $\mathfrak p \in F_0(y)$ (i.e., $\mathfrak p \subset \mathfrak q$), $(\mathcal J_{\mathfrak p} \cap P_x)_G = \mathcal J_{\mathfrak p} \cap (P_x)_G$. For $\mathfrak p \in F_0(x) \setminus F_0(y)$ with face $F_{\mathfrak p} = P_x \setminus \mathfrak p$, let $H$ be the face of $P_x$ generated by $F_{\mathfrak p}$ and $G$ and set $\mathfrak r = P_x \setminus H$; then $\mathfrak r \subset \mathfrak p$ and $\mathfrak r \subset \mathfrak q$, so $\mathfrak r \in F_0(y)$ (by generalization-closure of $F_0$). Any $a \in \bigcap_{\mathfrak p' \in F_0(y)} (\mathcal J_{\mathfrak p'} \cap (P_x)_G)$ lies in $\mathcal J_{\mathfrak r} = (\mathcal J_{\mathfrak p})_H = (\mathcal J_{\mathfrak p})_G$ and in $(P_x)_G$, so choosing $g_1, g_2 \in G$ with $a + g_1 \in \mathcal J_{\mathfrak p}$ and $a + g_2 \in P_x$ gives $a + (g_1 + g_2) \in \mathcal J_{\mathfrak p} \cap P_x$, hence $a \in (\mathcal J_{\mathfrak p} \cap P_x)_G$. Thus $(\widetilde{\mathcal J}_x)_G = \widetilde{\mathcal J}_y$ for every generalization $y$ of $x$, and $\widetilde{\mathcal J}_x = \mathcal J_x$ for $x \in F_0$. Hence $\widetilde{\mathcal J}$ is a coherent monoid ideal sheaf on $F$ containing $k\pi$, so $\widetilde J = \widetilde{\mathcal J} \cdot \mathcal O_{V_s^1}$ is a coherent boundary-cosupported monomial ideal on $V_s^1$ whose restriction to $N$ defines $N''' \to N$; its normalized blowup gives $V_s^* \to V_s^1$.

   By **Theorem `thm:c3-star-compose`**, the composite $V_s^* \to V_s^1 \to V_s^0 \to V_s$ is a log blowup of $V_s$ with all $m+1$ labels.

4. *Common open $U^*$ and its tube*:
   Define
   $$
   U^* = U \cap N''' \subset V'''.
   $$
   - Since $U$ is a common open of $V'''$ and $W_c$, and $N'''$ is open in $V'''$, $U^*$ is open in $U$ and hence open in $W_c$.
   - Since $N'''$ is identified (as a set of local rings in $K$) with the preimage of $N$ in $V_s^*$, $U^*$ is open in $N'''$ and hence open in $V_s^*$.
   Thus $U^*$ is a common open of $V_s^*$ and $W_c$ (in particular, $U^*$ is snc with all $m+1$ labels and the label condition since $U^* \subset W_c$).

   We now prove $\operatorname{tube}(U^*) = \operatorname{tube}(U) \cap \operatorname{tube}(N)$:
   - Clearly $\operatorname{tube}(U^*) \subset \operatorname{tube}(U)$. If $w \in \operatorname{tube}(U^*)$ has center $z \in U^* \subset N'''$ on $W_c$ (hence on $V'''$), its successive images $z_2 \in N'' \subset V''$, $z_1 \in N_b \subset V_b \subset W_b$, and $z_0 \in N \subset W_a$ satisfy local inclusions $\mathcal O_{W_a, z_0} \subset \mathcal O_{W_b, z_1} \subset \mathcal O_{V'', z_2} \subset \mathcal O_{V''', z}$, so $w$ has center $z_0 \in N$ on $W_a$, i.e., $w \in \operatorname{tube}(N)$.
   - Conversely, let $w \in \operatorname{tube}(U) \cap \operatorname{tube}(N)$. Since $w \in \operatorname{tube}(U)$, the center $z$ of $w$ on $W_c$ belongs to $U$, so $z$ is also a point of $V'''$ with $\mathcal O_{V''', z} = \mathcal O_{W_c, z}$ dominated by $w$. Let $z_2 \in V''$, $z_1 \in V_b \subset W_b$, and $z_0 \in W_a$ be the successive images of $z$ under $V''' \to V'' \to V_b \hookrightarrow W_b \to W_a$. Then $\mathcal O_{W_a, z_0} \subset \mathcal O_{V''', z}$ is a local inclusion, so $z_0$ is the center of $w$ on $W_a$. Since $w \in \operatorname{tube}(N)$ and $W_a$ is separated, the center of $w$ on $W_a$ is unique, whence $z_0 \in N$. By definition of $N_b, N'', N'''$ as the full preimages of $N$ in $W_b$ (contained in $V_b$), $V''$, and $V'''$ respectively, we obtain $z_1 \in N_b$, $z_2 \in N''$, and $z \in N'''$. Therefore $z \in U \cap N''' = U^*$, i.e., $w \in \operatorname{tube}(U^*)$.

   Finally, by Proposition `prop:c3-first-tail`, $\operatorname{tube}(N)$ contains an open neighborhood $O_1$ of $C_{n_3}$, and since $n_3 < n'$ we have $C_{n'} \subset C_{n_3} \subset O_1$. By Step 3, $\operatorname{tube}(U)$ contains an open neighborhood $O_2$ of $\{|a'| \le \exp(-1/2)|b'|\}$, which contains $C_{n'}$ by Lemma `lem:c3-enlarged-ratio`. Therefore
   $$
   \operatorname{tube}(U^*) = \operatorname{tube}(U) \cap \operatorname{tube}(N) \supset O_1 \cap O_2,
   $$
   an open neighborhood of $C_{n'}$.

This proves $\mathrm P_{m+1}$ over $\Lambda$, and since $\Lambda$ was an arbitrary Cohen power series base, $\mathrm P_{m+1}$ holds over all Cohen power series bases.

---

### Part 2: Deduction of the relative and absolute assertions for all finite $m$ from $\mathrm P_0$

Suppose the faithful relative assertion without labels ($\mathrm P_0$) holds over all Cohen power series bases.

1. **Relative assertion for any finite number of labels**: By Part 1 and ordinary induction on $m \ge 0$, $\mathrm P_m$ holds over all Cohen power series bases for every integer $m \ge 0$.
2. **Absolute assertion for any finite number of labels**: Fix any integer $m \ge 0$, a Cohen power series base $\Lambda$, an admissible frame $(X, \pi)$ over $\Lambda$, $m$ labels $D_1, \dots, D_m$ (reduced union snc off $V(\pi)$ with at most one branch per label at each point off $V(\pi)$), and a finite list of admissible ideals $I_i$ on $X$. Set
   $$
   a = \pi, \qquad b = \pi^2, \qquad s_0 = 0 < s' = 1, \qquad V_s = X \setminus V(\pi).
   $$
   Then:
   - $a$ and $b$ are admissible ideals on $X$;
   - $V_s = X \setminus V(\pi)$ is a nonempty Zariski-open subset of the model $X$, on which $\pi, a, b$ and all $I_i$ restrict to the unit ideal (hence are principal), and on which the $m$ labels are snc with the label condition (by the standing assumption off $V(\pi)$);
   - at every sphere point $w$ of $(X, \pi)$ we have $|a|_w = |\pi|_w = e^{-1} > e^{-2} = |\pi^2|_w = |b|_w$, so the outer ratio region is $\{|a| \le \exp(-0)|b|\} = \emptyset$, whose open neighborhood $\emptyset$ is contained in $\operatorname{tube}(V_s) = \emptyset$.

   Applying $\mathrm P_m$ to these data produces a global model $W \to X$ with principal boundary, principalizing all $I_i$, and snc with all $m$ labels $D_1, \dots, D_m$ (with the label condition) everywhere. This is the absolute assertion with $m$ labels. $\blacksquare$

