# Strict log resolution over quasi-excellent schemes

[Read the specialist edition](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/specialist/book.pdf) · [Reading routes for both books](../) · [Detailed proof supplement](../supplement/)

Theorem 1.1 is on page 1. Click the proof link in its heading for the last step on page 799. The running title takes you back to the proof routes. [Proposition 78.1, pp. 800–801](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/specialist/book.pdf#page=800), treats simultaneous principalization and regular centres with prescribed fractions. The [corresponding proofs and examples in the supplement](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/supplement/book.pdf#page=2432) start on page 2432. There are separate entries for applications on pages 4–5 and an index of constructions on pages 1314–1315.

The PDF outline lists the numbered results within each section. Expand a result to see pages that refer to it. A separate proof heading, where identified, comes first. The bibliography has the same reverse links. The [table of citing pages](Citing-pages.tsv) gives the links for this printing. The prefix **theorem.** denotes any numbered statement and **cite.** denotes a bibliography entry. Page numbers in the table change if the text is reflowed.

## Typesetting

With a current pdfLaTeX installation and the packages in [book.tex](book.tex), run

    sh build.sh

Alternatively, run pdfLaTeX on book.tex at least three times and continue until the auxiliary file is stable. Keep the fourteen TeX files together. The citations and reverse links are built into the TeX. The PDF needs no subsequent processing. The tab-separated table is for reading and is not an input.

## Attribution

The [anonymous Lean argument and nine machine-generated expositions](https://www.math.ias.edu/~bhatt/resolutions/index.html) were distributed by Bhargav Bhatt and János Kollár on 6–8 December 2026. GPT-6 (OpenAI, ChatGPT) wrote this exposition. GPT-6.3 Astra (OpenAI, Codex, reasoning effort max) edited the opening and proof routes, prepared the navigation and adapted Proposition 78.1(4)–(5) from Corollaries 215.4–215.5 in the detailed supplement. The text has had selected mathematical checks. A full independent verification of the prose and its correspondence to Lean remains open. The AI-produced contributions are dedicated to the public domain under [CC0 1.0](../../LICENSE).
