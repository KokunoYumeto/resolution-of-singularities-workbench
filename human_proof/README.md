# Human-readable proofs for the anonymous Lean proof of resolution of singularities (provisional edition)

**Reduced quasi-excellent schemes have strict embedded resolutions when their singular points of positive residue characteristic have $F$-finite residue fields**

Let $X$ be a reduced Noetherian quasi-excellent scheme and $B\subset X$ a closed subset with empty interior containing the singular locus, such that every point of $B$ of positive residue characteristic has an $F$-finite residue field. Then the points at which $B$ has simple normal crossings form an open set $G$, and there is an ideal $J$ with $V(J)\subseteq B$, invertible on $G$, whose blowup $\pi\colon W\to X$ is an isomorphism over $G$, with $W$ regular and $\pi^{-1}(B)$ having simple normal crossings. Taking $B$ to be the singular locus gives a strict embedded resolution of every reduced quasi-excellent scheme whose singular points of positive residue characteristic have $F$-finite residue fields. An anonymous Lean proof of this theorem, posted by B. Bhatt and J. Kollár in December 2026, came with nine expositions that leave many steps to the formal proof. We give human-readable proofs of those steps: valued fields and Henselian descent, polynomial separation and Taylor towers, stable charts and birational models, mixed-characteristic windows, semistable reduction over discrete valuation rings, functorial principalization, and weighted centres in large characteristic. The human work behind each statement, definition and method is credited where it is used, and constructions that first appear in AI work are credited as such. This is a provisional edition; its first pages say what has been checked so far.

[`human_proof.pdf`](human_proof.pdf) is the edition. Posted on Hexagon as [hexagon:2612.01310](https://hexagonmath.org/2612.01310).

## Status

2,507 pages. Provisional edition (work continuing; later versions will appear on this page). So far the human sources are credited at 1,346 of the 2,129 statements, with 837 method and 323 definition credits; 1,846 statements are matched to the expositions. Gemini 4 Neon at extra high effort has read 828 of the proofs as a referee and looked at 1,800 rendered pages; 47 statements have been proved again blind, from the statement alone; all 53 statements proved under stated hypotheses have been audited. No human has checked the proofs, and the Lean proof was not rerun. Appendix B corrects six places in the literature (Hils-Ludwig, Marker, Abramovich-Matsuki-Rashid, Engler-Prestel, Cohen, Gruson); each correction leaves the authors' main results standing.

## How it was produced and checked

How it was produced. On 6 December 2026 B. Bhatt and J. Kollár posted an anonymous Lean proof of resolution of singularities for quasi-excellent schemes, with nine AI-written expositions (6-8 December 2026) that leave many steps to the formal proof (https://www.math.ias.edu/~bhatt/resolutions/index.html). GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote human-readable proofs of those steps in six successive runs from 8 December 2026; the chapters printed here are those of its sixth run as saved at 2026-12-11 19:33 UTC. Gemini 4 Neon (Google) at extra high effort searched the human literature behind each statement, definition and method, wrote the history of the problem and the credit lines, and matched the statements to the expositions. Claude Opus 5.5 (Anthropic) at effort max merged these records into the proof and built and checked the edition.

How it was checked. The writing runs recorded 12,804 check events on their statements (proof checks, re-proofs, computations and source checks). Gemini 4 Neon at extra high effort read 828 of the 2,129 proofs as a referee and found no mathematical error (the slips it found went back to the writing run), looked at 1,800 rendered pages, and audited the 53 statements proved under stated hypotheses; 47 statements have been proved again blind, from the statement alone (38 recorded by the writing runs, 9 by Gemini). Claude Opus 5.5 at effort max read the opening pages, the reader's guide and Appendix B before posting, and sample pages of the rest. No human has checked the monograph, and the Lean proof was not rerun.

## What is here

- [`human_proof.pdf`](human_proof.pdf): the edition.
- [`sources/`](sources/): its TeX, as posted.
- [`RES_HUMAN_1/`](RES_HUMAN_1/), [`records/C5/`](records/C5/), [`records/C6/`](records/C6/): the writing run's registers that the reader's guide and Appendix D cite, at the paths they cite (check events, provenance and literature registers, open rows, retirements, hypothesis checks).
- The tables at the top: the consolidated provenance (`PROVENANCE_MASTER.tsv`, `METHOD_CREDITS.tsv`, `DEFINITION_CREDITS.json`, `EXPOSITION_BY_STATEMENT.tsv`, `NEW_BIBLIOGRAPHY.json`, the check events of the provenance and referee passes) and the build's ledgers (`ORDER.tsv`, `MANIFEST.tsv`, `PROVENANCE_INSERTS.tsv`, `FORWARD_REFS.tsv`, `RELOCATIONS.tsv`, `BLACK_BOX_MAP.tsv`, `CHAPTER_EXPOSITION_MAP.tsv`, `BUILD_AUDIT.json`).
- [`gemini_tracks/`](gemini_tracks/): the results of Gemini's passes (A: human provenance; B: the map to the expositions; C: referee reading; D: blind derivations; E: the audit of the statements proved under stated hypotheses). In `gemini_tracks/track_a/`, batches A_31 to A_44 are Claude's, not Gemini's (below).
- [`claude_track_a/`](claude_track_a/): Claude's provenance decisions (Claude Opus 5.5 at effort max, 11 December 2026) for the 408 statements whose human sources the writing run had recorded and which Gemini's pass had not reached: one line per statement (label, origin, relation, the sources used, the detail printed); the composer that turns them into batches A_31 to A_44 is `code/checks/track_a_claude.py`.
- [`code/`](code/): the build.

Local paths in these files are replaced by `<local>/`.

## Licence

What we wrote is dedicated to the public domain under CC0 1.0 (see [`../LICENSE`](../LICENSE)). The Lean proof and its expositions are the anonymous author's; every human work cited keeps its own rights.
