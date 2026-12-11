# SOURCE_QUEUE Primary-Source Provenance Verification Report — Tracks W6_LARGE_CHAR & W7_FOLIATIONS

**Scope:** All 122 open rows (`comparison` starting with `Open.`) in `records/C5/SOURCE_QUEUE.tsv` for tracks `W6_LARGE_CHAR` (65 rows, `002-553`–`002-617`, Chapter 50 `RES_HUMAN_1/chapters/50_gaussring.tex`) and `W7_FOLIATIONS` (57 rows, `002-618`–`002-676`, excluding already-partial rows `002-641` and `002-666`, Chapter 23 `RES_HUMAN_1/chapters/23_colours.tex`).

**Outputs:**
- Row-by-row 12-column comparison table: `SQ_W6_W7_COMPARISON.tsv` (123 lines = header + 122 rows).
- Cached OA primary sources, Stacks tag HTML snapshots, and local primary book digests: `oa_cache/W6_W7/MANIFEST_ALL_SHA256.tsv` (253 hashed files: 72 primary PDFs/archives, 179 Stacks HTML pages, 2 arXiv metadata/HTML files; 125 distinct SHA-256 digests directly cited in `SQ_W6_W7_COMPARISON.tsv`).

Every row classified `VERIFIED_MATCH`, `VERIFIED_QUALIFIED`, or `PARTIAL_OA_ONLY` (OA portion) was verified by reading BOTH the printed statement/proof in `50_gaussring.tex` / `23_colours.tex` AND the actual primary source text (including visual PNG inspection via PyMuPDF for image-only/custom-font PDFs `BGR1984_NonArchimedeanAnalysis.pdf` and `HueblSwanson_hueblvals.pdf`). No source was cited from memory; no paywall or bot wall was bypassed.

## 1. Exact Verification Status Counts

| Status | W6_LARGE_CHAR (Ch. 50) | W7_FOLIATIONS (Ch. 23) | Total (122) |
|---|---:|---:|---:|
| `VERIFIED_MATCH` | 1 | 3 | 4 |
| `VERIFIED_QUALIFIED` | 30 | 27 | 57 |
| `PARTIAL_OA_ONLY` | 22 | 15 | 37 |
| `BLOCKED_PAYWALL` | 4 | 12 | 16 |
| `NO_HUMAN_EQUIV_INTERNAL` | 8 | 0 | 8 |
| **Total** | **65** | **57** | **122** |

**Role reclassifications (64 of 122 rows):**
- `uses` -> `idea` (downgraded — characteristic, stack/scheme, rank/corank, or analytic-vs-formal mismatch): **23** rows (12 in W6, 11 in W7).
- `idea` -> `uses` (upgraded — verified Stacks / Swanson–Huneke / Maclagan–Dickson ingredients directly used in Ch. 50 proofs and corroborated in `PROVENANCE.tsv`): **17** rows (all in W6).
- `uses`/`idea` -> `unverified_paywall` (`BLOCKED_PAYWALL`): **16** rows (4 in W6, 12 in W7).
- `uses`/`idea` -> `internal_only` (`NO_HUMAN_EQUIV_INTERNAL`): **8** rows (all in W6: 3 mislabeled `uses`, 5 labeled `idea`).

**Exact `VERIFIED_MATCH` rows (4 total):**
- `002-564` (W6_LARGE_CHAR, `BIB:Stacks`, Ch. 50 (50.41, 50.50, exposition)): The Stacks Project: Lemma 15.123.2 (Tag 0AG0, RLR is UFD); Definition 31.35.1 (Tag 080K, U-admissible blowup); Lemma 31.35.2 (Tag 080L, composition of U-admissible blowups)
- `002-651` (W7_FOLIATIONS, `prop:c4-fol-lift`, 23.18): Temkin, Functorial desingularization of quasi-excellent schemes in characteristic zero: the non-embedded case (arXiv:0904.1592v2, 11 Dec 2011): Theorem 1.2.1 p. 3
- `002-652` (W7_FOLIATIONS, `prop:c4-fol-lift`, 23.18): Temkin, Functorial desingularization over Q: boundaries and the embedded case (arXiv:0912.2570v3, 21 Feb 2017): Theorem 1.1.6 p. 3, Theorem 1.1.11 p. 4, §§2.1.7-2.1.12 pp. 9-10, §§2.2.1-2.2.6 pp. 10-11
- `002-653` (W7_FOLIATIONS, `prop:c4-fol-lift`, 23.18): The Stacks Project: Lemma 15.51.14 (Tag 0AH2, completion A -> A^hat of a Noetherian G-ring A at an ideal I is regular)

## 2. MESSAGE004_RULES.tsv Compliance & Stacks Section-Tag Audit

All 14 rules in `records/C5/MESSAGE004_RULES.tsv` were enforced across all 122 rows (zero quarantined DOIs, arXiv IDs, or section-level Stacks URLs/hashes appear as active citations). Three rules directly intersect Tracks W6/W7:

1. **Rule `004-06` (Włodarczyk 2005 DOI — row `002-637`):** Replaced the quarantined unregistered DOI with the verified *J. Amer. Math. Soc.* 18 (2005), 779–822 DOI `10.1090/S0894-0347-05-00493-5` (confirmed via OpenAlex). Primary OA preprint `arXiv:math/0401401v1` Theorems 1.0.1–1.0.3 (pp. 2–3) verified verbatim.
2. **Rule `004-07` (`arXiv:1906.06745` author/version credit — rows `002-563`, `002-567`, `002-574`, `002-607`):** Verified directly on `arXiv:1906.06745` abs HTML and PDF p. 1 that only **`v1`** exists (16 Jun 2019, 37 pp.), titled *Very fast, very functorial, and very easy resolution of singularities*, with author line **"Michael McQuillan with the collaboration of Gianluca Marzo"** (arXiv metadata lists both authors). The published journal article is solo **Michael McQuillan**, *Geom. Funct. Anal.* 30 (2020), 858–909 (`doi:10.1007/s00039-020-00523-7`, Springer paywalled). All four rows now distinguish `arXiv:1906.06745v1` (McQuillan with Marzo, OA verified: Main Thm. I.a p. 2, Fact I.d p. 3, Prop. I.e p. 3) from solo McQuillan *GAFA* 2020.
3. **Rule `004-13` (Stacks Tag `0BSK` — rows `002-659`, `002-676`):** Tag `0BSK` is Section 10.155 (*Henselian local rings*). Replaced with verified statement-level tag **`04GN`** (Lemma 10.155.1, Henselization as filtered colimit of étale local ring maps — already used in `PROVENANCE.tsv` on `23.53`–`23.54`), alongside statement tags `04GH`, `05WR`, `03GE`, `09E8`.

### Additional Section-Level Stacks Tags Caught Beyond Rule `004-13`

All 58 distinct active Stacks tags cited in `SQ_W6_W7_COMPARISON.tsv` were programmatically verified against their cached HTML titles to be **100% statement-level** (Lemma/Proposition/Theorem/Corollary/Definition/Remark). Four additional section tags in `SOURCE_QUEUE.tsv` (and three more already sitting in `RES_HUMAN_1/PROVENANCE.tsv` on Ch. 23/50) were caught:

| Section Tag | Section Title | Queue Rows Affected | Existing `PROVENANCE.tsv` Statements Affected | Verified Statement-Level Replacement Tag(s) |
|---|---|---|---|---|
| `0BSK` (Rule `004-13`) | §10.155 Henselian local rings | `002-659`, `002-676` | *(already `04GN` on `23.53`–`23.54`)* | `04GN` (Lem. 10.155.1) |
| `09GP` | §9.10 Finite separable extensions | `002-577` | `50.20` (`prop:c4-lc-extension`) | `09GU` (Lem. 9.10.5), `09GV` (Lem. 9.10.6) |
| `07QS` | §15.53 Excellent rings | `002-601`, `002-604`, `002-614` | `50.37`, `50.40`, `50.49`, `50.64` | `07QU` (Lem. 15.53.2), `07QW` (Prop. 15.53.3), `07QV` (Lem. 15.53.5) |
| `052P` | §10.70 Associated primes | `002-609` | `50.46` (`prop:c4-lc-ray`) | `052Q` (Def. 10.70.1), `07Z3` (Lem. 10.70.2), `052R` (Lem. 10.70.10) |
| `01OF` | §31.33 Blowing up | `002-609` | `50.46` (`prop:c4-lc-ray`) | `01OG` (Def. 31.33.1), `0804` (Lem. 31.33.2), `02OS` (Lem. 31.33.4), `0806` (Lem. 31.33.5), `02NS` (Lem. 31.33.13) |
| `07GG` *(PROVENANCE only)* | §15.51 G-rings | — | `50.64` (`prop:c5-vertex`) | Recommend statement tag (e.g. `07PT`/`0AH2`/`07PS` per exact step) |
| `065U` *(PROVENANCE only)* | §10.110 Regular rings and global dimension | — | `50.67` (`thm:c5-log-special`) | `00OC` (Lem. 10.110.6, already named in text) |
| `0257` *(PROVENANCE only)* | §41.11 Étale morphisms | — | `23.46` (`thm:c5-fol-resolution`) | Recommend statement tag matching cited étale property |

## 3. Key Bibliographic, Locator, and Mathematical Catches

1. **Authorship conflation (`002-654`, `prop:c4-fol-lift`, `23.18`):** `SOURCE_QUEUE.tsv` attributes `arXiv:0808.3647` (§4, Prop. 4.6 & Cor. 4.7) to four authors (`Greb;Kebekus;Kovács;Peternell`). In fact `arXiv:0808.3647v3` (*Math. Ann.* 346, 2010) is the **3-author paper GKK10** (Greb–Kebekus–Kovács, **no Peternell**). The 4-author paper **GKKP11** is `arXiv:1003.2913v4` (*Publ. Math. IHÉS* 114, 2011), which itself cites `[GKK10, Cor. 4.7]` on p. 16. Mathematically, GKK10 works over $\mathbb{C}$ via local analytic $\mathbb{C}$-actions, whereas `23.18` works over any char-0 field $k$ via the formal exponential on $A[[t]]$ and Temkin regular functoriality.
2. **Wrong paper cited for flow-box (`002-658`, `FOL-02`, `23.55`):** `SOURCE_QUEUE.tsv` cites Belotto–Bierstone–Grandjean–Milman (`arXiv:1504.07280v2`) for "Formal flow-box / transverse splitting in foliation resolution". Reading `1504.07280v2` shows it proves Hsiang–Pati monomialization of the cotangent sheaf of a singular variety, not foliation flow-box. Belotto's actual flow-box paper is **Belotto–Panazzolo (`arXiv:1711.09948v2`, Thm. 1.1 p. 2)** (alongside `ABTW arXiv:2503.00926v2` §3).
3. **ATW theorem-number error (`002-574`, Ch. 50):** `SOURCE_QUEUE.tsv` cites `ATW §5.3 & Thm. 5.3.1 (invariant drops off center)`. Reading `arXiv:1906.07106v3` verbatim shows **Theorem 5.3.1 (p. 14)** proves *"Our chosen center is uniquely admissible"*, while **"The invariant drops"** is **Theorem 6.2.1 (p. 15)**.
4. **BGR 1984 locator error (`002-664`, `23.25`–`23.26`, `23.56`–`23.58`):** `SOURCE_QUEUE.tsv` cites `BGR §2.3.3 Propositions 1–2, §2.4 p. 101` for orthogonal bases. Visual inspection of the local scan `BGR1984_NonArchimedeanAnalysis.pdf` (PDF offset = book page + 8) shows **§2.3.3 Props. 1–2 (p. 92)** treat direct sums and base-field descent of *weakly* cartesian spaces; orthogonal bases ($K$-cartesian spaces) are **§2.4.1 Prop. 5 (p. 96), §2.4.2 Props. 1 & 3 (p. 97), §2.4.3 Props. 7–9 & Cor. 11 (pp. 101–102), and §2.4.4 Prop. 2 (p. 102)** (note also Boucksom–Eriksson `1805.01016v3` Lem. 1.12 p. 11 itself cites BGR `2.4.2/3` instead of `2.4.4/2`). Furthermore, BGR §2.4.4 / BE18 Lem. 1.12 require spherically/maximally complete (or complete discrete) fields, whereas Ch. 23 works over general valued fields (`uses` -> `idea`).
5. **Ch. 50 printed-number shifts in `SOURCE_QUEUE.tsv` (20 rows):** Because C5 inserted `50.27` (`prop:c5-reduction-integral`) and `50.42` (`lem:c5-reduction-zero-limit`), `target` numbers in `SOURCE_QUEUE.tsv` lag behind actual `PRINT_BINDINGS.tsv` printed numbers by **−1** on 14 rows (`002-587`, `002-588`, `002-593`–`002-597`, `002-599`–`002-605`, printing `50.28`–`50.41`) and by **−2** on 6 rows (`002-606`–`002-611`, printing `50.43`–`50.48`).
6. **Knaf–Kuhlmann paper confusion (`002-649`, `23.50`–`23.54`, `23.64`):** Queue cites KK05 (`math/0304159`) theorem numbers (which prove local uniformization for *Abhyankar* places only) for general finite-Galois local uniformization; the general Galois uniformization theorem is actually **KK09 (`arXiv:math/0702856v1`, Thms. 1.1–1.2 pp. 2–3)** (both OA PDFs verified verbatim).
7. **Genuine ultrapower saturation match (`002-589`, `50.17`):** `Bejarano (2017 REU)` Thms. 2.15 (Łoś's theorem, p. 5) and 4.1 ($\aleph_1$-saturation of non-principal ultrapowers, p. 7) cleanly match the ultrapower construction (`L*`, `E=L*`, `E'=E*`) executed in `50_gaussring.tex:966-1025`.
8. **Cascini–Spicer notation typo (`002-625`):** Queue writes `-cc(E)` where Cascini–Spicer `arXiv:1808.02711v4` Def. 2.2 (p. 9) defines $K_{\mathcal{F}'} = \pi^* K_{\mathcal{F}} + \sum (a(E,\mathcal{F}) - \epsilon(E))E$ with $\epsilon(E) \in \{0,1\}$.
9. **Visual verification of Hübl–Swanson JPAA 2001 (`002-670`, `23.31`–`23.33`):** `HueblSwanson_hueblvals.pdf` (custom-encoded PDF text) was visually rendered via PyMuPDF and confirmed to be *Discrete Valuations Centered on Local Domains* (JPAA 161, 2001), with the uniform Izumi theorem at **§1 Theorem 1.3 (p. 3)**.
10. **Dickson + Quek–Rydh Veronese generation (`002-575`, `50.61`–`50.75`):** Verified `Dickson1913_AJM.pdf` Lemma A (p. 414) and `QuekRydh2022_WeightedBlowups.pdf` Prop. 3.1.7 (p. 23, degree-1 generation of $d$-th Veronese) & Prop. 3.2.5 (p. 24, coarse moduli space $\operatorname{Bl}_{I_d} X$).
11. **Characteristic-0 vs. positive-characteristic and rank-1 vs. arbitrary-rank qualifications:** Across W6, char-0 weighted-blowup papers (`ATW`, `McQuillan–Marzo`, `ATW20`, `Quek`, `AQ24`, `ABQTW`) and low-dimension/fixed-translation positive-char papers (`CP14`, `CP3`, `CS14`, `Cutkosky`, `Kawanoue`, `KM10`, `KM12`, `BV15`, `Villamayor08`) serve as `idea`/comparison backdrop rather than logical `uses` for Ch. 50's arbitrary-dimension large-characteristic varying-translation descent. Across W7, rank-1 / corank-1 / 3-fold / complex-analytic foliation papers (`Cano`, `Panazzolo`, `CRS`, `McQuillan08`, `CS18`, `CS26`, `ABTW`, `ACSS`, `Belotto12/14`, `Belotto–Panazzolo`, `Rebelo–Reis`, `Druel21`, `Mattei–Moussu`, `Cerveau–Mattei`, `Martinet`, `Stolovitch`) and valuation-only papers (`KK05`, `KK09`, `Temkin0804`, `Izumi`, `Rond–Spivakovsky`) are strictly `idea`/comparison relative to Ch. 23's arbitrary-dimension, arbitrary-rank, arbitrary-height-valuation foliation resolution.

## 4. Overlap with Existing `RES_HUMAN_1/PROVENANCE.tsv`

- Existing `RES_HUMAN_1/PROVENANCE.tsv` contains **201 rows** covering Chapters 23 and 50 (**82 rows** for Ch. 23; **119 rows** for Ch. 50).
- **W6 labeled statements (35 distinct labels in queue):** **28** already have verified entries in `PROVENANCE.tsv`; **7** have no `PROVENANCE.tsv` entry: `lem:c4-lc-hyperplane` (`50.18`), `lemma:c4-lc-witness` (`50.21`), `prop:c4-lc-initial` (`50.22`), `prop:c4-lc-graph` (`50.25`), `prop:c4-lc-common` (`50.26`) — all 5 are purely internal anonymous-proof constructions (`NO_HUMAN_EQUIV_INTERNAL`) — plus `prop:c4-lc-taylor` (`50.23`, `002-583`, verified against `CP14` / `CS14` / `Hauser10` as `idea`) and `lem:c4-lc-separating` (`50.28`, `002-587`, verified `Stacks 030N` as `uses`, Cohen 1946 paywalled).
- **W7 labeled statements:** The single theorem-labeled open W7 queue target (`prop:c4-fol-lift`, `23.18`, rows `002-651`–`002-654`) already has entries in `PROVENANCE.tsv` (lines 35–38); all other 53 open W7 rows are exposition/bibliography/topic-level (`BIB-*`, `FOL-*`, named theorem/lemma bundles) spanning `23.18`–`23.71`.
- Four section-level Stacks tags (`09GP`, `07QS`, `052P`, `01OF`) present in existing `PROVENANCE.tsv` on Ch. 50 statements (`50.20`, `50.37`, `50.40`, `50.46`, `50.49`, `50.64`) plus three more (`07GG`, `065U`, `0257` on `50.64`, `50.67`, `23.46`) are flagged in Section 2 above for future statement-level tightening.

## 5. Purely Internal Constructions (`NO_HUMAN_EQUIV_INTERNAL`: 8 rows, all W6)

| `sq_id` | Label / Topic | Printed | Tome Span | Queue Role -> Verified | Nearest Human Backdrop |
|---|---|---|---|---|---|
| `002-570` | `EXP:Lem-3.1` | Ch. 50 (50.14-50.26, §Joining) | `RES_HUMAN_1/chapters/50_gaussring.tex:2231-2299` | `uses` -> `internal_only` | NO HUMAN EQUIVALENT (internal inductive gauge-defect specialization bound in 50_gaussring.tex:2231-2299). Nearest OA conceptual backdrop read: Kawanoue (math/0607009v3) Ch. 1-2 pp. 17-30; Villamayor (math/0606795v2) §1-3 pp. 1-4; Benito-Villamayor (1103.3462v1) §1 pp. 1-3. Paywalled backdrop: Hironaka 1964 |
| `002-571` | `EXP:Prop-3.2` | Ch. 50 (§Joining, Prop. 3.2) | `RES_HUMAN_1/chapters/50_gaussring.tex:2300-2377` | `uses` -> `internal_only` | NO HUMAN EQUIVALENT (internal root-pair and inseparable cluster bound Z_0 <= C_0 max(x, Delta'/p) in 50_gaussring.tex:2300-2377). Nearest OA conceptual backdrop read: Hauser (2010) pp. 1-3. Paywalled backdrop: Moh 1996, Hironaka 1964 |
| `002-573` | `EXP:Prop-3.4` | Ch. 50 (§Joining / 50.27) | `RES_HUMAN_1/chapters/50_gaussring.tex:2231-2435` | `uses` -> `internal_only` | NO HUMAN EQUIVALENT (internal recursive gauge cutoff P(d) <= exp(C 2^d)). Nearest OA conceptual backdrop read: Cutkosky (math/0606530v4) Thm. 1.4 p. 3 (Abhyankar's d! multiplicity bound yielding p > 3! = 6 in dim 3). Paywalled backdrop: Abhyankar 1966 |
| `002-580` | `lemma:c4-lc-witness` | 50.21 | `RES_HUMAN_1/chapters/50_gaussring.tex:1586-1595` | `idea` -> `internal_only` | NO HUMAN EQUIVALENT (internal trace-witness monomial selection in 50_gaussring.tex:1586-1595). Distant conceptual backdrop noted in queue: Hironaka 1964 (paywalled) |
| `002-582` | `prop:c4-lc-initial` | 50.22 | `RES_HUMAN_1/chapters/50_gaussring.tex:1693-1708` | `idea` -> `internal_only` | NO HUMAN EQUIVALENT (internal inseparable initial-factor lemma at a best approximation in 50_gaussring.tex:1693-1708). Nearest OA conceptual backdrop read: CP14 (1203.2484v2) Def. I.2-Prop. I.4 pp. 3-4. Paywalled backdrop: Abhyankar 1966; Moh 1996 |
| `002-585` | `prop:c4-lc-common` | 50.26 | `RES_HUMAN_1/chapters/50_gaussring.tex:2074-2087` | `idea` -> `internal_only` | NO HUMAN EQUIVALENT (internal common-translation and weight-cap-at-1 estimate in 50_gaussring.tex:2074-2087). Distant conceptual backdrop noted in queue: Moh, Hironaka (paywalled) |
| `002-586` | `prop:c4-lc-graph` | 50.25 | `RES_HUMAN_1/chapters/50_gaussring.tex:1977-1999` | `idea` -> `internal_only` | NO HUMAN EQUIVALENT (internal graph-variable approximation with Frobenius-trace precision >= 1 - Delta in 50_gaussring.tex:1977-1999). Nearest OA conceptual backdrop read: Kawanoue (math/0607009v3) Ch. 1-2. Paywalled backdrop: Kunz 1986 |
| `002-598` | `lem:c4-lc-hyperplane` | 50.18 | `RES_HUMAN_1/chapters/50_gaussring.tex:1151-1162` | `idea` -> `internal_only` | NO HUMAN EQUIVALENT (internal smooth-parameter hyperplane restriction lemma for monic systems in 50_gaussring.tex:1151-1162). Nearest OA conceptual backdrop read: ATW (1906.07106v3) §4-5 (char 0 maximal contact). Paywalled backdrop: Hironaka 1964 |

## 6. Paywalled / Unreachable Sources (`BLOCKED_PAYWALL`: 16 rows)

All publisher DOIs below were independently verified via OpenAlex (`api.openalex.org/works`). None of these texts is locally on disk or legally open-access without hitting a publisher paywall, HTTP 403, HTTP 406/404, or bot challenge.

| `sq_id` | Track | Label / Topic | Printed | Publisher URL(s) | Blocker |
|---|---|---|---|---|---|
| `002-554` | `W6_LARGE_CHAR` | `BIB:CP1` | Ch. 50 (exposition ref) | https://doi.org/10.1016/j.jalgebra.2008.03.032 | BLOCKED_PAYWALL: Elsevier J. Algebra 320 (2008) 1051-1082 (no OA PDF on arXiv; HAL returns HTML wall) |
| `002-555` | `W6_LARGE_CHAR` | `BIB:CP2` | Ch. 50 (exposition ref) | https://doi.org/10.1016/j.jalgebra.2008.11.030 | BLOCKED_PAYWALL: Elsevier J. Algebra 321 (2009) 1836-1976 (no OA PDF on arXiv; HAL returns HTML wall) |
| `002-560` | `W6_LARGE_CHAR` | `BIB:Hig` | Ch. 50 (50.59-50.60, 50.76) | https://doi.org/10.1112/plms/s3-2.1.326 | BLOCKED_PAYWALL: Oxford Academic Proc. LMS (3) 2 (1952) 326-336 |
| `002-562` | `W6_LARGE_CHAR` | `BIB:Lip` | Ch. 50 (exposition ref) | https://doi.org/10.2307/1971141 | BLOCKED_PAYWALL: JSTOR Ann. Math. 107 (1978) 151-207 |
| `002-622` | `W7_FOLIATIONS` | `BIB-05 [CC]` | Ch. 23 (exposition ref) | https://doi.org/10.1007/BF02392757 | BLOCKED_PAYWALL: Springer/Project Euclid Acta Math. 169 (1992) 1-103 |
| `002-627` | `W7_FOLIATIONS` | `BIB-10 [Hir]` | Ch. 23 (exposition ref) | https://doi.org/10.2307/1970486 ; https://doi.org/10.2307/1970547 | BLOCKED_PAYWALL: JSTOR Ann. Math. 79 (1964) 109-203, 205-326 |
| `002-631` | `W7_FOLIATIONS` | `BIB-14 [MP]` | Ch. 23 (exposition ref) | https://doi.org/10.4310/jdg/1376053448 | BLOCKED_PAYWALL: Project Euclid JDG 95 (2013) 279-319 |
| `002-633` | `W7_FOLIATIONS` | `BIB-17 [Ree]` | Ch. 23 (23.31-23.33) | https://doi.org/10.1007/978-1-4612-3660-3_22 | BLOCKED_PAYWALL: Springer MSRI 15 (1989) pp. 407-416 |
| `002-635` | `W7_FOLIATIONS` | `BIB-20 [Sei]` | Ch. 23 (exposition ref) | https://doi.org/10.2307/2373435 | BLOCKED_PAYWALL: JSTOR Amer. J. Math. 90 (1968) 248-269 |
| `002-638` | `W7_FOLIATIONS` | `BIB-23 [Zar]` | Ch. 23 (23.27-23.28, 23.64) | https://doi.org/10.1090/s0002-9904-1944-08206-2 | BLOCKED_PAYWALL: AMS Bull. AMS 50 (1944) 683-691 (HTTP 403) |
| `002-639` | `W7_FOLIATIONS` | `BIB-24 [Zar2]` | Ch. 23 (23.40-23.49) | https://doi.org/10.2307/1969189 | BLOCKED_PAYWALL: JSTOR Ann. Math. 45 (1944) 472-542 |
| `002-640` | `W7_FOLIATIONS` | `Theorem A & Theorem B [foliationReductionAnyRank]` | Ch. 23 (23.46, 23.68-23.71) | https://doi.org/10.4310/jdg/1376053448 | BLOCKED_PAYWALL: Project Euclid JDG 95 (2013) 279-319 |
| `002-645` | `W7_FOLIATIONS` | `Lemma 4.1 & Lemma 4.2 [Survival of a unit trace]` | Ch. 23 (23.19-23.24) | https://doi.org/10.1017/CBO9780511750922 ; https://doi.org/10.1017/9781009127684 | BLOCKED_PAYWALL: CUP Kedlaya p-adic Differential Equations (2010/2022) |
| `002-655` | `W7_FOLIATIONS` | `FOL-01` | 23.50-23.51 | https://doi.org/10.15083/00039637 | BLOCKED_PAYWALL: UTokyo Repository J. Fac. Sci. Univ. Tokyo 27 (1980) 265-291 (HTTP 406/404) |
| `002-662` | `W7_FOLIATIONS` | `FOL-05` | 23.19-23.24 | https://doi.org/10.1017/CBO9780511750922 ; https://doi.org/10.1007/BF02392519 ; https://doi.org/10.1007/BF02386195 | BLOCKED_PAYWALL: Kedlaya(10.1017/CBO9780511750922), Turrittin1955(10.1007/BF02392519), Levelt1975(10.1007/BF02386195) |
| `002-663` | `W7_FOLIATIONS` | `FOL-05` | 23.19-23.24 | https://doi.org/10.1090/s0002-9947-1963-0154906-3 | BLOCKED_PAYWALL: AMS Trans. AMS 108 (1963) 195-222 (HTTP 403) |

## 7. Partially Verified Rows (`PARTIAL_OA_ONLY`: 37 rows — 22 in W6, 15 in W7)

In all 37 `PARTIAL_OA_ONLY` rows, every OA/local source (Stacks tags, arXiv/Numdam/author PDFs, Swanson–Huneke 2006, Quek–Rydh 2022, Nizioł 2006, BGR 1984, and Belotto–Spicer v1 `arXiv-2612.13506v1.tar.gz`) was read and verified verbatim with SHA-256 recorded, while one or more co-listed books/papers on the same queue row remain paywalled (or unreachable). Exact paywalled co-listed sources across these 37 rows:

- **Books & monographs:** Matsumura *Commutative Ring Theory* (`10.1017/CBO9781139171762`), Kunz *Kähler Differentials* (Vieweg 1986), Nagata *Local Rings* (1962), Serre *Local Algebra* (`10.1007/978-3-662-04203-8`), Cox–Little–Schenck *Toric Varieties* (`10.1090/gsm/124`), Schoutens *The Use of Ultraproducts in Commutative Algebra* (`10.1007/978-3-642-13368-8`), Raynaud *Anneaux locaux henséliens* (`10.1007/BFb0069571`), Kedlaya *p-adic Differential Equations* (`10.1017/CBO9780511750922`), Cano *Desingularization Strategies for Three-Dimensional Vector Fields* (`10.1007/BFb0077952`), Brunella *Birational Geometry of Foliations* (`10.1007/978-3-319-14310-1`), Loray *Pseudo-groupe d'une singularité de feuilletage holomorphe* (`10.21711/217504322021/em362`), Abhyankar *Resolution of Singularities of Embedded Algebraic Surfaces* (`10.1007/978-3-662-03580-1`).
- **Journal articles & book chapters:** Zariski 1944 (*Bull. AMS* 50, `10.1090/s0002-9904-1944-08206-2`, AMS 403), Cohen 1946 (*Trans. AMS* 59, `10.1090/s0002-9947-1946-0016094-3`, AMS 403), Higman 1952 (*Proc. LMS* 2, `10.1112/plms/s3-2.1.326`), Rees 1961 (*Math. Proc. Cambridge Philos. Soc.* 57), Hironaka 1964 (*Ann. Math.* 79, `10.2307/1970486`), Lipman 1978 (*Ann. Math.* 107, `10.2307/1971141`), Saito 1980 (*J. Fac. Sci. Univ. Tokyo* 27, `10.15083/00039637`), Rees 1989 (MSRI 15, `10.1007/978-1-4612-3660-3_22`), Kato 1994 (*AJM* 116, `10.2307/2374941`), Moh 1996 (Birkhäuser, `10.1007/978-3-0348-9020-5_4`), Cossart–Piltant 2008/2009 (*J. Algebra* 320/321, `10.1016/j.jalgebra.2008.03.032` & `2008.11.030`), McQuillan–Panazzolo 2013 (*JDG* 95, `10.4310/jdg/1376053448`), Piltant 2013 (*RACSAM* 107, `10.1007/s13398-012-0090-6`, HAL HTML wall).
- **Exact per-row breakdown of verified OA hashes and paywalled blockers:** See `SQ_W6_W7_COMPARISON.tsv` columns `primary_source_and_exact_locator`, `primary_url`, and `source_sha256_or_blocker`.

## 8. Cached Primary Sources & SHA-256 Manifest

Full manifest of all 253 hashed files (including 58 statement-level Stacks tag HTML snapshots, local books, and freshly fetched arXiv/Numdam/author PDFs): `oa_cache/W6_W7/MANIFEST_ALL_SHA256.tsv`.

| Cached Primary File | Location | Bytes | SHA-256 |
|---|---|---:|---|
| `ABQTW_2503.13341.pdf` | `oa_cache/W6_W7` | 477,672 | `8ce67b968f53ac8463d9defb9bc910601b6d2253af36337b43e7ee1f4a25863d` |
| `ABTW_2503.00926.pdf` | `oa_cache/W6_W7` | 926,389 | `7e13ba104a74cc1c2cee42bf0143bd0a1eb61a16189b6f437d23643cb17e4a9b` |
| `ACSS_2111.00423.pdf` | `oa_cache/W6_W7` | 409,378 | `e5e8cf6494a3dc11f5a3eb544b49fc73ec99896ef76fe8db3db209d0c9fe37d4` |
| `Ambro_1310.3951v2.pdf` | `oa_cache/W6_W7` | 363,271 | `16edfc81dc9d9248c8f076b236b6d4918a88618b88de911248e33bf0b1190e72` |
| `AQ24_2112.06361.pdf` | `oa_cache/W6_W7` | 955,622 | `c1d8503aa9999e68cd24ba344b14a37b469152313406c676af1d1bf364f226d0` |
| `AT17_1407.2629v4.pdf` | `oa_cache/W6_W7` | 661,004 | `d471338ce4c0f785e24fd8b7c63509eaeda45d2a95ba27e9ba134f4063fb3bc0` |
| `ATW20_1709.03185v1.pdf` | `oa_cache/W6_W7` | 662,697 | `31e295d8d57d2a86a2e17bbfbb97647a3acb0c8a1bad2b4e5944f627a6e2d677` |
| `ATW_1906.07106v3.pdf` | `oa_cache/W6_W7` | 316,203 | `8707c3d6f77a68bd7aacce8ce878ae8e58c4274189c1b84cd1934a770196ea6c` |
| `BBGM_1504.07280.pdf` | `oa_cache/W6_W7` | 532,727 | `3aff95a64f48ea77b599b919e673f6cf34caa6ee16a8fa95c88a16986762c49e` |
| `Bejarano2017_REU.pdf` | `oa_cache/W6_W7` | 163,829 | `a53f8230ad325d3d15b7bf4b445bcb8765a17f4b35a0cdf8cee4389cc3d7a3ea` |
| `Belotto12_1211.2308.pdf` | `oa_cache/W6_W7` | 302,851 | `105adf8fff89f8103b8c2368dbfad2b959bf1778bdbed3d0e60aa8566b39ba1d` |
| `Belotto14_1411.5009.pdf` | `oa_cache/W6_W7` | 314,392 | `4d9f61c7c79e2f844820cc27f39667bc40d0377053d68ac13535fb47b838be69` |
| `Belotto14_Darboux_1411.5333.pdf` | `oa_cache/W6_W7` | 382,079 | `494c4fd0d15d3f9c847625c94e668d7083003d56b7bffc7267f839a0036d96ed` |
| `BelottoPanazzolo_1711.09948.pdf` | `oa_cache/W6_W7` | 460,258 | `d71ccee8265f956a19064f99640ada273fabe6772480a4346a5d6815e1595f8a` |
| `BM97_alggeom9508005.pdf` | `oa_cache/W6_W7` | 316,665 | `df21a46219e040ff5489a640a761aedc3be2b88a0bce1720d843cd3665fc82bd` |
| `BoucksomEriksson_1805.01016v3.pdf` | `oa_cache/W6_W7` | 1,034,400 | `51d02f75a65aa463f8e22393933f5ebef9036e322d720fc632f87759c2b71cb2` |
| `BV15_1103.3462.pdf` | `oa_cache/W6_W7` | 424,482 | `163b5bbe116c9902858ca825357acf36949551b7f65d23d04561e25aca14fa62` |
| `Cano2004_AnnMath.pdf` | `oa_cache/W6_W7` | 2,150,927 | `7db59f930afeea1472a3255fe93dd4d6a38a26c91f403228327c4691b929cd1f` |
| `CerveauMattei1982_Ast97.pdf` | `oa_cache/W6_W7` | 13,034,603 | `7bcf21bcc112c4827694fdf81d54ff7e1d9136e01ca213499e1f4c05e8c15bbb` |
| `CFD_1808.09067.pdf` | `oa_cache/W6_W7` | 665,776 | `cf6d6f3d73131e0acb0823e0d794b112a01194f73bf3eb5216c97ac5b0f081e7` |
| `CP14_1203.2484v2.pdf` | `oa_cache/W6_W7` | 120,765 | `458f6f3dbbf2a8f3af756a24845023834ccc8baa1b639d94b22dadff1bbde885` |
| `CP3_1412.0868.pdf` | `oa_cache/W6_W7` | 2,445,503 | `4ef87334b650bb451b0e9801496dd7c95b361233ca3615b1c45e2bef50a3f9ec` |
| `CRS_1009.1348.pdf` | `oa_cache/W6_W7` | 485,127 | `1e789c61881aa1eadc32e56bdffbb7a5f9db3b052a5154547f80778da46e62ac` |
| `CS14_1411.2522.pdf` | `oa_cache/W6_W7` | 477,969 | `64e309a49b4ef1bd897476dbe7ece3adbf9dbbc4a44efafa9b5d06d3da13c127` |
| `CS26_2604.09027.pdf` | `oa_cache/W6_W7` | 514,846 | `475c4d32aa61af50ac70cb26b85f2c9370764f247879386421c6c96924143fb6` |
| `CS_1808.02711.pdf` | `oa_cache/W6_W7` | 828,855 | `8ab3b4a14b3f417f1d4cdbb866f10e829db44b0a9b105e95695953cb494aa9d1` |
| `Cutkosky_math0606530.pdf` | `oa_cache/W6_W7` | 674,745 | `5f8628d855b0cd1d51757f72721384c1c2c78757c5defe60e5eead86575b3fba` |
| `deJong1996_IHES83.pdf` | `oa_cache/W6_W7` | 5,538,966 | `9e4e7dab2525e9a0fb0820752434c5a168914873b6118f5a967fcccae257ffb7` |
| `Dickson1913_AJM.pdf` | `oa_cache/W6_W7` | 1,108,020 | `208e6e305a3265da967ca9e204ed1d1da826b1a126c95d131aea61a06a5c6ca8` |
| `Druel2021_1809.06905.pdf` | `oa_cache/W6_W7` | 943,018 | `ba59a4515ba85d621236bf04f956f98bc674333334162947c0789dab344649f4` |
| `Fantini_1412.4676v2.pdf` | `oa_cache/W6_W7` | 627,916 | `621d6f607e3a6240e867b57d310e620dcc9d97afa3d8c6a396df8a20ddd094b1` |
| `FD_1611.08730.pdf` | `oa_cache/W6_W7` | 872,402 | `1988966db3ebe526c3b9ddb7a8a604216c7261f5d933b90fdd8fde041df3241f` |
| `GKKP11_1003.2913.pdf` | `oa_cache/W6_W7` | 2,239,107 | `30e32aa61b98c0e569fe7bd0c6d285b775b48de07a891433686b766c35f9592e` |
| `GKKP_0808.3647.pdf` | `oa_cache/W6_W7` | 354,554 | `9592df1e3f015797a9e1165a5daf8e3c76bd7aed95d79b4bdd697961f4948151` |
| `Hauser2010_ProblemPosChar.pdf` | `oa_cache/W6_W7` | 260,730 | `9b3e75dc2ac6a88b0d0fb643b6a4e48714919ce51fec54ba22503fa8f3a86baa` |
| `HueblSwanson_hueblvals.pdf` | `oa_cache/W6_W7` | 282,676 | `6be201afc88936b3e7b0ea16c45fe3220abfece60fab041b41de7e0e428a8f22` |
| `ILO_ExpX_IllusieTemkin.pdf` | `oa_cache/W6_W7` | 5,049,027 | `d83e8f2c0b3149ec3e92596ef6d0c2760ef9321943b41116f01cc5662edfb41a` |
| `ILO_Full_1207.3648.pdf` | `oa_cache/W6_W7` | 4,225,975 | `18a6193d6b71ff5ac91eae4443e1c8a54ab8f27f2173fda200d4bec547e3644a` |
| `Izumi1985_EMS.pdf` | `oa_cache/W6_W7` | 1,588,437 | `15605b433a74630aa53bd30024bca095bafce43fc12922ecaedbca8ada99e929` |
| `Kawanoue07_math0607009.pdf` | `oa_cache/W6_W7` | 718,448 | `531945e803689cc0de18a9de9597aa68a3a60ab24562aea526b43f1b219c4917` |
| `KM10_math0612008.pdf` | `oa_cache/W6_W7` | 508,444 | `af28df8a9c740b2c34b82c00d3f587f5bba782df744bd3842a2795ca629270d5` |
| `KM12_1205.4556.pdf` | `oa_cache/W6_W7` | 565,051 | `ec147581f43d31d9aa5cb9dd6b85831195e7ee1032d9e3a2af4dd250b69b4319` |
| `KnafKuhlmann05_math0304159.pdf` | `oa_cache/W6_W7` | 236,617 | `0fe1b8680513ab583be572bea69e0fe855e5b4c03a417ed1d627db0846ebc49c` |
| `KnafKuhlmann09_math0702856.pdf` | `oa_cache/W6_W7` | 272,968 | `ac50151de81d1e30ea746ada1500636c2457b1ad5e3887c5ab814f9ca9a64a03` |
| `Kollar_math0508332.pdf` | `oa_cache/W6_W7` | 742,087 | `b4d7f612cab880d7b7ad5e805ec386f99a3d604944648d6bd11c2a850e97b537` |
| `Maclagan_math9909168.pdf` | `oa_cache/W6_W7` | 121,314 | `7822f6039d20954684559cf3f38a94d8a7d6f1493842ae2e72b2efcafae2ff15` |
| `Martinet1981_Bourbaki564.pdf` | `oa_cache/W6_W7` | 1,286,979 | `27b4d5eb8b474aeb8862384a26efedc2e838b64d9492895a9610ff46bfb17cc2` |
| `MatteiMoussu1980_ASENS.pdf` | `oa_cache/W6_W7` | 4,843,453 | `739d4f573609000b6e5ba0934f13388fb805fd6eeae5900d79641971631be456` |
| `McQuillan2008_PAMQ.pdf` | `oa_cache/W6_W7` | 709,657 | `2e6aa06a2c6af31e8e7076c1dc789a072e23d1c7d727635f408b16cbda9c3c50` |
| `McQuillanMarzo_1906.06745.pdf` | `oa_cache/W6_W7` | 601,801 | `a5d9064e417b6f265866b290130518bdaf06b586cf26a763552b09c467869d3b` |
| `McQuillanMarzo_1906.06745v1.pdf` | `oa_cache/W6_W7` | 601,801 | `a5d9064e417b6f265866b290130518bdaf06b586cf26a763552b09c467869d3b` |
| `Panazzolo_math0506209.pdf` | `oa_cache/W6_W7` | 1,009,602 | `48e981efb96ba9aa720922b4b2f3a14e3a972b6f18e64b9cd09fdf3c3206edf3` |
| `Piltant2003_AIF53.pdf` | `oa_cache/W6_W7` | 1,710,687 | `c48843969d41b7eaf2c83608319aed651cdda1802b18e790619a5087afb429d9` |
| `Quek22_2005.05939.pdf` | `oa_cache/W6_W7` | 681,538 | `4912ede4dca8d4701123d5665524f1d012a0932011bff94cda11d15dc37ba3a9` |
| `RebeloReis_1712.10286.pdf` | `oa_cache/W6_W7` | 599,901 | `65f3b26a2dc8fa2d9d7355153876ded0a2b84346f40fc8d3329a8b9cbfc14eff` |
| `Rond_1506.04717.pdf` | `oa_cache/W6_W7` | 1,053,575 | `85e03ed4f34cd93e0f8d62d8d974d5fac66eb49b309ae140b1a412397cdc7058` |
| `RondSpivakovsky_1404.4885.pdf` | `oa_cache/W6_W7` | 268,238 | `2f3925a0d6c09d730662c10c63f1c4b8e2397b10b7cee354499830e586818b13` |
| `Stolovitch2000_IHES91.pdf` | `oa_cache/W6_W7` | 8,052,367 | `0bd3b0b581c9fe1fd64ee2b3ae0f7635cc7fafdbd65dd8f1d38708b3b1295426` |
| `Temkin0804_0804.1554.pdf` | `oa_cache/W6_W7` | 721,758 | `507d1b37351d176a8a016ab8a9fd05ac315ed85533a80ff1fb5dc7caf32c4f8b` |
| `Temkin1503_1503.05729v2.pdf` | `oa_cache/W6_W7` | 239,777 | `f8a5fdd932b530345ada35a816e700a8ae59eee5587ac3dbaeac64b5929be990` |
| `Temkin17_1508.06255v2.pdf` | `oa_cache/W6_W7` | 354,946 | `24f67ac306b7af4bf058c086a76f29bbd8854639354bcb241275d8e2dd43a435` |
| `Temkin_0904.1592v2.pdf` | `oa_cache/W6_W7` | 394,994 | `0c5e2f27ff35a48d605ab1573b9acb027b4fd550574855417e643d24336b5cc3` |
| `Temkin_0912.2570v3.pdf` | `oa_cache/W6_W7` | 466,474 | `3107b0f63323231ff45eba612c8d8bdd02770837193ce30adc16a9afdd8921ce` |
| `VanDerPut73_BSMF101.pdf` | `oa_cache/W6_W7` | 3,532,242 | `62e14ac59ec1cbcd536fcb848cfddcae962a8ef464050830f082891c57a3c866` |
| `Villamayor08_math0606795.pdf` | `oa_cache/W6_W7` | 296,498 | `588cbfaa42452c73c2e5353c81e45886a8a1d07b9be1b430aec04c7a944bf700` |
| `Villamayor1989_ASENS.pdf` | `oa_cache/W6_W7` | 2,899,583 | `3d0b98a51d764a62cc422a75c449c2074529008098868805c214b529051991d1` |
| `Wlodarczyk_math0401401.pdf` | `oa_cache/W6_W7` | 438,468 | `40ae1c6d294838c7dc820ea6e377b117f29700cab98b8998b3dec053c8f7d8fc` |
| `BGR1984_NonArchimedeanAnalysis.pdf` | `shared_local` | 14,153,572 | `459d2bbd9947c11a890495666bf505d78a91286f0dc0cb43397f7f0e9406ade4` |
| `BS_v1_tar` | `shared_local` | 52,867 | `a43b16b63ee8fdef03642f0273cbf274ec28b1860554c04ff49096a66622b81e` |
| `Niziol2006_ToricLogBlowups.pdf` | `shared_local` | 410,615 | `b22e9be85861759ab55efad8d43e6da40e063ee220ca46b385e0e6908d49e986` |
| `QuekRydh2022_WeightedBlowups.pdf` | `shared_local` | 613,867 | `846b9bd09fb65021d8462d90b30d983b56c7a438726c4627931c3e5394568875` |
| `SwansonHuneke2006.pdf` | `shared_local` | 3,521,018 | `a12705f066aee67648768bc37b58a37c661907dc3918a71974c1441bc551a18b` |
