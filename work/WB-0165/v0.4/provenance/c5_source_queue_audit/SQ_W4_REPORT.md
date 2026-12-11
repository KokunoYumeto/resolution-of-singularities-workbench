# Track `W4_BOOK4` Primary-Source Provenance Verification Report

## 1. Scope & Summary Counts

- **Queue scope**: All `135` open rows of `SOURCE_QUEUE.tsv` with `track == 'W4_BOOK4'` and `comparison` starting with `'Open.'` (`002-286` through `002-420`, spanning `106` unique theorem/lemma/proposition/corollary labels across 11 chapter files: `09_adic.tex`–`18_local.tex` and `prior_070.tex`).
- **Direct-reading verification**: Every single one of the 106 unique statements and full proofs in `RES_HUMAN_1/chapters/*.tex` was read directly, and every available OA/local primary source (35 freshly fetched OA papers/HTMLs + 31 Stacks Project HTML pages in `oa_cache/W4/` + 7 local/shared books) was read directly at the cited theorem/lemma/proposition level.
- **Output TSV**: `SQ_W4_COMPARISON.tsv` (12 columns, 135 data rows, exact `sq_id` alignment with `SOURCE_QUEUE.tsv`).

### Status Breakdown (135 rows)

| Status | Count | Share |
|---|---:|---:|
| `VERIFIED_MATCH` | 3 | 2.2% |
| `VERIFIED_QUALIFIED` | 45 | 33.3% |
| `PARTIAL_OA_ONLY` | 39 | 28.9% |
| `BLOCKED_PAYWALL` | 6 | 4.4% |
| `NO_HUMAN_EQUIV_INTERNAL` | 42 | 31.1% |
| **Total** | **135** | **100.0%** |

### Breakdown by Chapter File

| Chapter File | Total | `VERIFIED_MATCH` | `VERIFIED_QUALIFIED` | `PARTIAL_OA_ONLY` | `BLOCKED_PAYWALL` | `NO_HUMAN_EQUIV_INTERNAL` |
|---|---:|---:|---:|---:|---:|---:|
| `09_adic.tex` | 17 | 0 | 3 | 9 | 5 | 0 |
| `10_divisors.tex` | 16 | 0 | 2 | 4 | 0 | 10 |
| `11_mixed.tex` | 8 | 0 | 6 | 0 | 0 | 2 |
| `12_window.tex` | 13 | 0 | 3 | 0 | 0 | 10 |
| `13_sections.tex` | 16 | 0 | 15 | 1 | 0 | 0 |
| `14_gauss.tex` | 8 | 0 | 3 | 3 | 0 | 2 |
| `15_torus.tex` | 20 | 0 | 6 | 10 | 0 | 4 |
| `16_towers.tex` | 10 | 0 | 5 | 0 | 0 | 5 |
| `17_interpolation.tex` | 15 | 0 | 1 | 7 | 1 | 6 |
| `18_local.tex` | 9 | 0 | 1 | 5 | 0 | 3 |
| `prior_070.tex` | 3 | 3 | 0 | 0 | 0 | 0 |

### Role Transition Matrix (`proposed_role` -> `verified_role`)

| Proposed Role | Verified Role | Count | Notes |
|---|---|---:|---|
| `idea` | `idea` | 3 | Confirmed comparative literature analogies with sharp scope contrasts (`002-371`, `002-401`, `002-417`). |
| `idea` | `internal` | 32 | Purely internal anonymous-proof constructions with only distant human backdrop. |
| `idea` | `uses` | 3 | Promoted (`002-309, 002-364, 002-372`): proofs directly invoke Stacks `00PH` (`002-309`), AT17 via `15.3` (`002-364`), and Kuh11 §4.4 via `16.2` (`002-372`). |
| `uses` | `idea` | 3 | Downgraded (`002-297, 002-299, 002-390`): cited OA sources do not prove the claimed lemma directly. |
| `uses` | `internal` | 14 | Downgraded (`002-345, 002-346, 002-353, 002-358, 002-379, 002-389, 002-391, 002-392, 002-393, 002-405, 002-406, 002-408, 002-409, 002-410`): proofs do not invoke the listed primary sources (purely internal constructions or misbound queue row `002-389`). |
| `uses` | `uses` | 80 | Confirmed genuine dependencies (direct or via cited chapter lemma; note 6 `BLOCKED_PAYWALL` rows retain `uses` as unverified pending paywalled primary access). |

## 2. Critical Audit Catches

### 2.1 `MESSAGE004_RULES.tsv` Compliance & Identifier Corrections

1. **Rule `004-01` (Quarantined `[Rule 004-01 blocked arXiv ID]` -> Thuillier 2007 — 10 rows: `002-340`..`002-346`, `002-390`..`002-392`)**:
   - `[Rule 004-01 blocked arXiv ID]` is verified to be an unrelated combinatorics paper (*Multivariate generalizations of the Foata–Schützenberger equidistribution*) and is NEVER credited.
   - Correct published DOI: `https://doi.org/10.1007/s00229-007-0094-2` (A. Thuillier, *Manuscripta Math.* 123 (2007), 381–451; Springer paywalled).
   - **OA primary source verified on disk**: Thuillier's complete 47-page Regensburg 2006 institutional preprint `Thu07_RegensburgPreprint.pdf` (`https://epub.uni-regensburg.de/561/1/10-2006.pdf`).
   - **Locator numbering catch**: In the Regensburg 2006 OA preprint, Chapter 1 has only §§1.1–1.3 and constructs $X^\beth$ at **Proposition 1.2** (and formal completion tube at **Proposition 1.4**); there is no `§1.7`. Cross-checking Fantini (`arXiv:1412.4676v2`, p. 9) confirms that the published *Manuscripta Math.* version renumbered the $X^\beth$ construction to item **1.7** (and properness to **1.11**). Both the published `1.7` numbering and the OA preprint Prop. 1.2/1.4 & §§2.2, 3.2 locators are recorded.
2. **Rule `004-04` (Unregistered DOI `[Rule 004-04 blocked Kuhlmann DOI]` -> Kuhlmann 2011 — 19 rows: `002-325`..`002-328`, `002-333`..`002-335`, `002-353`..`002-358`, `002-368`..`002-373`)**:
   - Replaced everywhere by the valid published DOI `https://doi.org/10.1080/00927871003789157` (*Comm. Algebra* 39 (2011), 1730–1776) together with verified OA preprint `https://arxiv.org/abs/1003.5677` (`Kuh11_MapsUltrametricHensel.pdf`, §4.4 Theorems 22–25, pp. 19–21).
3. **Section-Level Stacks Tags Resolved to Statement-Level Tags (Rules `004-08`..`004-14` policy)**:
   - `04QM` (Section 33.25, on `002-420` and `prior_070.tex:248,297`) -> **`0B8X`** (Lemma 33.25.8) and **`05AX`** (Lemma 33.25.9).
   - `07QS` (Section 15.53, on `002-312`, `002-418`, `09_adic.tex:1284`, `12_window.tex:36`) -> **`07QU`** (Lemma 15.53.2, on `002-418`), **`07QW`** (Proposition 15.53.3) and **`07QV`** (Lemma 15.53.5, plus `035S` Lemma 29.55.11, on `002-312` and `002-296`).
   - `0323` (Section 10.160, on `002-404`..`002-407`) -> **`032A`** (Theorem 10.160.8) and **`032D`** (Lemma 10.160.11).
   - `01OF` (Section 31.33, in `09_adic.tex:1255` and `PROVENANCE.tsv` for `lem:c3-star-charts` `002-296`) -> **`0804`** (Lemma 31.33.2), **`0805`** (Lemma 31.33.3), **`0806`** (Lemma 31.33.5), **`02NS`** (Lemma 31.33.13), **`080B`** (Lemma 31.33.14).
   - Bare `Stacks Project` on `002-309` (`thm:c3-mix-expansion`) -> resolved to **`00PH`** (Lemma 10.119.13, explicitly cited at `11_mixed.tex:1289`).

### 2.2 Misbound Duplicate Rows Caught in `SOURCE_QUEUE.tsv` (2 rows)

1. **`002-387`**: `label_or_topic` is `thm:c3-q-family` (`16.12`, `16_towers.tex:854-984`), whereas `target` is `Theorem [thm:c3-fill]` (`17.7`, `17_interpolation.tex:597-690`). Caused by automated extraction of a cross-reference inside `thm:c3-fill`'s proof (`17_interpolation.tex:680`). Both `16.12` and `17.7` are purely internal (`NO_HUMAN_EQUIV_INTERNAL`); see `002-374` and `002-386`.
2. **`002-389`**: `label_or_topic` is `thm:c3-q-family` (`16.12`, `16_towers.tex:854-984`), whereas `target` is `Theorem [thm:c3-cube-join]` (`17.8`, `17_interpolation.tex:695-808`) with sole listed source `Abhyankar Theorem 1`. Caused by automated extraction of a cross-reference inside `thm:c3-cube-join`'s proof (`17_interpolation.tex:765`). Reading `16_towers.tex:854-984` confirms `thm:c3-q-family` makes zero use of Abhyankar's inequality; the actual Abhyankar Thm. 1 target is `002-388` (`thm:c3-cube-join`, `BLOCKED_PAYWALL`).

### 2.3 `PROVENANCE.tsv` Overlap Audit (26 overlapping labels; 9 overstated `uses` + 1 section tag caught)

`26` of the 106 unique `W4_BOOK4` labels already appear in `RES_HUMAN_1/PROVENANCE.tsv`. Direct comparison caught **9 overstated `role=uses` attributions** across 8 labels and **1 section-level Stacks tag**:

| Label | W4 `sq_id`(s) | `PROVENANCE.tsv` Claim | Direct-Read Finding |
|---|---|---|---|
| `thm:c3-simultaneous-successor` (10.25) | `002-403`, `002-417` | Temkin 2017 (`arXiv:1508.06255v2` Thm. 1.2.5) as `uses` | **Overstated (`idea` only)**: `09_adic.tex:45-53` explicitly notes Tem17 produces $p$-alterations (dim $\le 3$, changing function field), whereas the component induction requires birational models. |
| `thm:c3-atlas-frame` (11.19) | `002-310` | Arna & Scholze `MO387531` as `uses` | **Overstated (`idea` only)**: informal MathOverflow answer suggesting char $p \leftrightarrow$ mixed char transfer; contains no theorem or proof. |
| `thm:c3-window-join` (13.18) | `002-311`, `002-339` | Dine–Ishizuka `DI24` Thm. 3.5 and Scholze `Sch12` Thm. 6.3(i) as `uses` | **Overstated (`idea` only)**: `DI24` Thm. 3.5 bijects *perfectoid* ideals in non-Noetherian *perfectoid* rings and `Sch12` Thm. 6.3(i) treats perfectoid affinoids; neither is invoked in the proof on Noetherian models (which instead uses `Sch12` Lem. 3.4/Prop. 3.8, `SW20`, `BMS18`, `Poo93`, `HS06`). |
| `thm:c3-germ-gauss` (14.5) | `002-340`, `002-344` | Fantini 2018 `(3.2)-(3.6)` as `uses` | **Overstated (`idea` only)**: Fantini divides out $\mathbb R_{>0}$ over a trivially valued field, whereas `14.5` builds a mixed-char Gauss valuation by move suprema at fixed scale $|\pi|=e^{-1}$. |
| `thm:c3-jac-ideal` (16.4), `thm:c3-jac-ball` (16.5), `thm:c3-zoom` (16.7) | `002-371`, `002-372`, `002-373` | Temkin 2017 (`arXiv:1410.6892v2` Thms. 3.4.7, 3.5.5) as `uses` | **Overstated (`idea` only)**: `09_adic.tex:144-152` calls it 'a useful comparison in one dimension' (finite morphisms of Berkovich curves); `16.5` actually uses `Kuh11` §4.4 via `16.2`. |
| `thm:c3-minors-rank` (18.2) & `thm:c3-local-chart` (18.12) | `002-395`, `002-397`, `002-401` | Takeuchi 2026 (`arXiv:2604.17394v2` Main Thm., Thm. 4.5) as `uses` | **Overstated (`idea` only)**: `18.2` is the non-logarithmic regular-ring rank test (`HJ24` Lems. 4.6–4.7 + `Sai22` Prop. 2.6 eq. (2.9)) with no monoid $Q$; `18.12` contracts a tower via `AT17` (`15.3`/`15.4`) without invoking Takeuchi's log Frobenius–Witt criterion. |
| `lem:c3-star-charts` (9.15) | `002-296` | Stacks Tag `01OF` (§31.33, Lemmas 2, 5, 13, 14) | **Section tag resolved** -> `0804` (31.33.2), `0806` (31.33.5), `02NS` (31.33.13), `080B` (31.33.14). |

## 3. Paywalled / HTTP 403 Primary Sources (Not on Disk)

No paywall, HTTP 403 block, or anti-bot challenge was bypassed. Five primary sources remain unavailable on disk (note: for Fargues–Fontaine 2018, the HAL mirror presented an Anubis anti-bot gate which was NOT bypassed; instead, Fargues's direct official IMJ-PRG PDF was retrieved cleanly):

| Source | Publisher Block | Canonical Clickable URL | Impacted `BLOCKED_PAYWALL` Rows | Impacted `PARTIAL_OA_ONLY` Rows |
|---|---|---|---|---|
| **Kato (1994)**, *Toric singularities*, Amer. J. Math. 116(5), 1073–1099 | JSTOR paywall | https://doi.org/10.2307/2374941 | `002-288`, `002-289`, `002-290`, `002-291`, `002-292` (5 rows) | `002-286`, `002-287`, `002-293`..`002-295`, `002-347`..`002-350`, `002-353`..`002-359`, `002-361`, `002-376`..`002-379`, `002-383`..`002-385` (plus noted on internal `002-366`, `002-367`, `002-380`..`002-382`) |
| **Ogus (2018)**, *Lectures on Logarithmic Algebraic Geometry*, Cambridge Univ. Press | CUP paywall (Berkeley preprint 404) | https://doi.org/10.1017/9781316941614 | `002-291`, `002-292` (shared with Kato) | `002-296`..`002-299`, `002-353`..`002-359`, `002-361`, `002-362` (plus noted on internal `002-366`, `002-367`) |
| **Cohen (1946)**, *On the structure and ideal theory of complete local rings*, Trans. AMS 59, 54–106 | AMS PDF HTTP 403 Forbidden | https://doi.org/10.1090/S0002-9947-1946-0016094-3 | None (always paired with verified OA Stacks `032A`/`032D` or `HJ24`/`Sai22`) | `002-293`..`002-295`, `002-393`..`002-397`, `002-402`..`002-404`, `002-407` (plus noted on internal `002-405`, `002-406`) |
| **Huber (1996)**, *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*, Vieweg/Springer | Springer paywall | https://doi.org/10.1007/978-3-663-09991-8 | None (always paired with OA sources) | `002-311`, `002-376`..`002-379`, `002-383`..`002-385` (plus noted on internal `002-318`..`002-324`, `002-386`, `002-387`) |
| **Abhyankar (1956)**, *On the valuations centered in a local domain*, Amer. J. Math. 78, 321–348 | JSTOR paywall (local EP05 Thm. 3.4.3 is field-extension version only) | https://doi.org/10.2307/2372519 | `002-388` (note `17_interpolation.tex:716-730` gives a self-contained Hilbert–Samuel proof of $h \le \dim R$; `002-389` is a misbound duplicate of `002-388`) | `002-376`..`002-379` |

## 4. Key Hypothesis & Scope Qualifications Across Verified Sources

1. **Perfectoid vs. Noetherian Models (`Sch12`, `SW20`, `BMS18`, `FF18`, `DI24`, `And18`, `Bha18`)**: `Sch12` Lem. 3.4 / Prop. 3.8, `SW20` Thm. 6.2.11, `BMS18` Lems. 3.2–3.3, `FF18` §2.2, and `Poo93` Thms. 1–2 are genuinely used for point-level untilts $U_\xi = W(O^\flat)/(\xi)$ and Teichmüller lifts over a maximally complete algebraically closed $O^\flat$. However, the tome's paired atlas frames, move dictionaries, and ideal-norm transfers work on **finite-type Noetherian** schemes/models up to integral closure of powers — NOT on non-Noetherian perfectoid spaces (`Sch12` Thm. 6.3(i)) or perfectoid ideals (`DI24` Thm. 3.5).
2. **Moving Untilt vs. Fixed Complete Field (`Bosch14`, `Kuh11`, `Thu07`, `Fan18`)**: `Bosch14` §2.2 Prop. 5 / §3.1 Prop. 8 assume a *fixed* complete non-Archimedean field, whereas `13.1`–`13.4` and `16.1` evaluate on $W[[Y]]/(p-[\varpi]H)$ into *varying* untilts $W/(G([y]))$. `Kuh11` §4.4 Thms. 23–25 prove the $|\det J|^2$ threshold for *polynomials* over *spherically complete / Henselian* valued fields, whereas `13.6` and `16.2` prove it for *convergent power series* over rank-1 complete untilt rings $U$ via Banach contraction. `Thu07` and `Fan18` work over *trivially valued* fields and quotient by $\mathbb R_{>0}$, whereas `14.5` fixes $|\pi|=e^{-1}$ in mixed characteristic.
3. **Field vs. Mixed-Characteristic Cohen Base & Characteristic 0 vs. Mixed Characteristic (`Kol19`, `ATW24`, `ATW20`, `Wlod20`, `AM14`, `GM15`)**: `Kol19` Def.–Thm. 17 (p. 9) constructs the monomial hull over a *field*, whereas `14.12` adapts it over a mixed-char Cohen ring. `ATW24`, `ATW20`, `Wlod20`, `AM14`, and `GM15` all work in **characteristic 0** (often via DM stacks) and are distant comparative backdrop only. By contrast, `AT17` (`arXiv:1407.2629v4`) works in **arbitrary characteristic** for diagonalizable group actions with possibly nonreduced stabilizers $\subseteq \mu_r$ and is an exact verified match on `15.3` (`thm:c3-q-log`).
4. **Birational Arbitrary Dimension vs. Alterations / Low Dimension / Conditional Theorems (`Tem17`, `dJ96`, `CP19`, `CPS26`, `KW26`)**: Resolved `KW26` = Kollár–Witaszek, *Sci. China Math.* 69(7), 2026 (`arXiv:2102.03162`, conditional on projective resolutions/alterations) and `CPS26` = Cossart–Piltant–Schober (`arXiv:2611.36073v1`, conditional on `(HOR_d)`, unconditional dim $\le 3$). `Tem17` and `dJ96` produce alterations (changing the function field), and `CP19` holds only for dim $\le 3$.
5. **Exact Characteristic-Zero Bridge Matches (`002-418`, `002-419`, `002-420`)**: All three rows in `prior_070.tex` (`bridge:temkin-T1`, `bridge:temkin-T2`, `bridge:temkin-I09`) are `VERIFIED_MATCH` against `Tem0904` Thm. 1.2.1 / Lem. 2.1.5(i), `Tem0912` Thms. 1.1.3, 1.1.6(iii), 1.1.11, and statement-level Stacks tags `07QU`, `0AG0`, `0B8X`, `05AX`.

## 5. Verified OA & Local Source Manifest (`oa_cache/W4/` + Shared Local Books)

### 5.1 Freshly Fetched OA Papers & HTML (`oa_cache/W4/`)

| File | Bytes | SHA-256 |
|---|---:|---|
| `AM14_LogStableToric.pdf` | 487,962 | `89021d430673b430a675b11f259cfabb94da84d3d77d82db00851a7a8a366fd2` |
| `AT17_Torification.pdf` | 661,004 | `d471338ce4c0f785e24fd8b7c63509eaeda45d2a95ba27e9ba134f4063fb3bc0` |
| `ATW20_RelativeDesing.pdf` | 1,083,631 | `98044835f4a2133732352dcf901b88f6f675143eee1dc1a0047a2ff963522cd2` |
| `ATW24_WeightedBlowups.pdf` | 316,203 | `8707c3d6f77a68bd7aacce8ce878ae8e58c4274189c1b84cd1934a770196ea6c` |
| `And18_DirectSummand.pdf` | 217,946 | `57a439666e580a6ef58229d706a33d4c4a93ff248e77bc627f2464cf593a41f0` |
| `And18_PerfectoidAbhyankar.pdf` | 702,951 | `485c564a47f04a62f8df5a8595fd1957870e511c59fd4959cdd9be0ef29a618e` |
| `BMS18_IntegralPAdicHodge.pdf` | 1,447,143 | `285f7d2088607688365ca92222dcf44c0acd6c4788dd872fe6a6191b9c4e072a` |
| `Bha18_DirectSummand.pdf` | 254,637 | `08578ca15b17f51ee12c398ef305af3446057063c015e2bc8beb6012bcc26430` |
| `CP19_ArithThreefolds.pdf` | 2,445,503 | `4ef87334b650bb451b0e9801496dd7c95b361233ca3615b1c45e2bef50a3f9ec` |
| `CPS26_Principalization.pdf` | 356,191 | `9921c15219fe7c116ba2b6f7162325014b50f9e434f69a9780bd2fc680d0878c` |
| `DI24_TiltingIdeals.pdf` | 256,099 | `48770a19b7de2f98df219628e826c26f2122359a4aa44bcb46f82a446b194b92` |
| `FF18_CourbesIMJ.pdf` | 3,073,846 | `8c020573d3dce341088ea7e83fe1063b410686c08e3a144fa3c0de634667cc79` |
| `Fan18_NormalizedBerkovich.pdf` | 627,916 | `621d6f607e3a6240e867b57d310e620dcc9d97afa3d8c6a396df8a20ddd094b1` |
| `Fon13_Bourbaki1057.pdf` | 2,637,430 | `62826d4c34618cc79d91601e5796dbfe7e708e3ee9aabb0013dc94a02ff46cfe` |
| `GM15_LogDiff.pdf` | 1,249,446 | `b18b2e9cb2c9755c5e791d3a7a7aba9f17160872a50496e74d31a49a4988e1d9` |
| `GM15_StackyFans.pdf` | 826,497 | `2e9e34c8a4492e48dcb31bb903b50c9f61b219c34f66392cfa07efe50c54aa82` |
| `GR_AlmostRingTheory.pdf` | 18,328,593 | `b1e2af3f845e8933817b259cb1c00f9f5b56cae66472c91b4c147c06ede451bc` |
| `HJ24_JacobianMixedChar.pdf` | 370,285 | `c90cfb034fc8ef86513cd5d56813b91aa3b6231085d583fdf825dd2acc0644b7` |
| `KW21_AmpleExceptional.pdf` | 105,435 | `3212543112206df7130967f150607b9b7e3788e403647f53a0c56dcd3c56b239` |
| `Kol19_PartialResToroidal.pdf` | 488,646 | `37f6234ab5d1f67bb64b880d888e549e6e17b8ea50872332c53e6ac196f64849` |
| `Kuh11_MapsUltrametricHensel.pdf` | 394,815 | `fcc0f37917dbef1b3c6b385af1bcbbb32c1d0e1096ab7a6a5a68083059206ed7` |
| `MO387531_PerfectoidRes.html` | 109,799 | `f719e18f96aecdb078459380379d3e97d41c0fa350489bafb2bef2d1e8a95cd0` |
| `MT21_LogRegularMorphisms.pdf` | 286,427 | `379243e6dc1182bfc4817f48eeb0ec7528e64cdad960d84c077aa7fab06bb0f4` |
| `SW20_BerkeleyLectures.pdf` | 1,695,564 | `225505171ef809aa0070c023c881ff1da844923775f2d631474c0b42eea4bffc` |
| `Sai22_FrobeniusWittDiff.pdf` | 288,638 | `c43e8cf3ace4fc328b12cf7dddb0714eaffe4dca6b5bb14ee6c2bb96d2b566e3` |
| `Sch12_PerfectoidSpaces.pdf` | 648,255 | `065441a872c5861560014f5c7675fdd4606b5796684f6a829747f01afee18e7b` |
| `Schober14_CharPolyhedra.pdf` | 499,608 | `95d1ef2237174f3987789d5b38781da5e98707911fa32cc43c9b588c5a85b4c9` |
| `Tak26_LogFrobeniusWitt.pdf` | 343,182 | `3e0a9f7fd332e458c15cec8fac4e3cd100d291657d724246061fd3fbfcce9e0f` |
| `Tem0904_DesingNonEmbedded.pdf` | 394,994 | `0c5e2f27ff35a48d605ab1573b9acb027b4fd550574855417e643d24336b5cc3` |
| `Tem0912_DesingBoundaries.pdf` | 466,474 | `3107b0f63323231ff45eba612c8d8bdd02770837193ce30adc16a9afdd8921ce` |
| `Tem17_TameDistillation.pdf` | 354,946 | `24f67ac306b7af4bf058c086a76f29bbd8854639354bcb241275d8e2dd43a435` |
| `TemMetric17_BerkovichCurves.pdf` | 395,329 | `dd77754ec006e818ce24d223ba3ed6f17634d701b62ab7a115981ed1e9ef7a1a` |
| `Thu07_RegensburgPreprint.pdf` | 367,862 | `b7677897abebddb3fce6eabc6f034061e0ebb0e3f73f23983cc4d2bd9dd38a7e` |
| `Wlod20_FunctorialResToroidal.pdf` | 887,813 | `5fe055dfab628d6636212f3a385139c00987228df8a4c8eabaa3a8ffdc8ec425` |
| `dJ96_Alterations.pdf` | 5,538,966 | `9e4e7dab2525e9a0fb0820752434c5a168914873b6118f5a967fcccae257ffb7` |

### 5.2 Cached Stacks Project Statement & Section HTMLs (`oa_cache/W4/stacks/`)

| File | Bytes | SHA-256 |
|---|---:|---|
| `stacks/Tag_00IC.html` | 14,182 | `b57ea44d0dbfc646eee8caa27aa53882e1df493c17fb13ec06230585626fca85` |
| `stacks/Tag_00ML.html` | 15,545 | `9c2925df56cb8a5856078ad0194607728e176e06d76d655fb822b8eb120f6409` |
| `stacks/Tag_00PH.html` | 14,432 | `d2b492e91845f8ff5363b089439c644e665c982c0494b65b33c8d5ab7b812531` |
| `stacks/Tag_01OF.html` | 42,047 | `3365721a3d34ee99480b9ff60fc454cce600ee4e01393c67df52b58ae80f45ed` |
| `stacks/Tag_02NS.html` | 14,849 | `4c0caecbbad4af37a85a806089ac6f33b5ab44aa3974ba5e4bffa934149547e3` |
| `stacks/Tag_031T.html` | 16,980 | `60ca68ba7864eb7885f7d8525b4f2071ec88f04d8e2c2bcb310ab7c23c9f46dc` |
| `stacks/Tag_0323.html` | 31,476 | `9d6b732c706275cda63bd18865b0c7b7723a65d02bd1b8765ed2d6efa0730e86` |
| `stacks/Tag_032A.html` | 17,526 | `64908f97f4f655771b34e21058ea92a979cc8971c2a57da3dbcafb7d7eaddc2a` |
| `stacks/Tag_032D.html` | 16,224 | `afbcc0e261df0b9759edad8080703a663e002fadde8ae1981aa4ffa34c05c6b9` |
| `stacks/Tag_035S.html` | 14,751 | `bde1726812d3ba4de42e4e31ef36d984b91ea5276ac35ca490a1f1c50f8a3fcc` |
| `stacks/Tag_04QM.html` | 27,952 | `a2ca1cc791459393ec97ca9e1f48560723dcbec8822281f0338f5b58c72e8a4a` |
| `stacks/Tag_05AX.html` | 14,144 | `fd9ec885b760c39c2991cb7c373b059488f06bfddeaac3a9eddfa23c1bc0cede` |
| `stacks/Tag_07NQ.html` | 39,408 | `b359347e113538e414906e2c53185b99519680d403cf048c13eceed0ecefc831` |
| `stacks/Tag_07QS.html` | 20,623 | `719094ee28bf5a8c012ab9cbac9309865bb120a3a136ef8f34c5c423a39a05a6` |
| `stacks/Tag_07QT.html` | 13,675 | `1fbcc6e9b1bb41ece598774422640959c25d407457f0a2a0a74774369e8faf98` |
| `stacks/Tag_07QU.html` | 14,030 | `9711b5accbffdd8e894e91e400627b690b2fe12157365cdd8e8d012da3fc5de2` |
| `stacks/Tag_07QV.html` | 14,433 | `55fba694608fe9d0f076284dab82f15501e4502264611bce395395cc3e70e19f` |
| `stacks/Tag_07QW.html` | 14,565 | `f9fdb930c86f69ab8c7cab3f9512ca818ea5088aefd8ac173ad05656f64cd993` |
| `stacks/Tag_0804.html` | 14,938 | `18272df961b4c14f765c860ddb147d6ba33c06cdbefd3fc98e05b1d092aa9c0b` |
| `stacks/Tag_0805.html` | 15,195 | `68335ca2ba9f7be67d21f84a1d5dfaf4a54c5b8fa32fe9bd4d6deae526b717fa` |
| `stacks/Tag_0806.html` | 15,450 | `e6386d2a7ccbf5acae21e3206375bf9b5154f151518fbdec18d5a5cbfbbf9628` |
| `stacks/Tag_080B.html` | 18,228 | `9f08a2895dfe3aa950e28e159ba8bfd2912e0a18f31ac1cee283707144da3efa` |
| `stacks/Tag_08QQ.html` | 15,100 | `cf842d28f9b61e5ee4291701a48c9131bda2e5a05d05449061f097e152068296` |
| `stacks/Tag_08SP.html` | 16,076 | `a515fb54c837696f156e7d542648e51bbc478755744ed196c3cbd5a77e86753f` |
| `stacks/Tag_090W.html` | 15,069 | `1f146030ca596c42950bb22e3e4deb075148a41a1d06fde41123cf50caba74cd` |
| `stacks/Tag_0AG0.html` | 15,949 | `785af7cb4e040abda98bcbe4414785a4c2367059925a01b6d5524c44455008b7` |
| `stacks/Tag_0B8X.html` | 14,662 | `51c2015881aea1f64a5d0fb6199a6d7e3689be02e062f9c58ea166c3141184e2` |
| `stacks/Tag_0BJ0.html` | 15,593 | `6e84d5dc1f34ded2e7c91483f82efa2e0bbd9069dd6e0a910c1f43a0a408eb76` |
| `stacks/Tag_0C0S.html` | 15,884 | `d9968d0ab1375d148b4d9ce9798ee7464852085dcc1ffe56ea4ed51b60adc1eb` |
| `stacks/Tag_0C23.html` | 13,824 | `01c7f466dd407d0f61465957cc261d9294818695ddf98caf87523639a86e6270` |
| `stacks/Tag_0G5Z.html` | 15,155 | `5b180db83240663338a9da32b025a25a7b0ebcc15ef207554e0664c7d1b91b4f` |

### 5.3 Shared Local Books & OA Cache Files Referenced

| File | Bytes | SHA-256 |
|---|---:|---|
| `BGR1984_NonArchimedeanAnalysis.pdf` | 14,153,572 | `459d2bbd9947c11a890495666bf505d78a91286f0dc0cb43397f7f0e9406ade4` |
| `Bosch2014_FormalRigidGeometry.pdf` | 3,975,290 | `2f39e9e9bc71e34ce255278f09291412d7e0a9dadff673e4a2b8484df4685d7f` |
| `KKMS_Toroidal_Embeddings_I_full.pdf` | 3,728,987 | `63f91be9e517ac62fd63a968a2b3ebe9f785f0741cf49f86bca9b6d253f63722` |
| `Niziol2006_ToricLogBlowups.pdf` | 410,615 | `b22e9be85861759ab55efad8d43e6da40e063ee220ca46b385e0e6908d49e986` |
| `Poonen1993_MaxComplete.pdf` | 338,644 | `4e6c0d968c3d10fab6cdf120fb4fea1e1541734b012397af735f5eee58de369c` |
| `SwansonHuneke2006.pdf` | 3,521,018 | `a12705f066aee67648768bc37b58a37c661907dc3918a71974c1441bc551a18b` |
| `Valued fields.pdf` | 9,580,986 | `886a4afcf34c5a4d1b003831984212f85fc215527346b33e23e6ebc67eb3580c` |
