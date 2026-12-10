# WB-0165, version 0.2: human-readable proofs of the omitted resolution mechanisms (10 December 2026, checkpoint 04)

Working edition, 10 December 2026 (`RES_HUMAN_1_C3` checkpoint 04, 15:46 UTC). Permanent page: <https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0165.md>.

On 6 December 2026 Bhargav Bhatt and János Kollár posted an anonymous Lean proof of resolution of singularities and semistable reduction in positive and mixed characteristic, with five LLM-written PDF expositions (<https://www.math.ias.edu/~bhatt/resolutions/index.html>; editable LaTeX in <https://github.com/KokunoYumeto/anonymous-resolution-expositions-latex>). Version 0.1 recorded the 49 places where those expositions leave an argument to the Lean, with 1 of the 49 coarse rows proved (`FF-14.14-A`) plus two auxiliary theorems (`WB-0165.050`–`051`).

Version 0.2 records the state at `RES_HUMAN_1_C3` checkpoint 04: **23 of the 49 coarse rows now have written proofs and nonwriter checks** (plus `FF-14.14-B` proved conditionally under its four stated hypotheses `H`, and 25 rows still open: `OV-I01`–`OV-I08` and `OV-D01`–`OV-D17`). All four analytic inputs (`PF`, `SC`, `PFF`, `SCF`), all three PFF descent-loop hypotheses, the `F`-finite chart and factorization mechanisms, all four weak-factorization mechanisms (`OV-J01`–`OV-J04`), and all nine mixed-characteristic mechanisms (`MC-TORIC-ADIC` through `MC-LOCAL-CHART-TOWER`) are now proved and assembled into one **1,496-page working volume** (`tome/TOME.pdf`, 182 chapters, 1,448 registered statements, zero overfull boxes). Four early working partials for `OV-I01`–`OV-I04` are also rendered as standalone PDFs below.

## Quick links to readable PDFs

### 1. Consolidated working volume
- [`tome/TOME.pdf`](tome/TOME.pdf) ([`TOME.tex`](tome/TOME.tex), 1,496 pages, 0 overfull boxes) — complete consolidated volume, with all 182 chapter sources in [`tome/chapters/`](tome/chapters/) and earlier base papers in [`tome/paper/`](tome/paper/).

### 2. Readable topic partials (standalone PDFs + `.tex` wrappers)
Each file below extracts a focused chapter group from the 1,496-page volume (or the brand-new in-progress `OV-I` drafts) into a short standalone PDF:

| Partial PDF | LaTeX | Pages | Scope / Rows |
|---|---|---:|---|
| [`c3_01_04_taylor_actions_countable.pdf`](partials/c3_01_04_taylor_actions_countable.pdf) | [`.tex`](partials/c3_01_04_taylor_actions_countable.tex) | 58 | Chapters 1–4: Taylor fibres, deck actions, transport, countable arcs (`PFF` / `PF`) |
| [`c3_05_06_weights_and_terminal.pdf`](partials/c3_05_06_weights_and_terminal.pdf) | [`.tex`](partials/c3_05_06_weights_and_terminal.tex) | 104 | Chapters 5–6: triangular action on bounded relations, terminal Gauss obstruction (`PFF` / `PF`) |
| [`c3_07_08_charts_and_families.pdf`](partials/c3_07_08_charts_and_families.pdf) | [`.tex`](partials/c3_07_08_charts_and_families.tex) | 55 | Chapters 7–8: stable translation charts & polynomial families (`SC` / `SCF` / `PF`) |
| [`mc_09_adic.pdf`](partials/mc_09_adic.pdf) | [`.tex`](partials/mc_09_adic.tex) | 18 | Chapter 9: `MC-TORIC-ADIC` (12 adic chart properties & star-subdivision resolution) |
| [`mc_10_divisors.pdf`](partials/mc_10_divisors.pdf) | [`.tex`](partials/mc_10_divisors.tex) | 17 | Chapter 10: `MC-COMPONENT-FRAMES` (scalar change & simultaneous divisor induction) |
| [`mc_11_mixed.pdf`](partials/mc_11_mixed.pdf) | [`.tex`](partials/mc_11_mixed.tex) | 25 | Chapter 11: `MC-OVERBASE-TILT` (mixed-chart moves & over-base tilt frame) |
| [`mc_12_window.pdf`](partials/mc_12_window.pdf) | [`.tex`](partials/mc_12_window.tex) | 20 | Chapter 12: `MC-WINDOW-DICTIONARY` (ascent, descent, W1–W4, transfer links) |
| [`mc_13_sections.pdf`](partials/mc_13_sections.pdf) | [`.tex`](partials/mc_13_sections.tex) | 17 | Chapter 13: `MC-POLYDISC-SECTIONS` (polydisc sections & centred embeddings) |
| [`mc_14_gauss.pdf`](partials/mc_14_gauss.pdf) | [`.tex`](partials/mc_14_gauss.tex) | 14 | Chapter 14: `MC-GERM-DICTIONARIES` (Gauss points & stable neighbourhoods) |
| [`mc_15_torus.pdf`](partials/mc_15_torus.pdf) | [`.tex`](partials/mc_15_torus.tex) | 15 | Chapter 15: `MC-TORUS-DESCENT` & Glue/Slice (quotients, gluing & slicing) |
| [`mc_16_towers.pdf`](partials/mc_16_towers.pdf) | [`.tex`](partials/mc_16_towers.tex) | 13 | Chapter 16: `MC-TORUS-DESCENT` / finite contraction & extension of families |
| [`mc_17_interpolation.pdf`](partials/mc_17_interpolation.pdf) | [`.tex`](partials/mc_17_interpolation.tex) | 12 | Chapter 17: `MC-INTERPOLATING-IDEALS` (Jacobian/Hensel interpolation to global modification) |
| [`mc_18_local.pdf`](partials/mc_18_local.pdf) | [`.tex`](partials/mc_18_local.tex) | 13 | Chapter 18: `MC-LOCAL-CHART-TOWER` (order drop & local chart tower in mixed char.) |
| [`ov_i01_local_chain_partial.pdf`](partials/ov_i01_local_chain_partial.pdf) | [`.tex`](partials/ov_i01_local_chain_partial.tex) | 10 | **`OV-I01` (open, in progress):** local flat/arc/tube/jet ingredients |
| [`ov_i02_jet_chart_partial.pdf`](partials/ov_i02_jet_chart_partial.pdf) | [`.tex`](partials/ov_i02_jet_chart_partial.tex) | 9 | **`OV-I02` (open, in progress):** smooth chart cover & descent for jets |
| [`ov_i03_canonical_chain_partial.pdf`](partials/ov_i03_canonical_chain_partial.pdf) | [`.tex`](partials/ov_i03_canonical_chain_partial.tex) | 6 | **`OV-I03` (open, in progress):** canonical chains to an invariant ordinary blowup |
| [`ov_i04_block_word_partial.pdf`](partials/ov_i04_block_word_partial.pdf) | [`.tex`](partials/ov_i04_block_word_partial.tex) | 3 | **`OV-I04` (open, in progress):** word of a noncommuting block frame |

### 3. Standalone component articles & cross-model proof packs
- [`drafts/components/`](drafts/components/) — 28 standalone compiled component articles (`.tex` + `.pdf`) from `RES_HUMAN_1_C2`/`C3`: `ff_closure_factorization`, `ff_chart_steps`, `ov_j01`–`ov_j04`, 18 `pff_*` components, and 4 `sc_*` components.
- [`drafts/gemini/`](drafts/gemini/) — 4 independent cross-model proof packs drafted directly from the Lean source by **Gemini 4 Neon (Google) at extra high effort** (each with `.tex`, compiled `.pdf`, 100%-verified `file:line` `STEPS.tsv`, and reading notes), which were independently checked and integrated by `RES_HUMAN_1_C2`/`C3`:
  - `Pack1_FF_CLOSURE_AND_FACTORIZATION` (`FF-14.14-A`, `FF-14.14-B`, `FF-14.8-FACTORIZATION`, 32 Lean anchors)
  - `Pack2_FF_CHART_STEPS` (`FF-14.5-CHART`, 47 Lean anchors)
  - `Pack3_OV_J04_CIRCUIT_STEP` (`OV-J04` toric weak factorization circuit step, 34 Lean anchors)
  - `Pack4_OV_WF_GEOMETRY` (`OV-J01`, `OV-J02`, `OV-J03` weak factorization geometry, 95 Lean anchors)
- Earlier Claude Opus 5.5 drafts remain archived unmodified in [`../v0.1/drafts/claude/`](../v0.1/drafts/claude/).

### 4. Status tables and records
| File | What it is |
|---|---|
| [`REPORT.md`](REPORT.md) | Full `RES_HUMAN_1_C3` checkpoint 04 report (status, corrections, typesetting checks, open items) |
| [`GAPS.tsv`](GAPS.tsv) | Updated 49-row census (23 proved, 1 conditional under `H`, 25 open) |
| [`STATEMENTS.tsv`](STATEMENTS.tsv) | All 51 permanent tags `WB-0165.001`–`WB-0165.051` with `v0.2` statuses and proof locators |
| [`CHECK_EVENTS.tsv`](CHECK_EVENTS.tsv) | AI verification & cross-model check events for all closed rows |
| [`SOURCES.tsv`](SOURCES.tsv) | Sources used (including Bhatt–Kollár posting, Lean mirror, Ein–Lazarsfeld–Mustaţă, Stacks, Abramovich–Temkin, and the 7 Dec subsequent AI mixed-characteristic exposition) |
| `MANIFEST.sha256` | SHA-256 of every file in `v0.2` |

**Everything here was produced by AI (GPT-6 Astra in ChatGPT Pro mode, Gemini 4 Neon at extra high effort, and Claude Opus 5.5 at effort max/high) and checked only by AI.** No human has checked these proofs, and no Lean kernel replay was performed by us. The human-literature provenance audit remains open (certified human tiers are still zero). Work continues in `RES_HUMAN_1_C3` on `OV-I01`–`OV-I08` and `OV-D01`–`OV-D17`. Dedicated to the public domain under CC0 1.0 Universal.
