# Track `W3_BOOKS3_5` Primary-Source Provenance Verification Report

- **Scope**: All **171** open rows in `SOURCE_QUEUE.tsv` with `track == 'W3_BOOKS3_5'` and `comparison` starting with `'Open.'` (`002-115` through `002-285`, queue lines 116–286 including header): **164** rows bound across 107 unique theorem/lemma/definition labels in 13 chapter files under `RES_HUMAN_1/chapters/`, plus **7** unbound exposition-level rows (`002-279`..`002-285`).
- **Companion table**: `SQ_W3_COMPARISON.tsv` (171 data rows, exact 12 columns, 811 file-verified SHA-256 hash citations, 0 audit errors).
- **Method**: Every chapter statement and proof span in `RES_HUMAN_1/chapters/*.tex` was read directly, and every open-access or local primary source was read directly from cached files (`oa_cache/W3/`, shared `oa_cache/`, local `Valued fields.pdf`, and local `KKMS_Toroidal_Embeddings_I_full.pdf`, including rendered PNG page inspection for scanned PDFs `KKMS73`, `RaynaudGruson71`, and `Grot34` SGA 7 Exposé I). No paywalled or bot-gated endpoint was bypassed; all paywalled or bot-gated sources are recorded explicitly with Crossref-verified publisher URLs.

## 1. Status & Role Summary (171 Rows)

### Status Breakdown

| Status | Count | Share | Meaning |
|---|---:|---:|---|
| `VERIFIED_MATCH` | 5 | 2.9% | All primary sources read OA/local; exact statement-level locators and hypotheses match directly (`002-134`, `002-135`, `002-276`, `002-277`, `002-278`). |
| `VERIFIED_QUALIFIED` | 86 | 50.3% | All primary sources read OA/local; verified with explicit qualification (role=`idea`/`question`, section-level Stacks tag resolved to statement-level tag, hypothesis/characteristic refinement, Kedlaya Lem. 5.10 repair, AMR99 re-attribution, ILO14 Exposé correction, transitive use, expansion spillover, or misbinding). |
| `PARTIAL_OA_ONLY` | 45 | 26.3% | Row mixes verified OA/local primary sources (hashed and read) with one or more paywalled or bot-gated co-sources (not bypassed). |
| `BLOCKED_PAYWALL` | 11 | 6.4% | All primary sources on the row are behind publisher paywalls (HTTP 403 / JSTOR / AMS / CUP) and not on disk. |
| `NO_HUMAN_EQUIV_INTERNAL` | 24 | 14.0% | Purely internal proof construction (`Anonymous (Resolution 2026)`) verified in `chapters/*.tex` with nearest human literature backdrop cited. |
| **Total** | **171** | **100.0%** | **All 171 open `W3_BOOKS3_5` rows accounted for.** |

### Proposed vs. Verified Roles

| Verified Role | Count | Notes |
|---|---:|---|
| `uses` | 69 | Direct mathematical invocation of verified primary result(s) (includes `002-130` re-attributed from `Anonymous` to `AMR99` and `002-224` upgraded from `idea` to `uses` with explicit repair). |
| `idea` | 53 | Comparative literature, conceptual inspiration, or self-contained reproof (includes `002-121`..`002-124` downgraded from `uses` to `idea` for MK00). |
| `internal` | 24 | Internal anonymous-proof construction (`NO_HUMAN_EQUIV_INTERNAL`). |
| `upstream_ingredient` | 14 | Queue expanded a chapter-level or downstream-corollary citation onto an upstream local/non-equivariant ingredient (`002-190`, `002-222`, `002-223`, `002-251`, `002-252`, `002-255`..`002-257`, `002-259`..`002-261`, `002-263`..`002-265`). |
| `uses+idea` | 6 | Bundled row mixing direct `uses` (Stacks tags / Temkin smooth-atlas lifting) with comparative `idea` (DL98/EM08, Temkin17Boundary, SGA 7 I §9.5): `002-236`, `002-239`, `002-248`..`002-250`, `002-262`. |
| `context_misbound` | 4 | Spurious queue auto-expansion binding `OV-I01` (Ch. 20) citations onto `thm:c3-block-equivariant` (Ch. 19.13): `002-225`, `002-227`, `002-231`, `002-235`. |
| `question` | 1 | Direct answer to open question MO 248065 (`002-258`, `cor:c3-rule-equivariant`). |

Proposed roles in `SOURCE_QUEUE.tsv`: `idea` = 84, `uses` = 83, `question` = 4.

### Breakdown by Chapter File

| Chapter File | Total | `VERIFIED_MATCH` | `VERIFIED_QUALIFIED` | `PARTIAL_OA_ONLY` | `BLOCKED_PAYWALL` | `NO_HUMAN_EQUIV_INTERNAL` |
|---|---:|---:|---:|---:|---:|---:|
| `19_block.tex` | 9 | 0 | 2 | 7 | 0 | 0 |
| `20_chain.tex` | 8 | 0 | 2 | 6 | 0 | 0 |
| `21_jets.tex` | 6 | 0 | 6 | 0 | 0 | 0 |
| `22_canonical.tex` | 6 | 0 | 5 | 1 | 0 | 0 |
| `23_colours.tex` | 18 | 0 | 18 | 0 | 0 | 0 |
| `24_windows.tex` | 6 | 0 | 6 | 0 | 0 | 0 |
| `25_lifts.tex` | 5 | 0 | 5 | 0 | 0 | 0 |
| `26_log.tex` | 33 | 0 | 12 | 14 | 0 | 7 |
| `OPEN_OR_EXPOSITION_LEVEL` | 7 | 0 | 0 | 7 | 0 | 0 |
| `earlier_28_ov_j01.tex` | 19 | 2 | 5 | 6 | 2 | 4 |
| `earlier_29_ov_j02.tex` | 16 | 0 | 8 | 0 | 2 | 6 |
| `earlier_30_ov_j03.tex` | 17 | 0 | 6 | 4 | 2 | 5 |
| `earlier_31_ov_j04.tex` | 18 | 0 | 11 | 0 | 5 | 2 |
| `prior_070.tex` | 3 | 3 | 0 | 0 | 0 | 0 |

## 2. Major Forensic Catches

### 2.1 Misattribution to `Anonymous (Resolution 2026)` on `002-130` (`lem:c2-j04-profile-rigidity`, Ch. 79.4)
- **Finding**: `SOURCE_QUEUE.tsv` (`002-130`) attributed the four-entry gated profile $P(h,R,K)$ and codefinite clearing on `lem:c2-j04-profile-rigidity` to `Anonymous (Resolution 2026)`.
- **Primary-source verification**: Reading `AMR99.pdf` (`arXiv:math/9803126v2`) confirms the exact four-entry gated profile $(h, \mathbf{1}_{R>1}, \mathbf{1}_{R>1}K, \mathbf{1}_{c>0}R)$ is **AMR99 Definition 5.2 (pp. 21–22)** (credited by Abramovich–Matsuki–Rashid in Remark 5.12.2, p. 36 to Morelli via email), its non-increase/decrease behavior is **AMR99 Proposition 5.9 (pp. 27–33)**, and codefinite clearing is **AMR99 Corollary 5.11 (p. 34)**.
- **Action**: Re-attributed `002-130` to `AMR99` (`verified_role=uses`, `status=VERIFIED_QUALIFIED`), noting that only the sharp equality-rigidity clause and sequential single-ray well-founded induction (replacing simultaneous star subdivision) are Ch. 79 refinements. Sibling rows `002-131` (`lem:c2-j04-wall-crossing`, phantom-wall branching) and `002-132` (`thm:c2-j04-preservation`, relative-projectivity preservation) remain `NO_HUMAN_EQUIV_INTERNAL`.

### 2.2 Wrong Exposé Cited in `ILO14` (`002-161`, `002-205`..`002-208`)
- **Finding**: Five queue rows (`002-161` on Ch. 77.8; `002-205`..`002-208` on Ch. 26.13–26.15, 26.17) cited `Illusie–Temkin, Exposé X, pp. 167–212` for log-regular modifications via Kato fan subdivisions in arbitrary characteristic.
- **Primary-source verification**: Reading `ILO14.pdf` (`arXiv:1207.3648v1`, TOC p. 4 and Exposés VIII & X) proves that desingularization of log-regular schemes via Kato fans / Ogus monoschemes is in **Exposé VIII, §3** (Theorems 3.3.15, 3.4.9, 3.4.15; `arXiv` pp. 97–115, *Astérisque* 363–364 pp. 103–160). Exposé X (`arXiv` pp. 135–170; *Astérisque* pp. 167–212) proves Gabber's log-smooth modification / prime-to-$\ell$ alteration theorem over a base and explicitly back-references `VIII-3.4.9`.
- **Action**: Corrected all five rows to **ILO14 Exposé VIII, §3**.

### 2.3 Four Spurious Queue-Expansion Misbindings on `thm:c3-block-equivariant` (`002-225`, `002-227`, `002-231`, `002-235`)
- **Finding**: Four rows attach `OV-I01` (Chapter 20, `20_chain.tex`) citations — Kedlaya/Ye (`002-225`), Denef–Loeser/Ein–Mustaţă/Greenberg (`002-227`), Rosenlicht/Samuel/BGR14 (`002-231`), and 31 Stacks tags + BLR90 §3.2 (`002-235`) — onto `thm:c3-block-equivariant` (Ch. 19.13, `19_block.tex:L232-242`).
- **Root cause & verification**: Reading `19_block.tex:L232-242` confirms `thm:c3-block-equivariant` invokes **none** of those Ch. 20 Witt-vector, arc/jet-scheme, Rosenlicht orbit-quotient, or dilatation results (its 3-line proof uses only Ch. 19 lemmas). Automated queue expansion attached them because `20_chain.tex` mentions `\ref{thm:c3-block-equivariant}` in comparative prose at lines 68 and 152.
- **Action**: Marked all four rows `verified_role=context_misbound` (while still verifying the OA sources and flagging paywalled co-sources on `002-231` and `002-235`).

### 2.4 Queue-Expansion Spillover onto Upstream Ingredients (14 Rows)
- **Chapter 23 (`OV-I05`)**:
  - `002-251` (`23.11`) and `002-252` (`23.12`) inherit `Temkin11Stacks/Temkin17Boundary + Stacks 047P/0904/0912` from `[lem:c3-rule-global; thm:c3-rule-tower; cor:c3-rule-equivariant]`; neither `23.11` nor `23.12` uses `047P`/`0904`/`0912` or Temkin's smooth-atlas lifting.
  - `002-255` (`23.4`), `002-256` (`23.7`), `002-257` (`23.11`) inherit `CJS13/CPS26` from `[thm:c3-colour-local; thm:c3-rule-tower]`.
  - `002-259` (`23.11`), `002-260` (`23.12`), `002-261` (`23.15`) inherit `MO 248065 / Brion26G / Martinez26` from `[cor:c3-rule-equivariant]` (`23.16`); only `002-258` (`23.16`) directly answers MO 248065.
  - `002-263` (`23.11`), `002-264` (`23.12`), `002-265` (`23.15`) inherit `SGA 7 Exposé I §9.5` + 8 Stacks tags from `[cor:c3-radicial]` (`23.17`); all 8 Stacks tags are cited literally in `23_colours.tex:L1567-1606` (proof of `23.17`).
- **Other spillovers**: `002-190` expands `OV-I08` (`HJ24/Saito22/Tak26`) onto Ch. 25.13 (`thm:c3-witt-lift`, upstream of `26.1`–`26.2`); `002-222` (`def:c3-block`, a definition with no proof) and `002-223` (`lem:c3-block-sat`) inherit `OV-I04` comparative literature from `19.8`/`19.9`/`19.13`.
- **Also noted**: `002-121`..`002-124` (Matsuki–Karu 2000 on Ch. 79) were proposed as `uses` but downgraded to `idea` because Ch. 79 proves projective-cobordism preservation and wall-crossing self-containedly rather than invoking MK00 as a black box.

### 2.5 Kedlaya Lemma 5.10 / 2015 Errata Nuance (`002-185`..`002-187`, `002-224`, `002-266`..`002-275`)
- Verified across `Kedlaya12Witt.pdf` (`arXiv:1004.0466v5`), `Kedlaya13Nagoya.pdf` (*Nagoya Math. J.* 209 pp. 141–142), and `Kedlaya15Errata.pdf` (updated 5 Dec 2015, pp. 1–2): the 2015 errata credit Lizao Ye for finding the rescaling gap in `(5.11.1)` and fix componentwise convergence in Lemma 5.5, but do **not** address the failure of Lemma 5.10 (uniqueness of stable expansion) for merely power-multiplicative seminorms with nontrivial idempotents. `prop:c3-witt-norm` (`20_chain.tex:L226-358`, `002-224`) repairs Theorem 5.11(a,b) directly via a 'first maximizing coefficient' proof without invoking Lemma 5.10.

### 2.6 Scanned Primary Sources Visually Verified via Rendered Pages
- **Grothendieck, SGA 7 Exposé I** (`Grot34_SGA7_ExpI.pdf`, Montpellier cote 34): rendered scan 48 (ms p. 46 / sheet 47, Prop. 9.4 & start of §9.5) and scan 49 (ms p. 47 / sheet 48, §9.5 lines 2–7 confirming passage from resolution over the perfect closure $K^{\text{perf}}$ to a finite radicial extension $K'/K$).
- **KKMS73** (`KKMS_Toroidal_Embeddings_I_full.pdf`, printed p. $n$ = PDF p. $n+7$): visually verified Ch. II printed pp. 53, 70, 90, 94 (conical polyhedral complexes and regular/barycentric subdivisions).
- **Raynaud–Gruson 1971** (`RaynaudGruson71_GDZ.pdf`, *Invent. Math.* 13): visually verified Part I Lemme 5.1.4 p. 36 (GDZ PDF p. 43, composition/dominance of blowups).

## 3. `MESSAGE004_RULES.tsv` Compliance & 22 Resolved Section-Level Stacks Tags

### 3.1 Explicit Rules Checked (All 14 Rules)
- **Active in `W3_BOOKS3_5` (4 identifier rules — ZERO quarantined IDs emitted)**:
  - **`004-01`** (`002-283`, Thuillier 2007): used verified DOI `10.1007/s00229-007-0094-2` and OA Regensburg preprint `Thuillier07_Regensburg.pdf` (`https://epub.uni-regensburg.de/561/1/10-2006.pdf`).
  - **`004-03`** (`002-279`, Kunz 1976): used verified Crossref DOI `10.2307/2374038`.
  - **`004-05`** (`002-127`, Włodarczyk 1997 TAMS, queue line 128): used verified Crossref DOI `10.1090/S0002-9947-97-01701-7` (`BLOCKED_PAYWALL`, AMS HTTP 403).
  - **`004-06`** (`002-142`..`002-147`, `002-247`, Włodarczyk 2005 JAMS): used verified Crossref DOI `10.1090/S0894-0347-05-00493-5` and OA `arXiv:math/0401401v1` (`Wlo05.pdf`).
- **Outside `W3_BOOKS3_5` (`004-02`, `004-04`, `004-07`, `004-08`..`004-14`)**: verified none of their quarantined strings or section tags appear anywhere in `SQ_W3_COMPARISON.tsv` or this report.

### 3.2 All 22 Section-Level Stacks Tags Detected in W3 and Resolved to Statement-Level Tags

| Section Tag (Queue/Chapter) | Stacks Section | Affected `sq_id` Rows & Chapter Sites | Resolved Statement-Level Tag(s) Verified in `oa_cache/W3/stacks/` |
|---|---|---|---|
| `0GS7` | §37.37 | `002-133` (`earlier_28_ov_j01.tex` L1171, L1762) | `0GS8` (Lemma 37.37.1) |
| `0G1D` | §10.152 | `002-133` (`earlier_28_ov_j01.tex` L1172) | `0395` (Proposition 10.152.1) |
| `0BXQ` | §33.27 | `002-152` (`earlier_29_ov_j02.tex`) | `0BXR` (Lemma 33.27.1) |
| `07GG` | §15.51 | `002-152` (`earlier_29_ov_j02.tex`) | `07GH` (Definition 15.51.1), `0AH2` (Lemma 15.51.14) |
| `07QS` | §15.53 | `002-152`, `002-242`..`002-246` | `07QU` (Lemma 15.53.2), `07QW` (Proposition 15.53.3), `07QV` (Lemma 15.53.5) |
| `01PR` | §28.27 | `002-152` | `01Q3` (Proposition 28.27.13) |
| `00NN` | §10.106 | `002-172`..`002-174` | `00NP` (10.106.2), `00NQ` (10.106.3), `00NR` (10.106.4), `00NU` (10.106.7) |
| `05DU` | §10.45 | `002-172`..`002-174` | `030Y` (Def. 10.45.1), `030Z` (Lem. 10.45.2), `00I4` (Lem. 10.45.6) |
| `030I` | §10.42 | `002-172`..`002-174` | `030O` (Def. 10.42.1), `030Q` (Lem. 10.42.3) |
| `02O3` | §30.19 | `002-192`..`002-196`, `002-242`..`002-246` (`22_canonical.tex` L1044) | `02O5` (Proposition 30.19.1) |
| `01XO` | §30.17 | `002-192`..`002-196`, `002-242`..`002-246` (`22_canonical.tex` L47, L1060) | `0B5U` (Lemma 30.17.1) |
| `01OF` | §31.33 | `002-192`..`002-196`, `002-242`..`002-246` | `0804` (31.33.2), `0805` (31.33.3), `0806` (31.33.5), `02NS` (31.33.13), `080B` (31.33.14) |
| `04QM` | §33.25 | `002-209`..`002-210`, `002-232`..`002-235` (`20_chain.tex` L468, `26_log.tex` L613); also `prior_070.tex` L248/L297 (`002-278`) | `056S` (Lemma 33.25.3); in `prior_070.tex`: `0B8X` (Lem. 33.25.8), `05AX` (Lem. 33.25.9) |
| `00S0` | §10.134 | `002-232`..`002-235` (`20_chain.tex` L782) | `07BN` (Definition 10.134.1), `00S1` (Lemma 10.134.2) |
| `00TH` | §10.138 | `002-232`..`002-235` (`20_chain.tex` L686) | `00TN` (Proposition 10.138.13) |
| `00UP` | §10.150 | `002-232`..`002-235` (`20_chain.tex` L852, L1705) | `00UR` (Lemma 10.150.3) |
| `01V4` | §29.35 | `002-232`..`002-235` (`20_chain.tex` L1657, L1664, L1997) | `01V8` (Lemma 29.35.3), `01V9` (Lemma 29.35.14) |
| `0H1G` | §37.17 | `002-232`..`002-241` (`20_chain.tex` L652) | `0FUE` (Lemma 37.17.1) |
| `035E` | §29.55 | `002-242`..`002-246` | `035P` (Lem. 29.55.3), `0C3B` (Lem. 29.55.4), `035S` (Lem. 29.55.11) |
| `01VG` | §29.38 | `002-242`..`002-246` (`22_canonical.tex` L1053) | `0892` (Lemma 29.38.7) |
| `038S` | §33.12 | `002-262`..`002-265` (`23_colours.tex` L1579) | `038U` (Lemma 33.12.2), `038X` (Lemma 33.12.6) |
| `00P7` | §10.119 | `002-272`..`002-275` (`25_lifts.tex` L375) | `00PH` (Lemma 10.119.13), `00PD` (Lemma 10.119.7) |

(Confirmed separately: `01VF` is already statement-level, Lemma 29.35.9; `01VU` is Lemma 29.40.5; `080L` is Lemma 31.35.2.)

## 4. Overlap with Existing `PROVENANCE.tsv`
- Cross-checking `RES_HUMAN_1/PROVENANCE.tsv` against the 107 unique labels in `W3_BOOKS3_5` yields **80** overlapping label-source entries (concentrated in Chapters 19, 20, 21, 22, 23, 24, 25, 26, 77.9, and 140).
- All cached arXiv/Numdam/author PDF SHA-256 digests (`AT17`, `Wlod20`, `DL98Arcs`, `EinMustata08`, `Samuel57`, `BGR14`, `BM07`, `Temkin11Stacks`, `Temkin17Boundary`, `CJS13`, `CPS26`, `Martinez26`, `Kedlaya12Witt`, `Kedlaya13Nagoya`, `Kedlaya15Errata`, `Brion26G`, `Grot34`) match bit-for-bit with `PROVENANCE.tsv` where previously recorded.
- **Gap closed relative to `PROVENANCE.tsv`**: 9 section-level Stacks tags (`07QS`, `01OF`, `00P7`, `035E`, `02O3`, `01V4`, `01XO`, `0H1G`, `038S`) appeared unresolved in existing `PROVENANCE.tsv` records; all 9 (plus 13 more in the remaining W3 chapters) are now resolved to statement-level tags in `SQ_W3_COMPARISON.tsv`.

## 5. Paywalled / Bot-Gated Blocker Inventory

### 5.1 Pure `BLOCKED_PAYWALL` Rows (11 Rows)

| `sq_id` | Label (`printed_num`) | Primary Source(s) | Verified Publisher URL(s) |
|---|---|---|---|
| `002-125` | `thm:c2-j04-descent` (79.9) | Morelli (1996), The birational geometry of toric varieties, J. Algebraic Geom. 5 (1996), 709-766 (MR1393264; doi:10.1090/jag/1486987) | https://doi.org/10.1090/jag/1486987 |
| `002-126` | `thm:c2-j04-toric-assembly` (79.17) | Morelli (1996), The birational geometry of toric varieties, J. Algebraic Geom. 5 (1996), 709-766 (MR1393264; doi:10.1090/jag/1486987) | https://doi.org/10.1090/jag/1486987 |
| `002-127` | `thm:c2-j04-toric-assembly` (79.17) | Wlodarczyk (1997), Decomposition of birational toric maps in blow-ups and blow-downs, Trans. Amer. Math. Soc. 349 (1997), no. 1, 373-411 (doi:10.1090/S0002-9947-97-01701-7; Rule 004-05 verified DOI) | https://doi.org/10.1090/S0002-9947-97-01701-7 |
| `002-128` | `lem:c2-j04-multiplicity-one` (79.8) | Cox-Little-Schenck (2011), Toric Varieties, AMS Grad. Stud. Math. 124, Ch. 11, Theorem 11.1.9 (doi:10.1090/gsm/124) | https://doi.org/10.1090/gsm/124 |
| `002-129` | `thm:c2-j04-descent` (79.9) | Cox-Little-Schenck (2011), Toric Varieties, AMS Grad. Stud. Math. 124, Ch. 11, Theorem 11.1.9 (doi:10.1090/gsm/124) | https://doi.org/10.1090/gsm/124 |
| `002-136` | `thm:c2-j01-good-chart-initial` (76.11) | Bruns-Herzog (1993/1998), Cohen-Macaulay Rings, Thm. 6.1.4 (doi:10.1017/CBO9780511608681); Cox-Little-Schenck (2011), Toric Varieties, Prop. 1.2.17 (doi:10.1090/gsm/124) | https://doi.org/10.1017/CBO9780511608681; https://doi.org/10.1090/gsm/124 |
| `002-137` | `thm:c2-j01-coefficient-family` (76.12) | Bruns-Herzog (1993/1998), Cohen-Macaulay Rings, Thm. 6.1.4 (doi:10.1017/CBO9780511608681); Cox-Little-Schenck (2011), Toric Varieties, Prop. 1.2.17 (doi:10.1090/gsm/124) | https://doi.org/10.1017/CBO9780511608681; https://doi.org/10.1090/gsm/124 |
| `002-153` | `thm:c2-j02-common-refinement-full` (77.8) | Kato (1994), Toric singularities, Amer. J. Math. 116 (1994), no. 5, 1073-1099: Thm. 3.2 & §§9-10 (doi:10.2307/2374941) | https://doi.org/10.2307/2374941 |
| `002-154` | `thm:c2-j02-local-toric-realization-full` (77.9) | Kato (1994), Toric singularities, Amer. J. Math. 116 (1994), no. 5, 1073-1099: Thm. 3.2 & §§9-10 (doi:10.2307/2374941) | https://doi.org/10.2307/2374941 |
| `002-175` | `lem:c2-j03-record-equality` (78.5) | Zariski (1940), Local uniformization on algebraic varieties, Ann. of Math. 41, 852-896 (doi:10.2307/1968864); Zariski (1944), Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45, 472-542 (doi:10.2307/1969189) | https://doi.org/10.2307/1968864; https://doi.org/10.2307/1969189 |
| `002-176` | `thm:c2-j03-convert` (78.19) | Zariski (1940), Local uniformization on algebraic varieties, Ann. of Math. 41, 852-896 (doi:10.2307/1968864); Zariski (1944), Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45, 472-542 (doi:10.2307/1969189) | https://doi.org/10.2307/1968864; https://doi.org/10.2307/1969189 |

### 5.2 `PARTIAL_OA_ONLY` Co-Source Blockers (45 Rows)
- **Encinas–Villamayor 1998** (*Acta Math.* 181, `https://doi.org/10.1007/BF02392749`): Springer/Project Euclid gate (`002-142`..`002-147`, `002-247`; 7 rows). Co-sources `BM97`, `Villamayor89/92`, `Wlo05`, `Kollar07`, `BM07` verified OA.
- **Bourbaki, Commutative Algebra Ch. III** (`https://link.springer.com/book/9783540642398`): Springer paywall (`002-168`..`002-169`; 2 rows). Stacks `0BXR`, `0EGH`, `077G`, `0307` verified OA.
- **Hartshorne 1977** (`https://doi.org/10.1007/978-1-4757-3849-0`): Springer paywall (`002-170`..`002-171`, `002-192`..`002-196`, `002-283`; 8 rows). Stacks & `EGA2` verified OA.
- **Kato 1994** (*Amer. J. Math.* 116, `https://doi.org/10.2307/2374941`): JSTOR paywall (`002-197`..`002-201`, `002-205`..`002-208`, `002-283`; plus pure paywall `002-153`..`002-154`). Co-sources `AT17`, `Niziol06`, `BM06`, `ILO14` verified OA.
- **Cox–Little–Schenck 2011** (`https://doi.org/10.1090/gsm/124`): AMS GSM 124 paywall (`002-197`..`002-201`, `002-283`; plus pure paywall `002-128`..`002-129`, `002-136`..`002-137`).
- **Sumihiro 1974** (*Kyoto J. Math.*, `https://doi.org/10.1215/kjm/1250523277`): Project Euclid bot gate (`002-219`..`002-223`, `002-284`; explicitly bypassed in Ch. 19). `Martinez26`, `AKMW02`, `BM97` verified OA.
- **Rosenlicht 1956** (*Amer. J. Math.* 78, `https://doi.org/10.2307/2372523`): JSTOR paywall (`002-228`..`002-231`; 4 rows). `Samuel57` & `BGR14` verified OA.
- **Bosch–Lütkebohmert–Raynaud 1990** (*Néron Models*, `https://doi.org/10.1007/978-3-642-51438-8`): Springer paywall (`002-232`..`002-235`; 4 rows). All 32 resolved Stacks tags verified OA.
- **Exposition-level co-source paywalls (`002-279`..`002-285`, 7 rows)**: `Cohen46` (`10.1090/S0002-9947-1946-0016094-3`), `Mat86` (`10.1017/CBO9781139171762`), `Kunz69` (`10.2307/2373351`), `Kunz76` (`10.2307/2374038`), `Tyc88` (`10.2307/2047146`), `Nagata62`, `Tougeron72` (`10.1007/978-3-662-59320-2`), `Popescu85/86` (`10.1017/S0027763000000246`, `10.1017/S0027763000022698`), `Artin–Rotthaus88` (`10.1016/B978-0-12-348031-6.50009-7`), `Lipman78` (`10.2307/1971141`), `Berkovich90` (`10.1090/surv/033`), `BH93` (`10.1017/CBO9780511608681`), `Abh56/56u/66` (`10.2307/2372519`, `10.2307/1970014`, `10.1007/978-3-662-03580-1`), `Kap42` (`10.1215/S0012-7094-42-00922-0`), `Zar40/44` (`10.2307/1968864`, `10.2307/1969189`), `Hir64` (`10.2307/1970486`), `CP08` (`10.1016/j.jalgebra.2008.03.032`, `10.1016/j.jalgebra.2008.11.030`), `Hir67` (`10.1215/kjm/1250524227`). Every paired OA/local source (`EGA2/4_2/4_4`, `Stacks`, `Elkik73`, `Artin69`, `Temkin08/11/13`, `CP19`, `ILO14`, `deJong96`, `Thuillier07_Regensburg`, `SwansonHuneke2006`, `Niziol06`, `KKMS73`, `Poonen93`, `EP05`, `Cutkosky09`, `KnafKuhlmann05`, `AKMW02`, `ATW20Weight`) is verified and hashed.

## 6. `NO_HUMAN_EQUIV_INTERNAL` Inventory (24 Rows)

| `sq_id` | Label (`printed_num`) | Chapter File & Lines | Nearest Human Backdrop |
|---|---|---|---|
| `002-131` | `lem:c2-j04-wall-crossing` (79.16) | `RES_HUMAN_1/chapters/earlier_31_ov_j04.tex:L890-894; proof L895-996` | Matsuki-Karu (2000, arXiv:math/0006038v1) & AKMW02 (arXiv:math/9904135v4) |
| `002-132` | `thm:c2-j04-preservation` (79.11) | `RES_HUMAN_1/chapters/earlier_31_ov_j04.tex:L586-592; proof L593-651` | Matsuki-Karu (2000, arXiv:math/0006038v1) & AMR99 (arXiv:math/9803126v2) |
| `002-148` | `thm:c2-j01-constructed-key` (76.13) | `RES_HUMAN_1/chapters/earlier_28_ov_j01.tex:L407-426; proof L1312-1395` | AKMW02 (arXiv:math/9904135v4 §§2-4) & AT17 (arXiv:1407.2629v4 §4) |
| `002-149` | `thm:c2-j01-toric-update` (76.14) | `RES_HUMAN_1/chapters/earlier_28_ov_j01.tex:L428-447; proof L1312-1435` | AKMW02 (arXiv:math/9904135v4 §§2-4) & AT17 (arXiv:1407.2629v4 §4) |
| `002-150` | `thm:c2-j01-cyclic-selection` (76.15) | `RES_HUMAN_1/chapters/earlier_28_ov_j01.tex:L449-469; proof L1436-1545` | AKMW02 (arXiv:math/9904135v4 §§2-4) & AT17 (arXiv:1407.2629v4 §4) |
| `002-151` | `thm:c2-j01-centres-off` (76.18) | `RES_HUMAN_1/chapters/earlier_28_ov_j01.tex:L523-541; proof L1638-1675` | AKMW02 (arXiv:math/9904135v4 §§2-4) & AT17 (arXiv:1407.2629v4 §4) |
| `002-162` | `thm:c2-j02-barycentric-full` (77.4) | `RES_HUMAN_1/chapters/earlier_29_ov_j02.tex:L99-120; proof L465-546` | KKMS73 Ch. II, Niziol (2006), Wlo03, ILO14 Expose VIII §3 |
| `002-163` | `lem:c2-j02-created-strata` (77.12) | `RES_HUMAN_1/chapters/earlier_29_ov_j02.tex:L467-479; proof L480-502` | KKMS73 Ch. II, Niziol (2006), Wlo03, ILO14 Expose VIII §3 |
| `002-164` | `thm:c2-j02-monomial-fan-full` (77.5) | `RES_HUMAN_1/chapters/earlier_29_ov_j02.tex:L122-146; proof L547-610` | KKMS73 Ch. II, Niziol (2006), Wlo03, ILO14 Expose VIII §3 |
| `002-165` | `thm:c2-j02-local-toric-realization-full` (77.9) | `RES_HUMAN_1/chapters/earlier_29_ov_j02.tex:L227-245; proof L743-1100` | KKMS73 Ch. II, Niziol (2006), Wlo03, ILO14 Expose VIII §3 |
| `002-166` | `thm:c2-j02-wall-side-full` (77.10) | `RES_HUMAN_1/chapters/earlier_29_ov_j02.tex:L247-284; proof L668-696` | KKMS73 Ch. II, Niziol (2006), Wlo03, ILO14 Expose VIII §3 |
| `002-167` | `thm:c2-j02-wall-zigzag-full` (77.11) | `RES_HUMAN_1/chapters/earlier_29_ov_j02.tex:L286-322; proof L697-712` | KKMS73 Ch. II, Niziol (2006), Wlo03, ILO14 Expose VIII §3 |
| `002-180` | `prop:c2-j03-arbitrary-pivot` (78.11) | `RES_HUMAN_1/chapters/earlier_30_ov_j03.tex:L181-195; proof L196-206` | Raynaud-Gruson (1971 Part I) & AKMW02 (arXiv:math/9904135v4) |
| `002-181` | `thm:c2-j03-step` (78.13) | `RES_HUMAN_1/chapters/earlier_30_ov_j03.tex:L217-225; proof L226-253` | Raynaud-Gruson (1971 Part I) & AKMW02 (arXiv:math/9904135v4) |
| `002-182` | `prop:c2-j03-boundary-interfaces` (78.16) | `RES_HUMAN_1/chapters/earlier_30_ov_j03.tex:L279-288; proof L289-300` | Raynaud-Gruson (1971 Part I) & AKMW02 (arXiv:math/9904135v4) |
| `002-183` | `prop:c2-j03-snc-step` (78.17) | `RES_HUMAN_1/chapters/earlier_30_ov_j03.tex:L302-312; proof L313-325` | Raynaud-Gruson (1971 Part I) & AKMW02 (arXiv:math/9904135v4) |
| `002-184` | `thm:c2-j03-bridge` (78.20) | `RES_HUMAN_1/chapters/earlier_30_ov_j03.tex:L376-382; proof L383-393` | Raynaud-Gruson (1971 Part I) & AKMW02 (arXiv:math/9904135v4) |
| `002-212` | `lem:c3-log-jets` (26.1) | `RES_HUMAN_1/chapters/26_log.tex:L20-22; proof L23-63` | AT17 (1407.2629v4), Wlod20 (2007.13846v1), ILO14 Expose VIII §3 (1207.3648v1), Temkin17 (0912.2570v3) |
| `002-213` | `lem:c3-log-grad` (26.3) | `RES_HUMAN_1/chapters/26_log.tex:L119-121; proof L122-137` | AT17 (1407.2629v4), Wlod20 (2007.13846v1), ILO14 Expose VIII §3 (1207.3648v1), Temkin17 (0912.2570v3) |
| `002-214` | `thm:c3-log-quot` (26.9) | `RES_HUMAN_1/chapters/26_log.tex:L236-242; proof L243-261` | AT17 (1407.2629v4), Wlod20 (2007.13846v1), ILO14 Expose VIII §3 (1207.3648v1), Temkin17 (0912.2570v3) |
| `002-215` | `thm:c3-log-tor` (26.10) | `RES_HUMAN_1/chapters/26_log.tex:L263-270; proof L271-285` | AT17 (1407.2629v4), Wlod20 (2007.13846v1), ILO14 Expose VIII §3 (1207.3648v1), Temkin17 (0912.2570v3) |
| `002-216` | `lem:c3-log-stalk` (26.13) | `RES_HUMAN_1/chapters/26_log.tex:L465-472; proof L473-516` | AT17 (1407.2629v4), Wlod20 (2007.13846v1), ILO14 Expose VIII §3 (1207.3648v1), Temkin17 (0912.2570v3) |
| `002-217` | `prop:c3-log-monomial` (26.15) | `RES_HUMAN_1/chapters/26_log.tex:L539-549; proof L550-592` | AT17 (1407.2629v4), Wlod20 (2007.13846v1), ILO14 Expose VIII §3 (1207.3648v1), Temkin17 (0912.2570v3) |
| `002-218` | `thm:c3-log-descent` (26.17) | `RES_HUMAN_1/chapters/26_log.tex:L616-618; proof L619-623` | AT17 (1407.2629v4), Wlod20 (2007.13846v1), ILO14 Expose VIII §3 (1207.3648v1), Temkin17 (0912.2570v3) |

## 7. Cached Primary-Source Manifest (174 W3 Local & OA Files)

### 7.1 Local Primary Books & Shared OA Cache Used in W3 (5 Files)

| Category | File | Bytes | SHA-256 |
|---|---|---:|---|
| `local_book` | `Valued fields.pdf` | 9,580,986 | `886a4afcf34c5a4d1b003831984212f85fc215527346b33e23e6ebc67eb3580c` |
| `local_book` | `KKMS_Toroidal_Embeddings_I_full.pdf` | 3,728,987 | `63f91be9e517ac62fd63a968a2b3ebe9f785f0741cf49f86bca9b6d253f63722` |
| `oa_cache_shared` | `Niziol2006_ToricLogBlowups.pdf` | 410,615 | `b22e9be85861759ab55efad8d43e6da40e063ee220ca46b385e0e6908d49e986` |
| `oa_cache_shared` | `Poonen1993_MaxComplete.pdf` | 338,644 | `4e6c0d968c3d10fab6cdf120fb4fea1e1541734b012397af735f5eee58de369c` |
| `oa_cache_shared` | `SwansonHuneke2006.pdf` | 3,521,018 | `a12705f066aee67648768bc37b58a37c661907dc3918a71974c1441bc551a18b` |

### 7.2 W3 OA Papers & API Snapshots (`oa_cache/W3/papers/`, 54 Files)

| File | Bytes | SHA-256 |
|---|---:|---|
| `AKMW02.pdf` | 451,510 | `55bbc2c58f29d4b9dbe965035f80f3844f6968eaf98076ac625132ac3b3977a5` |
| `AMR99.pdf` | 415,314 | `f8d6de590e469d568c3601d67958a4e2b177f5340beb8dee257fbca1d25bc521` |
| `AT17.pdf` | 661,004 | `d471338ce4c0f785e24fd8b7c63509eaeda45d2a95ba27e9ba134f4063fb3bc0` |
| `ATW20Weight.pdf` | 316,203 | `8707c3d6f77a68bd7aacce8ce878ae8e58c4274189c1b84cd1934a770196ea6c` |
| `Artin69.pdf` | 3,840,069 | `38beaf58d5c557675c3783b6f25a68cfb1bbdbec84882e996f9d7d4b4cc6b434` |
| `BGR14.pdf` | 207,523 | `d910800b29e323b7f2b0bbbd39d02690ae6a2aa963a67199b3897aebe7db630b` |
| `BM06.pdf` | 466,756 | `476dbf69e2a804b65396a8086bb2c6e48e9f884b1c2b8b074b53db67ddb2a824` |
| `BM07.pdf` | 316,042 | `5fb3846588234976bf8281f58a04f3755398457734189ddcc18a2d8c1318a463` |
| `BM97.pdf` | 316,665 | `df21a46219e040ff5489a640a761aedc3be2b88a0bce1720d843cd3665fc82bd` |
| `BMS19.pdf` | 1,447,143 | `285f7d2088607688365ca92222dcf44c0acd6c4788dd872fe6a6191b9c4e072a` |
| `Brion26G.pdf` | 675,040 | `ad14bf9dd5f97981f33113adfbe7fe2735bed0cae9cccb8b8a17f6b84e5d481d` |
| `CJS13.pdf` | 1,220,471 | `93844cc84ee1b23f1f505054867d3c9408999b304b73ee295db30126e33a4e35` |
| `CP19.pdf` | 2,445,503 | `4ef87334b650bb451b0e9801496dd7c95b361233ca3615b1c45e2bef50a3f9ec` |
| `CPS26.pdf` | 356,191 | `9921c15219fe7c116ba2b6f7162325014b50f9e434f69a9780bd2fc680d0878c` |
| `Cutkosky09.pdf` | 674,745 | `5f8628d855b0cd1d51757f72721384c1c2c78757c5defe60e5eead86575b3fba` |
| `DL98Arcs.pdf` | 281,907 | `b2374c2309126c184cbb6b7b82e4510b2cde9ff3d985325cd1dddd826f392613` |
| `EGA2.pdf` | 27,414,108 | `111834efffe9e90d068389d418f08925a82b4a54ae2957f080712d4180e032eb` |
| `EGA4_2.pdf` | 31,819,022 | `c3e960aa1c5c37046e8892d8a3cac098e2738164136b5cdaa5d5d893f89931da` |
| `EGA4_4.pdf` | 49,852,990 | `b4277fb99c6edf8feec5b01f54368e4b8521bcd52871316c0edf6ff4ae69389e` |
| `EinMustata08.pdf` | 502,539 | `81c7935d9a34d0663f17d0f3f638d8014f96fae1989f340e1befe61a4802dcde` |
| `Elkik73.pdf` | 4,288,403 | `74ddbf6a04ca9fb4e6b9ef0da537231045a293d56242571749cda079349d40c5` |
| `Greenberg66.pdf` | 742,229 | `ff082e14996305ba987848c6827643342a5f1683e6947b17eef7993429260ac7` |
| `Grot34_SGA7_ExpI.pdf` | 84,513,436 | `f23cdc69dba962013edd3420e8f44c76ad7913c6e4b5688f21b8a9b24494c86b` |
| `HJ24.pdf` | 370,285 | `c90cfb034fc8ef86513cd5d56813b91aa3b6231085d583fdf825dd2acc0644b7` |
| `ILO14.pdf` | 4,225,975 | `18a6193d6b71ff5ac91eae4443e1c8a54ab8f27f2173fda200d4bec547e3644a` |
| `Karu05_LocalStrong.pdf` | 140,254 | `a7fb769b02da42b3841b59d1b9586461fdb85baa0be708d0f31aa87de6a44984` |
| `Kedlaya12Witt.pdf` | 499,924 | `b6408a3e6e55ff6051e18c3d7b1f49e9986a54e02d674c7dbbaa89050c613ede` |
| `Kedlaya13Nagoya.pdf` | 577,461 | `54d2dcd82c6657220ca9521abce9fa64728e88f30038799489699def158f4160` |
| `Kedlaya15Errata.pdf` | 82,227 | `fd4885bedd6337b791851ba486d7ab3d99372a9ec87fa86bb46d21369d20bd1e` |
| `KnafKuhlmann05.pdf` | 236,617 | `0fe1b8680513ab583be572bea69e0fe855e5b4c03a417ed1d627db0846ebc49c` |
| `Kollar07_Seattle.pdf` | 742,087 | `b4d7f612cab880d7b7ad5e805ec386f99a3d604944648d6bd11c2a850e97b537` |
| `MO248065_a.json` | 67 | `915359ee947daefe2659c6d37ac6f348fbc5d48f9af699c024f671bce6b076a4` |
| `MO248065_q.json` | 1,528 | `766e7e1139b0bca3c07a567086f043a3d6b58047331ecd334c46f644d629a1a6` |
| `Martinez26.pdf` | 492,261 | `c897ced54b22783863e50855b06d900fdbcad20823572ecb4fb641d664568b4b` |
| `MatsukiKaru00.pdf` | 65,578 | `79769438d7ff366abe065e48378bc208c629e59789984c7a4a9a82b1f7865222` |
| `RaynaudGruson71_GDZ.pdf` | 29,396,322 | `623b5e4f7182dc04bfa537ef2f656c979fcd93f7b08b179607e3cdfaab0a2a58` |
| `SW20.pdf` | 1,695,564 | `225505171ef809aa0070c023c881ff1da844923775f2d631474c0b42eea4bffc` |
| `Saito22.pdf` | 288,638 | `c43e8cf3ace4fc328b12cf7dddb0714eaffe4dca6b5bb14ee6c2bb96d2b566e3` |
| `Samuel57.pdf` | 1,426,088 | `0937d67ab04e93a50d5138b78a85631ad084fdc1ed3c12471fb90cbd4b2c0a78` |
| `Scholze11.pdf` | 648,255 | `065441a872c5861560014f5c7675fdd4606b5796684f6a829747f01afee18e7b` |
| `Tak26.pdf` | 343,182 | `3e0a9f7fd332e458c15cec8fac4e3cd100d291657d724246061fd3fbfcce9e0f` |
| `Temkin08.pdf` | 417,738 | `c62cdd3884756d303dfe905aba19bde837e735a0445654bb6b4ea6f33220f426` |
| `Temkin11Stacks.pdf` | 394,994 | `0c5e2f27ff35a48d605ab1573b9acb027b4fd550574855417e643d24336b5cc3` |
| `Temkin13.pdf` | 721,758 | `507d1b37351d176a8a016ab8a9fd05ac315ed85533a80ff1fb5dc7caf32c4f8b` |
| `Temkin17Boundary.pdf` | 466,474 | `3107b0f63323231ff45eba612c8d8bdd02770837193ce30adc16a9afdd8921ce` |
| `Thaddeus96.pdf` | 394,778 | `625f6dbd0c07a6e0db1c448c48be7419b2b500e9587395939e274fd9bfbc3084` |
| `Thuillier07_Regensburg.pdf` | 367,862 | `b7677897abebddb3fce6eabc6f034061e0ebb0e3f73f23983cc4d2bd9dd38a7e` |
| `Villamayor89.pdf` | 2,899,583 | `3d0b98a51d764a62cc422a75c449c2074529008098868805c214b529051991d1` |
| `Villamayor92.pdf` | 5,447,427 | `0a915ab02c23c9accddece642aa409e3c6a6e401d1914da4015ad0f4fbebe996` |
| `Wlo00_cobordisms.pdf` | 213,771 | `ac86c460c3a039284565630ef63a77028af53a71697d4d0deb356574d2b3aa9c` |
| `Wlo03_toroidal.pdf` | 938,326 | `2f7a0bce5871db86bf84f54c4562fc053c53a4313180a6eecb66587d21e4fcfe` |
| `Wlo05.pdf` | 438,468 | `40ae1c6d294838c7dc820ea6e377b117f29700cab98b8998b3dec053c8f7d8fc` |
| `Wlod20.pdf` | 887,813 | `5fe055dfab628d6636212f3a385139c00987228df8a4c8eabaa3a8ffdc8ec425` |
| `deJong96.pdf` | 5,538,966 | `9e4e7dab2525e9a0fb0820752434c5a168914873b6118f5a967fcccae257ffb7` |

### 7.3 W3 Stacks Project HTML Cache (`oa_cache/W3/stacks/`, 115 Files)
- Cached 115 Stacks Project HTML pages: **81** distinct statement-level tags hashed directly in `SQ_W3_COMPARISON.tsv`, **12** auxiliary statement-level tags inspected during child-tag disambiguation, and **22** section-level HTML pages fetched during audit to verify exact child lemma/proposition mappings (zero section-level tags remain in `primary_url` or `source_sha256_or_blocker` of `SQ_W3_COMPARISON.tsv`).

| Stacks Tag File | Bytes | SHA-256 |
|---|---:|---|
| `Tag_00I4.html` | 13,786 | `d60f3a8b13d52904208603406f137f3a9b5c98883dcc163dfa9bb305bacc96b4` |
| `Tag_00IA.html` | 17,438 | `907597decfd295ba0cab7f6622d76d2a4ee8bbb8e4e3de11cd59a18a54b3024d` |
| `Tag_00KQ.html` | 19,259 | `b78f985c922ea320bc89848fb965b0d67af935eb5466a9fb2b2cacf9d7e1c703` |
| `Tag_00MB.html` | 14,434 | `9579802a5e169a915c48b9c528fbb9485cc5f05be50b932baedc8093d62e6804` |
| `Tag_00NN.html` | 25,944 | `98cac08d411f940ceaee0a20c0d0c108565b76ccc1895facd305b0ff2af284cb` |
| `Tag_00NP.html` | 15,558 | `5e8fc76f202b603711e5dcd02dbfe673b7452a02be4fed0320e35468e5a60ccd` |
| `Tag_00NQ.html` | 14,315 | `28e8c01c12a52b05820c32d5a1dfc3f5f8d4e79776d2507b5588bcee0f4ffeac` |
| `Tag_00NR.html` | 15,057 | `8e1ebcb63613a9a84ea1729bd62bf7ce31027ee174aba08eb4eed6ab5d543b43` |
| `Tag_00NU.html` | 14,281 | `a93a14b65e8e5dad9a0e9f257992821aac91a661edcad6708c05460cf515f718` |
| `Tag_00OF.html` | 14,462 | `cc436974bcce27f95101f0791f2ea577b4edddfb0313a8298a2cb735875bdce2` |
| `Tag_00P0.html` | 14,388 | `33fc37cc97da399f7291bc847556cdea4ab32ac33a7b89a1e37f8d5bd5e3416c` |
| `Tag_00P1.html` | 17,030 | `fbabd508c1f6fc86006f7776cef6dae5057f257e6791d907714ac4e3a77e6cf2` |
| `Tag_00P7.html` | 35,535 | `5f24a81dc24aa42a0cf20ffedf07119f0e08e522ec0eef31102d26f3ec0e2291` |
| `Tag_00PD.html` | 19,156 | `12181c194ad1effb460160b232382e942ac9c4c83dce3ea864a5518c0c21707f` |
| `Tag_00PH.html` | 14,432 | `d2b492e91845f8ff5363b089439c644e665c982c0494b65b33c8d5ab7b812531` |
| `Tag_00S0.html` | 53,919 | `d7be602b1ff3264bdcb438faeae911676d6aa39e6bd039e1f67d099ca797ff99` |
| `Tag_00TH.html` | 40,828 | `ce69c0d51da3494a3590c7e6858cd4515a763ee0c3fe8b9c83dab4e3f206c5aa` |
| `Tag_00UP.html` | 22,832 | `4682412fb4382fdc578fddc8453a98669e61e5a05cb048b07866830e29adbd8b` |
| `Tag_00UX.html` | 16,825 | `ce01be6ac6d176378c10a7bea6e1b8cb1f4bdf6119d69a71f1358a76b963da3e` |
| `Tag_01OF.html` | 42,047 | `3365721a3d34ee99480b9ff60fc454cce600ee4e01393c67df52b58ae80f45ed` |
| `Tag_01PR.html` | 48,192 | `10e5729facc1f46a826ad3adad02c107aa2d7aec3f87b7650122c46c5d9a59c1` |
| `Tag_01Q3.html` | 28,911 | `5211e2d8b963df3ecf95b8c2ab886b59f05e30786833a5a7457cbe6076e8df7d` |
| `Tag_01V4.html` | 41,298 | `4327b0dc32a5b7a4fc554e6587f0d622d978e306bba4d2783a8aade3704aa3da` |
| `Tag_01VF.html` | 13,807 | `e6a35b63906c70d8e141c599ac71f57e25d1ebfb0bd7a3a770a2015ccddbf365` |
| `Tag_01VG.html` | 32,047 | `2156fd5102e7f7f0d5f5ead97894a05a5e27141f9d21ce749eeeeea2da589d48` |
| `Tag_01VU.html` | 14,769 | `fbf730a270f64af47051adaa200f1abe84c9af0e236458083721c9e10dd0d863` |
| `Tag_01XO.html` | 31,359 | `228441d6596bc461fee9a764cd32c9dd9424b18d48ddb2e31ff5346e6d894312` |
| `Tag_023N.html` | 23,213 | `b8d9a77257d45cfdf1068727990ce4b697f54f311b97b80511c9ed85a5f37cbd` |
| `Tag_02KH.html` | 23,224 | `9da5d88e9ba6915ffdea0b6191750eb65dcc108799c35dc54f4f9bad1fc29777` |
| `Tag_02L4.html` | 13,950 | `db39e2b79aaa34921ca3e3d7cb4c2f59c6165b6b84dcb3c22b850fdf713163f6` |
| `Tag_02NS.html` | 14,849 | `4c0caecbbad4af37a85a806089ac6f33b5ab44aa3974ba5e4bffa934149547e3` |
| `Tag_02O3.html` | 23,548 | `ce0b5617576dbec3ff067a98e5f6b4316a4bdc98264f9efe4e7a2af3526bfcf4` |
| `Tag_02O5.html` | 20,206 | `4ae14d8c651b49563d4e75d7807c3be2fbb93317c594b372b768df0bb4e8c5c8` |
| `Tag_02V4.html` | 16,661 | `914ffdcd1869ab15675f8be3d37858d08eef4b167466cad358076710ef9593b3` |
| `Tag_02VL.html` | 14,248 | `e3e2e09062e4e755c61ffbba61c1d453266de9f1230439a8138cba61f1baf4f0` |
| `Tag_0307.html` | 15,037 | `bc6e3834818d6bb0cd6df617e061be2cea5fd79292872e5f2d0a1102ba8c27b2` |
| `Tag_030I.html` | 21,458 | `65649ec7bd51872474477e1a6e095ea9de5b12e9ccfa2f37758625219bfe530f` |
| `Tag_030O.html` | 13,911 | `bf87cc238e85c3d3591f9d22a56714ab4ce87196093c344b02ee7c1f24e6cb3f` |
| `Tag_030Q.html` | 14,174 | `61fc6de39e0c3bd4603a9d35e471c536fe208967de678a77996a568f8eacc880` |
| `Tag_030V.html` | 15,618 | `4b23d12085c45247c0f0b81758a9ff759825439542a8880c5206be13f28742fe` |
| `Tag_030Y.html` | 14,188 | `60f1491450f58a28e8258304cc56481525351e7d733ee6beb98e23fa2ef58c0b` |
| `Tag_030Z.html` | 13,849 | `529a532939818891ffed5ffe095a1c72ad58cdba1fcfae7880c3e213fdfb229f` |
| `Tag_031E.html` | 14,238 | `470505ed171eae8b9ca4345a0aa8d13879206c72aa5a391dae419418c942c02b` |
| `Tag_032A.html` | 17,526 | `64908f97f4f655771b34e21058ea92a979cc8971c2a57da3dbcafb7d7eaddc2a` |
| `Tag_034F.html` | 14,832 | `94baa40604d5e4bc276cfff75bec32ee1ae904a6cc0bd628f21f16f50465e86d` |
| `Tag_035E.html` | 36,217 | `20357ace07393c1fb4768b56283825c4eefb16c06abd8135350ac0e93dd91f44` |
| `Tag_035S.html` | 14,751 | `bde1726812d3ba4de42e4e31ef36d984b91ea5276ac35ca490a1f1c50f8a3fcc` |
| `Tag_038S.html` | 25,676 | `236725ca1108da36383aa1d4ff30f864440f4987ab73ef001c53f62f72378e7f` |
| `Tag_0395.html` | 24,349 | `d27edabb352940c9ebb51aa7df90e3554dba5910d4096fd74fa5d20bb5159be8` |
| `Tag_03GG.html` | 16,156 | `8be66334350887b0ab218a8a2a1614fdaa6ee7fd6e4d28fc028505fae6fa7a33` |
| `Tag_047P.html` | 14,023 | `6e89b3065a5bea9af0ef75e9c12e1964f12d9b844a95a78063321697a8c09413` |
| `Tag_04KT.html` | 16,320 | `6acedc31c525c38080a11b0f5e43bf9aea0f227d42ab17039b2a99c33b1f7e82` |
| `Tag_04QM.html` | 27,952 | `a2ca1cc791459393ec97ca9e1f48560723dcbec8822281f0338f5b58c72e8a4a` |
| `Tag_051S.html` | 15,452 | `3fa85ba1b87d0e427bad6881eb82c2d7a01185eafa0019731b4819a0030870b8` |
| `Tag_056G.html` | 14,003 | `c9dea55de2297a5cb000e0357955949764020f9f061e62e8e804e6afc5fa8bc8` |
| `Tag_056S.html` | 14,471 | `cb5683e695bbbdac2d55d01a78cc46bc0556bf9f3860b716aa048110ec2df881` |
| `Tag_056V.html` | 16,520 | `dea6682261dd2ffaf349ff96e2645cdebaad34e8a86792f968e02f89282890f2` |
| `Tag_05DU.html` | 17,794 | `c950cc296ab12546506977311b83b3e135f9f921a498797b844700121a2a1f42` |
| `Tag_077G.html` | 16,681 | `1c7b66750098f4881f711f47e5c210a0f33e7a3e7fad09cddd4acf6520ebef8c` |
| `Tag_07BN.html` | 14,342 | `8afc0c4c897a223fa292eb8b47db65387ee13a2f86b90f8ef9946fef44b7fa38` |
| `Tag_07C1.html` | 15,868 | `5d59484a8d46f4c3e789cef42c890706c99c52221f1c4b50feefb4ad132bf55c` |
| `Tag_07GG.html` | 46,630 | `26c7632a0f2ae5ffa446d34572fb896319003b416f0f686a7d146bc236018f66` |
| `Tag_07GH.html` | 13,358 | `ae857cc2f88fc6d626e887dbab474ad19695224f1ff175fe8a9e4c82c17f533b` |
| `Tag_07QS.html` | 20,623 | `719094ee28bf5a8c012ab9cbac9309865bb120a3a136ef8f34c5c423a39a05a6` |
| `Tag_07QU.html` | 14,030 | `9711b5accbffdd8e894e91e400627b690b2fe12157365cdd8e8d012da3fc5de2` |
| `Tag_07QW.html` | 14,565 | `f9fdb930c86f69ab8c7cab3f9512ca818ea5088aefd8ac173ad05656f64cd993` |
| `Tag_07Z8.html` | 16,297 | `2b68d3167de98615d38deeb94301526fd36098e76670f97ddc86c76b6cea2716` |
| `Tag_0805.html` | 15,195 | `68335ca2ba9f7be67d21f84a1d5dfaf4a54c5b8fa32fe9bd4d6deae526b717fa` |
| `Tag_0806.html` | 15,450 | `e6386d2a7ccbf5acae21e3206375bf9b5154f151518fbdec18d5a5cbfbbf9628` |
| `Tag_080B.html` | 18,228 | `9f08a2895dfe3aa950e28e159ba8bfd2912e0a18f31ac1cee283707144da3efa` |
| `Tag_080L.html` | 14,487 | `df7a3fd02a138990f9e630bd66e9e162feb548320b285e44953d3e58acddec74` |
| `Tag_0904.html` | 14,542 | `45c7cce818d11134109c43012eaad194f2003996e8bf55b6c6e0cc1b434fb7d4` |
| `Tag_0912.html` | 18,047 | `f3b592632aa48a5c0d4952f7bc3b7ccab8d165213e8894691078fab3b3aa6ccf` |
| `Tag_0AFS.html` | 14,124 | `b87a3b180fd468914b8d74516dde72cc5a785d51ee4c36a495da50ecf2d6d55f` |
| `Tag_0AG0.html` | 15,949 | `785af7cb4e040abda98bcbe4414785a4c2367059925a01b6d5524c44455008b7` |
| `Tag_0AH2.html` | 15,788 | `6c715143f9f75ab436e6aefe222d7d24b503f9abf6e3fae0821dda76a293304a` |
| `Tag_0BFK.html` | 15,169 | `d9efd8fc1dacf182fba776f6efb1b6fadac99dfdbc4d224325bd7b3f771dbdd2` |
| `Tag_0BXQ.html` | 25,115 | `7fc401b609392d9dc1bf78bdd534a1dc0bf40fcbe6ddc2d97d15795a5b191737` |
| `Tag_0BXR.html` | 15,238 | `342e114b06193e6f2d576438f2bd2ebba693a3d0e78bc0444899c4471b7f663c` |
| `Tag_0C0S.html` | 15,884 | `d9968d0ab1375d148b4d9ce9798ee7464852085dcc1ffe56ea4ed51b60adc1eb` |
| `Tag_0C22.html` | 14,311 | `73672c96b88f762ee0b3b40967dfcfa60f19d89ea75bb815108305271524d0cf` |
| `Tag_0C23.html` | 13,824 | `01c7f466dd407d0f61465957cc261d9294818695ddf98caf87523639a86e6270` |
| `Tag_0C4P.html` | 14,267 | `b4c36fb961dad8d4ebf8811efe5a441a2a213f2b3f86f79c796ea67decc3561b` |
| `Tag_0EBS.html` | 15,134 | `51ddcf5c5ba90d728d49d5aa13ec5ad1eadd7353b997bd4634c6f5d2eef6be61` |
| `Tag_0EGH.html` | 14,673 | `e5eadc079bdc77c79f7f8a2973ff4629b88b2e8891bbd0ddf18879cff33598d8` |
| `Tag_0G1D.html` | 28,716 | `3118db2b66ab724d1f707e9318e60b7c6303908e4642a48b1315a0b6d138cd76` |
| `Tag_0GS7.html` | 18,022 | `670d298ca35c4f3c80b3720d0d27893dc5fea4cf138af359adc6b1a94c858933` |
| `Tag_0GS8.html` | 14,540 | `15f2548633d9c0d75049cf1057ed91724801009bcd8c9b6b44bb2198f3964856` |
| `Tag_0GS9.html` | 16,002 | `56cf6016cf5cd61ab4c583db037519c5a0dee1efba3ab2fddcd56309f4db6673` |
| `Tag_0H1G.html` | 20,545 | `c9d43e53cdabab9de4f8a8511366febab587a07e1b6e4100ed492d04640696c5` |
| `tag_00S1.html` | 23,313 | `632af1ae919b419095154306fdc6d2084321f57a13cf4e0c3a717119f27df83e` |
| `tag_00TN.html` | 14,215 | `eea5a1577ba501ec6034afba002ad51f6e67f07a92a84f4d0118475481b63f27` |
| `tag_00UR.html` | 14,403 | `4e0254efa94babf1312aae901b52c1ae61c306e9fc97a13b07b1852f10b84915` |
| `tag_01OG.html` | 15,532 | `52cca85fab9c81e14da99de0b138b8dbb14220df80b246ca1c50fec9165df3ec` |
| `tag_01V8.html` | 16,104 | `7226bf5d2f1fcb17b6e79da005dd36130d6ff93c3a0302a248e62fc00723deea` |
| `tag_01V9.html` | 18,356 | `8a6a1a6f070f96bf2e8769c1b346686d11daef60d6b6c7a36b5d076a26f07a4a` |
| `tag_01VH.html` | 15,760 | `1d6c650a7b96cfaaddaf5d227f6d6fbc27e8d06dbe86dcbb12ca9b80d113ad7c` |
| `tag_01VK.html` | 14,975 | `8e2c6cc6467420242c754bfb8acc22362dd75a98e1d4ea6a5cd8c7ef65445aaf` |
| `tag_02NN.html` | 13,976 | `e8a0444025bf3765e5f300e4ec386bdb994c29f6984d19597536b0b7c88f37a6` |
| `tag_02OS.html` | 15,913 | `662c3ec74e800c90cac065421339cf462a25c8ed2cc0cd25ec4fc6cfaf5a3443` |
| `tag_035N.html` | 14,673 | `140c0cd1df5b51074ffc4591e3bd76c76f1d6d98d52021ae92d4304837c29c03` |
| `tag_035P.html` | 16,334 | `0047a120656803f3c3b9b857c52136cc3f14016e385e67bcc1532e4a905d011e` |
| `tag_035Q.html` | 26,531 | `5e61b2665633f37a030a1848e08311c12ac0cc65f29292be7120c95cc56b86d1` |
| `tag_035R.html` | 14,075 | `67bc2b6b75a75a10136343533c60085038883c47a21f1b8e838eca5bb6dad850` |
| `tag_038U.html` | 15,199 | `335eb435eda516c2324374be3901eb711365dd3cde1b366e3f6532aec1135052` |
| `tag_038X.html` | 16,465 | `7c0fdb2d57f8ae7b9025df124163765d2bc99a3381c11bc5941927754dd31574` |
| `tag_05AX.html` | 14,144 | `fd9ec885b760c39c2991cb7c373b059488f06bfddeaac3a9eddfa23c1bc0cede` |
| `tag_07QV.html` | 14,433 | `55fba694608fe9d0f076284dab82f15501e4502264611bce395395cc3e70e19f` |
| `tag_0804.html` | 14,938 | `18272df961b4c14f765c860ddb147d6ba33c06cdbefd3fc98e05b1d092aa9c0b` |
| `tag_0892.html` | 16,564 | `e3f876a9219fe22371d04c1373ef07f3663aa736ddf37dc1297c4cff02dd3be0` |
| `tag_0B5U.html` | 16,189 | `211b92783fcbed343d46167521eb769787e0c25d77901682f9f7fb5fb51a0350` |
| `tag_0B8X.html` | 14,662 | `51c2015881aea1f64a5d0fb6199a6d7e3689be02e062f9c58ea166c3141184e2` |
| `tag_0C3B.html` | 21,033 | `2b1c120c3170e8fc0eb9cf5a767d1ab1dc1f10352750ac9027494a7666463697` |
| `tag_0C4K.html` | 14,389 | `441e44c5d503eedd1cfb8540b8704108838daa9c52b7bc5fdbe3f90f9f97b335` |
| `tag_0FUE.html` | 16,857 | `58c06100b59c6f7d1bbd6bb749837aab5f3bd07bd4eb9d1b397f75280586bb91` |
