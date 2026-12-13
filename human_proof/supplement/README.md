# Resolution of singularities and strict normal crossings on quasi-excellent schemes

Revised manuscript of 13 December 2026

## Reading

[Detailed proof supplement](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/supplement/book.pdf#page=2) · [Specialist edition](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/specialist/book.pdf#page=1) · [Guide to both books](../)

For the statement read [page 2](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/supplement/book.pdf#page=2). Pages 3–6 explain the sequence of reductions. Pages 7–10 give eight routes to the main results. The guide distinguishes the field input for equal characteristic from the order-reduction input for mixed characteristic. Chapter 215 contains the complete local and global assertions, the proof, the two endpoint precision tests, simultaneous principalization and prescribed elements at a regular centre.

For the exact centre, the calculation on [page 2420](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/supplement/book.pdf#page=2420) makes the boundary ideal invertible with centre disjoint from its Cartier locus. The descent and induction finish on [page 2429](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/supplement/book.pdf#page=2429). The corresponding argument in the specialist edition is [Theorem 3.4, pp. 18–19](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/specialist/book.pdf#page=18).

For a finite list of ideals or prescribed fractions, read [Corollaries 215.4 and 215.5, pp. 2432–2433](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/supplement/book.pdf#page=2432). For the direct deductions from the global theorem, see [Proposition 78.1(4)–(5), pp. 800–801](https://raw.githubusercontent.com/KokunoYumeto/resolution-of-singularities-workbench/main/human_proof/specialist/book.pdf#page=800).

To follow a citation backwards, expand a numbered result in the PDF outline. Its child entries lead to pages in the twelve proof parts with links to that result. A separate proof heading, where detected, comes first. These entries omit links on the statement page itself. A citing page may compare results or give an example. The index makes no assertion of logical dependence.

A linked number in a statement heading opens the corresponding row in Appendix E. Click a paper page there for the original paper, or a result number for the proof in this volume. The chapter numbers in the bibliography return to that work in the proof. Appendix B and its detailed notes after Appendix E can be read independently of the main argument.

## Building

The working directory is self-contained. Use a full TeX Live installation with pdfLaTeX, Bash, Python 3.10 or later and PyMuPDF. The distributed build used PyMuPDF 1.26.6. In this directory run

    bash build.sh

The entry point is book.tex. The script sets TeX memory limits for its own process and runs up to five passes, at least three, to resolve references. It then refreshes the two concordances from the auxiliary file and the literal labels in the four parts. The last step augments the PDF outline and writes the citing-page table. It does not add printed pages. Run the full script again after edits. Page numbers can vary with fonts and TeX installations.

The three UTF-8 tab-separated files are usable in a spreadsheet or a text editor.

* Concordance.tsv lists result numbers, titles, pages, source files and lines. Two pairs of alternate keys refer to the same result.
* Paper-passages.tsv associates results with the nine papers. Several page links in one field are separated by a vertical bar.
* Citing-pages.tsv gives the reverse references in the PDF outline.

Keep the key and title columns synchronized if you add or delete numbered results. The scripts check the edition's key counts so an inadvertent omission cannot pass silently.

The authorship and scope statement in the guide applies throughout. The mathematical prose, the nine papers and the statements formalized in Lean have distinct scopes. This manuscript has received targeted mathematical and source checks. A new kernel replay and a complete independent audit of the prose have not been performed.
