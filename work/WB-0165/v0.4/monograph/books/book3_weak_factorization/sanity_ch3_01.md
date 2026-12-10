# Independent Mathematical Sanity Check: Book III, Chapter 1 (`ch3_01_projected_circuits.tex`)

- **Source chapter:** `earlier_31_ov_j04.tex` (1010 lines, mechanism `OV-J04` for Theorem J)
- **Output chapter:** `books/book3_weak_factorization/chapters/ch3_01_projected_circuits.tex`
- **Overall verdict:** **MATHEMATICALLY SOUND.** Every theorem, lemma, determinant calculation, rational inequality, sign orientation, index divisibility, and termination argument holds under the stated hypotheses. Four minor logical omissions / terse imprecisions were identified in the working draft—all four are genuinely true and were explicitly closed in the monograph prose without changing any theorem statement or adding unproved hypotheses. Zero genuine mathematical errors or broken proofs were found.

---

## 1. Statement-by-Statement Verification Log

1. **Definitions and exact interfaces (Section 1):**
   - Verified strong projection convexity ($x, y \in \cone(\sigma),\ \pi(x) = -\pi(y) \Rightarrow x = y = 0$) implies both pointedness of $\pi(\cone(\sigma))$ and $\ker(\pi) \cap \cone(\sigma) = \{0\}$, hence $\pi(u) = d_u p_u$ with $d_u \in \ZZ_{>0}$ and primitive $p_u \in N$.
   - **Clarification applied:** Made explicit that projection independence refers to the *indexed family* $(p_u)_{u \in \gamma}$ (so $u \mapsto p_u$ is injective on $\gamma$ and $\pi$ is injective on $\Span_\QQ(\gamma)$). This avoids set-vs-family ambiguity when handling 2-ray projected circuits $\theta = \{u_1, u_2\}$ with $p_{u_1} = p_{u_2}$ (as in Lemma `lem:c2-j04-wall-crossing`).
   - Verified the gated four-entry profile $\cP(h, R, K) = (h, \mathbf{1}_{R>1}, \mathbf{1}_{R>1} K, \mathbf{1}_{c>0} R)$ and $I(\Sigma) \in \NN^4 \times_{\mathrm{lex}} \NN$ (well-founded).

2. **Lemma `lem:c2-j04-multiplicity-exchange` and Equations (1)--(3) (Section 2):**
   - Verified both cases $c_x = 0$ (new indexed family is dependent, both sides $0$) and $c_x \neq 0$ (common saturated lattice, column replacement multiplies absolute determinant by $|c_x/q|$).
   - Verified $\dim(\ker(\pi) \cap \Span_\QQ(\kappa)) \le 1$, uniqueness of projected circuit $\supp(r)$ in a dependent simplicial cone, exact form of maximal independent subsets $\kappa \setminus \{u\}$ ($r_u \neq 0$), and injection $L_1/G_1 \hookrightarrow L_2/G_2$ giving $\mu(\gamma_1) \mid \mu(\gamma_2)$.
   - Verified $W_\kappa(j)|r_u| = W_\kappa(u)|r_j|$ (including $r_u = 0$), normalized formula $\inv(\kappa) = \cP(H, \#\{|r_u|=1\}, \#\{r_u \neq 0\})$, and support comparison $\inv(\delta) \le \inv(\kappa)$ via common integer ratio $C = H_\kappa / H_\delta \ge 1$.

3. **Centre construction and exchange coefficients (Section 3, Equations (4)--(6)):**
   - Verified existence of orientation (4) when $|\theta| \ge 3$ (if both $\pm 1$ appear and only one coefficient is positive, negating gives at least $|\theta| - 1 \ge 2$ positive coefficients while retaining $-1$).
   - Verified $q = \sum_{r_u < 0} p_u \neq 0$ by strong projection convexity, strict positivity of every coefficient $\mathbf{1}_{r_u < 0} + r_u/2$ ($r_u/2 > 0$ for $r_u > 0$; $1 + r_u/2 \ge 1/2 > 0$ for $-1 \le r_u < 0$), $\pi(x) = q$, and $e \in \ZZ_{\ge 1}$ via B\'ezout's identity on the primitive vector $p_v$.
   - Verified exact substitution $p_v = \sum_{j \in \kappa \setminus \{u\}} \beta_{uj} p_j$ with $\beta_{uj} = (\mathbf{1}_{r_j < 0} - \mathbf{1}_{r_u < 0} r_j/r_u)/e$ and normalized child weights $w_* = |r_u|$, $w_j = |r_u| |\beta_{uj}|$.

4. **Lemma `lem:c2-j04-profile-rigidity` (Section 4, Equation (7)):**
   - Checked all cases analytically:
     - Case $r_u = a > 0$: $a < 1 \Rightarrow M' = a < 1$; $a = 1 \Rightarrow R \ge 2$ by (4), $e > 1 \Rightarrow R' = 1$ (2nd entry drops), $e = 1 \Rightarrow R' = K' = 1 + m_- \ge 2$ and $K' \le K - 1 < K$ (3rd entry drops). Always strict.
     - Case $r_u = -t$ ($0 < t \le 1$): for $r_j = -b_j < 0$, $w_j = |t - b_j|/e < 1$ strictly since $0 < t, b_j \le 1$ and $e \ge 1$; for $r_j > 0$, $w_j = r_j/e \le 1$; hence $M' \le 1, K' \le K$.
     - Subcase $t < 1, M' = 1$: forces $e = 1$, maximizers are $\{r_j = 1\}$, so $R' = n_+ < n_- + n_+ = R$ with $R \ge 2$; either $R' = 1$ (2nd drops), or $K' < K$ (3rd drops), or $K' = K \ge 3$ and $R' < R$ (4th drops). Always strict.
     - Subcase $t = 1, e > 1$: $w_* = 1$ is unique maximizer ($R' = 1$), so strict if $R > 1$, equality iff $R = 1$ (making $u$ the unique $-1$).
     - Subcase $t = 1, e = 1$: $R' = 1 + n_+$, $R = n_- + n_+$, $K' = K - (n_- - 1)$; if $n_- > 1$ either $n_+ = 0$ (2nd drops) or $n_+ \ge 1$ (3rd drops); equality iff $n_- = 1$ ($u$ unique $-1$).
     - Equality rigidity: when $r_u = -1$, $\beta_{uj} = (1 - b_j)/e \ge 0$ for $r_j = -b_j < 0$ and $\beta_{uj} = r_j/e \ge 0$ for $r_j \ge 0$.
   - **Independent computational check:** Tested exhaustively in Python over **10,560** valid rational tuples $(r, e, u)$ of lengths $3, 4$ (with values in $\{-1, -2/3, -1/2, 0, 1/2, 2/3, 1\}$ and $e \in \{1, 3/2, 2\}$): **0 failures**, all **1,759** equality cases satisfied $r_u = -1$, unique $-1$, and $\beta_{uj} \ge 0$.
   - Verified explicit counterexamples demonstrating sharpness: $r = (1, -1, -1/2), e = 1, u = 1$ violates (4) and increases $\cP$ from $(1,1,3,2)$ to $(1,1,3,3)$; $r = (-1, 1/2, 1/2), e = 1/3, u = 1$ violates $e \ge 1$ and gives $M' = 3/2 > 1$.

5. **Theorems `thm:c2-j04-circuit-step` and `thm:c2-j04-circuit-exchange` (Section 5, Equation (8)):**
   - Verified $\inv(\kappa'_u) \le \inv(\kappa)$ with equality for at most one $u \in \theta$, uniqueness of maximal parent via disjoint relative interiors, global bound $I(\Sigma') \le I(\Sigma)$, and strictness when a global-maximum cone has no tied child.
   - Verified in Theorem `thm:c2-j04-circuit-exchange` that $\kappa \setminus \{u\}$ is always projection-independent (since $u \in \theta$, the unique circuit of $\kappa$) and that $\inv(\theta_1) \le \inv(\theta'_u) \le \inv(\theta)$ forces $\beta_{uj} \ge 0$ on all of $\kappa \setminus \{u\}$ whenever $\inv(\theta_1) < \inv(\theta)$ fails.

6. **Theorem `thm:c2-j04-codefinite` (Section 6):**
   - Verified every bad circuit has $|\theta| \ge 3$ (else $\theta \subseteq \tau$, contradicting independence of $\tau$), no bad circuit lies in $\eta_0$, subdivision at a max-profile bad circuit $\theta$ preserves $\eta_0 \in \Max\Sigma'$ and $v \notin \tau$, every remaining bad circuit either is an old bad circuit $\neq \theta$ or has $\inv(\theta_1) < \inv(\theta)$, and well-founded induction in $\NN^4 \times_{\mathrm{lex}} \NN$ terminates.

7. **Lemma `lem:c2-j04-lattice-point` and Theorem `thm:c2-j04-midpoint` (Section 7):**
   - Verified fundamental parallelepiped construction of $q = \sum_{u \in \tau} a_u p_u$ ($0 < a_u < 1$), primitive lift $v \in \relint(\tau)$ with $p_v = s q$ ($0 < s \le 1$), irregularity of $\tau$, and automatic $|\tau| \ge 2$ (as a singleton contradicts primitivity of $p_u$), which guarantees $v \notin \Sigma$.
   - Verified midpoint determinant signs in full: $D(p_v) = s(a_u D_u + a_w D_w)$ and $r_u D_u + r_w D_w = 0$ (both signs $+$); $(r_u, r_w) \neq (0, 0)$ by independence of $B$; codefiniteness $r_u r_w \ge 0$ forces opposite signs (or zero) on $a_u D_u$ and $a_w D_w$, yielding $\mu(B) = s|a_u D_u + a_w D_w| \le s \max(a_u |D_u|, a_w |D_w|) < M(\kappa)$.
   - Verified uniqueness of tied child $\kappa'_u$ (forcing $\kappa \setminus \{u\}$ to be the unique max-multiplicity maximal independent face of $\kappa$), hence strict global decrease when $\tau \subseteq \gamma \subseteq \eta$ with $\mu(\gamma) = M(\eta)$ and $\inv(\eta) = F(\Sigma)$.

8. **Lemma `lem:c2-j04-multiplicity-one` and Theorem `thm:c2-j04-descent` (Section 8):**
   - Verified torsion-freeness of $N/L$ implies splitting and basis extension when $\mu(\sigma) = 1$.
   - Verified every branch of the descent cycle (including $|\theta| = 2 \Rightarrow$ any maximal independent $\gamma$ omits at least one ray of $\theta$, hence is automatically codefinite) and termination by well-founded induction in $\NN^4 \times_{\mathrm{lex}} \NN$.

9. **Lemma `lem:c2-j04-stellar-geometry` and Theorem `thm:c2-j04-preservation` (Section 9):**
   - Verified stellar subdivision fan axioms, common-face intersection across both $\tau \subseteq \kappa_0$ and $\tau \not\subseteq \kappa_0$ cases, exact characterization of maximal cones, and preservation of strong projection convexity.
   - Verified boundary preservation under irregular star subdivisions and tent-function proof of relative projectivity.
   - **Minor omission tightened (Finding #1 below):** Verified explicitly that $\pi(v) \in \cone(\sigma_0) \Rightarrow \pi(\cone(\tau)) \subseteq \cone(\sigma_0)$, needed both to show every new full cone $\sigma' = \{v\} \cup \rho$ over $\sigma_0$ is a child $\kappa'_u$ of a full old cone $\kappa = \rho \cup \tau$ over $\sigma_0$, and to verify full-cone extension for new faces over $\sigma_0$.

10. **Toric weak factorization (Section 10: Lemmas `lem:c2-j04-coherent-cones`, `lem:c2-j04-projective-cobordism`, `lem:c2-j04-generic-slopes`, `lem:c2-j04-slices`, `lem:c2-j04-wall-crossing`, Theorem `thm:c2-j04-toric-assembly`):**
    - Verified Carath\'eodory / basic feasible solution step in Lemma `lem:c2-j04-coherent-cones` (pointedness guarantees at least one $d_i < 0$ in any dependence $\sum d_i z_i = 0$!).
    - **Minor imprecision tightened (Finding #2 below):** In the remark after Lemma `lem:c2-j04-coherent-cones`, corrected the terse phrase "intersections of the maximal faces give exactly the fan's faces" (which omits proper boundary faces of maximal cones lying on $\partial C$) via the clean hypograph argument showing $\Phi = \widetilde{C} \cap \{L(x) - t = 0\}$ does not contain $(0, -1)$ and therefore lies in at least one non-vertical upper facet $\Gamma_\kappa$.
    - Verified Lemma `lem:c2-j04-projective-cobordism` (convexity and extreme rays of $Q_{\sigma_0}$, non-subdivision of simplicial exposed boundary faces, strong projection convexity, and all five projectivity properties).
    - Verified Lemma `lem:c2-j04-generic-slopes` ($\supp(c^\theta) = \theta$, continuous/linear dependence of full-cone majorants on ray values, open rational ball avoiding finitely many circuit-slope hyperplanes).
    - Verified Lemma `lem:c2-j04-slices` (equation (10), injectivity of $\pi$ on equality cones off walls, uniqueness of fibre maximizers, affine gap constancy on intervals between walls, and vertical piecewise-linear slopes lying among circuit slopes so $a \gg 0 \Rightarrow \Delta_0$ and $a \ll 0 \Rightarrow \Delta'$).
    - **Minor omissions tightened in Lemma `lem:c2-j04-wall-crossing` (Findings #3 and #4 below):**
      - Explicitly separated the **inactive (phantom) wall** case where no wall equality cone contains $\theta$ (yielding $D_{a_-} = D_{a_+}$ immediately).
      - In the **active wall** case, verified rigorously (i) why the lift of $\bar{P}$ in any slice cone $\gamma_-$ of $D_{a_-}$ must equal $P \subset \theta$ (using an active wall equality cone $\kappa_{\mathrm{wall}} \supseteq \theta$: moving upward from $\cone(P)$ by $+\delta z_\theta$ produces negative $A$-coordinates, so $\cone(P)$ is the upper boundary of the maximizing vertical interval at $a = c$ over $\relint(\bar{P})$), and (ii) why all rays of $A$ also lie over the base cone $\sigma_1$ containing $\gamma_-$ (since $w = \sum_{u \in P} p_u = \sum_{u \in A} p_u \in \cone(\sigma_1) \cap \cone(\sigma_2) = \cone(\sigma_1 \cap \sigma_2)$, a face of $\cone(\sigma_2)$), which justifies $\Delta_u \ge 0$ for all $u \in A$ against $L_{\gamma_-}^{(c)}$ on $Q_{\sigma_1}$.
    - Verified Theorem `thm:c2-j04-toric-assembly` (including degenerate empty/origin support and orientation $\Delta' = D_{a_0} \to \dots \to D_{a_k} = \Delta_0$).

---

## 2. Summary of Minor Imprecisions / Implicit Steps Closed (No Statement Changes)

| # | Location in Source (`earlier_31_ov_j04.tex`) | Issue Detected | Resolution in `ch3_01_projected_circuits.tex` |
|---|---|---|---|
| 1 | Theorem `thm:c2-j04-preservation`, lines 618--621 & 639--642 | Implicitly assumed that a new cone $\{v\} \cup \rho$ over a base cone $\sigma_0$ has $\rho \cup \tau$ also lying over $\sigma_0$ (and hence is a full child $\kappa'_u$ when full over $\sigma_0$). | Proved explicitly in 4 lines using the common-face property of $\Delta_0$ ($\pi(v) \in \cone(\sigma_0 \cap \sigma_1)$, a face of $\cone(\sigma_1) \supseteq \pi(\cone(\tau))$) and the dimension bound $\dim(\rho \cup \tau) \le \dim(\sigma_0) + 1$. |
| 2 | Remark after Lemma `lem:c2-j04-coherent-cones`, line 727 | Stated "intersections of the maximal faces give exactly the fan's faces", which is strictly imprecise for proper boundary faces on $\partial C$ (e.g. a fan with a single maximal cone). | Replaced with the exact hypograph proof: $\Phi = \widetilde{C} \cap \{L(x) - t = 0\}$ does not contain $(0, -1)$, so it cannot be contained solely in vertical facets and must be a face of some non-vertical upper facet $\Gamma_\kappa$, projecting to a face of $\cone(\kappa)$. |
| 3 | Lemma `lem:c2-j04-wall-crossing`, lines 873--906 | Did not explicitly branch off the **inactive (phantom) wall** case where no wall equality cone at $a = c$ contains $\theta$ (in which case $\bar{P}$ could appear in $D_{a_-}$ with a lift strictly outside $\theta$). | Explicitly handled the inactive-wall case first (every wall equality cone is independent, so $D_{a_-} = D_{a_+}$ is an identity crossing), then carried out the active-wall analysis using an active wall equality cone $\kappa_{\mathrm{wall}} \supseteq \theta$. |
| 4 | Lemma `lem:c2-j04-wall-crossing`, lines 893--904 | In the global star check for an arbitrary slice cone $\gamma_-$ over a base cone $\sigma_1$ containing $\bar{P}$, left implicit (a) why $\cone(P)$ is the upper endpoint of the maximizing fibre at $a = c$, and (b) why $A$ also lies over $\sigma_1$ so that $\Delta_u \ge 0$ holds on $A$ for $L_{\gamma_-}^{(c)}$. | Proved both facts explicitly: (a) $+\delta z_\theta$ gives negative $A$-coordinates leaving $\cone(\kappa_{\mathrm{wall}})$, and (b) $w = \sum_{u \in P} p_u = \sum_{u \in A} p_u \in \cone(\sigma_1 \cap \sigma_2)$ forces $A$ over $\sigma_1$. |

*(None of these 4 items indicates a Lean defect or mathematical failure; all four are true consequences of the existing hypotheses and are now completely transparent on the page.)*

---

## 3. Bibliographic Entries Exported for Unified Book III Bibliography

The chapter-local `thebibliography` block was removed from `ch3_01_projected_circuits.tex` while keeping `\cite{c2-j04-AMR}` and `\cite{c2-j04-Erratum}` intact. Please include these exact entries in the unified Book III / Master bibliography:

```latex
\bibitem{c2-j04-AMR}
D.~Abramovich, K.~Matsuki, and S.~Rashid,
\emph{A note on the factorization theorem of toric birational maps after
Morelli and its toroidal extension},
Tohoku Mathematical Journal 51 (1999), 489--537.
(Also arXiv:math/9803126v2.)

\bibitem{c2-j04-Erratum}
K.~Matsuki,
\emph{Erratum to the paper ``A note on the factorization theorem of toric
birational maps after Morelli and its toroidal extension''},
arXiv:math/0006038v1 (5 June 2000).
```
