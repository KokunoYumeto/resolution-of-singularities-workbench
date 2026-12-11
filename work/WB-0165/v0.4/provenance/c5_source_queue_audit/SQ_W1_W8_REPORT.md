# Primary-Source Provenance Verification Report: Tracks `W1_D18_KKMS_EP05` and `quotient`

Companion structured table: `SQ_W1_W8_COMPARISON.tsv` (26 open rows).
Cached open-access sources and manifests: `oa_cache/W1_W8/` (`_w1_manifest.json`, `_w8_manifest.json`).

---

## 1. Scope and Status Summary

Filtered `SOURCE_QUEUE.tsv` to rows with `track in ('W1_D18_KKMS_EP05', 'quotient')` and `comparison` starting with `'Open.'`: **26 open rows** total (14 in `W1_D18_KKMS_EP05`: `002-003`–`002-016`; 12 in `quotient`: `005-003`–`005-005`, `005-007`–`005-008`, `005-010`–`005-016`). Non-open rows (`002-001`, `002-002`, `005-001`, `005-002`, `005-006`, `005-009`) were excluded per scope.

| Track | Open Rows | `VERIFIED_MATCH` | `VERIFIED_QUALIFIED` | `PARTIAL_OA_ONLY` | `BLOCKED_PAYWALL` | `NO_HUMAN_EQUIV_INTERNAL` |
|---|---:|---:|---:|---:|---:|---:|
| `W1_D18_KKMS_EP05` | 14 | 0 | 14 | 0 | 0 | 0 |
| `quotient` | 12 | 0 | 7 | 1 | 4 | 0 |
| **Total** | **26** | **0** | **21** | **1** | **4** | **0** |

Every `VERIFIED_QUALIFIED` row was checked by direct first-hand reading of BOTH the C5 chapter text (`RES_HUMAN_1/chapters/{47_all,50_gaussring,38_kummer,23_colours}.tex`) AND the primary source (local PDFs on disk for Engler–Prestel 2005 and KKMS 1973; freshly fetched and SHA-256-hashed OA PDFs/HTMLs in `oa_cache/W1_W8/` for all remaining OA sources). Paywalled texts not on disk were NOT marked verified; their publisher DOIs were verified via Crossref and recorded as `BLOCKED_PAYWALL` (or `PARTIAL_OA_ONLY` for `005-010`, where Shephard–Todd 1954 was verified from Cambridge Core OA while Bourbaki and Chevalley 1955 remain paywalled).

Rule `004-14` (`MESSAGE004_RULES.tsv`) is enforced across all Stacks Project rows (`002-014`–`002-016`): the quarantined Section 9.13 tag is never cited and is replaced throughout by statement-level **`Tag 0CKL` (Lemma 9.13.1)**.

---

## 2. Track `W1_D18_KKMS_EP05` (14 Open Rows)

### 2.1 Local Primary Books Inspected First-Hand

1. **Engler & Prestel (2005), *Valued Fields*, Springer Monographs in Mathematics**
   - File: `<local-cache> fields.pdf` (9,580,986 bytes; SHA-256: `886a4afcf34c5a4d1b003831984212f85fc215527346b33e23e6ebc67eb3580c`)
   - Publisher URL: https://doi.org/10.1007/3-540-30035-X
   - Pagination offset: printed p. $n$ = PDF p. $n + 14$. Inspected TOC, Ch. 2 §2.2 (pp. 32–34), all of Ch. 3 (pp. 57–84), Ch. 4 §4.1 (p. 92), and Ch. 5 §5.3 (pp. 131–134).
2. **Kempf, Knudsen, Mumford & Saint-Donat (1973), *Toroidal Embeddings I*, Springer LNM 339**
   - File: `...\scratch\primary_sources_extract\KKMS_Toroidal_Embeddings_I_full.pdf` (3,728,987 bytes; SHA-256: `63f91be9e517ac62fd63a968a2b3ebe9f785f0741cf49f86bca9b6d253f63722`)
   - Publisher URL: https://doi.org/10.1007/BFb0070318
   - Scanned image PDF (no text layer); rendered at 150 dpi and read visually: front matter p. VII, Ch. I Thm. 11 (p. 32), Ch. II intro & §1 Def. 1 (pp. 53–54), Ch. II §1 Defs. 5–6 (pp. 69–71), Ch. II §2 Thm. 11* (p. 94), Ch. II §3 setup & Lemma 2* (pp. 98, 103–104), Ch. III §1 Defs. 1.1–1.7 (pp. 110–112), Ch. III §2 Thm. 2.22 (pp. 145–151), Ch. III §4 Thm. 4.1 (p. 161), Ch. IV §3 (pp. 190, 193–202).

### 2.2 D18 Exposition & Combinatorial Subdivision Rows (`002-003`, `002-004`)

Tome target: `RES_HUMAN_1/chapters/47_all.tex` — exposition paragraphs *"The common height and projectivity"* and *"From the formal face data to the slices"* (ll. 113–253), supporting `thm:c3-d10-all` (`47.2`, ll. 36–48), `lem:c3-d13-level` (`47.3`, ll. 273–282), `lem:c3-d13-ideal` (`47.4`, ll. 451–462), and `thm:c3-d13-refine` (`47.5`, ll. 599–611).

- **`002-003` — G. Liu (2021), `arXiv:2112.04654v1` (`VERIFIED_QUALIFIED`, `proposed_role=idea` → `verified_role=compares`)**
  - Cached: `Liu21_2112.04654.pdf` (SHA-256 `48c7a3dbdd77eb4073f7df47ddc107bf8547511b32d82156986159750702ec60`).
  - **Exact locator verification:** Thms. 1.1–1.2 (pp. 1–2) prove unimodular triangulation of $c'P$ for all integers $c' \ge c$ for an integral polytope $P$; p. 3 extends to finite integral polytopal complexes via canonical boundary triangulations; §4.2 (pp. 20–23, Prop. 4.1 & Thm. 4.2) gives a short box-point proof of KMW (Thm. 1.1).
  - **Qualifications:**
    1. **No regularity/projectivity:** Liu explicitly writes on p. 2 that *"to keep the paper simpler we do not prove [regularity]"*. C5 itself flags this at `47_all.tex:131–132` (*"Liu explicitly leaves regularity out of his proof"*). Because `lem:c3-d13-ideal` (`47.4`) and `thm:c3-d13-refine` (`47.5`) require a strictly concave piecewise-linear support function to construct the projective blowing-up ideal sheaf (`47_all.tex:221–233`), Liu21 cannot supply the projective input.
    2. **Polytopes vs. formal cone face data:** Liu operates on integral polytopes / polytopal complexes meeting in single faces, whereas `47_all.tex` starts from formal cone face data where cells may meet in unions of faces and bridges them via height-$h_0$ slicing and coherent barycentric subdivision (`47_all.tex:188–209`).

- **`002-004` — KKMS (1973) + Abramovich–Karu (2000) + Temkin (2010) (`VERIFIED_QUALIFIED`, `proposed_role=idea` → `verified_role=idea`)**
  - Cached: `AK00_alg-geom_9707012.pdf` (SHA-256 `d8ea2413d02d52091b06aab4581f42628a3678f082c20784c204961ffbbed8d3`), `Temkin10_1001.5433.pdf` (SHA-256 `6ea6aaafdd60753bc75f2c8acf4d0dd13eb5a4eaa7760ceeeb9df94a191842f4`), plus local `KKMS_Toroidal_Embeddings_I_full.pdf`.
  - **Exact locator verification & catches:**
    1. **KKMS Ch. III (directly used in `47_all.tex:115–119, 175–186`):** §1 Defs. 1.1, 1.3, 1.5 (pp. 110–112) and §4 Main Theorem 4.1 (p. 161) match C5's citation. Sign-convention note: KKMS Def. 1.5 (p. 112) defines a "convex" function on a complex as a pointwise minimum $\min \ell_i$ (i.e. **concave**, majorized by affine forms $\ell \ge f|_\sigma$), matching C5's concave roof sign (`47_all.tex:221–231`). Also note a pagination correction against older secondary notes: Ch. III §2 Thm. 2.22 starts on **p. 145** (proof pp. 145–151), not p. 147.
    2. **KKMS Ch. II §1 Defs. 5–6 (pp. 69–71):** Defines conical and compact polyhedral complexes with integral structure (and cone slicing $|\Delta_0| = \{f(x) = 1\}$ on p. 70), allowing two cells to intersect in a union of faces — explicitly bridged by coherent barycentric subdivision in `47_all.tex:196–209`.
    3. **KKMS Ch. II §2 Thm. 11* (p. 94):** Toroidal desingularization ($B_{\mathcal{I}}(X)$ non-singular) assumes a toroidal embedding without self-intersection over an algebraically closed field $k$ (Ch. I Thm. 11 p. 32 is the toric special case).
    4. **KKMS Ch. II §3 Lemma 2* (pp. 103–104):** States for $\nu \mid d$ that $X_d \xrightarrow{\approx} X_\nu \times_{C_\nu} C_d$ with stratum bijection (note a minor misprinted arrow direction `$X_\nu \to X_d$` on p. 104 line 1; footnote `*` notes reducedness of closed fibre). Ch. II §3 assumes a smooth curve $C$ over **$\operatorname{char} k = 0$** (uses Hironaka on p. 98).
    5. **KKMS Ch. IV §3 `IV.3.II` (p. 195) & Semi-stable Reduction Theorem II (pp. 198–202):** `IV.3.II` extends toroidal embeddings over any DVR $R$ via étale charts (arbitrary residue field), whereas Semi-stable Reduction Theorem II (pp. 198–202) requires $\operatorname{char}(R/(\pi)) = 0$ (excellence, Hironaka, $\operatorname{char} k \nmid e$). **Substantive provenance discovery:** KKMS Ch. IV §3 pp. 200–202 gives literally the exact root-extraction / `gcd` / Bézout unit-absorption étale pullback proof of C5's `thm:c3-d17-kummer` (`38.2`, `38_kummer.tex:76–150`), which `38_kummer.tex` had credited only to Ambro (2015).
    6. **Abramovich–Karu (2000), `arXiv:alg-geom/9707012v1` (pp. 3, 21):** Verified verbatim: p. 3 cites KKMS Lemma 2 p. 103 for mild reduction when $\dim B = 1$; p. 21 states Conjecture 8.4 (combinatorial semistable reduction) and cites KKMS Ch. III Main Theorem via `[ℵ-R]` for codim-1 semistability. Restricted to **complex projective varieties ($\operatorname{char} k = 0$)**.
    7. **Temkin (2010), `arXiv:1001.5433v2` (§3.1.4 pp. 15–16, Thm. 3.1.7):** Verified verbatim: repeats KKMS Ch. II §3 over an excellent DVR $O$ of **characteristic zero** (not positive residue characteristic). In contrast, `47_all.tex` (`47.2`–`47.5`) handles positive residue characteristic over a non-discrete rank-1 algebraically closed base via discrete forms.

---

### 2.3 Structural Finding Across `002-005`–`002-016`: Three-Theorem Fan-Out Misattribution

`SOURCE_QUEUE.tsv` copied four `OV-D17 / thm:c3-d17-gauss` source entries (EP05, Kuhlmann, Jahnke/Marker/Chatzidakis, Stacks Project) identically onto three distinct C5 theorems:

1. **`thm:c3-d17-gauss`** (`50.7`, `50_gaussring.tex:292–297`, proof ll. 298–323; helpers `50.4`–`50.6` ll. 166–290): proves module-finiteness of the integral closure of the Gauss ring $A(t)$ in a finite extension $K/F$ ($C = \bar{C}$, residue char 0, arbitrary-rank valuation). Its actual proof uses:
   - Valuation-ring domination (`lem:c3-d17-relation` l. 197, `lem:c3-d17-inertia` l. 230) → **Stacks `00IA` (Lemma 10.50.2)** / EP05 Thm. 3.1.1 / Kuhlmann Thm. 4.7;
   - Integral closure as intersection of dominating valuation rings (`lem:c3-d17-relation` l. 197) → **Stacks `090P` (Lemma 10.50.11)** (actually cited at l. 197, alongside `00IA`, rather than `00IC` Lemma 10.50.3) / EP05 Thm. 3.1.3 & Cor. 3.1.4 / Kuhlmann Thm. 4.14 & Cor. 4.15;
   - Divisibility of $v(C^\times)$ forcing $e = 1$ (`lem:c3-d17-relation`(1)) and polynomial-splitting relation (`lem:c3-d17-relation`(2), ll. 187–196);
   - Dedekind linear independence of monoid homomorphisms into a field (`prop:c3-d17-det`, ll. 270–271) → **Stacks `0CKL` (Lemma 9.13.1)**.
   - **It does NOT invoke Ostrowski's theorem or Fundamental Equality.**
2. **`thm:c3-d17-kummer`** (`38.2`, `38_kummer.tex:76–89`, proof ll. 90–150): extracts $O' = O[t]/(t^m - \pi)$ over a DVR $O$ of residue char 0 and computes étale toric normalizations of a strict log resolution $W_{O'}$ via `lem:c3-d17-cone` (`38.1`). **Uses NONE of EP05 Ch. 3, Kuhlmann Chs. 4/6/7/11, Jahnke/Marker/Chatzidakis, or Stacks `00IA`/`00IC`/`090P`/`0CKL`.** All four rows on `thm:c3-d17-kummer` (`002-006`, `002-009`, `002-012`, `002-015`) are **scope-mismatched fan-outs** (`verified_role = none`). Its real provenance is KKMS Ch. IV §3 pp. 198–202, Ambro (2015) Prop. 3.7/Thm. 3.8, and Stacks `054L`/`07DY`/`00MD` (in `38.3`–`38.6`).
3. **`thm:c3-d17-good`** (`38.7`, `38_kummer.tex:382–392`, proof ll. 393–488): constructs a good normalized blowup on a rank-1 residue-char-0 base **assuming** finiteness of normalization as an external hypothesis (supplied by `thm:c3-d17-gauss`). Inside `38.7`'s own proof, ONLY valuation-ring domination (`38_kummer.tex:400–401`, closedness of diagonal) matches **Stacks `00IA` (Lemma 10.50.2)** / EP05 Thm. 3.1.1 / Kuhlmann Thm. 4.7 / Jahnke Thm. 2.1 / Marker Thm. 3.11. Conjugation, Fundamental Inequality, Ostrowski defectlessness, and Dedekind's lemma (`0CKL`) are NOT used in `38.7` (`002-007`, `002-010`, `002-013`, `002-016`).

### 2.4 Engler–Prestel (2005) First-Hand Theorem-by-Theorem Audit (`002-005`–`002-007`)

Comparing the queued locators against the actual text of `Valued fields.pdf`:

| Queued EP05 Locator | Actual Statement & Page in `Valued fields.pdf` | Audit Verdict |
|---|---|---|
| §3.1 Thm. 3.1.1 | **Thm. 3.1.1 (p. 57):** Chevalley's Extension Theorem (domination of local subring by valuation ring). | Exact match to domination step (`50.4`, `50.5`, `38.7` l. 400). |
| §3.1 Thm. 3.1.2 | **Thm. 3.1.2 (p. 59):** Prolongation of a valuation ring $\mathcal{O}$ to an extension field $L/K$. | Exact match (general prolongation). |
| §3.1 Thm. 3.1.3 | **Thm. 3.1.3 (p. 59):** Every valuation ring is integrally closed; integral closure of subring $D \subset K$ = $\bigcap \mathcal{O}$ ($\mathcal{M} \cap D$ maximal). | Exact match, **but queue omits Cor. 3.1.4 (p. 60)**, which states directly that the integral closure of a valuation ring $\mathcal{O}$ in $L$ is $\bigcap \mathcal{O}'$ over prolongations $\mathcal{O}'$. |
| §3.2 Thm. 3.2.15 | **Thm. 3.2.15 (p. 69):** Conjugation Theorem for arbitrary normal $N/K$ (**Thm. 3.2.14 p. 68** is finite normal). | Background comparison for `50.7`; unused in `38.2`, `38.7`. |
| §3.3 Thm. 3.3.3 | **Thm. 3.3.3 (p. 75):** Finite **Galois** $N/K$: $n = refd$ with $d = 1$ if $\operatorname{char} \bar{K} = 0$, $d = p^k$ if $\operatorname{char} \bar{K} = p$ (proof cites Ch. 5 Cor. 5.3.8 p. 134). | Background comparison for `50.7`; **queue omits Thm. 3.3.4 (p. 75)** (general Fundamental Inequality $\sum_{i=1}^r e_i f_i \le [L:K]$). |
| §3.3 Thm. 3.3.5 *(claimed: "equality in residue char 0 and finitely ramified mixed char")* | **Thm. 3.3.5 (p. 76):** Equality $[L:K] = \sum_{i=1}^r e_i f_i$ when **value group $\Gamma \cong \mathbb{Z}$ and $L/K$ is finite separable** (arbitrary residue char, via Zariski–Samuel module-finiteness over a DVR). | **MISDESCRIBED IN QUEUE.** Finitely ramified mixed char appears instead in **Ch. 4 §4.1 Rem. 4.1.8 & Thm. 4.1.10 (p. 92)** (finitely ramified $\Rightarrow$ henselian $\Leftrightarrow$ algebraically maximal). |
| §3.5 Exs. 3.5.5–3.5.6 | **Ex. 3.5.5 (pp. 82–83):** Pseudo-Cauchy sequences / pseudo-completeness $\Rightarrow$ maximal valued. **Ex. 3.5.6 (pp. 83–84):** Hahn power series $K((\Gamma))$ is maximal. | **IRRELEVANT** to `thm:c3-d17-gauss`/`kummer`/`good`. |

**Mathematical scope gap (applies equally to EP05 §3.3, Kuhlmann Ch. 11, Jahnke, Marker, and Chatzidakis):** Defectlessness ($\sum e_i f_i = [L:K]$) does **NOT** by itself imply that the integral closure $B$ of a non-discrete valuation ring (such as the Gauss ring $A(t)$ over $C = \bar{C}$) is a finitely generated $A(t)$-module. Module-finiteness additionally requires either $\Gamma \cong \mathbb{Z}$ or $e_i = 1$ (no proper value-group extension). C5's `thm:c3-d17-gauss` obtains $e_i = 1$ from divisibility of $v(C^\times)$ (`lem:c3-d17-relation`(1)) and proves module-finiteness directly via Dedekind's character determinant (`prop:c3-d17-det`).

### 2.5 Kuhlmann (`002-008`–`002-010`), Jahnke/Marker/Chatzidakis (`002-011`–`002-013`), and Stacks (`002-014`–`002-016`)

- **Kuhlmann OA book chapters (`002-008`–`002-010`):**
  - Cached: `Kuhlmann_bookch4.pdf` (`81e27e7f...`), `bookch6.pdf` (`d1f4aaa3...`), `bookch7.pdf` (`691fe7b9...`), `bookch11.pdf` (`881de575...`).
  - All 11 queued locators (`Ch. 4 Thm. 4.7, Cor. 4.9, Cor. 4.11, Thm. 4.14, Cor. 4.15`; `Ch. 6 Lem. 6.13, Lem. 6.17, Thm. 6.52`; `Ch. 7 Thm. 7.49, Cor. 7.50`; `Ch. 11 Lem. 11.17, Thm. 11.23`) and page numbers match verbatim and carry complete proofs.
  - Bonus alignment: `Ch. 6 Lem. 6.50` (pp. 25–26) uses the exact same polynomial-splitting argument as `lem:c3-d17-relation`(2) (`50_gaussring.tex:187–196`).
  - Qualified by direct-determinant / $e_i = 1$ gap on `50.7`, fan-out `none` on `38.2`, and domination-only partial match on `38.7`.

- **Jahnke, Marker, Chatzidakis OA lecture notes (`002-011`–`002-013`):**
  - Cached: `Jahnke_franzi-notes.pdf` (`1f972fc7...`), `Marker_valued_fields_3.pdf` (`ed576670...`), `Marker_vf-5.pdf` (`6001356f...`), `Chatzidakis_cours08.pdf` (`3fc3bac4...`).
  - **Jahnke:** Thm. 2.1 (p. 5), Thm. 2.8 (p. 8, single-extension $ef \le [F:K]$ only, not the sum), Thm. 2.13 (p. 11, finite normal conjugation) are proved; **Fact 2.14 (p. 12)** and **Fact 2.17 (p. 12)** are **stated WITHOUT proof** — and Fact 2.17 is the exact source of the erroneous EP05 Thm. 3.3.5 attribution for finitely ramified mixed-char equality.
  - **Marker:** Thm. 3.11 (p. 29), Lem. 3.15 (p. 30), Thm. 3.18 (p. 31, single extension), and Thm. 3.24 (p. 34, conjugation — proof via Lem. 3.22 p. 33 **explicitly assumes $\operatorname{char} = 0$**; Lem. 3.23 pp. 33–34 matches `50.4`(2) splitting) are proved. **Ch. 5 Thm. 5.14 (pp. 51–52)** proves only that **henselian** equichar-0 or finitely ramified fields are **algebraically maximal** (neither non-henselian defectlessness nor module-finiteness).
  - **Chatzidakis:** **Thm. 3.25 (p. 33, Ostrowski for henselian fields)** is **stated WITHOUT proof** (*"Je les cite sans démonstration"*, citing Kaplansky 1942).
  - Downgraded from `idea` to `compares` on `50.7`/`38.7` and `none` on `38.2`.

- **Stacks Project (`002-014`–`002-016`, Rule `004-14`):**
  - Cached: `Stacks_00IA.html` (`907597de...`), `Stacks_00IC.html` (`b57ea44d...`), `Stacks_090P.html` (`bea840c0...`), `Stacks_0CKL.html` (`40085042...`).
  - **Rule `004-14` resolution:** The quarantined Section 9.13 tag in `SOURCE_QUEUE.tsv` is replaced by statement-level **`Tag 0CKL` (Lemma 9.13.1)**: Dedekind linear independence of pairwise distinct monoid homomorphisms $\chi_1, \dots, \chi_n : G \to L$ into a field $L$ — directly cited in `prop:c3-d17-det` (`50_gaussring.tex:270–271`).
  - **`Tag 00IA` (Lemma 10.50.2):** Existence of a valuation ring with fraction field $K$ dominating a local subring $A \subset K$ — directly cited in `50_gaussring.tex:197, 230` and directly used in `38_kummer.tex:400–401`.
  - **`Tag 00IC` (Lemma 10.50.3) vs. `Tag 090P` (Lemma 10.50.11):** `50_gaussring.tex:197` actually cites **Lemma 10.50.11 (`Tag 090P`)** (normal local domain = intersection of dominating valuation rings) alongside `00IA`, rather than `00IC` (valuation rings are normal, used implicitly).
  - Per-theorem verdict: `002-014` (`50.7`): `uses` (`00IA`, `090P`, `0CKL` used; `00IC` implicit); `002-015` (`38.2`): `none` (fan-out mismatch; `38.2` uses none of these tags); `002-016` (`38.7`): `uses` (partial: ONLY `00IA` is used at `38_kummer.tex:400–401`).

---

## 3. Track `quotient` (12 Open Rows)

All 12 open rows target **`prop:c5-lclf-quotient`** (printed **`23.70`**, `RES_HUMAN_1/chapters/23_colours.tex:9418–9426`, proof ll. 9427–9533; cf. `cor:c5-lclf`, printed `23.71`, ll. 9537–9618).

**What `prop:c5-lclf-quotient` actually proves and cites:**
- Works over **any algebraically closed field of characteristic zero** and for **arbitrary rank** $0 \le r \le \dim W$ (and arbitrary dimension).
- Proves chart lc $(\mathcal{A}, E^{\mathrm{ni}})$ directly from `thm:c5-fol-open`, `lem:c5-fol-lattice`, `thm:c5-fol-div` (ll. 9428–9442).
- Proves $\mathbb{Q}$-factoriality of $Q = P/G$ directly via the $G$-norm of a local equation over a semilocal ring (ll. 9444–9454), and descends invertibility étale-locally to $W$ via Stacks `Tag 05B2` (Lemma 35.7.6, ll. 9455–9469).
- Proves invariance agreement $\epsilon(D) = \epsilon(q(D))$ and foliated Riemann–Hurwitz directly via logarithmic lattices:
  $$K_{\mathcal{A}} + E^{\mathrm{ni}} = q^*(K_{\mathcal{F}_Q} + B_Q^{\mathrm{ni}}) + R, \qquad R = \sum_{D \not\subset E} (e_D - 1)\epsilon(D)\,D \ge 0$$
  (ll. 9471–9501), noting over $\mathbb{C}$ comparisons with **Druel (`arXiv:1809.06905`, Lem. 3.4)** and **Cascini–Spicer (`arXiv:2604.09027`, Prop. 2.9)** (ll. 9503–9515).
- Descends lc from $P$ to $Q$ by applying **Belotto–Spicer (`BS`) Lemma 2.2(1)** to the (possibly non-effective!) boundary $E^{\mathrm{ni}} - R$ upstairs, AND gives a self-contained alternative discrepancy-multiplication proof via logarithmic lattices (ll. 9517–9526), then étale-descends to $W$ (ll. 9527–9532).
- **Crucially:** `prop:c5-lclf-quotient` does **NOT** cite any of the 12 queued sources (`005-003`–`005-016`), and does **NOT** use pseudoreflection factorization.

### 3.1 Open-Access Primary Audits (`VERIFIED_QUALIFIED`: 7 Rows)

1. **`005-003` — Cascini–Spicer (2021), `arXiv:1808.02711v2` (`VERIFIED_QUALIFIED`, `uses` → `compares`)**
   - Cached: `CS21_1808.02711.pdf` (`8ab3b4a1...`).
   - **CRITICAL LOCATOR ERROR CAUGHT:** **`Proposition 2.2` DOES NOT EXIST in `arXiv:1808.02711v2`**, nor does the paper contain any foliated Riemann–Hurwitz formula! (`SOURCE_QUEUE.tsv` conflated CS21 with CS25 `arXiv:2012.11433v2` Prop. 2.2.)
   - `Definition 2.2` (p. 9) matches foliated discrepancies and lc pairs (and `Definition 2.1` p. 9 explicitly permits non-effective $\mathbb{R}$-divisors $\Delta$).
   - `Lemma 3.16` (p. 29) is restricted to **corank-1**, **non-dicritical** foliations on **normal threefolds over $\mathbb{C}$**, strictly narrower than `prop:c5-lclf-quotient`.

2. **`005-004` — Cascini–Spicer (2025, rank-1), `arXiv:2012.11433v2` (`VERIFIED_QUALIFIED`, `uses` → `compares`)**
   - Cached: `CS25_rank1_2012.11433.pdf` (`4b93e6a3...`).
   - `Proposition 2.2` (p. 6): foliated Riemann–Hurwitz for finite surjective $\sigma : Y \to X$ between normal varieties over $\mathbb{C}$ (arbitrary rank, crediting Druel 2021 Lem. 3.4); notes $K_{\mathcal{G}} = \sigma^* K_{\mathcal{F}}$ when all ramified divisors are $\mathcal{G}$-invariant.
   - `Lemma 2.8` (pp. 9–10, citing `[MP13, Cor. III.i.5]` and `[KM98, Prop. 5.20]`): proves $a(\bar{E}, \bar{\mathcal{F}}, \bar{\Delta}) = r_{\bar{E}} a(E, \mathcal{F}, \Delta) + \varepsilon(\bar{E})(r_{\bar{E}} - 1)$, **but carries two strictly narrower hypotheses** than `prop:c5-lclf-quotient`: (a) restricted to **rank-1** foliations, and (b) requires $\bar{\Delta} := q^*(K_{\mathcal{F}} + \Delta) - K_{\bar{\mathcal{F}}}$ to be an **effective** $\mathbb{Q}$-divisor — which **fails** for `prop:c5-lclf-quotient`'s $E^{\mathrm{ni}} - R$ whenever non-invariant branch divisors exist off $E$.

3. **`005-005` — Spicer (2020), `arXiv:1709.06850v4` (`VERIFIED_QUALIFIED`, `uses` → `compares`)**
   - Cached: `Spicer20_1709.06850.pdf` (`b2c4ceb3...`).
   - `Proposition 3.7` (pp. 13–14) & `Remark 3.8` (p. 14): foliated Riemann–Hurwitz $K_{\mathcal{F}_Y} = \pi^* K_{\mathcal{F}} + \sum \epsilon(D)(r_D - 1)D$, citing Brunella pp. 20–21.
   - **Scope restrictions:** Stated only for **corank-1** foliations over $\mathbb{C}$ with $K_{\mathcal{F}}$ $\mathbb{Q}$-Cartier (and does not spell out $\epsilon(D) = \epsilon(\pi(D))$), narrower than `prop:c5-lclf-quotient`.

4. **`005-011` — Cascini–Spicer (2025, *Foliation adjunction*), `arXiv:2309.10697v3` (`VERIFIED_QUALIFIED`, `compares` → `compares`)**
   - Cached: `CS25_adj_2309.10697.pdf` (`7d57d4d5...`).
   - Verified verbatim: `Prop.-Def. 3.7` (p. 13), `Rem. 3.9` (p. 15), `Thm. 1.1` / `Thm. 3.16` (pp. 2, 21–22: adjunction $(K_{\mathcal{F}} + \epsilon(D)D)|_D \sim K_{\mathcal{F}_D} + \operatorname{Diff}_D(\mathcal{F})$ with $D$ **non-invariant** in Thm. 3.16), `Prop. 3.14(3)–(4)` (p. 17: quotient-stratum different $\frac{m-1}{m}\epsilon(\mathcal{F}_S, P)$ and $\frac{a + \epsilon(\mathcal{F}_S, P)(m-1)}{m}$), and `Lemma 5.3` (p. 34: equidimensional contractions $f : X \to Z$ with connected fibres, $K_{\mathcal{H}} = K_{\mathcal{F}} - f^* K_{\mathcal{G}} - R(f)^{\mathrm{n\text{-}inv}}$).
   - **Scope difference:** Adjunction onto a divisor and contractions with connected fibres are distinct from `prop:c5-lclf-quotient`'s finite quotient descent.

5. **`005-013` — Bongiorno (2026), `arXiv:2603.24997v1` (`VERIFIED_QUALIFIED`, `compares` → `compares`)**
   - Cached: `Bongiorno26_2603.24997.pdf` (`2d5a34cb...`).
   - Verified verbatim: `Main Theorem` (p. 1), `Corollaries A–B` (p. 2), `Def. 2.11` (relative lc of a normal finite-type algebraic stack $\mathcal{X}$ over alg. closed char-0 $k$ with affine diagonal and finite generic stabilizers via smooth presentation $X \to \mathcal{X}$).
   - **Scope contrast:** Treats **algebraically integrable** foliations $T_{X/\mathcal{X}}$ without boundary on algebraic stacks, whereas `prop:c5-lclf-quotient` treats **arbitrary** foliations with boundary $E^{\mathrm{ni}}$ on chart-wise quotients not assumed to glue to a DM stack.

6. **`005-014` — Abramovich–Belotto da Silva–Temkin–Włodarczyk (2025), `arXiv:2503.00926v2` (`VERIFIED_QUALIFIED`, `compares` → `compares`)**
   - Cached: `ABTW25_2503.00926.pdf` (`7e13ba10...`).
   - Verified verbatim: `§1.5.1` (p. 8), `§2.1–2.2` `Defs. 2.2.1–2.2.6` & `Rem. 2.2.2` (pp. 14–15), `Appendix A §A.6` `Lem. A.6.2` (pp. 65–67).
   - **Scope contrasts:** (a) ABTW25 allows **non-saturated** foliations $\mathcal{F} \subset \mathcal{D}^{\log}_X$ (`Rem. 2.2.2` p. 15) for controlled transforms, whereas `prop:c5-lclf-quotient` handles saturated ordinary foliations; (b) ABTW25's smooth DM-stack orbifolds `[W_i/\mu_{w_i}]` arise from weighted blowups with boundary-supported inertia, whereas `prop:c5-lclf-quotient` allows non-glued abelian quotients with branch divisors $D \not\subset E$.

7. **`005-015` — Abramovich–Temkin–Włodarczyk (2020), `arXiv:1709.03185v1` & `arXiv:1709.03206v1` (`VERIFIED_QUALIFIED`, `compares` → `compares`)**
   - Cached: `ATW20_princ_1709.03185.pdf` (`31e295d8...`), `ATW20_destack_1709.03206.pdf` (`bb1be020...`).
   - Verified verbatim: `1709.03185v1` `Def. 1.1.3` & `Thm. 1.2.2` (p. 2); `1709.03206v1` `Thms. 1–3` / `Thms. 4.1.5, 3.4.7, 5.4.16` (pp. 1–3).
   - **Scope contrasts:** No foliation; `Def. 1.1.3` requires a simple toroidal embedding $U \subset \mathcal{X}$ with $U$ a **scheme**, i.e., inertia strictly supported on the boundary $\mathcal{X} \setminus U$. This contrasts with `prop:c5-lclf-quotient` (off-boundary ramification $R$) and instead matches the free-off-boundary setting of `cor:c5-lclf` (`23.71`, `23_colours.tex:9554–9556, 9578–9617`).

### 3.2 Partial OA Verification (`PARTIAL_OA_ONLY`: 1 Row)

- **`005-010` — Shephard–Todd (1954) [OA] + Bourbaki Lie Ch. V §5 Thm. 4 [Paywalled] + Chevalley (1955) [Paywalled] (`PARTIAL_OA_ONLY`, `uses` → `compares`)**
  - **Verified OA component:** G. C. Shephard & J. A. Todd (1954), *Finite Unitary Reflection Groups*, Canad. J. Math. 6, pp. 274–304, §5 Thms. 5.1 & 5.2 (pp. 282–283) — cached `ShephardTodd1954.pdf` (SHA-256 `258a31902314d6223ac52c41f061f86fc020b010f32c5a46c5c5674fdf7243c4`, Open Access from https://doi.org/10.4153/CJM-1954-028-3). Proves over $\mathbb{C}$ (via classification of finite unitary reflection groups) that $G \subset U_n$ is generated by pseudoreflections iff $\mathbb{C}[x_1,\dots,x_n]^G$ is a polynomial ring.
  - **Paywalled components (DOIs verified via Crossref):**
    - N. Bourbaki, *Lie Groups and Lie Algebras, Chapters 4–6*, Springer (Ch. V §5 Thm. 4): https://doi.org/10.1007/978-3-540-89394-3 (French edition: https://doi.org/10.1007/978-3-540-34491-9)
    - C. Chevalley (1955), *Invariants of Finite Groups Generated by Reflections*, Amer. J. Math. 77(4), pp. 778–782: https://doi.org/10.2307/2372597
  - **Critical tome-side catch:** `prop:c5-lclf-quotient` (`23_colours.tex:9418–9533`) does **NOT** use pseudoreflection factorization at all; it handles arbitrary finite $G$ directly via $R \ge 0$. Pseudoreflection factorization appears only in the auxiliary working note `C5_IN004_QUOTIENT_BOUNDARY_SOURCES.md` §3.3.

### 3.3 Paywalled Primary Sources (`BLOCKED_PAYWALL`: 4 Rows)

All publisher DOIs below were verified live against Crossref metadata; none of these texts are on disk or legally available OA without bypassing publisher gates, so primary theorem wording remains unverified.

| `sq_id` | Citation | Verified Clickable Publisher URL(s) | Tome-Side Note (`23_colours.tex:9418–9533`) |
|---|---|---|---|
| `005-007` | J. Kollár & S. Mori (1998), *Birational Geometry of Algebraic Varieties*, CUP (Props. 5.15 & 5.20, pp. 158, 160) | https://doi.org/10.1017/CBO9780511662560 (https://www.cambridge.org/core/product/identifier/9780511662560/type/book) | Not cited. `prop:c5-lclf-quotient` proves $\mathbb{Q}$-factoriality directly via $G$-norm (ll. 9444–9454) and descends lc via BS Lem. 2.2(1) / direct lattice proof (ll. 9517–9526). Non-foliated analogue (`compares`). |
| `005-008` | J. Kollár & S. Kovács (2013), *Singularities of the Minimal Model Program*, CUP (§2.3: 2.41, Prop. 2.42, Cor. 2.43, p. 66) | https://doi.org/10.1017/CBO9781139547895 (https://www.cambridge.org/core/product/identifier/9781139547895/type/book) | Not cited. Note Crossref credits both authors (János Kollár & Sándor Kovács). `prop:c5-lclf-quotient` avoids fractional $(1 - 1/e_B)$ boundary terms downstairs (`compares`). |
| `005-012` | M. McQuillan (2008), *Canonical Models of Foliations*, PAMQ 4(3), pp. 877–1012; M. McQuillan & D. Panazzolo (2013), *Almost Étale Resolution of Foliations*, JDG 95(2), pp. 279–319 | https://doi.org/10.4310/PAMQ.2008.v4.n3.a9 ; https://doi.org/10.4310/jdg/1376053448 | Not cited. Project Euclid returned a 1 KB interstitial for both; `preprints.ihes.fr/2009/M/M-09-51.pdf` returned HTTP 404. Note PAMQ `a9` is McQuillan (`a8` is Kaledin). |
| `005-016` | K. Kato (1994), *Toric Singularities*, AJM 116(5), pp. 1073–1099; A. Ogus (2018), *Lectures on Logarithmic Algebraic Geometry*, CUP | https://doi.org/10.2307/2374941 ; https://doi.org/10.1017/9781316941614 | Not cited. `prop:c5-lclf-quotient` does not assume Kummer log-étaleness (handles off-boundary ramification directly via $R \ge 0$). |

---

## 4. Cached File SHA-256 Registry (`oa_cache/W1_W8/` + Local Books)

- `Valued fields.pdf` (local EP05): `886a4afcf34c5a4d1b003831984212f85fc215527346b33e23e6ebc67eb3580c`
- `KKMS_Toroidal_Embeddings_I_full.pdf` (local KKMS): `63f91be9e517ac62fd63a968a2b3ebe9f785f0741cf49f86bca9b6d253f63722`
- `Liu21_2112.04654.pdf`: `48c7a3dbdd77eb4073f7df47ddc107bf8547511b32d82156986159750702ec60`
- `AK00_alg-geom_9707012.pdf`: `d8ea2413d02d52091b06aab4581f42628a3678f082c20784c204961ffbbed8d3`
- `Temkin10_1001.5433.pdf`: `6ea6aaafdd60753bc75f2c8acf4d0dd13eb5a4eaa7760ceeeb9df94a191842f4`
- `Kuhlmann_bookch4.pdf`: `81e27e7fc6b839a6cd460a3ffa467ed2de31dd4c5857e4c4ad6808d5ecf890b4`
- `Kuhlmann_bookch6.pdf`: `d1f4aaa37321365f5bb6ebb943e961f3b78a4fb0406592e335e947e69a20df1a`
- `Kuhlmann_bookch7.pdf`: `691fe7b9ebe381cf1825dfd105557908a03f19b1e64b0f5b1e4be286410095de`
- `Kuhlmann_bookch11.pdf`: `881de575939a2b8b5ed34e0fdc649c8d5c05f115bc9bec1f274fa1ac209d3423`
- `Jahnke_franzi-notes.pdf`: `1f972fc7df5d28198e0095e9c95ce3bd28905f905b68d82c6c76c702cb74fc4c`
- `Marker_valued_fields_3.pdf`: `ed576670b1830639aeb553335ff1a090f852510684699aea1280728aad450e7a`
- `Marker_vf-5.pdf`: `6001356f19f28729131a8fd4e9d58bf585af010b0a74ad6e7f4172867d7b6289`
- `Chatzidakis_cours08.pdf`: `3fc3bac415ba2afe0ec67a3b3c15ffdb159622f1eeac3a86d7f370c5cdb4f281`
- `Stacks_00IA.html`: `907597decfd295ba0cab7f6622d76d2a4ee8bbb8e4e3de11cd59a18a54b3024d`
- `Stacks_00IC.html`: `b57ea44d0dbfc646eee8caa27aa53882e1df493c17fb13ec06230585626fca85`
- `Stacks_090P.html`: `bea840c0c9956a592f824dcd114a9363437b38952779431de1fa878a0b0e0a78`
- `Stacks_0CKL.html`: `400850428088cbfa8feab124a88b97be8c6a93131d9a5ff8c155e15b67e3e362`
- `CS21_1808.02711.pdf`: `8ab3b4a14b3f417f1d4cdbb866f10e829db44b0a9b105e95695953cb494aa9d1`
- `CS25_rank1_2012.11433.pdf`: `4b93e6a3d89b59a41aa0ced5eddcca957a691bf496e11b3a1ae265a883d3f2fe`
- `Spicer20_1709.06850.pdf`: `b2c4ceb3b4f6312992cd9a75a6a93e4fc092b4d13d099e833f2f265f19285f88`
- `ShephardTodd1954.pdf`: `258a31902314d6223ac52c41f061f86fc020b010f32c5a46c5c5674fdf7243c4`
- `CS25_adj_2309.10697.pdf`: `7d57d4d51fc4e924d2e5176e575bf65f8742aa1bdd8fae19d2e6b4cefae48d56`
- `Bongiorno26_2603.24997.pdf`: `2d5a34cb23babe82f954fcafc23c1c999aa815a60648c2d2f700fc92188d668a`
- `ABTW25_2503.00926.pdf`: `7e13ba104a74cc1c2cee42bf0143bd0a1eb61a16189b6f437d23643cb17e4a9b`
- `ATW20_princ_1709.03185.pdf`: `31e295d8d57d2a86a2e17bbfbb97647a3acb0c8a1bad2b4e5944f627a6e2d677`
- `ATW20_destack_1709.03206.pdf`: `bb1be02086dd014170fa7021ce44906d1c3c4a2f664977c823697e5155e7117f`
