# WB-0165, version 0.1: the steps the expositions of the anonymous resolution proof leave to the Lean

Research note, 9 December 2026. Permanent page: <https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0165.md>.

On 6 December 2026 Bhargav Bhatt and János Kollár posted an anonymous Lean proof of resolution of singularities and semistable
reduction in positive and mixed characteristic, with five expositions that an LLM wrote from the code
(<https://www.math.ias.edu/~bhatt/resolutions/index.html>). This note lists every place where those expositions leave an argument
to the Lean: the four analytic inputs PF, SC, PFF and SCF, and 45 further groups of steps. It also gives the human-readable proofs
written so far and the drafts in progress.

| File | What it is |
|---|---|
| [`resolution_gaps_note.tex`](resolution_gaps_note.tex), [`.pdf`](resolution_gaps_note.pdf) | The note (8 pages) |
| [`GAPS.tsv`](GAPS.tsv) | The census: 49 rows, each with its places in the expositions and its Lean identifiers |
| [`STATEMENTS.tsv`](STATEMENTS.tsv) | Every row and result with its permanent tag `WB-0165.nnn` and its status (3 proved, 48 open) |
| [`CHECK_EVENTS.tsv`](CHECK_EVENTS.tsv) | The checks of the three proved results |
| [`SOURCES.tsv`](SOURCES.tsv) | What was used of others |
| [`drafts/run/`](drafts/run/) | The proofs written so far by GPT-6 Astra (ChatGPT Pro mode), as of 8 December 2026, 22:45 UTC: 61 LaTeX files, with PDFs of the 34 that compile alone (the rest are parts of those) |
| [`drafts/claude/`](drafts/claude/) | Proofs of the remaining steps of SC, SCF and PFF, drafted from the Lean by Claude Opus 5.5 at effort max; not yet checked |
| `MANIFEST.sha256` | The hash of every file of this version |

**Everything here was produced by AI and checked only by AI.** No person has checked it, and no Lean was run by us. This is a
version in progress. Later versions will follow the run as it closes rows; this folder will not be changed once a later version
exists.
