# Independent Mathematical Sanity-Check Digest (`WB-0165 v0.4`)

**Date:** 10 December 2026
**Auditor:** Gemini 4 Neon (Google), extra high effort (main session + 25 dedicated `monograph-editor` subagents)
**Base Proof Corpus Audited:** `RES_HUMAN_1_C3` checkpoint 09 (`TOME.tex`, **GPT-6 Astra (OpenAI), ChatGPT Pro mode**) across **Books III, IV, V, and VI.1** (**31 chapters total**: 25 subagent-audited chapters with 579 KB of line-by-line referee logs + 6 personal line-by-line chapter audits), plus cross-check of the 9 posted 6–8 December 2026 anonymous expositions.
**Epistemic Disclaimer:** This is an AI-on-AI independent mathematical verification pass. **No human mathematician has yet refereed these proofs.** Dedicated to the public domain under CC0 1.0 Universal.

---

## 1. Executive Verdict

- **Overall Mathematical Verdict: PASS — ZERO fatal mathematical errors, ZERO broken theorems, and ZERO unpatchable logical gaps** across all 31 audited chapters of Books III (4 ch.), IV (11 ch.), V (8 ch.), and VI.1 (8 ch.).
- **Computational Stress Check:** Book III Ch. 1 Lemma `lem:c2-j04-profile-rigidity` (profile rigidity in toric weak factorization, `OV-J04`) was additionally verified by an exhaustive 10,560-tuple exact rational Python check (**0 failures**).
- **Concrete `TOME.tex` cp09 Slips Patched in `v0.4`:** **13 concrete typographical, notational, directional, citation, or terse-omission slips** were identified in `TOME.tex` cp09, repaired cleanly in our `v0.4` monograph chapters, and cataloged in Section 2 below so `RES_HUMAN_1_C3` can fold them upstream into `TOME.tex`.
- **Minor Referee Watchlist for Lean-Source Confirmation (`RES_HUMAN_1_C3`):** **2 subtle interface checks** (Section 3 below) are sound under the expected Lean definitions and are flagged for explicit confirmation against the Lean 4 source by `RES_HUMAN_1_C3`.
- **Convention Register Refinements:** Two cross-Book precision catches (`rem:M1-M2-conductor` on normal-base Veronese vs. general conductor realization; `conv:C2` fixing $g \in S$ arbitrary rather than $g \in S^\times$, noting $g = 0$ recovers the characteristic-$p$ untilt $\zeta = p$) were fed back into Module 0B (`00B_DEFINITIONS_CONVENTIONS.tex`).

---

## 2. Thirteen Concrete `TOME.tex` cp09 Slips Patched in `v0.4` (Actionable for `RES_HUMAN_1_C3`)

| # | Book / Ch. | `TOME.tex` cp09 Source | Label / Location | Slip Found in `TOME.tex` cp09 | Fix Applied in `v0.4` |
|---:|---|---|---|---|---|
| 1 | **Book III, Ch. 1** | `earlier_31_ov_j04.tex` (`OV-J04`) | `lem:c2-j04-wall-crossing`, `lem:c2-j04-coherent-cones`, `thm:c2-j04-preservation` | Four terse polyhedral proof omissions: (a) inactive/phantom wall case; (b) hypograph proof for proper boundary faces; (c) common-face full-cone extension; (d) active-wall upper-endpoint justification. | All four arguments supplied in full in `ch3_01_j04_toric_weak_factorization.tex`; profile rigidity stress-tested on 10,560 rational tuples (0 failures). |
| 2 | **Book III, Ch. 2** | `earlier_28_ov_j01.tex` (`OV-J01`) | Line 1319; (T7); principal $H_R$; local symbols | (a) Free-index typo `$m_j$` instead of `$m_{j'}$`; (b) fractional $R$-ideal status of $I_{S,a}$ in (T7) without (T10); (c) $N_0 = \varnothing$ when $H_R$ is principal; (d) colliding local symbol $L$ vs. $L_{\mathrm{gr}}$. | Fixed `$m_j \to m_{j'}$`, explicitly verified fractional-ideal status and $N_0 = \varnothing$ branch, disambiguated $L_{\mathrm{gr}}$ vs. $L$. |
| 3 | **Book III, Ch. 3** | `earlier_29_ov_j02.tex` (`OV-J02`) | Lines 656, 797, 1180; §3.1 vs. §4 | (a) Typo `$KK = (x,y)$` instead of `$A = (x,y)$` (line 1180); (b) stray argument `$k$` in `ToricChartOver` (line 797); (c) wall-zigzag endpoint orientation understated (line 656); (d) ordinary parameter count $h = \mathrm{ht}(\mathfrak{p}' \cap F_0[Q_F^\times])$ after face localization even for inseparable residue extensions; (e) §3.1 vs. §4 Tag `0BFK` reconciliation. | All five fixed cleanly in `ch3_03_j02_wall_zigzags.tex`. |
| 4 | **Book III, Ch. 4** | `earlier_30_ov_j03.tex` (`OV-J03`) | `prop:c2-j03-boundary-interfaces`(1) (line 290); `def:c2-j03-weak-record` (line 51) | (a) **English inversion**: stated the snc complement contains the generic point $\eta$, rather than the open subset $V_2$; (b) Mathlib-induced directional slip calling the generization/localization map a *specialization*. | Inverted sentence corrected; *specialization* corrected to *generization/localization map*. |
| 5 | **Book IV, Ch. 1** | `09_adic.tex` (`MC-TORIC-ADIC`) | Stacks Project citations | Coarse Stacks references for formally smooth / regular-sequence lemmas. | Pinpointed exact Stacks tags `0G5Z` (Lemma 92.10.2) and `08SP` (Lemma 92.16.1). |
| 6 | **Book IV, Ch. 2** | `11_mixed.tex` (`MC-OVERBASE-TILT`) | Line 474; `thm:c3-mix-steps`(2) (line 583); `lem:c3-mix-equation`; `lem:c3-atlas-affine` | (a) Coordinate typo `a_l L_l` instead of `x_l L_l` (line 474); (b) ambiguous universal vs. existential lift quantifiers in `thm:c3-mix-steps`(2); (c) $p$-coefficient $= 1$ when $\deg M = 1$ implicit; (d) polynomial identity $E(E-1) = -(D^2-D)^2(3+4D-4D^2)$ compressed. | Fixed `a_l \to x_l`, disambiguated quantifiers explicitly, spelled out $\deg M = 1$ case and polynomial identity. |
| 7 | **Book IV, Ch. 8** | `17_interpolation.tex` (`MC-INTERPOLATING-IDEALS`) | Opening heading | Orphaned opening `\subsection{Small defect over a level class}` before any `\section` (would number `8.0.1`). | Promoted cleanly to `\section{Small defect over a level class}`. |
| 8 | **Book V, Ch. 1** | `19_block.tex` (`OV-I04`) | `lem:c3-block-level` (line 94) | Overly narrow inductive-branch citation: Case 1 can preserve effective dimension $n$ while strictly dropping torus rank $j' < j(A)$ (witness: $\mathbb{A}^2$ with $\mathrm{wt}(x)=1, \mathrm{wt}(y)=0, \pi=(y), \xi=(x)$). Theorem holds unconditionally because $H(A,m,0)$ covers both branches. | Corrected proof to invoke both dimension-drop and rank-drop branches of $H(A,m,0)$. |
| 9 | **Book V, Ch. 3** | `21_jets.tex` (`OV-I02`) | `lem:c3-jet-pair` (line 728 vs. 770) | Statement ellipsis: uniqueness/overlap clause omitted repeating *"integrally closed"*, even though line 770 of its proof explicitly requires it. | Restored *"integrally closed"* in the statement of `lem:c3-jet-pair`. |
| 10 | **Book V, Ch. 5** | `23_colours.tex` (`OV-I05`) | `lem:c3-laurent-middle` (lines 542–548) | Referred to a bare $\mathfrak{b}$-chart where $\mathfrak{a}=(a_0)$ and $P=(p_0)$ need not both be globally principal simultaneously; the proof requires the $\mathfrak{b}P$-product chart $\overline{A[\mathfrak{b}P/(a_0 b'_0 p_0)]}$. | Replaced bare $\mathfrak{b}$-chart with the explicit $\mathfrak{b}P$-product chart. |
| 11 | **Book V, Ch. 7** | `25_lifts.tex` (`OV-I07`) | Stacks citation | Cited Tag `00P7` for the smoothness/étale lifting lemma. | Refined to exact Stacks Section 10.119 / Lemma 10.119.13 (Tag `00PH`). |
| 12 | **Book V, Ch. 8** | `26_log.tex` (`OV-I08`) | `prop:c3-log-ideal`; `lem:c3-log-jets` | (a) Cited `lem:c3-chain-regular` (stated over a perfect field) over $\mathbb{Z}_{(p)}$ without noting that its flat-with-regular-fibre proof via `lem:c3-chain-flat` (Tags `031E`, `00OF`, `04QM`) applies unconditionally over $\mathbb{Z}_{(p)}$; (b) local unit ratio $V$ collided with untilt ring $V = W/(\xi)$. | Made the unconditional $\mathbb{Z}_{(p)}$ flat-fibre invocation explicit; renamed local unit ratio $V \to v_x$. |
| 13 | **Book VI.1, Ch. 3** | `29_additive.tex` (`OV-D03`) | Cardinality bound | Symbol clash `|C| \le |K|` using absolute-value bars for set cardinality alongside real norms $|\cdot|$ on the same page. | Replaced set cardinalities with `\#C \le \#K < \#\widetilde{P}`. |

*Note also two structural/order corrections carried into `v0.4` (not errors in proofs, but dependency-order fixes):*
- `prior_040.tex` (`thm:small-extension`) belongs in **Book I, Part I.1** (cited by Books I, II, and VI), not Book II;
- `10_divisors.tex` (`MC-COMPONENT-FRAMES`) belongs at **Book IV, Ch. 10** (matching 8 Dec Part 2c §§16–17) rather than Ch. 2;
- `27_semistable.tex` (`OV-D01`) belongs at **Book VI.1, Ch. 2** (right after `OV-D09`), because `33_wild.tex` (`OV-D02`) imports `lem:c3-d01-normal`, `thm:c3-d01-chart`, and `thm:c3-d01-transfer`;
- In `BOOK_2`, `lem:sc32-etale-presentation` heading already carries the working-edition correction *"finite presentation"* rather than *"finite étale presentation"*.

---

## 3. Two Minor Referee Watchlist Items for `RES_HUMAN_1_C3` to Confirm Against Lean

Neither item indicates a broken theorem; both are boundary hypotheses that are implicitly guaranteed by the standard Lean structure definitions and should be confirmed verbatim in the Lean source during `RES_HUMAN_1_C3`'s rigor sweep:

1. **Book V, Ch. 1 (`19_block.tex`, `lem:c3-block-change`, line 51):** Confirm that `res-varieties` §11.2 induces the closure torus on the boundary stratum via the reduced grading or a *saturated* direct-summand sublattice $\Lambda_{\mathrm{sat}} \subseteq \mathbb{Z}^j$. (If the induced weight sublattice were unsaturated of index divisible by $p$, dividing weights by $p$ would obstruct formal $p$-th root extraction of $1 + Z^p$ in $k[[Z]]$.)
2. **Book VI.1, Ch. 3 (`29_additive.tex`, `thm:c3-d03-block`):** Confirm that no internal helper inside Book I's `ExistsNormalFrameExtension` / `FrameValuesProperties` silently assumes $|\alpha(c)| \le 1$ on the nontrivially valued ground field $C$ outside the scaled finite relations handled explicitly in the theorem.

---

## 4. Chapter-by-Chapter Audit Index (31 Chapters Audited)

### Book III — Weak Factorization (`BOOK_3.pdf`, 4/4 chapters audited)
- Ch. 1 (`OV-J04`, `ch3_01_j04_toric_weak_factorization.tex`) — **PASS** (4 polyhedral omissions closed; 10,560-tuple Python verification) — log: `books/book3_weak_factorization/sanity_ch3_01.md`
- Ch. 2 (`OV-J01`, `ch3_02_j01_toroidalizing_towers.tex`) — **PASS** (free-index typo + fractional-ideal/principal-$H_R$ clarifications) — log: `books/book3_weak_factorization/sanity_ch3_02.md`
- Ch. 3 (`OV-J02`, `ch3_03_j02_wall_zigzags.tex`) — **PASS** (`KK -> A`, stray `k`, zigzag orientation, inseparable residue height) — log: `books/book3_weak_factorization/sanity_ch3_03.md`
- Ch. 4 (`OV-J03`, `ch3_04_j03_scheme_conversion.tex`) — **PASS** (English inversion on $V_2$ + generization/specialization fixed) — log: `books/book3_weak_factorization/sanity_ch3_04.md`

### Book IV — Mixed Characteristic & Char-0 Bridge (`BOOK_4.pdf`, 11/11 chapters audited)
- Ch. 1 (`MC-TORIC-ADIC`, `ch4_01_adic.tex`) — **PASS** (Stacks `0G5Z`/`08SP` pinpointed) — log: `books/book4_mixed_characteristic/sanity_ch4_01.md`
- Ch. 2 (`MC-OVERBASE-TILT`, `ch4_02_mixed.tex`) — **PASS** (`a_l -> x_l`, lift quantifiers, $\deg M = 1$, polynomial identity) — log: `books/book4_mixed_characteristic/sanity_ch4_02.md`
- Ch. 3 (`MC-WINDOW-DICTIONARY`, `ch4_03_window.tex`) — **PASS** — log: `books/book4_mixed_characteristic/sanity_ch4_03.md`
- Ch. 4 (`MC-POLYDISC-SECTIONS`, `ch4_04_sections.tex`) — **PASS** — log: `books/book4_mixed_characteristic/sanity_ch4_04.md`
- Ch. 5 (`MC-GERM-DICTIONARIES`, `ch4_05_gauss.tex`) — **PASS** — log: `books/book4_mixed_characteristic/sanity_ch4_05.md`
- Ch. 6 (`MC-TORUS-DESCENT` Pt 1, `ch4_06_torus.tex`) — **PASS** — log: `books/book4_mixed_characteristic/sanity_ch4_06.md`
- Ch. 7 (`MC-TORUS-DESCENT` Pt 2, `ch4_07_towers.tex`) — **PASS** — log: `books/book4_mixed_characteristic/sanity_ch4_07.md`
- Ch. 8 (`MC-INTERPOLATING-IDEALS`, `ch4_08_interpolation.tex`) — **PASS** (orphaned opening subsection promoted) — log: `books/book4_mixed_characteristic/sanity_ch4_08.md`
- Ch. 9 (`MC-LOCAL-CHART-TOWER`, `ch4_09_local.tex`) — **PASS** — log: `books/book4_mixed_characteristic/sanity_ch4_09.md`
- Ch. 10 (`MC-COMPONENT-FRAMES`, `ch4_10_divisors.tex`) — **PASS** (reordered to true logical terminus matching Part 2c §§16–17) — log: `books/book4_mixed_characteristic/sanity_ch4_10.md`
- Ch. 11 (`A-TEMKIN`, `ch4_11_temkin_bridge.tex`) — **PASS** (personal line-by-line audit + reconciled with 7 Dec `res-quasi-excellent` §5)

### Book V — Functorial Resolution (`BOOK_5.pdf`, 8/8 chapters audited)
- Ch. 1 (`OV-I04`, `ch5_01_block.tex`) — **PASS** (`lem:c3-block-level` rank-drop branch fixed; watchlist item #1 flagged) — log: `books/book5_functorial_resolution/sanity_ch5_01.md`
- Ch. 2 (`OV-I01`, `ch5_02_arcs.tex`) — **PASS** — log: `books/book5_functorial_resolution/sanity_ch5_02.md`
- Ch. 3 (`OV-I02`, `ch5_03_jets.tex`) — **PASS** (`lem:c3-jet-pair` integrally closed qualifier restored) — log: `books/book5_functorial_resolution/sanity_ch5_03.md`
- Ch. 4 (`OV-I03`, `ch5_04_centre.tex`) — **PASS** — log: `books/book5_functorial_resolution/sanity_ch5_04.md`
- Ch. 5 (`OV-I05`, `ch5_05_colours.tex`) — **PASS** (`lem:c3-laurent-middle` $\mathfrak{b}P$-product chart clarified) — log: `books/book5_functorial_resolution/sanity_ch5_05.md`
- Ch. 6 (`OV-I06`, `ch5_06_window.tex`) — **PASS** (also triggered Module 0B `conv:C2` $g \in S$ precision update) — log: `books/book5_functorial_resolution/sanity_ch5_06.md`
- Ch. 7 (`OV-I07`, `ch5_07_lifts.tex`) — **PASS** (Stacks `00PH` pinpointed) — log: `books/book5_functorial_resolution/sanity_ch5_07.md`
- Ch. 8 (`OV-I08`, `ch5_08_log.tex`) — **PASS** (`lem:c3-chain-regular` over $\mathbb{Z}_{(p)}$ clarified; unit ratio $V \to v_x$) — log: `books/book5_functorial_resolution/sanity_ch5_08.md`

### Book VI, Part VI.1 — Semistable Local Uniformization (`BOOK_6.pdf`, 8/8 chapters audited)
- Ch. 1 (`OV-D09`, `ch6_01_d09_differentials.tex`) — **PASS** (personal line-by-line audit; verified Bouis 2023 Cartier comparison & Part 3 App. B alignment)
- Ch. 2 (`OV-D01`, `ch6_02_d01_semistable_charts.tex`) — **PASS** (personal line-by-line audit; reordered ahead of `OV-D02`)
- Ch. 3 (`OV-D03`, `ch6_03_d03_additive_flows.tex`) — **PASS** (`|C| \le |K| \to \#C \le \#K`; watchlist item #2 flagged) — log: `books/book6_semistable_reduction/sanity_ch6_03.md`
- Ch. 4 (`OV-D04`, `ch6_04_d04_overconvergent_models.tex`) — **PASS** (personal line-by-line audit)
- Ch. 5 (`OV-D05`, `ch6_05_d05_flow_disc_slice.tex`) — **PASS** (personal line-by-line audit)
- Ch. 6 (`OV-D06`/`OV-D07`, `ch6_06_d06_d07_terminal_pairs.tex`) — **PASS** (personal line-by-line audit)
- Ch. 7 (`OV-D02`, `ch6_07_d02_wild_one_variable.tex`) — **PASS** (`cor:c3-r8` verified live) — log: `books/book6_semistable_reduction/sanity_ch6_07.md`
- Ch. 8 (`OV-D08`, `ch6_08_d08_tilted_fields.tex`) — **PASS** — log: `books/book6_semistable_reduction/sanity_ch6_08.md`
- *Book VI Parts VI.2–VI.3 (Ch. 9–16, `OV-D14` through `OV-D17`)* incorporate our eight standalone human-grade Section 8 expositions previously cross-checked against 1,267 disk-verified Lean 4 anchors (Packs 5–12) and now cross-referenced 1-to-1 to 8 December Part 3 Appendix A.2–A.3.

---

## 5. Post-`RES_HUMAN_1_C4` (cp01–cp02) Cross-Audit Patch Log (`v0.4` Update)

Following `RES_HUMAN_1_C4` checkpoints 01–02 (10 December 2026, 22:10–22:57 UTC), every mathematical precision catch logged by GPT-6 Astra in `records/C4/D12.md`, `D11.md`, `D10.md`, `REVISION_FF.md`, `REVISION_Q.md`, `TELEGRAMS.md`, and `LC_CHECK.md` was audited directly against our Book VI Chapters 10–12, Book II, Book IV Ch. 11, Module 0A, and Back Matter Appendix, and patched cleanly:

- **Book VI, Ch. 10 (`OV-D12`, `ch6_10_d12_toroidalization_gauss_charts.tex`, 13 fixes):** Reversed strict Taylor norm inequality fixed (`|J|_{\zeta_r} < \sup_{\mathrm{ball}(m)} |J|`); invalid conjugates claim over non-Henselian $F_0$ replaced with strict ultrametric two-least-values polynomial tie proof; witness-of-motion bound (`X < mg`, not arbitrary axes) and direct small push restored; monomial-ideal equality replaced with *same integral closure*; finite centres proved via homogeneous unit-generator subsets (not bare compactness); $N > 0$, positive test radius $t > 0$, `IsChart` vs. bare framed ring, `IsStandardEtale` derivative bound, small ground multiple of $i(p_0)$, nonzero parameter filter, `\chi|_{\Gamma_{E_b}} \equiv 1` on the entire ground value group, perfect vs. algebraically closed $\kappa$ (Artin–Schreier $X^p - X - 1$ test), $K = \mathrm{Frac}(A)$ in normalization finiteness, all 4 class-implication premises, twisting descent on $F_3$, and strict local generator exclusion (`\|C_M\| > e^{-M}`) all restored cleanly (all 57 labels and 181 Lean concordance rows intact).
- **Book VI, Ch. 11 (`OV-D11`, `ch6_11_d11_vertical_dilatations.tex`, 14 fixes):** Reversed `D11-072` vanishing locus (*on* whose vanishing locus, not *off*), reversed `D11-126` chart inclusion (`A^\sharp \subseteq B^\sharp`, not $\supseteq$), erroneous parenthetical `(or I' \preceq_w 1_B)`, blowup-stalk fractional-module extension (`\Delta_x(R'')T` without recomputing inverses on $T$), missing $R \le \xi$ branch split in Stages 6–8, Veronese degree $d$ for normalized Rees algebra generation in degree 1, exact domination + normalization-localization proof in Stage 10, common-stalk $S_1$ prime-filtration proof, normal base-changed lift in `IsGoodLocus`, subspace continuity on $\mathcal{T}_1(F)$, pointwise center coincidence, `isStrictlyStable_mul_add_pow` line 91/100 note, and Remark `d11:rem:part3-lemma62-dep` (documenting C4's catch that 8 Dec Part 3 Lemma 6.2 attributes strictness to subdivision whereas `ToricRefinementStrictness.lean` lines 26–28 takes that argument unused) all patched cleanly (all 60 original labels + 1 new remark label and 159 concordance rows intact).
- **Book VI, Ch. 12 (`OV-D10`, `ch6_12_d10_form_descent_relative_resolution.tex`, 13 fixes):** Countability of valuation range $v_E(E)$ vs. field $E$ fixed; reversed multiplicative pivot terminology fixed (largest multiplicative norm / least additive order); $\mathrm{Frac}(A)=K$ and characteristic-free conductor denominator clearing fixed; Stacks Tags `031T`/`00PD` replacing `031O`; unit denominator $u_d \in R^\times$ outside centre and étale idempotent direct-factor flatness fixed; logarithmic coordinates corrected to nonzero field elements $e_a \in K^\times$; support local ring $R_w$ distinguished from valuation ring and center; family-patching neighborhood hypotheses & norm-equality walls restored; quantifier order for $\Psi$, two-clause `RefinesOnHighRankLocus`, pre-refinement strip proof, and $U_1 = \emptyset$ / `[Tag 08YD]` closedness fixed; rational cutoffs strictly inside transition collar, conditional principalization clause in relative seeing, explicit `(p1, p2, p3)` premises, and `D10-172` namespace/theorem lines clarified (all 45 labels and 179 concordance rows intact).
- **Cross-volume reconciliations & CC0 Outer Expositions remix:** Updated `BOOK_2.tex` (7 Dec `res-F-finite` 7-page revision `c41ca5a`, p. 2 dependency update for Thms. 1.3/1.4/1.6 and p. 6 flow rewrite), `BOOK_4.tex` Ch. 11 (`REVISION_Q.md`: Stacks Lemma 15.53.2 Tag `07QU`, bad-locus centers, base characteristic $0$ when $p \neq 0$ on integral component), `BOOK_6.tex` (15 A.2 description headings + Part 3 Lemma 6.2 catch), `appC_things_for_humans.tex` (Swanson & Huneke p. 230 reversed signs, Part 3 Lemma 6.2, `res-large-characteristic` §3.5 p. 17 line 518), and bundled all nine verbatim CC0 7–8 December expositions (`c41ca5a`, zero prose rewritten) into `outer_expositions/` (`OUTER_A` 419 pp., `OUTER_B` 244 pp., `OUTER_C` 80 pp.; 0 ref/cite/dup issues) plus `COMPLETE_REMIXED_MASTER.tex`.

