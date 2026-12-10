# WB-0165, version 0.3: complete 49/49 working reconstruction, Global Reader's Guide v2, Structural Blueprint, Section 8 Human Expositions, and Notes for Humans (10 December 2026)

Working edition, 10 December 2026 (`RES_HUMAN_1_C3` checkpoint 09, 19:31 UTC + complete Section 8 dual-track packs and expositions). Permanent page: <https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0165.md>.

On 6 December 2026 Bhargav Bhatt and János Kollár posted an anonymous Lean 4 proof of resolution of singularities and semistable reduction in positive and mixed characteristic, accompanied by five initial LLM-written PDF expositions (<https://www.math.ias.edu/~bhatt/resolutions/index.html>; editable LaTeX in <https://github.com/KokunoYumeto/anonymous-resolution-expositions-latex>; five follow-up/updated AI expositions posted 7–8 December 2026 are also being converted to editable LaTeX there).

**Version 0.3 marks the closure of all 49/49 coarse omitted mechanisms at their stated scopes (0 open rows):**
- **Consolidated 1,900-page working volume** ([`tome/TOME.pdf`](tome/TOME.pdf), 225 chapters, 1,913 registered statements, 0 overfull boxes, 0 missing characters, produced by **GPT-6 Astra (OpenAI), ChatGPT Pro mode** in `RES_HUMAN_1_C3` checkpoint 09).
- **Three navigation, editorial, and human-interest companions** in [`guide/`](guide/) (produced by **Gemini 4 Neon (Google) at extra high effort**):
  1. **Literature-Grounded Global Reader's Guide (v2)** ([`guide/READERS_GUIDE_V2.pdf`](guide/READERS_GUIDE_V2.pdf), 22 pp.) — complete 49/49 architectural sketch, visual dependency and six-book reorganization diagrams, human-literature grounding across all five mathematical traditions, full 225-chapter directory, and six specialist reading tracks.
  2. **Structural & Editorial Reorganization Blueprint** ([`guide/STRUCTURAL_BLUEPRINT.pdf`](guide/STRUCTURAL_BLUEPRINT.pdf) / [`.md`](guide/STRUCTURAL_BLUEPRINT.md), 5 pp.) — exact lossless mapping of all 225 chronological chapters of `TOME.tex` into a **Prologue + Six Logical Books + Four Appendices** (zero proofs dropped, zero cliff-notes condensation), deduplication rules, and a 49-row human-literature grounding matrix.
  3. **Things the AIs Noticed That May Be Worth a Human Look** ([`guide/THINGS_FOR_HUMANS_TO_LOOK_AT.pdf`](guide/THINGS_FOR_HUMANS_TO_LOOK_AT.pdf) / [`.md`](guide/THINGS_FOR_HUMANS_TO_LOOK_AT.md), 4 pp.) — nine unusual proof mechanisms and structural ideas buried in the Lean library, followed by concrete published-literature discrepancies and sharpness checks we bumped into (Van der Put 1973, Kedlaya 2013/2015, Ben Yaacov 2014, Sambale 2023, Temkin 2011, Kedlaya 2016 vs. Kuhlmann 2018, Poonen 1993, Rayner 1968, Stacks `07P2`/`00H8`/`025N`, and `overview.tex` §8.3.6(iv)), and six open mathematical frontiers we have not pursued here but flagged in case they are interesting to explore.
- **Eight standalone, publication-grade human-readable expositions for Section 8 (Semistable Reduction, `OV-D10`–`OV-D17`, 310 pp. total)** in [`expositions/`](expositions/), paired with **eight machine-verified Lean-exact cross-model proof packs (`Pack5`–`Pack12`, 183 pp., 1,267 verified Lean anchors)** in [`drafts/gemini/`](drafts/gemini/).

---

## Start Here: Guides & Editorial Companions ([`guide/`](guide/))

| Document | PDF | LaTeX / Markdown | Pages | Purpose |
|---|---|---|---:|---|
| **Global Reader's Guide v2** | [`READERS_GUIDE_V2.pdf`](guide/READERS_GUIDE_V2.pdf) | [`.tex`](guide/READERS_GUIDE_V2.tex) | 22 | Full 49/49 architecture, 2 TikZ diagrams, human-literature grounding, 225-chapter directory, 6 reading tracks |
| **Structural Reorganization Blueprint** | [`STRUCTURAL_BLUEPRINT.pdf`](guide/STRUCTURAL_BLUEPRINT.pdf) | [`.tex`](guide/STRUCTURAL_BLUEPRINT.tex) · [`.md`](guide/STRUCTURAL_BLUEPRINT.md) | 5 | Lossless 225-chapter mapping from chronological `TOME.tex` into a Six-Book Monograph + 4 Appendices |
| **Things the AIs Noticed (For Humans)** | [`THINGS_FOR_HUMANS_TO_LOOK_AT.pdf`](guide/THINGS_FOR_HUMANS_TO_LOOK_AT.pdf) | [`.tex`](guide/THINGS_FOR_HUMANS_TO_LOOK_AT.tex) · [`.md`](guide/THINGS_FOR_HUMANS_TO_LOOK_AT.md) | 4 | Hidden proof mechanisms to play with, literature checks we bumped into, and open research frontiers worth exploring |

---

## Standalone Human-Readable Expositions: Section 8 Semistable Reduction ([`expositions/`](expositions/))

Each exposition below is written in clean, self-contained mathematical prose grounded in human algebraic geometry (zero Lean identifiers in the main body; verbatim machine-verified Lean concordance separated into Appendix A):

| Row | Human-Readable PDF | LaTeX | Pages | Scope |
|---|---|---|---:|---|
| `OV-D10` | [`OV_D10_HUMAN_EXPOSITION.pdf`](expositions/OV_D10_HUMAN_EXPOSITION.pdf) | [`.tex`](expositions/OV_D10_HUMAN_EXPOSITION.tex) | 41 | Form descent over valuation rings, imperfect-base log-Taylor monomiality, rank-restricted slice-down & relative extension |
| `OV-D11` | [`OV_D11_HUMAN_EXPOSITION.pdf`](expositions/OV_D11_HUMAN_EXPOSITION.pdf) | [`.tex`](expositions/OV_D11_HUMAN_EXPOSITION.tex) | 34 | Weighted vertical dilatations, residue-field resolution import, and high-rank open-tube strictness |
| `OV-D12` | [`OV_D12_HUMAN_EXPOSITION.pdf`](expositions/OV_D12_HUMAN_EXPOSITION.pdf) | [`.tex`](expositions/OV_D12_HUMAN_EXPOSITION.tex) | 43 | Ambient Hahn fields, toroidalization, Gauss valuation charts, and cut-out-by-minors |
| `OV-D13` | [`OV_D13_HUMAN_EXPOSITION.pdf`](expositions/OV_D13_HUMAN_EXPOSITION.pdf) | [`.tex`](expositions/OV_D13_HUMAN_EXPOSITION.tex) | 38 | Five-clause valuative test, global good normalized blowups, and semistable refinement |
| `OV-D14` | [`OV_D14_HUMAN_EXPOSITION.pdf`](expositions/OV_D14_HUMAN_EXPOSITION.pdf) | [`.tex`](expositions/OV_D14_HUMAN_EXPOSITION.tex) | 40 | Finite normalization over non-excellent DVRs via $\mathcal{O}_{\overline{F}}$ conductor descent & Gauss-ring finiteness |
| `OV-D15` | [`OV_D15_HUMAN_EXPOSITION.pdf`](expositions/OV_D15_HUMAN_EXPOSITION.pdf) | [`.tex`](expositions/OV_D15_HUMAN_EXPOSITION.tex) | 41 | Directed form descent of semistable models and log charts to finite field extensions |
| `OV-D16` | [`OV_D16_HUMAN_EXPOSITION.pdf`](expositions/OV_D16_HUMAN_EXPOSITION.pdf) | [`.tex`](expositions/OV_D16_HUMAN_EXPOSITION.tex) | 34 | Realizing normalized component blowups as a single ordinary scheme blowup (fixing `overview.tex` §8.3.6(iv)) |
| `OV-D17` | [`OV_D17_HUMAN_EXPOSITION.pdf`](expositions/OV_D17_HUMAN_EXPOSITION.pdf) | [`.tex`](expositions/OV_D17_HUMAN_EXPOSITION.tex) | 39 | Residue-characteristic-0 tame Kummer normalization, Gauss-ring defectlessness & good model construction |

---

## Consolidated Working Volume & Cross-Model Proof Packs

- **Working Volume ([`tome/`](tome/)):** [`tome/TOME.pdf`](tome/TOME.pdf) ([`TOME.tex`](tome/TOME.tex), **1,900 pages**, 225 chapters in [`tome/chapters/`](tome/chapters/), base papers in [`tome/paper/`](tome/paper/), 0 overfull boxes, 0 missing characters).
- **Section 8 Cross-Model Lean-Exact Proof Packs ([`drafts/gemini/`](drafts/gemini/)):** `Pack5_OV_D17_KUMMER_GOODMODEL` through `Pack12_OV_D10_FORM_FRAMES` (183 pp. total, 1,267 disk-verified `file:line` Lean anchors in `STEPS.tsv`, each with `.tex`, `.pdf`, `STEPS.tsv`, and `NOTES.md`).
- **Earlier Cross-Model Packs & Components (archived unmodified):** Packs 1–4 (`FF-*`, `OV-J01..J04`) and 28 C2 component articles remain in [`../v0.2/drafts/`](../v0.2/drafts/); earlier Claude Opus 5.5 drafts remain in [`../v0.1/drafts/claude/`](../v0.1/drafts/claude/).

---

## Status Ledgers & Provenance Records

| File | Description |
|---|---|
| [`REPORT.md`](REPORT.md) | Complete `RES_HUMAN_1_C3` checkpoint 09 report (all 49 rows, corrections, typesetting checks, intake log) |
| [`GAPS.tsv`](GAPS.tsv) | 49-row coarse census (**49/49 proved**, 0 open) |
| [`STATEMENTS.tsv`](STATEMENTS.tsv) | All 51 permanent tags `WB-0165.001`–`WB-0165.051` (`v0.3`, all `proved`, with exact chapter/pack/exposition locators) |
| [`CHECK_EVENTS.tsv`](CHECK_EVENTS.tsv) | Complete AI check and cross-model re-proof ledger across all 51 tags |
| [`LITERATURE.tsv`](LITERATURE.tsv) | Complete 244-row verified bibliography from `RES_HUMAN_1_C3` cp09 (103 non-Stacks rows + 141 Stacks tags with SHA-256 digests) |
| [`CLASSICAL_INPUT_GATES.tsv`](CLASSICAL_INPUT_GATES.tsv) | Classical-input coverage gates: `A-TEMKIN` (closed), `I09` (closed), `D18` (KKMS Ch. II §1 Defs. 5–6 — sole open primary-access gate) |
| [`GATES.md`](GATES.md) · [`DECISIVE_STEPS.md`](DECISIVE_STEPS.md) | Publication gates (0–8) and detailed mathematical nonwriter check logs |
| [`SOURCES.tsv`](SOURCES.tsv) | Curated workbench source index (corrected Abramovich–Temkin 2017 reference + Dec 7–8 author-posted AI expositions clearly flagged as AI) |
| `MANIFEST.sha256` | SHA-256 digest of every file in `v0.3` |

**Epistemic Disclaimer & Licence:** Every document in this workbench was produced by AI (**GPT-6 Astra in ChatGPT Pro mode**, **Gemini 4 Neon at extra high effort**, and **Claude Opus 5.5**) and checked only by AI. **No human has checked these proofs, and no Lean kernel replay was performed by us.** Open gates remain: whole-statement human-literature provenance auditing (`PROVENANCE_PENDING.tsv`), direct primary inspection of KKMS Ch. II §1 Definitions 5–6 (`D18`), editorial consolidation into the Six-Book Monograph, and human mathematical refereeing. Dedicated to the public domain under **CC0 1.0 Universal**.
