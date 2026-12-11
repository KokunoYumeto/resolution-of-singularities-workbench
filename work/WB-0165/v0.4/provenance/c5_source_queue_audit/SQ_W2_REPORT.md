# Primary-Source Provenance Verification Report: Track `W2_BOOKS1_2` (Books I–II: Local Uniformization & F-Finite)

Companion structured table: `SQ_W2_COMPARISON.tsv` (98 open rows, 12 columns).
Cached open-access sources and manifest: `oa_cache/W2/` (`W2_MANIFEST.json`, 73 downloaded OA files + 10 logged failed/blocked fetch attempts), alongside 6 shared OA PDFs in `oa_cache/` and 2 local monographs on disk (`Valued fields.pdf` and `KKMS_Toroidal_Embeddings_I_full.pdf`).

---

## 1. Scope and Status Summary

Filtered `SOURCE_QUEUE.tsv` to rows with `track == 'W2_BOOKS1_2'` and `comparison` starting with `'Open.'`: **98 open rows** total (`002-017`–`002-114`; all 98 rows in `W2_BOOKS1_2` were open). They split into **52 tome/exposition rows** (`002-017`–`002-068`) and **46 bibliography rows** (`002-069`–`002-114`, corresponding to `bib:*` citations in `res-local-uniformization.tex`, `res-F-finite.tex`, `res-F-finite-2026-12-07.tex`, and `overview.tex`).

| Subset | Open Rows | `VERIFIED_MATCH` | `VERIFIED_QUALIFIED` | `PARTIAL_OA_ONLY` | `BLOCKED_PAYWALL` | `NO_HUMAN_EQUIV_INTERNAL` |
|---|---:|---:|---:|---:|---:|---:|
| Tome & Exposition (`002-017`–`002-068`) | 52 | 0 | 15 | 35 | 0 | 2 |
| Bibliography (`002-069`–`002-114`) | 46 | 9 | 12 | 0 | 25 | 0 |
| **Total (`W2_BOOKS1_2`)** | **98** | **9** | **27** | **35** | **25** | **2** |

### Overlap with Existing `PROVENANCE.tsv`

- **88 rows** are completely **NEW** relative to `RES_HUMAN_1/PROVENANCE.tsv`.
- **10 rows** (spanning 7 theorem/proposition labels) have **partial overlap** with existing `PROVENANCE.tsv` rows:
  - `thm:c3-pff` (`002-036`, `002-038`, `002-041`, `002-045`): 4 prior rows cover `Hasse37`/`Schmidt37`/`Mat82`/`HK14`; all Banach/Berkovich/Tate, `Stacks 00FN`/`09I3`, `VanDerPut73`, `Kuh10`, `Milne22`, `Oes84`, `Poineau13`, `Scholze26v3`, `KL15`, `Poonen93`, `Sambale26`, `ConradGp` verifications are NEW.
  - `cor:c3-pf` (`002-044`): same 4 prior rows; `VanDerPut73`, `Kuh10`, `Milne22`, `Oes84`, and `CGP15` blocker are NEW.
  - `prop:c3-pbase-constant` (`002-042`): 4 prior rows cover `VanDerPut73` at `role=uses`; audited here at `role=idea`/refutation-and-repair of `Prop. (7.3)(1),(2)`.
  - `prop:c3-ked-coefficients` (`002-043`): 2 prior rows cover `Ked17` and `Kuhl18`; direct verification of `Ked01` Thm. 1 vs. retracted Thm. 8 and `Rayner68` Thm. 3 (CUP OA) are NEW.
  - `thm:c3-ordinary-axes` (`002-046`), `thm:c3-translation-of-stabilization` (`002-047`), `cor:c3-all-ground-stabilization` (`002-048`): 4–5 prior rows cover `KK05`/`Tem13`/`Cut22`/`Cut15`/`AT17`; `Chr79` paywall check for $F^\#_k \supsetneq F^h$ is NEW.

### Primary Sources Directly Read and Hashed

Every `VERIFIED_MATCH`, `VERIFIED_QUALIFIED`, and `PARTIAL_OA_ONLY` row was checked by direct first-hand reading of BOTH the relevant `.tex` statement/proof (via `PRINT_BINDINGS.tsv` and `anonymous-resolution-expositions-latex/tex/*.tex`) AND the primary source text:

1. **Local monographs (2 files):**
   - Engler & Prestel (2005), *Valued Fields*, `Valued fields.pdf` (SHA-256 `886a4afcf34c5a4d1b003831984212f85fc215527346b33e23e6ebc67eb3580c`; printed p. $n$ = PDF p. $n+14$).
   - Kempf, Knudsen, Mumford & Saint-Donat (1973), *Toroidal Embeddings I*, `KKMS_Toroidal_Embeddings_I_full.pdf` (SHA-256 `63f91be9e517ac62fd63a968a2b3ebe9f785f0741cf49f86bca9b6d253f63722`; printed p. $n$ = PDF p. $n+7$; Ch. I Thm. 11 p. 32 read visually from rendered PDF p. 39).
2. **Shared OA cache (6 PDFs in `oa_cache/`):** `Ax1970_BU.pdf`, `BenYaacov_ValuedTensorProduct.pdf`, `SwansonHuneke2006.pdf`, `BGR1984_NonArchimedeanAnalysis.pdf` (scanned PDF; 10 exact pages rendered and visually read, offset +8 in Chs. 2–3 and +6 in Chs. 5–6), `Bosch2014_FormalRigidGeometry.pdf`, `Poonen1993_MaxComplete.pdf`.
3. **Newly fetched OA files in `oa_cache/W2/` (73 files on disk, hashed in `W2_MANIFEST.json`):**
   - **45 PDFs**: 27 arXiv PDFs (`KK05`, `KK09`, `Tem13`, `Tem08`, `Tem16`, `Tem25`, `AT17`, `Cut22`, `Cut09`, `Cut99`, `CP19`, `HOST12`, `HMOS22`, `Caruso19`, `Kuh10`, `Kuh11`, `Kuhl18`, `Ked01`, `Ked17`, `KL15`, `BE21`, `Scholze26v3`, `HK14`, `ELM04`, `Elliott12`, `NS14`, `Tei14`) + 18 Numdam / CUP OA / Regensburg / author PDFs (`Poineau13`, `VanDerPut73`, `deJong96`, `Artin69`, `EGA4_1`, `EGA4_2`, `EGA4_4`, `Mat82`, `Pop86`, `Rayner68`, `Sambale26`, `Milne22`, `Marker18`, `Babahmed24`, `Conrad_InfSeries`, `Conrad_Hensel`, `Conrad_GpAction`, `Thu07_Regensburg.pdf`).
   - **17 GDZ original page scans (`.jpg`, visually read)**: `Hasse37` pp. 217–219, `Schmidt37` pp. 226, 229–230, `Kiehl69` pp. 90–92, `Oes84` pp. 13–14, 54–55, 58, 62, `Perron07` p. 1, `Ostrowski35` p. 269.
   - **11 Stacks Project HTML files**: 9 statement-level tags (`00DV`, `00FN`, `00IP`, `00MA`, `00NO`, `0325`, `05GG`, `05GH`, `09I3`) plus 2 audit-only section captures (`0BNH`, `00FM`) retained only as evidence of tag resolution and never emitted as locators.

---

## 2. Critical Discrepancies, Citation Bugs, and Corrections Caught

### 2.1 Direct Citation Errors in Books I–II Expositions

1. **`002-087` (`bib:EP05`) — Wrong theorem/corollary number at `res-local-uniformization.tex#L123`:**
   - The exposition cites `[EP05, Cor. 3.4.4]` for *"If $\operatorname{cork}(F) = 0$, then $|F^\times| \cong \mathbb{Z}^{\operatorname{rr}(F)}$ and $\kappa_F$ is finitely generated over $k$"*.
   - Direct reading of `Valued fields.pdf` confirms that this equality characterization is the second sentence of **Theorem 3.4.3** (printed p. 80, PDF p. 94), whereas **Corollary 3.4.4** (printed p. 81, PDF p. 95) is the rank inequality $\operatorname{tr.deg.}(\overline{L}/\overline{K}) + \operatorname{rk}(\Delta) \le \operatorname{tr.deg.}(L/K) + \operatorname{rk}(\Gamma)$. All other 8 `EP05` citations (`Thm. 3.1.1`, `Cor. 3.2.3`, `Thm. 3.4.3`, `§4.1`, `Thm. 4.1.3`, `§5.2`, `Thms. 5.2.2, 5.2.5`) match verbatim.

2. **`002-091` (`bib:Ked01`) & `002-043` (`prop:c3-ked-coefficients`) — Retracted Theorem 8 cited instead of Theorem 1 at 3 exposition sites:**
   - All three exposition citations (`res-local-uniformization.tex#L1369`, `res-F-finite.tex#L1958`, `res-F-finite.tex#L2867`) cite `[Ked01, Thm. 8]` for the theorem that supports of series algebraic over $k(x)$ or $k((t))$ lie in $\frac{1}{M}\mathbb{Z}[\frac{1}{p}]$.
   - Direct reading of `Ked01_math9810142.pdf` confirms that the algebraically-closed-field / $\frac{1}{M}\mathbb{Z}[\frac{1}{p}]$-support statement is **Theorem 1** (arXiv p. 2, published *Proc. AMS* 129 p. 3462; proved independently in `Rayner68` *Glasgow Math. J.* 9 Thm. 3 & Cor., pp. 149–150, verified via CUP OA), whereas **Theorem 8** (arXiv p. 6, twist-recurrent characterization of $\overline{K((t))}$) was **retracted by Kedlaya himself** via counterexample in `Ked17` (`arXiv:1508.01836v3`, Abstract p. 1).

### 2.2 Primary-Source Mathematical Errors Refuted / Repaired in the Tome

3. **`002-042` (`prop:c3-pbase-constant`, `08_families.tex#L612-L705`) — Refutation and repair of `van der Put (1973)` Prop. (7.3)(1),(2):**
   - Direct reading of `VanDerPut73_BSMF.pdf` confirms `Prop. (7.1)` (p. 106) and `Thm. (7.2)` (p. 107) match the tome's usage, and confirms that `Prop. (7.3)(1),(2)` (p. 107) explicitly claims same-constant equivalence ($A$ is $\alpha$-$p$-free / $\alpha$-$p$-base $\iff$ $\{a^{-1}da\}$ is $\alpha$-orthonormal / $\alpha$-orthonormal base).
   - `prop:c3-pbase-constant` proves the sharp reverse constant on $n$ elements is $\alpha^{n(p-1)}$, constructs the explicit Gauss-norm counterexample $x_i = 1 + u_i$ ($|u_i| = r < 1$) refuting the same-constant converse already for $n = 1, p > 2$ or $n = 2, p = 2$, and rules out any $\beta > 0$ for infinite families.

4. **`002-043` (`prop:c3-ked-coefficients`, `08_families.tex#L405-L457`) — Repair of `Kedlaya (2017)` Lem. 10.2 / Cor. 10.3:**
   - Direct reading of `Ked17_1508.01836.pdf` (pp. 15–16) and `Kuhl18_1812.01836.pdf` (Lem. 2.1 pp. 2–3, Ex. 2.2 p. 4 after Delon) confirms `Ked17` Lem. 10.2 / Cor. 10.3 omit the hypothesis $[F:F^p] \le p$ and fail for $[K:K^p] = p^2$.
   - `prop:c3-ked-coefficients` proves the valid $[F:F^p] \le p$ version (rescuing `Ked17` Thm. 10.4 for $F = k(t)$).

### 2.3 Stacks Project Tag Resolutions & `MESSAGE004_RULES.tsv` Compliance

5. **Section tag `0BNH` resolved (`002-021`, `002-022`, `002-023`):**
   - `prop:ff-completion-image-topology` (`prior_041.tex#L714`) and `SOURCE_QUEUE.tsv` cite `Stacks Tag 0BNH` for Lemma 10.97.1. Direct fetch confirmed `0BNH` is **Section 10.97** (*Completion for Noetherian rings*); resolved throughout to statement-level **`Tag 00MA` (`Lemma 10.97.1`)**.
   - Also resolved unnamed Stacks lemma references to exact statement-level tags:
     - `Lemma 10.31.1` (Hilbert basis theorem) $\to$ **`Tag 00FN`** (`002-037`, `002-038`, `002-051`);
     - `Lemma 9.21.6` (Artin's Galois fixed-field lemma) $\to$ **`Tag 09I3`** (`002-039`, `002-040`, `002-041`, `002-050`, `002-066`, `002-067`).
   - All remaining cited statement-level tags directly fetched and verified: `00DV` (`Lem. 10.20.1`), `00IP` (`Lem. 10.51.4`), `00NO` (`Lem. 10.106.1`), `0325` (`Lem. 10.160.2`), `05GG` (`Lem. 10.96.3`), `05GH` (`Lem. 10.97.5`).

6. **`MESSAGE004_RULES.tsv` enforcement:**
   - **Rule `004-01` (`Thu07`, rows `002-049`, `002-111`):** Verified publisher DOI `10.1007/s00229-007-0094-2` and directly read Regensburg OA Preprint Nr. 10/2006 (`https://epub.uni-regensburg.de/561/1/10-2006.pdf`, §§1.2–1.3, 2–3 pp. 7–40). Quarantined arXiv ID never emitted.
   - **Rule `004-03` (`Kun76`, row `002-097`):** Verified via Crossref to exact DOI `10.2307/2374038` (*Amer. J. Math.* 98 (1976), 999–1013). Quarantined DOI never emitted.
   - Zero quarantined identifiers from `004-01`–`004-14` appear anywhere in `SQ_W2_COMPARISON.tsv` or `SQ_W2_REPORT.md`.

### 2.4 Scope, Locator, Edition, and Granularity Nuances

7. **`002-092` (`bib:KK05`, `res-F-finite.tex#L161`):** Exposition summarizes `KK05` broadly as *"Local uniformization holds for Abhyankar valuations (Knaf–Kuhlmann [KK05])"* in an F-finite/imperfect context without mentioning `KK05` Thm. 1.1's **separable residue extension** ($FP/K$ separable) hypothesis (the general inseparable-residue case is `Cut22` Thms. 1.1–1.3). In `res-local-uniformization.tex#L98,L434` (perfect ground $k$), separability is automatic.
8. **`002-105` (`bib:Poo93`, `res-F-finite.tex#L1320`):** Exposition cites `[Poo93, Cor. 4]` for the general implication *(maximally complete + divisible value group + algebraically closed residue field $\implies$ algebraically closed)*. In `Poonen1993_MaxComplete.pdf`, that general statement is **Prop. 6(2)** (p. 8), while **Cor. 4** (p. 10) specializes it to Mal'cev–Neumann (Hahn) fields. Since $\widehat{\Omega}$ is a Hahn field, Cor. 4 applies validly, with `Prop. 6(2) + Cor. 4` as the exact locator.
9. **`002-074` (`bib:BGR84`, `res-local-uniformization.tex#L168`):** Exposition cites `[BGR84, 5.1.2, Prop. 1]` for *"reduction is multiplicative"*. On p. 193 (PDF p. 199), **Prop. 1** states the Gauss norm is a valuation on $T_n$, while **Prop. 2** states $\widetilde{T}_n = \widetilde{k}[X]$ (proved jointly).
10. **`002-084` (`bib:EGA4`, `res-F-finite.tex#L903,L1136,L1759,L1786,L1840`):** All 8 cited EGA IV statements (`0_IV` 19.6.1, 20.7.2, 21.2.1; `IV_2` 7.8.3; `IV_4` 17.4.1, 18.4.6, 18.6.6, 18.6.14) match exact hypotheses across IHÉS 20, 24, 32, except `res-F-finite.tex` writes `[EGA4, IV, 7.8.3]` omitting subscript `2` (strictly `IV_2` Scholie 7.8.3, IHÉS 24 pp. 214–216).
11. **`002-072` (`bib:Ax70`, `res-local-uniformization.tex#L1518`):** `Ax70` Prop. 2'(b) (p. 425) assumes a **henselian** rank-1 valued field of char $p$, whereas `LU#L1518` applies an *"Ax–Sen–Tate type statement"* to a subfield inside $P$ not assumed henselian at the outset (`verified_role = idea`).
12. **`002-080` (`bib:CP19`) & `002-112` (`bib:Tyc88`) — Exposition edition discrepancy:** Both appear in `res-F-finite-2026-12-07.tex` (`L166,L3335` and `L170,L3357`) and are absent from the Dec 6 `res-F-finite.tex`.
13. **Overbroad target-level fan-outs in `SOURCE_QUEUE.tsv`:**
    - `002-018` (`prop:c2-boundary-repair`): uses only Hasse–Schmidt twist (`Hasse37`/`Schmidt37`), not the rest of the shared `FF-14.5-CHART` source list (`Coh46`, `Mat86`, `KKMS73`, `CLS11`, `BGR84`, `EP05`, Stacks tags).
    - `002-024` (`lem:fubini`): matches `Conrad InfSeries` Thm. 2.9 (pp. 5–6, generalized from $p$-adic to arbitrary complete ultrametric field $\Omega$) alone; none of the other shared `FF-14.8-FACTORIZATION` sources apply.
    - `002-051` (`thm:c3-canonical-echelon`): uses only the Hilbert basis theorem (`Stacks Tag 00FN`, Lem. 10.31.1); the additive-polynomial/unipotent-group sources on the shared `05_weights.tex` list apply to `5.43` (`002-052`) and `5.93` (`002-053`).
14. **Exact `VERIFIED_MATCH` rows (9 bibliography entries):** `002-080` (`bib:CP19`), `002-081` (`bib:Cut99`), `002-082` (`bib:Cut09`), `002-083` (`bib:dJ96`), `002-095` (`bib:Kuh10` Thms. 1.1 & 2.14), `002-103` (`bib:NS14` Thms. 1.1–1.2), `002-107` (`bib:SH06` Prop. 5.2.1), `002-109` (`bib:Tem08` Thm. 1.1, corrected from wrong arXiv ID `0707.3953` to true `arXiv:math/0703678`), and `002-110` (`bib:Tem13` Thms. 1.3.2, 4.1.1, 5.5.2–5.5.3).

---

## 3. Internal-Only Orchestration Rows (`NO_HUMAN_EQUIV_INTERNAL`: 2 Rows)

- **`002-064` (`thm:c2-pff-main-thirteen`, `earlier_18_pff_main_descent.tex#L127-L237`):** Pure 13-input contradiction-descent assembly over internal predicates (`H_0`..`H_E`), choosing minimal $j \in [s, n]$ with $\mathrm{St}(j)$, ruling out $j = s$, passing to invariant/flat quotients, and contradicting minimality. Nearest human backdrop: `Hasse37`/`Schmidt37`/`Mat82`/`HK14` derivation integration + `Oes84`/`Milne22` wound unipotent groups.
- **`002-065` (`thm:c2-pff-main-prime-normalized`, `earlier_18_pff_main_descent.tex#L439-L458`):** Pure interface-transfer wrapper specializing `thm:c2-pff-main-thirteen` to `ULift(F_p)` and forwarding `Fam_p` to `PolynomialFamilyExists` with no new mathematical content.

---

## 4. Paywalled, HTTP 403, and Unlocated Primary Sources

### 4.1 All 25 `BLOCKED_PAYWALL` Bibliography Rows

| `sq_id` | Bib Key | Primary Reference | Publisher / Blocker | URL |
|---|---|---|---|---|
| `002-069` | `bib:Abh56` | Abhyankar, *Amer. J. Math.* 78 (1956), 321–348 | JSTOR paywall *(co-cited with verified `EP05` Thm. 3.4.3)* | https://doi.org/10.2307/2372519 |
| `002-070` | `bib:Abh56u` | Abhyankar, *Ann. of Math.* 63 (1956), 491–526 | JSTOR paywall | https://doi.org/10.2307/1970014 |
| `002-071` | `bib:Abh66` | Abhyankar, *Resolution of singularities of embedded algebraic surfaces*, 1966 / 1998 | Academic Press / Springer book paywall | https://doi.org/10.1007/978-3-662-03580-1 |
| `002-073` | `bib:Ber90` | Berkovich, *Spectral theory and analytic geometry over non-Archimedean fields*, AMS 1990 | AMS monograph paywall | https://doi.org/10.1090/surv/033 |
| `002-075` | `bib:CGP15` | Conrad–Gabber–Prasad, *Pseudo-reductive groups*, 2nd ed., CUP 2015, App. B | CUP monograph paywall | https://doi.org/10.1017/CBO9781316092439 |
| `002-076` | `bib:Chr79` | Christol, *Theoret. Comput. Sci.* 9 (1979), 141–145 | Elsevier paywall | https://doi.org/10.1016/0304-3975(79)90011-2 |
| `002-077` | `bib:CLS11` | Cox–Little–Schenck, *Toric varieties*, GSM 124, AMS 2011, Thm. 11.1.9 | AMS book paywall *(co-cited with verified `KKMS73` Ch. I Thm. 11)* | https://doi.org/10.1090/gsm/124 |
| `002-078` | `bib:Coh46` | Cohen, *Trans. Amer. Math. Soc.* 59 (1946), 54–106 | AMS HTTP 403 | https://doi.org/10.1090/S0002-9947-1946-0016094-3 |
| `002-079` | `bib:CP08` | Cossart–Piltant, *J. Algebra* 320 (2008) & 321 (2009) | Elsevier paywall; HAL HTML block | https://doi.org/10.1016/j.jalgebra.2008.03.032 ; https://hal.science/hal-00139124 |
| `002-085` | `bib:Eis95` | Eisenbud, *Commutative algebra*, GTM 150, Springer 1995, Cor. 13.13 & §20.2 | Springer book paywall | https://doi.org/10.1007/978-1-4612-5350-1 |
| `002-086` | `bib:End72` | Endler, *Valuation theory*, Springer 1972 | Springer book paywall *(co-cited with verified `Kuh10` Thm. 2.14)* | https://doi.org/10.1007/978-3-642-65505-0 |
| `002-088` | `bib:Hir64` | Hironaka, *Ann. of Math.* 79 (1964), 109–326 | JSTOR paywall | https://doi.org/10.2307/1970486 |
| `002-089` | `bib:Kap42` | Kaplansky, *Duke Math. J.* 9 (1942), 303–321, Thm. 5 | Duke Math. J. paywall | https://doi.org/10.1215/S0012-7094-42-00922-0 |
| `002-090` | `bib:Kat94` | Kato, *Amer. J. Math.* 116 (1994), 1073–1099, Thm. 4.1 & §§9–11 | JSTOR paywall | https://doi.org/10.2307/2374941 |
| `002-096` | `bib:Kun69` | Kunz, *Amer. J. Math.* 91 (1969), 772–784 | JSTOR paywall | https://doi.org/10.2307/2373351 |
| `002-097` | `bib:Kun76` | Kunz, *Amer. J. Math.* 98 (1976), 999–1013 *(Rule `004-03` DOI verified)* | JSTOR paywall | https://doi.org/10.2307/2374038 |
| `002-098` | `bib:Lip78` | Lipman, *Ann. of Math.* 107 (1978), 151–207 | JSTOR paywall | https://doi.org/10.2307/1971141 |
| `002-099` | `bib:Mac36` | MacLane, *Trans. Amer. Math. Soc.* 40 (1936), 363–395 | AMS HTTP 403 | https://doi.org/10.1090/S0002-9947-1936-1501879-8 |
| `002-100` | `bib:Mat86` | Matsumura, *Commutative ring theory*, CUP 1986, §§25, 26, 28, 30 | CUP book paywall | https://doi.org/10.1017/CBO9781139171762 |
| `002-101` | `bib:Nag62` | Nagata, *Local rings*, Interscience/Wiley 1962, §43 | Wiley book paywall *(co-cited with verified `EGA4` `IV_4` 18.6.6, 18.6.14)* | https://mathscinet.ams.org/mathscinet-getitem?mr=0155856 |
| `002-102` | `bib:Neu54` | Neumann, *J. London Math. Soc.* 29 (1954), 236–248, Lem. 4.1 | Wiley paywall | https://doi.org/10.1112/jlms/s1-29.2.236 |
| `002-106` | `bib:Ray70` | Raynaud, *Anneaux locaux henséliens*, LNM 169, Springer 1970, Ch. V | Springer book paywall *(co-cited with verified `EGA4` `IV_4` 18.4.6)* | https://doi.org/10.1007/BFb0059573 |
| `002-112` | `bib:Tyc88` | Tyc, *Proc. Amer. Math. Soc.* 103 (1988), 389–394 *(Dec 7 FF edition only)* | JSTOR / AMS HTTP 403 | https://doi.org/10.2307/2047146 |
| `002-113` | `bib:Vaq07` | Vaquié, *Trans. Amer. Math. Soc.* 359 (2007), 3439–3481 | AMS HTTP 403 | https://doi.org/10.1090/S0002-9947-07-04184-0 |
| `002-114` | `bib:Zar40` | Zariski, *Ann. of Math.* 41 (1940), 852–896 | JSTOR paywall | https://doi.org/10.2307/1968864 |

### 4.2 Additional Blocked / Unlocated Sources Affecting `PARTIAL_OA_ONLY` Tome Rows

Besides the paywalled books/articles above that also appear in `PARTIAL_OA_ONLY` rows (`Coh46`, `Mat86`, `CLS11`, `CGP15`, `Chr79`, `Kat94`, `Kap42`, `Nag62`, `Ray70`, `Ber90`, `Neu54`, `Zar40`, `Vaq07`, `Abh56u`, `CP08`, `Mac36`), the following non-bibliography references could not be accessed and keep their corresponding tome rows at `PARTIAL_OA_ONLY`:

- **Chevalley (1943)**, *Ann. of Math.* 44, 690–708, Lem. 7 — JSTOR paywall (`002-021`–`002-023`, `002-061`–`002-062`): https://doi.org/10.2307/1969105
- **Hochster (Oct 24, 2007)**, Math 711 lecture notes, p. 6 (PDF p. 159) — `www.math.lsa.umich.edu` HTTP 403 / DNS failure (`002-021`–`002-023`)
- **Morin**, lecture notes Thm. 15.8 / Cor. 15.10 / Lem. 15.11 pp. 57–59 — unlocated online (`002-021`–`002-023`)
- **Green & Matignon (1999)**, *J. Amer. Math. Soc.* 12, 269–303 — AMS HTTP 403 (`002-039`–`002-041`, `002-050`, `002-066`–`002-067`): https://doi.org/10.1090/S0894-0347-99-00284-2
- **Ore (1933)**, *Trans. Amer. Math. Soc.* 35, 559–584 — AMS HTTP 403 (`002-051`–`002-053`): https://doi.org/10.1090/S0002-9947-1933-1501703-0
- **Goss (1996)**, *Basic Structures of Function Field Arithmetic*, Ch. 1 — Springer book paywall (`002-051`–`002-053`): https://doi.org/10.1007/978-3-642-61480-4
- **Crachiola (2005)**, IHÉS preprint Lems. 2.1–2.2 — CERN CDS HTTP 403 (`002-051`–`002-053`)
