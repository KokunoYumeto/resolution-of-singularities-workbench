# Blind Independent Derivation D_03: `thm:c2-j01-final-charts` (C6 84.17)

- Date: 2026-12-11
- Worker: Gemini 4 Neon at extra high effort
- Blind packet SHA-256: `c67ba96dcb385da0630fe1d4ecd131e5e850a8516cf4b1a47a669e94dc4fb5c2`
- Blind derivation SHA-256: `3602eb9d74f240e20d44b8ed20b98850d1658a30f8e318ac651bfb79f8acf5df`
- Verdict: `proved_with_clarified_hypothesis`
- Dependencies used: def:c2-j01-full-toric-record (T1)-(T5), def:c2-j01-coefficients (T8), thm:c2-j01-good-chart-initial, Clarified omitted definitions from truncated Section~\ref{sec:c2-j01-inputs}: (H1)-(H3)

## Obstructions / Notes

The proof-free packet truncates `Section~\ref{sec:c2-j01-inputs}`, omitting the definitions of: (1) an admissible wall-side datum $(Y, I, W, X_0, D_0, N, s, \Lambda, X_t, D_t)$ and the original chart conditions, (2) the chosen chamber $X_{\mathrm{ch}}$, (3) the weighted model $(X_t, D_t)$ and the weighted-domination property, and (4) `$D_t$-boundary monomials of R_t`. Under the explicit clarification (H1)-(H3) of those omitted definitions (corresponding to $N>0$, $s\in\{1,-1\}$, $\{w(e_j):j\in V\}\subseteq\Lambda$, and $X_t = \operatorname{nBl}_{\prod_{l\in\Lambda} (A_l^N A_{sN}^{-sl})}(X_{\mathrm{ch}})$ with $\sqrt{(D_t)_{R_t}} = \sqrt{(\prod_{k<b} (\chi^{e_k})^N (A_{sN})^{-sw(e_k)} \prod_{l\in\Lambda} (A_l)^N (A_{sN})^{-sl}) R_t}$), the theorem is completely proved with no mathematical gaps. Section 4 of `independent_proof_md` also gives explicit counterexamples ($w = (-1,1,2)$ and $w = (0,1,2)$) showing that dropping either principality of $A_l$ ($l\in\Lambda$) on $X_t$ or the inclusion of $(A_l)^N (A_{sN})^{-sl}$ in $D_t$ falsifies (T12)/(T13). A key technical subtlety resolved in Step 3 is that $\kappa$ itself is only determined up to $E$-units of $R^\times$ (which need not lie in $R_t^\times$), so the $N\tilde{m}$ decomposition and boundary equations in $R_t$ must be formulated using a weight-$sN$ generator $m_0 \in P$ with $\chi^{m_0 - s\kappa} \in R^\times$ rather than $\kappa$ directly.

## Independent Proof

# Independent Derivation of `thm:c2-j01-final-charts`

## 1. Scope and Clarified Hypotheses from the Truncated Prefix

The input packet truncates the earlier part of the chapter (`Section~\ref{sec:c2-j01-inputs}`), so the following objects and predicates appearing in the statement of `thm:c2-j01-final-charts` are not defined in the packet:
- an *admissible* wall-side datum $(Y, I, W, X_0, D_0, N, s, \Lambda, X_t, D_t)$ and the *original chart conditions* of `Section~\ref{sec:c2-j01-inputs}`;
- the *chosen chamber* $X_{\mathrm{ch}}$, the weighted model $(X_t, D_t)$, and the *weighted-domination property*;
- the exact definition of a *$D_t$-boundary monomial* of $R_t \in X_t$.

Below we:
1. Establish the unconditional toric core (Lemmas 1–4) purely from `def:c2-j01-full-toric-record`, `def:c2-j01-coefficients`, and `thm:c2-j01-good-chart-initial`.
2. State the exact hypotheses **(H1)–(H3)** specifying the truncated definitions from `Section~\ref{sec:c2-j01-inputs}` and give a complete, gap-free proof of all conclusions of `thm:c2-j01-final-charts`, including (T12) and (T13).
3. Record two concrete examples showing that weaker interpretations of $(X_t, D_t)$—specifically, taking $X_t$ to be the unblown-up GIT chamber $\operatorname{Proj}\bigoplus_{k\ge 0} A_{sk}$ without principalizing $A_l$ ($l\in\Lambda$), or omitting the normalized weight ideals $(A_l)^N(A_{sN})^{-sl}$ from $D_t$—yield explicit counterexamples to (T12) and/or (T13).

### Clarified Hypotheses for the Omitted Section `sec:c2-j01-inputs`

For an admissible datum $(Y, I, W, X_0, D_0, N, s, \Lambda, X_t, D_t)$ satisfying the weighted-domination property, we make explicit the following properties of the omitted definitions:

- **(H1) Parameters and wall charts.** $N > 0$ and $s \in \{1, -1\}$. At every wall point $x \in W$, the selected chart $(M, b, p, d, w, \chi, R_0)$ satisfies the original chart conditions (hence is a good chart by `thm:c2-j01-good-chart-initial`), satisfies $w(e_j) \in \Lambda$ for every original variable $j \in V = \{b, \dots, p-1\}$, and satisfies $R_0[\chi^{P \cap L}] \subseteq \mathcal{O}_{W,x}$.
- **(H2) Weighted-domination property.** Whenever $X$ is normal, every point of $X$ dominates a point of the chosen chamber $X_{\mathrm{ch}}$, $X$ lies over $W$, and at every $R \in X$ and wall point $x \in W$ dominated by $R$ the ideals $A_{sN} R$ and $A_l R$ ($l \in \Lambda$) are principal (equivalently, $(A_l R)^N (A_{sN} R)^{-sl}$ is principal for all $l \in \Lambda$), every $R \in X$ dominates some $R_t \in X_t$. (This is the universal property of the normalized multi-blowup $X_t = \operatorname{nBl}_{\prod_{l\in\Lambda} (A_l^N A_{sN}^{-sl})}(X_{\mathrm{ch}})$.)
- **(H3) Structure of $(X_t, D_t)$ and $D_t$-boundary monomials.** Every $R_t \in X_t$ is a normal local subring of $K$ (with $\operatorname{Frac}(R_t) = K$) such that:
  - **(H3a)** $R_t$ dominates a point $R_{\mathrm{ch}} \in X_{\mathrm{ch}}$ which dominates a wall point $x \in W$; on the selected chart at $x$, the chamber ring $R_{\mathrm{ch}}$ contains the degree-$0$ graded localization $(S_\bullet)_{(\chi^{m_1})} = R_0[\chi^{v - q m_1} : v \in P,\ q \ge 0,\ w(v) = q w(m_1)]$ of $S_\bullet = \bigoplus_{k \ge 0} A_{ks}$ for some $m_1 \in P$ with $s w(m_1) > 0$.
  - **(H3b)** For every $l \in \Lambda$ and for $sN$, the fractional $R_t$-ideals $A_l R_t$ and $A_{sN} R_t$ are principal (generated by nonzero elements of $K$).
  - **(H3c)** On the chart at $x$, writing $A_{sN} R_t = (\chi^{m_0}) R_t$ and $A_l R_t = (\chi^{g_l}) R_t$ (shown intrinsic below), the ideal $D_t$ at $R_t$ satisfies
    $$\sqrt{(D_t)_{R_t}} = \sqrt{\left(\prod_{k < b} (\chi^{e_k})^N (A_{sN} R_t)^{-s w(e_k)} \cdot \prod_{l \in \Lambda} (A_l R_t)^N (A_{sN} R_t)^{-s l}\right)}.$$
    *(Note: the proof below works identically if the second product runs over any subset $\Lambda_0$ with $\{w(e_j) : j \in V\} \subseteq \Lambda_0 \subseteq \Lambda$.)*
  - **(H3d)** A nonzero element $h \in R_t$ is a *$D_t$-boundary monomial of $R_t$* (at least up to a unit in $R_t^\times$) whenever $h = \chi^v \in R_t$ ($v \in L$) satisfies $(D_t)_{R_t} \subseteq \sqrt{(h) R_t}$ (i.e., $h$ vanishes only on $V(D_t)$). *(Remark: if $R_t$ is regular with snc boundary $(D_t)_{R_t} = (z_1 \cdots z_q)$, unique factorization automatically writes every $h \in R_t \setminus \{0\}$ with $(D_t)_{R_t} \subseteq \sqrt{(h) R_t}$ as a unit of $R_t^\times$ times a literal monomial $\prod_{r=1}^q z_r^{c_r}$, so (H3d) holds automatically for literal boundary monomials.)*

---

## 2. Unconditional Toric Core at Level $|\Lambda|$

Fix a good chart $(M, b, p, d, w, \chi, R_0)$ with $N > 0$, $s \in \{1, -1\}$, and $\{w(e_j) : j \in V\} \subseteq \Lambda$, carrying a full toric record $(U, (b_t)_{t \in B \sqcup U \sqcup E}, (\lambda_t)_{t \in B \sqcup U \sqcup E}, \kappa)$ for $(N, s, R, D_R)$ at level $|\Lambda|$ (`def:c2-j01-full-toric-record`, `def:c2-j01-coefficients`).

### Lemma 1 (Minimal marked weight generators and principality of $A_l R$)
For every $l \in \Lambda$, there exists a marked vector $g_l \in P$ (i.e., $(g_l)_k = 0$ for all $k \in U$) with $w(g_l) = l$ such that:
1. $\nu_i(g_l) \le \nu_i(m)$ for all $m \in P$ with $w(m) = l$ and all $i \in B$;
2. $m - g_l \in Q_T$ for all $m \in P$ with $w(m) = l$;
3. $A_l R = (\chi^{g_l}) R$.

*Proof.*
For any $l \in \Lambda$, the singleton $S = \{l\} \subseteq \Lambda$ satisfies $|S| = 1 > 0$, hence $|\Lambda| < |S| + |\Lambda|$. Applying (T8) at level $r = |\Lambda|$ yields a marked $g_l \in P$ with $w(g_l) \in \{l\}$ (so $w(g_l) = l$) satisfying (1).

Now let $m \in P$ satisfy $w(m) = l$. Then $m - g_l \in \ker w = L$.
- For every $i \in B$, since $w(m - g_l) = 0$, definition (T4) gives
  $$\lambda_i(m - g_l) = \frac{\lambda_i(N(m - g_l) - w(m - g_l)\kappa)}{N} = \nu_i(m) - \nu_i(g_l) \ge 0.$$
- For every $k \in U$, condition (3) of `def:c2-j01-full-toric-record` gives $\lambda_k(m - g_l) = m_k - (g_l)_k = m_k - 0 = m_k \ge 0$, because $m \in P$ and $U \subseteq V \subseteq \{0, \dots, p-1\}$.

Hence $m - g_l \in Q_T$, proving (2). By condition (1) of `def:c2-j01-full-toric-record`, $R$ is a localization of $R_0[\chi^{Q_T}]$, so $\chi^{m - g_l} \in R$ and $\chi^m = \chi^{m - g_l} \chi^{g_l} \in \chi^{g_l} R$. Thus $A_l R \subseteq (\chi^{g_l}) R$. Conversely, $g_l \in P$ and $w(g_l) = l$ imply $\chi^{g_l} \in A_l \subseteq A_l R$, proving (3). $\square$

### Lemma 2 (Order identities for $e_j - g_{w(e_j)}$ for all $j \in V$, including $j \notin U$)
For every $j \in V$, put $v_j := e_j - g_{w(e_j)}$ (well-defined since $w(e_j) \in \Lambda$). Then:
1. $v_j \in L$;
2. $\lambda_i(v_j) = 0$ for every $i \in B$;
3. $\lambda_k(v_j) = \delta_{jk}$ for every $k \in U$;
4. $\chi^{v_j} \in R$ for all $j \in V$, and $\chi^{v_j} \in R^\times$ for all $j \in V \setminus U$.

*Proof.*
1. $w(v_j) = w(e_j) - w(g_{w(e_j)}) = 0$, so $v_j \in L$.
2. Fix $i \in B$. Because $e_j \in P$ (as $j \in V \implies j < p$) and $w(e_j) = w(g_{w(e_j)})$, Lemma 1(2) gives $\lambda_i(e_j - g_{w(e_j)}) \ge 0$. Conversely, because $g_{w(e_j)} \in P$ and $w(g_{w(e_j)}) = w(e_j)$, condition (T2) of `def:c2-j01-full-toric-record`—which quantifies over **all** original variables $j \in V$, including $j \in V \setminus U$—gives $\lambda_i(g_{w(e_j)} - e_j) \ge 0$, i.e., $\lambda_i(v_j) \le 0$. Hence $\lambda_i(v_j) = 0$.
3. For every $k \in U$, condition (3) of `def:c2-j01-full-toric-record` and markedness of $g_{w(e_j)}$ give
   $$\lambda_k(v_j) = (e_j)_k - (g_{w(e_j)})_k = \delta_{jk} - 0 = \delta_{jk}.$$
4. For all $j \in V$, parts (1)–(3) show $v_j \in Q_T$, so $\chi^{v_j} \in R$ by (T5). If $j \in V \setminus U$, then $\delta_{jk} = 0$ for all $k \in U$, so $\lambda_t(v_j) = 0$ for all $t \in B \sqcup U$; hence both $v_j$ and $-v_j$ lie in $Q_T$, and (T5) gives $\chi^{v_j} \in R^\times$. $\square$

### Lemma 3 (Canonical decomposition of $Q_T$)
For every $m \in Q_T$, define
$$\tilde{m} := m - \sum_{j \in V} m_j (e_j - g_{w(e_j)}) = \sum_{k < b} m_k e_k + \sum_{k \ge p} m_k e_k + \sum_{j \in V} m_j g_{w(e_j)}.$$
Then:
1. $m_j = \lambda_j(m) \ge 0$ for every $j \in U$;
2. $\tilde{m} \in L$, $\lambda_i(\tilde{m}) = \lambda_i(m) \ge 0$ for every $i \in B$, and $\lambda_k(\tilde{m}) = 0$ for every $k \in U$; in particular, $\tilde{m} \in Q_T$ and $\chi^{\tilde{m}} \in R$;
3. $\chi^m = \left(\prod_{j \in U} (\chi^{v_j})^{m_j}\right)\left(\prod_{j \in V \setminus U} (\chi^{v_j})^{m_j}\right) \chi^{\tilde{m}}$ in $K^\times$.

*Proof.*
The index set $\{0, \dots, d-1\}$ partitions into $\{0, \dots, b-1\} \sqcup V \sqcup \{p, \dots, d-1\}$, so writing $m = \sum_{k=0}^{d-1} m_k e_k$ immediately yields the second expression for $\tilde{m}$, and (3) follows from multiplicativity of $\chi$. Since $m \in Q_T \subseteq L$, condition (3) of `def:c2-j01-full-toric-record` gives $m_j = \lambda_j(m) \ge 0$ for $j \in U$, proving (1). Finally, $\tilde{m} \in L$ because $m \in L$ and each $v_j \in L$. Using Lemma 2(2) (which relies on (T2) for all $j \in V$), for each $i \in B$,
$$\lambda_i(\tilde{m}) = \lambda_i(m) - \sum_{j \in V} m_j \lambda_i(v_j) = \lambda_i(m) \ge 0.$$
Using Lemma 2(3), for each $k \in U$,
$$\lambda_k(\tilde{m}) = \lambda_k(m) - \sum_{j \in V} m_j \delta_{jk} = m_k - m_k = 0.$$
Hence $\tilde{m} \in Q_T$, so $\chi^{\tilde{m}} \in R$ by (T5). $\square$

### Lemma 4 (Weight-$sN$ generator $m_0$ and strict positivity of boundary orders)
1. There exists $m_0 \in P$ with $w(m_0) = sN$ such that $\chi^{m_0 - s\kappa} \in R^\times$ and $\lambda_t(m_0 - s\kappa) = 0$ for all $t \in B \sqcup U$.
2. For every $k \ge p$ and every $i \in B$, $\nu_i(e_k) = 0$.
3. Put
   $$\delta := \sum_{k < b} (N e_k - w(e_k) s m_0) + \sum_{l \in \Lambda} (N g_l - l s m_0) \in L, \qquad d_t := \chi^\delta.$$
   Then $\lambda_u(\delta) = 0$ for all $u \in U$, $\lambda_i(\delta) \ge 1$ for all $i \in B$, and
   $$\sqrt{d_t R} = \sqrt{D_R}.$$

*Proof.*
1. By condition (4) of `def:c2-j01-full-toric-record`, $\chi^{s\kappa} \in A_{sN} R$, so $\chi^{s\kappa} = \sum_\alpha r_\alpha \chi^{m_\alpha}$ for finitely many $r_\alpha \in R$ and $m_\alpha \in P$ with $w(m_\alpha) = sN$. Dividing by $\chi^{s\kappa}$ gives $1 = \sum_\alpha r_\alpha \chi^{m_\alpha - s\kappa}$. For each $\alpha$, $\chi^{m_\alpha} \in A_{sN} R = \chi^{s\kappa} R$, so $\chi^{m_\alpha - s\kappa} \in R$. Since $R$ is local, some term satisfies $\chi^{m_\alpha - s\kappa} \in R^\times$; put $m_0 := m_\alpha$. Because both $\chi^{m_0 - s\kappa}$ and $\chi^{-(m_0 - s\kappa)}$ lie in $R$, (T5) implies both $\pm(m_0 - s\kappa) \in Q_T$, so $\lambda_t(m_0 - s\kappa) = 0$ for all $t \in B \sqcup U$.

2. For any Laurent index $k \ge p$, both $e_k \in P$ and $-e_k \in P$ by (T1). Applying (T3) to $e_k$ and $-e_k$ yields $\nu_i(e_k) \ge 0$ and $-\nu_i(e_k) = \nu_i(-e_k) \ge 0$, hence $\nu_i(e_k) = 0$ for all $i \in B$.

3. Since $w(s m_0) = s^2 N = N$, each summand of $\delta$ lies in $L$, so $\delta \in L$. For any $p' \in M$ and any $t \in B \sqcup U$, the identity
   $$N p' - w(p') s m_0 = (N p' - w(p')\kappa) - w(p') s (m_0 - s\kappa)$$
   together with part (1) shows
   $$\lambda_t(N p' - w(p') s m_0) = \lambda_t(N p' - w(p')\kappa).$$
   - For every $u \in U$: for $k < b$ we have $(e_k)_u = 0$ (since $u \in U \subseteq V = \{b, \dots, p-1\}$), and for $l \in \Lambda$ we have $(g_l)_u = 0$ (since $g_l$ is marked); also $\kappa_u = 0$ by condition (3). Hence $\lambda_u(N e_k - w(e_k)\kappa) = N(e_k)_u - w(e_k)\kappa_u = 0$ and $\lambda_u(N g_l - l\kappa) = N(g_l)_u - l\kappa_u = 0$, giving $\lambda_u(\delta) = 0$.
   - For every $i \in B$:
     $$c_i := \lambda_i(\delta) = \sum_{k < b} N \nu_i(e_k) + \sum_{l \in \Lambda} N \nu_i(g_l) \in \mathbb{Z}_{\ge 0},$$
     where every summand is nonnegative by (T3). Suppose for contradiction that $c_i = 0$ for some $i \in B$. Then $\nu_i(e_k) = 0$ for all $k < b$, and $\nu_i(g_l) = 0$ for all $l \in \Lambda$. For every $j \in V$, since $w(e_j) \in \Lambda$, Lemma 2(2) gives $\nu_i(e_j) = \nu_i(g_{w(e_j)}) + \lambda_i(v_j) = 0 + 0 = 0$. For every $k \ge p$, part (2) gives $\nu_i(e_k) = 0$. Thus the $\mathbb{Z}$-linear functional $\nu_i : M \to \frac{1}{N}\mathbb{Z}$ vanishes on the entire standard basis $\{e_0, \dots, e_{d-1}\}$ of $M = \mathbb{Z}^d$, so $\nu_i \equiv 0$ on $M$. In particular, $\lambda_i(m) = \nu_i(m) = 0$ for all $m \in L$, contradicting $\lambda_i(b_i) = 1$. Hence $c_i \ge 1$ for every $i \in B$.

   By (T5), $d_t / \prod_{i \in B} x_i^{c_i} \in R^\times$, so $d_t R = (\prod_{i \in B} x_i^{c_i}) R$. Put $C := \max(\{1\} \cup \{c_i : i \in B\})$ (valid even if $B = \varnothing$, where both products are $1$). Since $1 \le c_i \le C$ for every $i \in B$, we have
   $$\prod_{i \in B} x_i^{c_i} \in \left(\prod_{i \in B} x_i\right) R \qquad\text{and}\qquad \left(\prod_{i \in B} x_i\right)^C \in \left(\prod_{i \in B} x_i^{c_i}\right) R.$$
   Therefore, using condition (2) of `def:c2-j01-full-toric-record`,
   $$\sqrt{d_t R} = \sqrt{\left(\prod_{i \in B} x_i^{c_i}\right) R} = \sqrt{\left(\prod_{i \in B} x_i\right) R} = \sqrt{D_R}. \quad \square$$

---

## 3. Proof of `thm:c2-j01-final-charts` under (H1)–(H3)

### Step 1: Existence of $R_t \in X_t$ dominated by $R$
Let $R \in X$. By hypothesis, $X$ is normal, every point of $X$ dominates a point of the chosen chamber $X_{\mathrm{ch}}$, $X$ lies over $W$, is toric everywhere for $D$, and has all levels good at $|\Lambda|$. For every wall point $x \in W$ dominated by $R$, the selected chart at $x$ is good by (H1) and `thm:c2-j01-good-chart-initial`, and carries a full toric record for $(N, s, R, D_R)$ at level $|\Lambda|$. By condition (4) of `def:c2-j01-full-toric-record`, $A_{sN} R = (\chi^{s\kappa}) R$ is principal; by Lemma 1(3), $A_l R = (\chi^{g_l}) R$ is principal for every $l \in \Lambda$. Therefore, by the weighted-domination property (H2), there exists $R_t \in X_t$ dominated by $R$.

### Step 2: Matching a wall chart to an arbitrary dominated $R_t \in X_t$
Fix *any* $R_t \in X_t$ dominated by $R$. By (H3a), $R_t$ dominates a point $R_{\mathrm{ch}} \in X_{\mathrm{ch}}$ which dominates a wall point $x \in W$. By transitivity of domination ($R$ dominates $R_t$, $R_t$ dominates $R_{\mathrm{ch}}$, $R_{\mathrm{ch}}$ dominates $x$), $R$ dominates $x \in W$. Because $(X, D)$ is toric everywhere and has all levels good at $|\Lambda|$—which by definition holds for **every** pair $(x, R)$ with $R$ dominating $x$—the selected chart $(M, b, p, d, w, \chi, R_0)$ at this wall point $x$ is good and carries a full toric record for $(N, s, R, D_R)$ at level $|\Lambda|$.

From (H1) and domination we have
$$R_0[\chi^{P \cap L}] \subseteq \mathcal{O}_{W, x} \subseteq R_{\mathrm{ch}} \subseteq R_t \subseteq R.$$
Apply Lemmas 1–4 to this record to obtain $g_l \in P$ ($l \in \Lambda$), $v_j = e_j - g_{w(e_j)}$ ($j \in V$), and $m_0 \in P$ ($w(m_0) = sN$, $\chi^{m_0 - s\kappa} \in R^\times$).

### Step 3: Exact generators of $A_l R_t$ and $A_{sN} R_t$, and membership of $\chi^{v_j}$ and $\chi^{Np - w(p) s m_0}$ in $R_t$
We first identify the generators of $A_l R_t$ ($l \in \Lambda$) and $A_{sN} R_t$:
- For each $l \in \Lambda$, $A_l R_t$ is principal by (H3b), say $A_l R_t = h_l R_t$ with $h_l \in K^\times$. Since $\chi^{g_l} \in A_l \subseteq h_l R_t$, write $\chi^{g_l} = r_l h_l$ with $r_l \in R_t$. Extending to $R$ and applying Lemma 1(3) gives
  $$h_l R = A_l R = \chi^{g_l} R = r_l h_l R.$$
  Canceling $h_l \neq 0$ in the domain $R$ shows $r_l \in R^\times$. Because $R$ dominates $R_t$ ($\mathfrak{m}_{R_t} = \mathfrak{m}_R \cap R_t$), we have $R_t \cap R^\times = R_t^\times$, so $r_l \in R_t^\times$ and hence
  $$A_l R_t = (\chi^{g_l}) R_t \qquad (\forall l \in \Lambda).$$
- By the identical argument applied to $A_{sN} R_t$ (principal by (H3b)) and $\chi^{m_0} \in A_{sN}$ (which generates $A_{sN} R = \chi^{s\kappa} R$ since $\chi^{m_0 - s\kappa} \in R^\times$), we obtain
  $$A_{sN} R_t = (\chi^{m_0}) R_t.$$

Consequences for $\chi^{v_j}$ ($j \in V$):
- For every $j \in V$, $e_j \in P$ has weight $w(e_j) \in \Lambda$, so $\chi^{e_j} \in A_{w(e_j)} \subseteq A_{w(e_j)} R_t = (\chi^{g_{w(e_j)}}) R_t$, hence
  $$\chi^{v_j} = \chi^{e_j - g_{w(e_j)}} \in R_t \qquad (\forall j \in V).$$
- For every $j \in V \setminus U$, Lemma 2(4) (using (T2) for all $j \in V$) yields $\chi^{v_j} \in R^\times$; hence by domination,
  $$\chi^{v_j} \in R_t \cap R^\times = R_t^\times \qquad (\forall j \in V \setminus U).$$

Next we prove that for **every** $p' \in P$,
$$\chi^{N p' - w(p') s m_0} \in R_t. \tag{$*$}$$
By (H3a), $R_{\mathrm{ch}}$ contains $(S_\bullet)_{(\chi^{m_1})}$ for some $m_1 \in P$ with $k_1 := s w(m_1) \in \mathbb{Z}_{>0}$ (so $w(m_1) = k_1 s$). Since $k_1 m_0 \in P$ has weight $k_1 s N = N w(m_1)$ and $N > 0$, we have $\chi^{k_1 m_0 - N m_1} \in (S_\bullet)_{(\chi^{m_1})} \subseteq R_{\mathrm{ch}} \subseteq R$. By (T5), $\lambda_t(k_1 m_0 - N m_1) \ge 0$ for all $t \in B \sqcup U$. On the other hand,
$$k_1 m_0 - N m_1 = k_1(m_0 - s\kappa) - (N m_1 - w(m_1)\kappa),$$
where $\lambda_t(m_0 - s\kappa) = 0$ (Lemma 4(1)) and $\lambda_t(N m_1 - w(m_1)\kappa) \ge 0$ by (T3); thus $\lambda_t(k_1 m_0 - N m_1) \le 0$ for all $t \in B \sqcup U$. Hence $\lambda_t(k_1 m_0 - N m_1) = 0$ for all $t \in B \sqcup U$, so $\chi^{k_1 m_0 - N m_1} \in R^\times$ by (T5). Since $R$ dominates $R_{\mathrm{ch}}$, it follows that $\chi^{k_1 m_0 - N m_1} \in R_{\mathrm{ch}}^\times$.

Now let $p' \in P$ have weight $l' := w(p') \in \mathbb{Z}$:
- **Case $s l' \ge 0$:** Put $r := s l' \in \mathbb{Z}_{\ge 0}$, so $N p' - w(p') s m_0 = N p' - r m_0$. Write
  $$N p' - r m_0 = \bigl(N p' + r(k_1 - 1) m_0 - r N m_1\bigr) - r(k_1 m_0 - N m_1).$$
  Here $N p' + r(k_1 - 1) m_0 \in P$ (since $k_1 \ge 1, r \ge 0$) has weight $N l' + r(k_1 - 1) s N = r k_1 s N = (r N) w(m_1)$ with $r N \ge 0$. Hence $\chi^{N p' + r(k_1 - 1) m_0 - r N m_1} \in (S_\bullet)_{(\chi^{m_1})} \subseteq R_{\mathrm{ch}}$, and since $(\chi^{k_1 m_0 - N m_1})^{-r} \in R_{\mathrm{ch}}^\times$, we obtain $\chi^{N p' - r m_0} \in R_{\mathrm{ch}} \subseteq R_t$.
- **Case $s l' < 0$:** Put $r := -s l' \in \mathbb{Z}_{>0}$, so $N p' - w(p') s m_0 = N p' + r m_0$. Since $p', m_0 \in P$ and $N, r > 0$, we have $N p' + r m_0 \in P \cap L$, hence $\chi^{N p' + r m_0} \in R_0[\chi^{P \cap L}] \subseteq R_t$.

This proves ($*$). Applying ($*$) to both $e_k \in P$ and $-e_k \in P$ for every Laurent index $k \ge p$ yields
$$\chi^{N e_k - w(e_k) s m_0} \in R_t^\times \qquad (\forall k \ge p). \tag{$**$}$$

### Step 4: Proof of (T13)
By Step 3, in $R_t$ we have $(\chi^{e_k})^N (A_{sN} R_t)^{-s w(e_k)} = (\chi^{N e_k - w(e_k) s m_0}) R_t$ for each $k < b$ and $(A_l R_t)^N (A_{sN} R_t)^{-sl} = (\chi^{N g_l - l s m_0}) R_t$ for each $l \in \Lambda$. Therefore the element $d_t = \chi^\delta \in R_t$ of Lemma 4(3) satisfies
$$\sqrt{(D_t)_{R_t}} = \sqrt{d_t R_t}$$
by (H3c). Passing to the extended ideals in $R$ (note that for any ring map $R_t \to R$ and ideals $I_1, I_2 \subseteq R_t$, $\sqrt{I_1} = \sqrt{I_2}$ implies $\sqrt{I_1 R} = \sqrt{I_2 R}$: if $f \in I_1$ then $f^n \in I_2 \subseteq I_2 R$ for some $n \ge 1$, so $I_1 R \subseteq \sqrt{I_2 R}$, and symmetrically) and applying Lemma 4(3), we obtain
$$\sqrt{(D_t \mathcal{O}_X)_R} = \sqrt{(D_t)_{R_t} R} = \sqrt{d_t R} = \sqrt{D_R},$$
which proves (T13).

### Step 5: Proof of (T12)
For any $m \in Q_T$, let $\tilde{m} \in Q_T$ be as in Lemma 3. Since $w(\tilde{m}) = 0$,
$$\sum_{k < b} m_k w(e_k) + \sum_{k \ge p} m_k w(e_k) + \sum_{j \in V} m_j w(g_{w(e_j)}) = 0.$$
Multiplying by $s m_0$ and subtracting from $N \tilde{m}$ gives the identity in $L$:
$$N \tilde{m} = \sum_{k < b} m_k \bigl(N e_k - w(e_k) s m_0\bigr) + \sum_{k \ge p} m_k \bigl(N e_k - w(e_k) s m_0\bigr) + \sum_{j \in V} m_j \bigl(N g_{w(e_j)} - w(e_j) s m_0\bigr).$$
Decompose each integer coefficient as $m_k = m_k^+ - m_k^-$ ($k < b$) and $m_j = m_j^+ - m_j^-$ ($j \in V$) with $m_k^\pm, m_j^\pm \in \mathbb{Z}_{\ge 0}$, and set
$$a_m := \prod_{k < b} \bigl(\chi^{N e_k - w(e_k) s m_0}\bigr)^{m_k^+} \cdot \prod_{j \in V} \bigl(\chi^{N g_{w(e_j)} - w(e_j) s m_0}\bigr)^{m_j^+},$$
$$b_m := \prod_{k < b} \bigl(\chi^{N e_k - w(e_k) s m_0}\bigr)^{m_k^-} \cdot \prod_{j \in V} \bigl(\chi^{N g_{w(e_j)} - w(e_j) s m_0}\bigr)^{m_j^-},$$
$$u_m := \prod_{k \ge p} \bigl(\chi^{N e_k - w(e_k) s m_0}\bigr)^{m_k}.$$
By ($*$) and ($**$), we have $a_m, b_m \in R_t \setminus \{0\}$ and $u_m \in R_t^\times$, and
$$(\chi^{\tilde{m}})^N = u_m \frac{a_m}{b_m}, \qquad\text{hence}\qquad (b_m \chi^{\tilde{m}})^N = u_m a_m b_m^{N - 1} \in R_t.$$
Because $R_t$ is normal (integrally closed in $K$) and $c_m := b_m \chi^{\tilde{m}} \in K^\times$ satisfies the monic equation $Z^N - u_m a_m b_m^{N-1} = 0$ over $R_t$, we have $c_m \in R_t \setminus \{0\}$ and
$$\chi^{\tilde{m}} = \frac{c_m}{b_m}.$$
Note that both $b_m$ and $c_m = b_m \chi^{\tilde{m}}$ are values of $\chi$ on $L$. Furthermore, every factor appearing in $a_m$ and $b_m$ divides $d_t$ in $R_t$ (since every $e_k$ for $k < b$ and every $g_{w(e_j)}$ for $j \in V$ appears in $d_t$ and all remaining factors of $d_t$ lie in $R_t$ by ($*$)). Choosing an integer $M_m \ge 1$ larger than all exponents $m_k^\pm, m_j^\pm$, we have $d_t^{M_m} \in (a_m) R_t$ and $d_t^{M_m} \in (b_m) R_t$, so
$$d_t \in \sqrt{(a_m) R_t} \cap \sqrt{(b_m) R_t} = \sqrt{(u_m a_m b_m^{N-1}) R_t} = \sqrt{(c_m^N) R_t} = \sqrt{(c_m) R_t}.$$
By (H3c), $(D_t)_{R_t} \subseteq \sqrt{d_t R_t} \subseteq \sqrt{(c_m) R_t}$ and $(D_t)_{R_t} \subseteq \sqrt{(b_m) R_t}$. Thus by (H3d), $c_m$ and $b_m$ are nonzero $D_t$-boundary monomials of $R_t$ (up to units of $R_t^\times$; if $c_m = v_1 \mu_1$ and $b_m = v_2 \mu_2$ with $v_1, v_2 \in R_t^\times$ and literal $D_t$-boundary monomials $\mu_1, \mu_2 \in R_t \setminus \{0\}$, then put $t_m := \mu_1 / \mu_2 = v_1^{-1} v_2 \chi^{\tilde{m}} \in R$, so $\chi^{\tilde{m}} = v_1 v_2^{-1} t_m \in R_t[t_m]$; otherwise put $t_m := c_m / b_m = \chi^{\tilde{m}} \in R$).

Let $F := \{b_i : i \in B\} \cup \{b_j : j \in U\} \cup \{\pm b_e : e \in E\}$, a finite generating set for the additive monoid $Q_T$, and define the finite set
$$T := \{t_m : m \in F\} \subset R \subset K$$
of ratios of nonzero $D_t$-boundary monomials of $R_t$.
- Since $R_t \subseteq R$ and $T \subset R$, we have $R_t[T] \subseteq R$ as actual subalgebras of $K$. Let $\mathfrak{p} := \mathfrak{m}_R \cap R_t[T]$, a prime ideal of $R_t[T]$. Every element of $R_t[T] \setminus \mathfrak{p}$ lies in $R \setminus \mathfrak{m}_R = R^\times$, so
  $$(R_t[T])_{\mathfrak{p}} \subseteq R.$$
- Conversely, $R_0 \subseteq R_t \subseteq R_t[T]$, and for every $m \in F$, Lemma 3 and Step 3 give
  $$\chi^m = \left(\prod_{j \in U} (\chi^{v_j})^{m_j}\right)\left(\prod_{j \in V \setminus U} (\chi^{v_j})^{m_j}\right) \chi^{\tilde{m}} \in R_t[t_m] \subseteq R_t[T],$$
  because $m_j \ge 0$ and $\chi^{v_j} \in R_t$ for $j \in U$, while $\chi^{v_j} \in R_t^\times$ for $j \in V \setminus U$. Since $F$ generates $Q_T$ as an additive monoid and $\chi$ is multiplicative, $\chi^{Q_T} \subseteq R_t[T]$, hence
  $$R_0[\chi^{Q_T}] \subseteq R_t[T] \subseteq (R_t[T])_{\mathfrak{p}} \subseteq R.$$
- By condition (1) of `def:c2-j01-full-toric-record`, $R = (R_0[\chi^{Q_T}])_{\mathfrak{q}}$ for some prime $\mathfrak{q}$ of $R_0[\chi^{Q_T}]$. Necessarily $\mathfrak{q} = \mathfrak{m}_R \cap R_0[\chi^{Q_T}] = \mathfrak{p} \cap R_0[\chi^{Q_T}]$. Hence every element of $R_0[\chi^{Q_T}] \setminus \mathfrak{q}$ belongs to $R_t[T] \setminus \mathfrak{p}$ and is therefore a unit in $(R_t[T])_{\mathfrak{p}}$. By the universal property of localization inside $K$,
  $$R = (R_0[\chi^{Q_T}])_{\mathfrak{q}} \subseteq (R_t[T])_{\mathfrak{p}}.$$

Combining both inclusions yields $R = (R_t[T])_{\mathfrak{p}}$, proving (T12). $\square$

---

## 4. Necessity of (H3b)–(H3c): Concrete Counterexamples to Weaker Interpretations

Because `Section~\ref{sec:c2-j01-inputs}` was omitted from the packet, we verify via explicit examples that hypotheses (H3b) and (H3c) cannot be dropped:

1. **Failure of (T12) if $X_t$ is only the unblown-up chamber $X_{\mathrm{ch}} = \operatorname{Proj}\bigoplus_{k \ge 0} A_{sk}$ (dropping (H3b)).**
   Take $M = \mathbb{Z}^3$, $b = 1$, $p = d = 3$, $V = \{1, 2\}$, $w(a, c, e) = -a + c + 2e$, $K = k(z_1, z_2)$, $\chi(a, c, e) = z_1^c z_2^e$, $R_0 = k[z_1, z_2]_{(z_1, z_2)}$, $N = 2$, $s = +1$, $\Lambda = \{1, 2\}$. Then $A_1 = (z_1, z_2)$ and $A_2 = (z_1^2, z_2)$.
   - On the chamber $X_{\mathrm{ch}} = \operatorname{Proj}\bigoplus_{k \ge 0} A_k$, the affine chart $D_+(\chi^{e_2})$ has an $A_1$-singularity at
     $$R_+ = k[X, Y, Z]_{(X, Y, Z)}/(XZ - Y^2), \qquad X = z_2,\ Y = z_1,\ Z = z_1^2/z_2,$$
     where $A_2 R_+ = (X)$ is principal, but $A_1 R_+ = (X, Y)$ is not principal.
   - Let $R_1 := k[z_2, z_1/z_2]_{(z_2, z_1/z_2)}$ with $D_{R_1} = (z_2)$, dominating $R_+$. Set $B = \{1\}$, $U = \{1\}$, $E = \varnothing$, $b_1 = (2, 0, 1)$, $b_u = (-1, 1, -1)$, $\lambda_1(a,c,e) = c + e$, $\lambda_u(a,c,e) = c$, $\kappa = (0, 0, 1)$. Direct verification shows all conditions (1)–(7) of `def:c2-j01-full-toric-record`, (T5), and level $|\Lambda| = 2$ (with $g_1 = (1, 0, 1)$, $g_2 = (0, 0, 1)$, $\nu_1(a,c,e) = (a+c)/2$) hold at $R_1$.
   - Yet for *any* ideal $D_+ \subseteq R_+$ with $\sqrt{D_+ R_1} = (z_2)$, we have $V_{R_+}(D_+) \subseteq V_{R_+}(X) = V_{R_+}(\mathfrak{q}_0)$ where $\mathfrak{q}_0 = (X, Y)$ is the unique height-$1$ prime of $R_+$ containing $X$. Because $\mathfrak{q}_0$ is non-principal in the normal local domain $R_+$ while $\operatorname{ord}_{\mathfrak{q}_0}(X) = 2$, every nonzero $f \in R_+$ with $V_{R_+}(f) \subseteq V_{R_+}(\mathfrak{q}_0)$ has even order $2k$ along $\mathfrak{q}_0$ and hence $f \in X^k R_+^\times$. Any ratio $f_1/f_2 \in R_1$ therefore has $k_1 \ge k_2$, so $f_1/f_2 \in R_+$. Thus $R_+[T] = R_+$, giving $(R_+[T])_{\mathfrak{p}} = R_+ \neq R_1$ (since $z_1/z_2 \in R_1 \setminus R_+$).
   - When we instead pass to $X_t = \operatorname{nBl}_{A_1^2 A_2^{-1}}(X_{\mathrm{ch}})$ (blowing up $(X, Y, Z)$ on $R_+$), $R_1$ itself becomes a point of $X_t$ and both (T12) and (T13) hold.

2. **Failure of (T12) and (T13) if $D_t$ omits $(A_l)^N(A_{sN})^{-sl}$ (dropping (H3c)).**
   Take $M = \mathbb{Z}^3$, $b = 1$, $p = d = 3$, $V = \{1, 2\}$, $w(a, c, e) = c + 2e$, $N = 2$, $s = +1$, $\Lambda = \{1, 2\}$. On $D_+(\chi^{e_2}) = \operatorname{Spec} k[u_0, u_1^2/u_2]$ with local ring $R_t = k[x, y]_{(x, y)}$ ($x = u_0$, $y = u_1^2/u_2$), blow up $(x, y)$ and take $R = k[x, y/x]_{(x, y/x - 1)}$ with $D_R = (x)$. Setting $B = \{0\}$, $U = \varnothing$, $E = \{1\}$, $b_0 = (1, 0, 0)$, $b_E = (-1, 2, -1)$, $\lambda_0(a, c, e) = a - e$ (so $\nu_0(a, c, e) = a + c/2$), $\kappa = (0, 0, 1)$, all clauses of `def:c2-j01-full-toric-record`, (T5), and level $|\Lambda| = 2$ (with $g_1 = e_1$, $g_2 = e_2$) hold at $R$. If $D_t$ contained only the wall boundary $(x)$ and omitted $A_1^2 A_2^{-1} = (y)$, then every ratio of $D_t$-boundary monomials in $R$ would be a nonnegative power of $x$ (times a unit of $R_t$), so $y/x \notin (R_t[T])_{\mathfrak{p}}$ and (T12) fails. Including $A_1^2 A_2^{-1} = (y)$ in $D_t$ (so $D_t = (xy)$) restores both (T12) (with $T = \{y/x\}$) and (T13) ($\sqrt{(xy) R} = \sqrt{(x^2) R} = (x) = \sqrt{D_R}$).

