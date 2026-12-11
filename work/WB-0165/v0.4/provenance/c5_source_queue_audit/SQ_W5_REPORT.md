# W5_BOOK6 Primary-Source Provenance Verification Report

## 1. Scope and Summary Counts

- **Queue slice**: `SOURCE_QUEUE.tsv`, `track == 'W5_BOOK6'` and `comparison` starting with `'Open.'`: **132 rows** (`002-421` through `002-552`; 86 proposed `uses`, 46 proposed `idea`; 83 unique labels across 19 chapters in `RES_HUMAN_1/chapters/` plus 11 `Part3-Bib` entries in `res-semistable-reduction-2026-12-08.tex`).
- **Output TSV**: `SQ_W5_COMPARISON.tsv` (132 rows, 12 columns, exact `SOURCE_QUEUE.tsv` order).
- **Tome coverage**: 100% of statements and proofs for all 83 chapter labels and all 11 `Part3-Bib` citation sites were read directly from `.tex` sources with exact file and line spans recorded.
- **Primary-source coverage**: 54 OA primary files fetched to `oa_cache/W5/` (50 cited in the table below, including 6 scanned GDZ journal volumes visually verified at exact theorem pages, plus 4 inspected and ruled out as edition/content mismatches: `GabberRamero_0002064.pdf`, `GabberRamero_0409584.pdf`, `Kedlaya_9810142.pdf`, `Kedlaya_1508.01836v3.pdf`), 95 Stacks Project HTML pages cached in `oa_cache/W5/stacks/`, plus 7 local/shared-cache books (`Valued fields.pdf`, `KKMS_Toroidal_Embeddings_I_full.pdf`, `BGR1984_NonArchimedeanAnalysis.pdf`, `Bosch2014_FormalRigidGeometry.pdf`, `Niziol2006_ToricLogBlowups.pdf`, `Poonen1993_MaxComplete.pdf`, `SwansonHuneke2006.pdf`). Every file has a recorded SHA-256 digest.

### Status Breakdown (132 rows)

| Status | Count | Meaning |
|---|---:|---|
| `VERIFIED_MATCH` | 6 | Tome text and all primary sources on the row read and verified; exact locator, hypotheses, and role match. |
| `VERIFIED_QUALIFIED` | 61 | Tome text and all relevant primary sources read and verified on disk; concrete qualifications recorded (role downgrade, indirect dependency, section-to-statement Stacks tag resolution, wrong in-tome hyperlink, over-bundling, or char-0 hypothesis gap). |
| `PARTIAL_OA_ONLY` | 45 | Tome text and all OA/local primary sources on the row verified with SHA-256; one or more additional primary sources named on the row are paywalled, HTTP 403, or bot-gated (exact clickable publisher URLs and blocker codes recorded). |
| `NO_HUMAN_EQUIV_INTERNAL` | 20 | Purely internal anonymous-proof construction with no direct external theorem equivalent; nearest verified human backdrop recorded. |
| `BLOCKED_PAYWALL` | 0 | All primary sources on the row paywalled/blocked. |
| **Total** | **132** | |

### Role Transitions (`proposed_role` -> `verified_role`)

| `proposed_role` | `verified_role` | Count |
|---|---|---:|
| `idea` | `idea` | 40 |
| `uses` | `uses` | 27 |
| `uses` | `idea` | 25 |
| `uses` | `internal` | 14 |
| `uses` | `uses (indirect)` | 8 |
| `idea` | `internal` | 6 |
| `uses` | `none (over-bundled)` | 2 |
| `uses` | `uses (indirect: Marker); idea (Kaplansky, Kuhlmann)` | 2 |
| `uses` | `uses (00KV); idea (ALPT)` | 1 |
| `uses` | `uses (Marker); idea (Kaplansky, Kuhlmann)` | 1 |
| `uses` | `uses (Stacks 0806); idea (de Jong, Swanson-Huneke)` | 1 |
| `uses` | `uses (Stacks); idea (Ambro, KKMS)` | 1 |
| `uses` | `uses (indirect); idea (KKMS, Swanson-Huneke)` | 1 |
| `uses` | `uses (indirect: AT17); idea (ALT, HPPS, Liu21, Tem17)` | 1 |
| `uses` | `uses (indirect: Stacks 0806); idea (de Jong, Swanson-Huneke)` | 1 |
| `uses` | `uses (via 37.1); idea (Swanson-Huneke)` | 1 |

## 2. Audit of `MESSAGE004_RULES.tsv` (All 14 Rules Checked)

- **Rule `004-02` (`002-444`..`002-446`, lines 445–447)**: Quarantined `[Rule 004-02 blocked arXiv ID]` is completely absent from `SQ_W5_COMPARISON.tsv`. Replaced with published `doi:10.1515/crll.2000.018` (*J. reine angew. Math.* 519 (2000), 73–95) and verified against the author's official arXiv upload `arXiv:1408.3329v1` (cached in `oa_cache/W5/GrosseKloenne_1408.3329.pdf`, §1.1–1.3 & Props. 1.13–1.14).
- **Rule `004-08` (`002-433`..`002-435`, lines 434–436)**: Section tag `00U0` (Section 10.143) resolved to exact statement tags `00U1` (Def. 10.143.1), `00U2` (Lem. 10.143.3), `00U3` (Lem. 10.143.4), `00U4` (Lem. 10.143.5).
- **Rule `004-09` (`002-424`, `002-425`, `002-427`..`002-429`)**: Section tag `08PL` (Section 92.3) resolved to exact statement tag `08S9` (Lem. 92.3.4).
- **Rule `004-10` (`002-424`, `002-425`)**: Section tag `08QL` (Section 92.6) resolved to exact statement tag `08QQ` (Lem. 92.6.2).
- **Rule `004-11` (`002-424`, `002-425`, `002-427`..`002-429`)**: Section tag `08R4` (Section 92.9) resolved to exact statement tag `08R5` (Lem. 92.9.1).
- **Rule `004-12` (`002-424`, `002-425`, `002-427`..`002-429`)**: Section tag `08R6` (Section 92.11) resolved to exact statement tags `08RB` (Lem. 92.11.3) and `08RA` (Lem. 92.11.2).
- **Rules `004-01`, `004-03`..`004-07`, `004-13`, `004-14`**: None of those lines fall in `W5_BOOK6`; verified zero occurrences of all quarantined DOIs/arXiv IDs across `SQ_W5_COMPARISON.tsv`.
- **Bonus section-level Stacks tags caught and resolved beyond `MESSAGE004_RULES.tsv`** (11 additional section tags in W5 rows/tome text):
  - `08QR` (Sec. 92.7) -> `08QX` (Prop. 92.7.4)
  - `08QY` (Sec. 92.8) -> `08R2` (Lem. 92.8.4), `08R3` (Lem. 92.8.5), `08SF` (Lem. 92.8.6)
  - `0G1A` (Sec. 10.144) -> `00UE` (Prop. 10.144.4) and `00UB` (Def. 10.144.1)
  - `07QS` (Sec. 15.53) -> `07QT` (Def. 15.53.1), `07QU` (Lem. 15.53.2), `07QW` (Prop. 15.53.3), `07QV` (Lem. 15.53.5)
  - `07GG` (Sec. 15.51) -> `07GH` (Def. 15.51.1, G-rings)
  - `035E` (Sec. 29.55) -> `035P` (Lem. 29.55.3), `035Q` (Lem. 29.55.5), `035S` (Lem. 29.55.11)
  - `00I8` (Sec. 10.50) -> `00I9` (Def. 10.50.1), `00IA` (Lem. 10.50.2), `00IC` (Lem. 10.50.3), `090P` (Lem. 10.50.11)
  - `01OF` (Sec. 31.33) -> `01OG` (Def. 31.33.1), `02OS` (Lem. 31.33.4), `0805` (Lem. 31.33.3), `0806` (Lem. 31.33.5)
  - `00PI` (Sec. 10.123) -> `00Q9` (Thm. 10.123.12)
  - `03GC` (Sec. 10.147) -> `03GE` (Lem. 10.147.2), `03GG` (Lem. 10.147.4)
  - `00NN` (Sec. 10.106) -> `00NP` (Lem. 10.106.2), `00NQ` (Lem. 10.106.3), `00NR` (Lem. 10.106.4), `00NU` (Lem. 10.106.7)

## 3. Key Verification Catches

1. **Wrong in-tome Stacks hyperlinks (section tags linked with statement labels)**: (a) `33_wild.tex:27` (`lem:c3-wild-scale`, `002-458`) writes `Proposition 10.144.4` but hyperlinks `tag/0G1A` (Section 10.144) instead of `tag/00UE`; (b) `40_descent.tex:752` (`lem:c3-d14-gauss-point`) writes `Lemma 10.147.2` but hyperlinks `tag/03GC` (Section 10.147) instead of `tag/03GE`.
2. **Wrong Stacks tag in `SOURCE_QUEUE.tsv` for Ch. 36 (`002-502`..`002-505`)**: `SOURCE_QUEUE.tsv` lists `Stacks Tag 00Q9` (Zariski's Main Theorem) as `uses` on all four `OV-D11` labels (`36_vertical.tex`), but `00Q9` never appears in `36_vertical.tex` (it is cited in `40_descent.tex:892`). Instead, `thm:c3-vert-star` (`36_vertical.tex:699`, `002-503`) explicitly invokes **`Stacks Tag 00KV` (Lemma 10.60.11, Krull's Principal Ideal Theorem)**. Moreover, ALPT (`1806.09168v3`) is explicitly contrasted as an alternative (`idea`) in `35_forms.tex:15-16, 52-53`, not used in Ch. 36.
3. **Inverted dependency / over-bundled `uses` rows**: (a) `002-440` (`thm:c3-d03-add`, 29.3) is tagged `uses` Kuhlmann `arXiv:1003.5678v1`, but 29.3 precedes `lem:c3-d03-layout` (29.5) and never uses Kuhlmann's Generalized Stability Theorem (only `lem:c3-d03-layout` invokes it directly); (b) `002-472` (`cor:c3-r8`, 33.22) is tagged `uses` Scholze/BMS/Bouis from `OV-D08` (Ch. 34 tilting), whereas `cor:c3-r8` is an equal-characteristic-$p$ theorem in Ch. 33 proved *before* tilting (Ch. 34 calls `cor:c3-r8`, not vice versa).
4. **`Part3-Bib` role inflation (`002-542`..`002-552`)**: All 11 bibliographic entries in `res-semistable-reduction-2026-12-08.tex` were proposed as `uses`, but reading every citation site shows only **2** (`[KKMS]` `002-547`, used directly at L1144/1155/1167/1850 for Thm. 8.1, and `[Tem18]` `002-551`, used at L1522/1864 via `[P2a, Thm. A]` for the char-0 starting model) are actually `uses`. The other **9** (`[AK]`, `[ALT]`, `[dJ]`, `[HPPS]`, `[KK05]`, `[Lyu]`, `[Tem10]`, `[Tem17]`, `[Tem24]`) are strictly literature comparisons, nomenclature (`[HPPS]` "For the name"), or explicit non-applicability/independence notices (`[KK05]` L252: "does not apply over $V_C$"; `[Lyu]` L298: "The proof below is independent of [Lyu]").
5. **Marker (2018) Lemma 3.22 char-0 gap verified on primary PDF (`002-489`)**: On p. 33 of `Marker2018_ValuedFields.pdf`, Marker explicitly restricts the proof of Lemma 3.22 to characteristic zero ('For the remainder of the proof we will assume that our fields have characteristic zero'). The tome (`41_gauss.tex:26-37`) catches this gap and replaces it with an all-characteristic determinant-norm argument + Stacks Tag `0BRI` (Lem. 15.112.8).
6. **Gabber–Ramero edition/numbering mismatch (`002-426`, `002-430`..`002-432`)**: The cited `Ch. 6 §6.5, Thms. 6.5.8(ii), 6.5.12, Prop./Lem. 6.5.20` belongs to the paywalled Springer monograph *Almost Ring Theory* (LNM 1800, 2003, `https://link.springer.com/book/10.1007/b10047`), NOT `arXiv:math/0002064` (51 pp., no Ch. 6) and NOT `arXiv:math/0409584` Release 7.5 (where §6.5 treats fans and p. 841 cites `[52, Th. 6.5.12(i)]` pointing back to LNM 1800).
7. **BGR84 Weierstrass Division theorem numbering (`002-447`..`002-452`)**: `SOURCE_QUEUE.tsv` cites `BGR84 §5.2.1 Thm. 1 & §5.2.2`; visual inspection of `BGR1984_NonArchimedeanAnalysis.pdf` printed pp. 200–201 (PDF pp. 206–207) confirms §5.2.1 has **Definition 1 & Theorem 2** (Weierstrass Division, p. 200) while **Theorem 1** is §5.2.2 (Weierstrass Preparation, p. 201).
8. **Raynaud–Gruson (1971) exact corollary locator (`002-479`)**: Visual inspection of `RG1971_Invent13_GDZ.pdf` printed pp. 25–26 (PDF pp. 32–33) confirms that while `40_descent.tex:662` cites Part I `Theorem (3.4.6)` (openness of flat locus & finite presentation of modules when $\mathrm{Ass}(S)$ is locally finite, p. 25), the exact integral-domain finite-type algebra statement is **`Corollaire (3.4.7)`** on p. 26.
9. **BLR95 Parts III and IV journal assignment verified from GDZ scans (`002-484`..`002-488`, `002-527`..`002-529`)**: *Formal and rigid geometry. III. The relative maximum principle* is in *Math. Ann.* 302 (1995), 1–29 (`BLR95_IV_MathAnn302_GDZ.pdf` in cache), while *Formal and rigid geometry. IV. The Reduced Fibre Theorem* (Thms. 2.1 & 2.1', pp. 367–368) is in *Invent. Math.* 119 (1995), 361–398 (`BLR95_III_Invent119_GDZ.pdf` in cache). TSV URLs and SHA-256 digests are mapped to the true published part in every row.
10. **Missing locators in `SOURCE_QUEUE.tsv` for `ex:c3-d14-limits` (`002-483`)**: `40_descent.tex:441-479` directly adapts Qing Liu MO83647 (comment 215144) and cites Stacks Tags `00PB` (Ex. 10.119.5), `09E1` (Ex. 10.162.17), `07GH` (Def. 15.51.1, via `07GG`), and `07QT` (Def. 15.53.1, via `07QS`) — none of those four tags were listed in `002-483`'s queue locator.
11. **Kedlaya exact source in `lem:c3-gauss-specialize` (`002-491`)**: `41_gauss.tex:311-312` directly cites Kedlaya's online *Notes on prismatic cohomology*, §3.3 Lemma 3.3.2 (`https://kskedlaya.org/prismatic/sec_Witt.html`, verified verbatim), NOT his Hahn-series papers (`math/9810142` or `1508.01836`).
12. **Liu21 regularity omission (`002-511`, `002-520`)**: Verified in `Liu21_2112.04654v1.pdf` (§4.2) and echoed by `47_all.tex:131-132`: Liu explicitly leaves regularity out of his proof, confirming `idea`/contrast status rather than `uses`.

## 4. Overlap with Existing `PROVENANCE.tsv`

- **89 rows** across **38 unique W5 chapter labels** already appear in `RES_HUMAN_1/PROVENANCE.tsv` (matched by `[label]` brackets). However, `PROVENANCE.tsv` still carries unresolved section-level Stacks tags (`00U0`, `08PL`, `08QL`, `08QR`, `08QY`, `08R4`, `08R6`, `0G1A`, `07QS`, `07GG`, `035E`, `00I8`) across those entries and bundles some comparative citations (`deJong96`, `Swanson-Huneke`, `Ambro15`) as `uses`. `SQ_W5_COMPARISON.tsv` resolves all section-level tags to exact statement-level tags and separates direct `uses`, indirect `uses`, `idea`, and `internal` constructions.

## 5. Paywalled, HTTP 403, and Bot-Gated Primary Sources (Not Bypassed)

| Source | Blocker | Clickable Publisher URL | Affected W5 Rows |
|---|---|---|---|
| Gabber–Ramero (2003), *Almost Ring Theory*, LNM 1800 §6.5 | `PAYWALL` | https://link.springer.com/book/10.1007/b10047 | `002-426`, `002-430`..`002-432` |
| Berkovich (1999), *Invent. Math.* 137 | `PAYWALL / Weizmann HTTP 404` | https://doi.org/10.1007/s002220050323 | `002-436`..`002-437`, `002-495`..`002-501`, `002-520`..`002-522` |
| Berkovich (1990), *Spectral Theory...*, AMS Surv. 33 | `PAYWALL` | https://doi.org/10.1090/surv/033 | `002-447`..`002-452`, `002-495`..`002-501` |
| Abhyankar (1956), *Amer. J. Math.* 78 (inequality itself verified in Engler–Prestel Thm. 3.4.3) | `PAYWALL` | https://doi.org/10.2307/2372519 | `002-436`..`002-437`, `002-456`..`002-457`, `002-463`..`002-467` |
| Kaplansky (1942), *Duke Math. J.* 9 | `PAYWALL` | https://doi.org/10.1215/S0012-7094-42-00922-0 | `002-441`..`002-443` |
| Robinson (1956), *Complete Theories* (verified via Marker 2018 Thm. 4.4 & fn. 5) | `UNAVAILABLE_BOOK` | https://isbnsearch.org/isbn/9780444854094 | `002-441`..`002-443` |
| Monsky–Washnitzer (1968), *Ann. of Math.* 88 | `PAYWALL` | https://doi.org/10.2307/1970571 | `002-444`..`002-446` |
| Cohen (1946), *Trans. AMS* 59 | `HTTP_403 (AMS)` | https://doi.org/10.1090/S0002-9947-1946-0016094-3 | `002-447`..`002-452` |
| Lucas (1878), *Amer. J. Math.* 1 | `PAYWALL` | https://doi.org/10.2307/2369308 | `002-447`..`002-452` |
| Artin–Winters (1971), *Topology* 10 | `PAYWALL` | https://doi.org/10.1016/0040-9383(71)90028-0 | `002-463`..`002-467`, `002-533`..`002-534` |
| Fontaine–Wintenberger (1979), *C. R. Acad. Sci. Paris* 288 | `UNAVAILABLE` | https://www.numdam.org/item/ASENS_1983_4_16_1_59_0/ | `002-473`..`002-478` |
| Nagata (1966), *J. Math. Kyoto Univ.* 5 | `BOT_GATE_INCAPSULA (Project Euclid)` | https://doi.org/10.1215/kjm/1250524533 | `002-479` (over-bundled on `002-480`..`002-483`) |
| Bosch–Lütkebohmert–Raynaud (1990), *Néron Models*, Ch. 3 §3.2 | `PAYWALL` | https://doi.org/10.1007/978-3-642-51438-8 | `002-506`..`002-509` |
| Fulton (1993), *Introduction to Toric Varieties* | `PAYWALL (unused in Ch. 36)` | https://doi.org/10.1515/9781400882526 | `002-502`..`002-505` |
| Matsumura (1986), *Commutative Ring Theory* | `PAYWALL (unused; covered by Stacks)` | https://doi.org/10.1017/CBO9781139171762 | `002-523`..`002-526` |
| Kato (1994), *Toric singularities*, *Amer. J. Math.* 116 | `PAYWALL` | https://doi.org/10.2307/2374941 | `002-539`..`002-541` |

*(Note: Zero rows are `BLOCKED_PAYWALL` because every W5 row containing a paywalled source also includes verified OA/local primary sources on disk, resulting in `PARTIAL_OA_ONLY`, `VERIFIED_QUALIFIED`, or `NO_HUMAN_EQUIV_INTERNAL`.)*

## 6. Local & OA Cache Inventory (Verified SHA-256 Digests)

### Local Books & Shared OA Cache

| Key | File | SHA-256 |
|---|---|---|
| `EP05` | `Valued fields.pdf (Engler–Prestel 2005)` | `886a4afcf34c5a4d1b003831984212f85fc215527346b33e23e6ebc67eb3580c` |
| `KKMS` | `KKMS_Toroidal_Embeddings_I_full.pdf (KKMS 1973)` | `63f91be9e517ac62fd63a968a2b3ebe9f785f0741cf49f86bca9b6d253f63722` |
| `BGR84` | `BGR1984_NonArchimedeanAnalysis.pdf` | `459d2bbd9947c11a890495666bf505d78a91286f0dc0cb43397f7f0e9406ade4` |
| `Bosch14` | `Bosch2014_FormalRigidGeometry.pdf` | `2f39e9e9bc71e34ce255278f09291412d7e0a9dadff673e4a2b8484df4685d7f` |
| `Niziol06` | `Niziol2006_ToricLogBlowups.pdf` | `b22e9be85861759ab55efad8d43e6da40e063ee220ca46b385e0e6908d49e986` |
| `Poonen93` | `Poonen1993_MaxComplete.pdf` | `4e6c0d968c3d10fab6cdf120fb4fea1e1541734b012397af735f5eee58de369c` |
| `SH06` | `SwansonHuneke2006.pdf` | `a12705f066aee67648768bc37b58a37c661907dc3918a71974c1441bc551a18b` |

### Freshly Cached W5 OA Sources (`oa_cache/W5/`)

| Key | File | SHA-256 |
|---|---|---|
| `AK` | `AK_9707012.pdf` | `d8ea2413d02d52091b06aab4581f42628a3678f082c20784c204961ffbbed8d3` |
| `ALPT` | `ALPT_1806.09168v3.pdf` | `009837c28d4cc2cdde3906a3126de1d1a2d27fb2e1063086db6c96912293b1e3` |
| `ALT` | `ALT_1810.03131v2.pdf` | `09ac6958cc75d7fb2223a17b3109831da2ff5c8cc8a4df51e4fa577cea578700` |
| `AT17` | `AT17_1407.2629v4.pdf` | `d471338ce4c0f785e24fd8b7c63509eaeda45d2a95ba27e9ba134f4063fb3bc0` |
| `Ambro15` | `Ambro_1310.3951v2.pdf` | `16edfc81dc9d9248c8f076b236b6d4918a88618b88de911248e33bf0b1190e72` |
| `BL93_I` | `BL93_I_MathAnn295_GDZ.pdf` | `54de65476a17e59e247fa576360e1c1c624ffcf7ec9e238fec5c4e36e8d3ed8b` |
| `BL93_II` | `BL93_II_MathAnn296_GDZ.pdf` | `58e6ec463340a508c9a1dd03bdfca1818abf83df5d13db2383e855a540888603` |
| `BLR95_III` | `BLR95_IV_MathAnn302_GDZ.pdf` | `5f2d87563a613f5616d9ae7aef81710b2fae3b8801e6cc4295ebf0ec6b45ff88` |
| `BLR95_IV` | `BLR95_III_Invent119_GDZ.pdf` | `bd34806ffbfb47e84cebeedef75f723d7001d368721bbd2422c296c4e80b02c1` |
| `BMS19` | `BMS_1602.03148v3.pdf` | `285f7d2088607688365ca92222dcf44c0acd6c4788dd872fe6a6191b9c4e072a` |
| `Bouis23` | `Bouis2023_CartierSmoothness.pdf` | `2e95ef6e8ed8b803b1d5e2015293f19b384bf63d6572c32326c3b849b657d8b1` |
| `DI23` | `DineIshizuka_2308.09600v1.pdf` | `48770a19b7de2f98df219628e826c26f2122359a4aa44bcb46f82a446b194b92` |
| `DM69` | `DeligneMumford1969_IHES36.pdf` | `79316edb045ef5540367e9beaa4c057ac954a887eabb8c42a8208304dd8f60c5` |
| `EGA_IV_3` | `EGA_IV_3_IHES28.pdf` | `f365212b38f20608ba34c21ae3ee40bbae1b42d9d3dff01a85356f9cc819c23e` |
| `Epp73` | `Epp1973_Invent19_GDZ.pdf` | `8c173da379d400ec5765215905b69739a86b3252d4999ac07103fd8b092f912c` |
| `Fantini14` | `Fantini_1412.4676v2.pdf` | `621d6f607e3a6240e867b57d310e620dcc9d97afa3d8c6a396df8a20ddd094b1` |
| `GK00` | `GrosseKloenne_1408.3329.pdf` | `f75311cc7638b225ec79a528d59abdc71f3cf7e3270ff081287c328d60cb071b` |
| `HPPS` | `HPPS_1405.1687v3.pdf` | `1208e34f4c3f5533f09f7313a3255f9b45059a70893abf48681570728b20519e` |
| `KK05` | `KnafKuhlmann_0304159.pdf` | `0fe1b8680513ab583be572bea69e0fe855e5b4c03a417ed1d627db0846ebc49c` |
| `KM18` | `KellyMorrow_1810.12203.pdf` | `8b225aa3d8a4928ebf49ed18ff4008bdb218adcc365111b140b4015501c2f668` |
| `Karu` | `Karu_9711020.pdf` | `010ab9d7b2d006a8d4768cd3022aa3660649dac7ed95c7139d9a9dab32c40eef` |
| `Ked10` | `Kedlaya_1004.0466v5.pdf` | `b6408a3e6e55ff6051e18c3d7b1f49e9986a54e02d674c7dbbaa89050c613ede` |
| `KedWitt` | `Kedlaya_Witt_sec.html` | `17bd3bd7745e3156e9f1fcc7aca9303b1e66076a636f391d824be623e5515c51` |
| `Kuhl03_Epp` | `Kuhlmann_1003.5687_EppCorrection.pdf` | `02f56a9475986bca19c541edc11cb670d18dd9d9ef339ac651401d32004fe30f` |
| `Kuhl10_Add` | `Kuhlmann_1003.5683.pdf` | `d3bb8c5636996313a6b7a5569b9f2a085c98b0f906bc2d8600efd828b83bb7aa` |
| `Kuhl10_GST` | `Kuhlmann_1003.5678v1.pdf` | `fd49b1873fc245363d1bae9edcef02c96e3d37c7d6ab8a4c7e1c852e954ab808` |
| `KuhlCh9` | `Kuhlmann_bookch9.pdf` | `0aaf0795f8ac0377e5e1a96731a072159fbf16c087afda560696ecc3a001feb0` |
| `Liu21` | `Liu21_2112.04654v1.pdf` | `48c7a3dbdd77eb4073f7df47ddc107bf8547511b32d82156986159750702ec60` |
| `Lyu25` | `Lyu_2502.12357v3.pdf` | `79de1a1217507df7f2c20b0a8e134192a7765a019c8567fe33e07ce954bedd19` |
| `MO387531` | `Scholze_MO387531.html` | `5a8e42225f0ab1c7b32ea09627db4662cec37a620bfe6271ebbbae81fa41b96e` |
| `MO83647` | `Liu_MO83647.html` | `335a1a7b282d992446e6468b123e44abd53beea24c06bdba0939053f84f9e0e9` |
| `Marker18` | `Marker2018_ValuedFields.pdf` | `b291b08ae1cd7fd19eb9a556b9c302fc5e631011ca8aafdf2e0b2c88667e08e1` |
| `RG71` | `RG1971_Invent13_GDZ.pdf` | `623b5e4f7182dc04bfa537ef2f656c979fcd93f7b08b179607e3cdfaab0a2a58` |
| `Ray74` | `Raynaud1974_MSMF39.pdf` | `f7d6be6ef74653f888c0486911629238f4ade94467658e71374f9c4f6fb150f8` |
| `SW20` | `SW20_Berkeley.pdf` | `225505171ef809aa0070c023c881ff1da844923775f2d631474c0b42eea4bffc` |
| `Scholze11` | `Scholze_1111.4914v1.pdf` | `065441a872c5861560014f5c7675fdd4606b5796684f6a829747f01afee18e7b` |
| `Tem07` | `Temkin_0707.3953v3.pdf` | `f08e3a912438c1755995b95b34214463352c7bc5612534dceccff935e03da225` |
| `Tem08` | `Temkin_0804.1554v3.pdf` | `507d1b37351d176a8a016ab8a9fd05ac315ed85533a80ff1fb5dc7caf32c4f8b` |
| `Tem09` | `Temkin_0912.2570v3.pdf` | `3107b0f63323231ff45eba612c8d8bdd02770837193ce30adc16a9afdd8921ce` |
| `Tem14_Alt` | `Temkin_1410.6892v2.pdf` | `dd77754ec006e818ce24d223ba3ed6f17634d701b62ab7a115981ed1e9ef7a1a` |
| `Tem14_Kah` | `Temkin_1410.3079.pdf` | `638b2122cd8a0511dea9037895da2c55408306222d2cea77db3cf8e515916258` |
| `Tem15_ALU` | `Temkin_1503.05729v2.pdf` | `f8a5fdd932b530345ada35a816e700a8ae59eee5587ac3dbaeac64b5929be990` |
| `Tem15_Met` | `Temkin_1508.06255v2.pdf` | `24f67ac306b7af4bf058c086a76f29bbd8854639354bcb241275d8e2dd43a435` |
| `Tem16_Kah` | `Temkin_1610.09162v2.pdf` | `df32be2841a71677ded61b9957fe50e650b2e41ba9874daf96b15330bc4c75af` |
| `Tem24` | `Temkin_2301.09160.pdf` | `c60c7fb28afcbcda4490cf72b33104f84c80d9e13a320d185ef50bf1eeca67f7` |
| `Ulirsch14` | `Ulirsch_1410.2216v3.pdf` | `32f4d1817e25a0ffbbc4cfdb7c09df3dc4d1c940af773a563074f7335a80d025` |
| `dJ96` | `deJong1996_IHES83.pdf` | `9e4e7dab2525e9a0fb0820752434c5a168914873b6118f5a967fcccae257ffb7` |
| `dJ97` | `deJong1997_AIF47.pdf` | `caf07fbacaea01f0fc9bba14aad435d23f2fe2b847f1607baf6f2a3f874e4854` |
| `vdP73` | `vanderPut1973_BSMF101.pdf` | `62e14ac59ec1cbcd536fcb848cfddcae962a8ef464050830f082891c57a3c866` |
| `vdP86` | `vanderPut1986_MSMF23.pdf` | `a519563255e1b95ae0c051dda3f6ed635858c9a20f89bf07b3757c6196e4b275` |

*(All 95 cached Stacks Project HTML files and their SHA-256 digests are recorded in `oa_cache/W5/W5_MANIFEST.json`, and exact statement-level tag hashes appear inline in `SQ_W5_COMPARISON.tsv`.)*
