# Notes for `RES_HUMAN_1_C3`: Pack 7 (`OV-D15`, Step S6 — Descent to a Finite Field Level)

## 1. Exact Scope and Master Theorem
- **Ledger row:** `OV-D15` (Step S6 of Section 8 of `overview.tex`: *Descent to a finite field level*).
- **Master Lean theorem:** `semistableBlowupWithLogChartsDescends : SemistableBlowupWithLogChartsDescends` (`SemistableReduction/FormDescent/LogChartBlowups/SemistableReductionWithLogCharts.lean:483-490`), wrapping:
  - `semistableBlowupWithLogChartsDescends_of_chartDescent` (`FormDescent/LogChartBlowups/SemistableBlowupDescent.lean:14-43`), and
  - `semistableBlowupDescendsToFracField_of_chartDescents` (`FormDescent/ChartFormDescent/ChartFormDescent.lean:72-74`).
- **Delivered files:**
  - `OV_D15_FINITE_DESCENT.tex` / `OV_D15_FINITE_DESCENT.pdf` (26 pages; 3-pass `lualatex`: **0 errors, 0 warnings, 0 overfull, 0 underfull, 0 undefined, 0 missing characters**; visually inspected via `pdftoppm`).
  - `STEPS.tsv` (**174/174** Lean `file:line` declarations and LaTeX `\label{...}` targets machine-verified against `Resolution\Desingularization\`, 0 mismatches).
  - `NOTES.md` (this file).

## 2. Critical Architectural Finding: Mixed AND Equal Characteristic Without `[CharZero g.Eb]`
- **Watch out for the legacy file `SemistableChartCover.lean`:** `ResidueCharP/ChartFormDescent/RegularSemistableLocalRings/SemistableChartCover.lean` (together with `MaximalIdealGenerators.lean`) proves horizontal log-coordinate descent only under an extra `[CharZero g.Eb]` assumption (using separability of $E_b / L.E$).
- **Actual theorem wired into `OV-D15`:** `semistableBlowupWithLogChartsDescends` does **not** use `SemistableChartCover.lean` at horizontal points. It uses `chartCoveredBySemistableOrGenericFiberCharts` (`FormDescent/Toroidalization/BlowupDescentViaCharts.lean:117-119`), which calls `exists_finite_cover_semistable_or_genericFiber` (`ResidueCharP/EqualCharacteristic/FiniteSemistableCover.lean:172-177`) and `existsEtaleLevelChartAtHorizontalPoint` (`ResidueCharP/EqualCharacteristic/HorizontalEtaleLevelChart.lean:11-13`).
- **How horizontal points are handled in arbitrary characteristic:**
  1. `smoothGenericFiberOfGoodHorizontal` (`SmoothGenericFiberEtaleChart.lean`): shows $B_t = E_b[A]$ is smooth over $E_b$ by Zariski locality of smoothness from `exists_away_isEtaleChartOverPolynomial` at primes not containing $\pi$.
  2. `smoothGenericFiberDescendsToLevel_of_smoothDescends` (`SmoothGenericFiberDescent.lean`, `SmoothDescent.lean`): proves $B_s = L.E[L.\mathrm{res}(A)]$ is finitely generated over $L.E$ and $E_b \otimes_{L.E} B_s \xrightarrow{\sim} B_t$, then descends smoothness along the field extension $L.E \hookrightarrow E_b$ (Stacks Project Tag `02VL`).
  3. `etaleLevelChartOfSmooth_of_smoothLocallyEtale` (`EtaleLevelChartOfSmooth.lean`, `SmoothLocallyEtale.lean`): extracts a Zariski-local étale map $\varphi : L.E[X_1,\dots,X_n] \to (B_s)_f$ around $\mathfrak{p} = \mathfrak{m}_R \cap B_s$ (Stacks Project Tag `054L`), scales $f$ to $s = \varpi_L^{N+1} f \in L.\mathrm{res}(A)$ so that $\varpi_L^{-1} \in \operatorname{away}(L.\mathrm{res}(A), s) \cong (B_s)_f$, and obtains `IsGenericFiberChartAt` on $\operatorname{away}(A, L.\mathrm{incl}(s))$.
- Consequently, **all seven pillars of `OV-D15` are completely characteristic-free** (working identically in mixed char $(0,p)$ and equal char $(p,p)$, and the core modules in `ResidueCharP/ChartFormDescent/` are reused verbatim in residue char $0$, `OV-D17`).

## 3. Exact Seven-Pillar Map & Key Non-Trivial Arguments
| Pillar | Role | Core Lean Files | Key Technical Mechanism |
| :--- | :--- | :--- | :--- |
| `h0` | `ExistsSemistableBlowupForm` $\to$ `SemistableReductionChartForm E_0` | `FiniteSemistableCover.lean`, `HorizontalEtaleLevelChart*.lean`, `SmoothGenericFiber*.lean`, `EtaleLevelChartOfSmooth.lean`, `ChartCover.lean` | Order-unit re-centering to $(\varpi_L,0)$ or $(1,0)$ at vertical points; generic-fibre smoothness descent at horizontal points; quasi-compact subcover |
| `h1` | `ExistsLevelFormAboveSmallForm` (+ discrete subfields & compositums) | `DiscreteSubfield.lean`, `Compositum.lean`, `CompositumSubfield.lean`, `SmallLevelForms.lean` | $M = d!$ exponent trick + `Nat.find` minimal valuation exponent (`adjoin`); $\Lambda$-multiplier subfield for linear disjointness of compositum; `insert L.\varpi S` preserving exact $F_0'.\varpi = L_0.\varpi$ |
| `h2` | `SemistableChartDataDescendsToCommonSubfield` | `SmallLevelDescent.lean`, `VarietyLevelDescent.lean`, `IdealLevelDescent.lean`, `EtaleFaithfullyFlatDescent.lean`, `FunctionFieldMap*.lean`, `SemistableLogChartDescent.lean`, `SemistableChartDataDescent.lean` | Eventuality filter; colon-ideal radical trick for ideal descent; PID free-basis pushout + faithfully flat descent of étale maps (Stacks `02VN`); **load-bearing use of $F.\varpi = L.\varpi$** in `exists_integer_mul_of_mem_standardSimplexMonoid` |
| `h3` | `NormalizedBlowupCommutesWithFormDescent` | `RestrictSubalgebraSpan.lean`, `BaseChangeSubalgebra.lean`, `DescendedIdeal.lean`, `BlowupChartDescent.lean`, `BlowupDescent.lean`, `ChartPointCoherence.lean`, `NormalizedBlowupDescent.lean` | Non-circular proof that $C = \operatorname{Norm}(A[T/t])$ is $M$-defined by representing $C$ as a finite nonempty intersection of $M$-defined normal localizations via Noetherian conductor ideals, then applying `isChartDefinedOverForm_sInf`; uniform uniformizer exponent $eN$ |
| `h4` | `ChartSpecDescends` | `ChartSpecDescent.lean` | FG via `AdjoinHasFormOverSubfield`; $\Frac$ via localization at $(0)$; normality direct; $\Spec(M.\mathrm{res}(A)) = M.\mathrm{res}(\Spec A)$ |
| `h5`, `h6` | `RegularSemistableOfSemistableLogChart`, `RegularOfGenericFiberChart` | `DiscreteValuationRingInteger.lean`, `LaurentModel.lean`, `LogChartStandardModel.lean`, `GenericFiberPolynomialRing.lean`, `RegularSemistableLocalRing.lean`, `StandardModelRegular.lean`, `RegularSemistableEtale.lean`, `RegularSemistableLocalization.lean`, `RegularSemistableLogChart.lean` | Normal-form Laurent embedding into $k[\mathbb{Z}^r]$; Jacobian + Krull dimension squeeze (Stacks `00KW`, `00NQ`) for regularity & strict semistability of `SemistablePolynomialRing`; forward étale transfer **without excellence** via unramified $\mathfrak{m}_R S = \mathfrak{m}_S$ + flat going-down (Stacks `024M`, `025N`) |

## 4. Exact Interface Contracts (`OV-D14` $\to$ `OV-D15` $\to$ `OV-D16`)
- **Consumed from `OV-D14` (10 explicit inputs in Interface Input 1.2):**
  1. `FormsOverSubfield.integersSplitOverLevelIntegersOverSubfield`
  2. `FormsOverSubfield.linearIndepOverFieldFormOverSubfield`
  3. `FormsOverSubfield.adjoinHasFormOverSubfield`
  4. `FormsOverSubfield.formOfLocalizationEqOverSubfield`
  5. `FormsOverSubfield.existsPrimeLyingOverOverSubfield`
  6. `FormsOverSubfield.formNormalOfNormalChartOverSubfield`
  7. `FormsOverSubfield.formOfNormalizationEqIntegralClosureOverSubfield`
  8. `existsFormModelOfDefinedOverForm_of`
  9. `isCoherentAtChartsAndPoints_valuation`
  10. `isCoherentAtChartsAndPoints_atAllLevels`
- **Consumed from `OV-D10`--`OV-D13`:** `ExistsSemistableBlowupForm g`, `levelProperties_hold_of_discrete` (`LogChartNearGoodPoint`), and `exists_away_isEtaleChartOverPolynomial`.
- **Supplied to `OV-D16` (`RES_HUMAN_1_C3_in_004`):** `ExistsSemistableBlowupWithLogCharts g` (and `ExistsRegularSemistableBlowupOverFracField g`), providing the single discrete subfield $F_0'$, forms $F_i \ge F_{1,i}$, coherent ideals $\mathfrak{s}_i$ with uniform uniformizer power $N_{\max} = \sup_i N_i$, separated varieties $V_i' = \operatorname{NBlow}(F_i.\mathrm{formSpace}(X_i), \mathfrak{s}_i)$ with regular strictly semistable stalks, and finite covers by semistable or generic-fibre log charts.

## 5. Companion Human-Readable Exposition
A companion publication-grade algebraic-geometry exposition (`OV_D15_HUMAN_EXPOSITION.{tex,pdf}`, with zero Lean identifiers in Sections 1--N and a 174-row Appendix A concordance) is being produced separately as Track B.
