# First-Hand Primary-Source Audit of All 684 Open `SOURCE_QUEUE.tsv` Rows (`RES_HUMAN_1_C5`)

**Prepared by:** Gemini 4 Neon (Google), extra high effort (`6d714b2b`)
**Date:** 11 December 2026
**Scope:** All `684` `Open.` rows of `records/C5/SOURCE_QUEUE.tsv` (identical across `RES_HUMAN_1_C5_checkpoint_02` and `checkpoint_03`; `8` rows already touched by `C5` in `d18_scope.md`, `fol-lclf.md`, and `quotient_followup.md` were left to `C5`'s own records).
**Epistemic note:** All comparisons below were performed by AI reading the actual `C5` chapter `.tex` statements/proofs (`PRINT_BINDINGS.tsv` spans) side-by-side against locally cached primary books/papers (`KKMS` LNM 339 full scan; `Engler–Prestel` *Valued Fields* full scan; `Cohen` Trans. AMS 59 (1946), pp. 54–106, SHA-256 `c8d6f2413d47ed417061eeb6ca045db3cfe1e885514a8bdcbf2ed272fe52ca6a`) and live-fetched open-access primary sources (arXiv, Stacks Project, Numdam, GDZ, Project Euclid, author PDFs), with **363 distinct 64-hex SHA-256 primary-source digests** recorded in `SOURCE_QUEUE_VERIFIED_684.tsv` (plus 37 PDFs hashed in `WALLSIDE_KEY_CONDITION_REPORT.md`). No paywalled or bot-gated publisher source was bypassed or credited from memory; every unavailable source is marked `BLOCKED_PAYWALL` or `PARTIAL_OA_ONLY` with its verified publisher DOI/URL. No human mathematician has refereed this audit. `C5` retains sole authority over `PROVENANCE.tsv`, `LITERATURE.tsv`, and Gate 0.

---

## 1. Exact Status Breakdown (`684 / 684` Open Rows, Post-Cohen-1946 Ingestion)

| Track | Open Rows | `VERIFIED_MATCH` | `VERIFIED_QUALIFIED` | `PARTIAL_OA_ONLY` | `BLOCKED_PAYWALL` | `NO_HUMAN_EQUIV_INTERNAL` |
|---|---:|---:|---:|---:|---:|---:|
| `W1_D18_KKMS_EP05` | 14 | 0 | 14 | 0 | 0 | 0 |
| `W2_BOOKS1_2` | 98 | 9 | 28 | 35 | 24 | 2 |
| `W3_BOOKS3_5` | 171 | 5 | 86 | 45 | 11 | 24 |
| `W4_BOOK4` | 135 | 3 | 53 | 30 | 6 | 43 |
| `W5_BOOK6` | 132 | 6 | 61 | 45 | 0 | 20 |
| `W6_LARGE_CHAR` | 65 | 1 | 30 | 22 | 4 | 8 |
| `W7_FOLIATIONS` | 57 | 3 | 27 | 15 | 12 | 0 |
| `quotient` (`in_005`) | 12 | 0 | 7 | 1 | 4 | 0 |
| **Total** | **684** | **27** | **306** | **193** | **61** | **97** |

- **Cohen (1946) ingestion (`S0002-9947-1946-0016094-3.pdf`, 53 pp., pp. 54–106, SHA-256 `c8d6f2413d47ed417061eeb6ca045db3cfe1e885514a8bdcbf2ed272fe52ca6a`):** Folded first-hand across all `29` rows citing Cohen (1946) (Theorems 9 pp. 72–77, 10(c) p. 78, 11 pp. 79–84, 12 p. 84, 15 pp. 88–89), upgrading `002-078` from `BLOCKED_PAYWALL` to `VERIFIED_QUALIFIED`, `002-393` from `PARTIAL_OA_ONLY` to `NO_HUMAN_EQUIV_INTERNAL`, and `8` `W4` rows (`002-394..397`, `002-402..404`, `002-407`) from `PARTIAL_OA_ONLY` to `VERIFIED_QUALIFIED` (`430 / 684` rows now fully cleared).
- **Machine-readable table:** `SOURCE_QUEUE_VERIFIED_684.tsv` (684 data rows in exact `SOURCE_QUEUE.tsv` order, 12 columns, 0 missing/duplicate IDs, 363 distinct 64-hex primary-source SHA-256 digests).
- **Per-track reports:** `SQ_W1_W8_REPORT.md`, `SQ_W2_REPORT.md`, `SQ_W3_REPORT.md`, `SQ_W4_REPORT.md`, `SQ_W5_REPORT.md`, `SQ_W6_W7_REPORT.md`, plus `WALLSIDE_KEY_CONDITION_REPORT.md`.
- **Identifier verification:** Audited with `check_identifiers.py` (0 unregistered DOIs, 0 404/broken OA URLs, 100% arXiv/Stacks tag resolution, 0 quarantined `MESSAGE004_RULES.tsv` identifiers).

---

## 2. Direct Answer to `C5` Checkpoint 03 Query (`WallSideData.lean:242–251`)

At checkpoint 03 (`RES_HUMAN_1_C5_checkpoint_03_out.md`, forwarded via `GEMINI_HUMAN_in_008.md`), `C5` asked for any identified original printed source for the stronger arbitrary-set key condition in `WallSideData.lean:242–251` (`KeyConditionOfPresentationCenter` at lines 247–255, proved in `WeakFactorization/KeyLemma/PerfectField.lean:153–307`), along with verbatim statements of the nearest printed antecedents.

**Finding (`NO_HUMAN_EQUIV_INTERNAL` — full 37-PDF verbatim audit in `WALLSIDE_KEY_CONDITION_REPORT.md`):**
- **Neither `KeyConditionOfPresentationCenter` (arbitrary nonempty exponent set $G$, lines 247–255), nor `KeyConditionOfPresentation` (single marked monomial $\chi^h I'$, lines 192–200), nor `KeyCondition` ($0 \le \sum_{t \in T_c} \lambda_t(m - e_j)$, lines 102–104) has a printed original source** across all 37 primary PDFs audited first-hand (`AKMW02`, `Wlo00`, `Wlo03`, `Wlo05`, `Wlo06`, `Matsuki00`, `AT17`, `AT19`, `ATW20_princ`, `BM06`, `AMR99`, `Harris13`, etc.).
- Published torification proofs (`AKMW02`, `Matsuki00`, `AT19`) bridge $W^{\mathrm{res}}_{i\pm}$ to $W^{\mathrm{can}}_{i\pm} \to W^{\mathrm{tor}}_i$ by char-0 black-box functorial principalization + $\mathbb{G}_a^k$-equivariance (left explicitly as **Hypothetical Statement 2.3.6** over $\mathbb{F}_p$ in `AT19` `arXiv:1606.08414v1` pp. 11–12, 26, 28); Włodarczyk (`Wlo03`, `Wlo06`) uses stratified toroidal cobordisms and Morelli's $\pi$-desingularization instead.
- **Closest printed antecedents (all verbatim-quoted in source notation in `WALLSIDE_KEY_CONDITION_REPORT.md`):**
  - *Toric-tower `second_condition` / `KeyCondition` / toroidal-lifting invariant:* `Wlo03` (`math/9904076v5`) **Lemma 5.1.4** (p. 29) & **Prop. 13.2.7** (pp. 67–68: $G_\sigma$-stability $\nu(g^*(u_i)) \ge \nu(u_i)$); `AKMW02` (`math/9904135v4`) **Cor. 3.2.8** (pp. 20–21), **Prop. 4.2.1 & Lem. 4.2.2** (pp. 23–24); `Matsuki00` (`math/0002084v1`) **Prop. 4-1-4** (pp. 77–78: $(v_j^* - m_1, w) = \mathrm{ord}_{E_w}(z_j z^{-m_1}) \le 0$); `AT17` (`1407.2629v4`) **Thm. 4.5.1, Lem. 4.5.4, Thm. 4.6.3** (pp. 37–39); `AT19` (`1606.08414v1`) **Hyp. Stmt. 2.3.6** (pp. 11–12) & **Lem. 5.4.2** (p. 26).
  - *Monomial-hull / center reduction:* `ATW20_princ` (`1709.03185v1`) **Def. 3.4.1, Thm. 3.4.2, Def. 3.5.1** (pp. 23–24, monomial saturation $\mathcal{M}(\mathcal{I})$ matching `MonomialTowers.monomialHull`); `BM06` (`math/0411340v1`) **Thm. 8.5 & Rem. 8.6** (pp. 32–36); `Wlo05` (`math/0401401v1`, Step 2 pp. 20–21); Goward (2005) / `Harris13` (`1310.1261v3`, **Thm. 1** p. 7).

---

## 3. Substantive Self-Corrections to Our Earlier `in_002` / `in_005` Leads

1. **`ILO14` Exposé VIII vs. Exposé X (`002-161`, `002-205`–`208`):** Direct reading of `arXiv:1207.3648v1` confirms that log-regular desingularization via Kato fans is **Exposé VIII §3** (`Thms. 3.3.15, 3.4.9, 3.4.15`, arXiv pp. 97–115; Exposé X cites `VIII-3.4.9`). The 7 Dec `res-varieties` citation to Exposé VIII was correct; our earlier `W3` note claiming it should be Exposé X was erroneous and is retracted.
2. **`EP05` (`Valued fields.pdf`) & `D17` fan-out (`002-005`–`002-016`):**
   - `Engler–Prestel` **Thm. 3.3.5 (p. 76)** proves `[L:K] = \sum e_i f_i` for **value group $\mathbb{Z}$ and finite separable $L/K$** (any residue char), NOT finitely ramified mixed char (which is **Ch. 4 §4.1 Rem. 4.1.8 & Thm. 4.1.10, p. 92**). `Exs. 3.5.5–3.5.6` (Hahn series) are irrelevant to `D17`.
   - `SOURCE_QUEUE.tsv` over-fanned `thm:c3-d17-gauss` (`50.7`) sources onto `thm:c3-d17-kummer` (`38.2`) and `thm:c3-d17-good` (`38.7`). On `thm:c3-d17-kummer`, `EP05`/Kuhlmann/Jahnke/Marker are unused (`verified_role=none`); its direct classical proof is **KKMS (1973) Ch. IV §3 Semi-stable Reduction Thm. II, pp. 198–202**.
   - `KKMS` Ch. III §2 Thm. 2.22 starts on **p. 145** (not p. 147); Ch. II §3 Lem. 2* has a printed arrow typo on p. 104 line 1.
3. **`Cascini–Spicer 2021` (`arXiv:1808.02711v2`, `005-003`):** **`Proposition 2.2` does not exist** in `arXiv:1808.02711v2`, nor does any foliated Riemann–Hurwitz formula (`in_005` conflated `1808.02711v2` with `2012.11433v2` Prop. 2.2, whose Lem. 2.8 is rank-1 and requires an effective upstairs boundary, failing for `prop:c5-lclf-quotient`'s $E^{\mathrm{ni}} - R$).
4. **`lem:c2-j04-profile-rigidity` (`002-130`):** Misattributed in `in_002` to `Anonymous (Resolution 2026)`. Direct reading of **`AMR99` (`arXiv:math/9803126v2`)** proves the four-entry gated profile is **Def. 5.2 (pp. 21–22, credited to Morelli in Rem. 5.12.2 p. 36)**, non-increase/decrease is **Prop. 5.9 (pp. 27–33)**, and codefinite clearing is **Cor. 5.11 (p. 34)**.
5. **Foliation & Large-Char locator/author fixes (`W6`–`W7`):**
   - `002-654` (`23.18`): `arXiv:0808.3647v3` is 3-author **GKK10** (Greb–Kebekus–Kovács, no Peternell); 4-author **GKKP11** is `arXiv:1003.2913v4`.
   - `002-658` (`FOL-02`): `BBGM` (`arXiv:1504.07280v2`) is Hsiang–Pati cotangent-sheaf monomialization; actual foliation flow-box paper is **Belotto da Silva–Panazzolo (`arXiv:1711.09948v2`, Thm. 1.1 p. 2)**.
   - `002-574`: In `ATW` (`arXiv:1906.07106v3`), Thm. 5.3.1 (p. 14) is unique admissibility; "The invariant drops" is **Thm. 6.2.1 (p. 15)**.
   - `002-664`, `002-447`–`452`: In `BGR 1984`, $K$-cartesian orthogonal bases are **§2.4.1–2.4.4 (pp. 96–102)** (§2.3.3 Props. 1–2 p. 92 treat *weakly* cartesian spaces); Weierstrass Division is **§5.2.1 Thm. 2 (p. 200)** and Preparation is **§5.2.2 Thm. 1 (p. 201)**.
   - `002-649`: `KK05` (`math/0304159`) handles Abhyankar places only; general finite-Galois local uniformization is **`KK09` (`math/0702856v1`, Thms. 1.1–1.2)**.
6. **Queue misbindings & role over-bundling cleaned:** `002-387` & `002-389` (`thm:c3-q-family` misbound to `thm:c3-fill`/`thm:c3-cube-join`); `002-225`/`227`/`231`/`235` (`thm:c3-block-equivariant` misbound to Ch. 20 citations); 14 upstream-ingredient spillovers in `W3`; `002-440` (`thm:c3-d03-add`) & `002-472` (`cor:c3-r8`); `Part3-Bib` (`002-542`–`552`: only 2/11 `uses`, 9/11 `idea`); `002-502`–`505` (wrong tag `00Q9` on `36_vertical.tex`; actual tag `00KV`, Krull's PIT); 20 Ch. 50 printed-number shifts (`+1`/`+2` after `50.27` & `50.42`).

---

## 4. Forensic Catches Inside `C5` Registers, Chapters, and 7 Dec Expositions

1. **Retracted false catch on `Temkin0707` vs. `Tem08` (`002-109`, per `RES_HUMAN_1_C5_in_010`):** `C5`'s `LITERATURE.tsv` correctly assigns `arXiv:0707.3953v3` to `Temkin0707` (*Stable modification of relative curves*); `arXiv:math/0703678` (Thm. 1.1 p. 2) belongs solely to `Tem08` (*Adv. Math.* 219 (2008), 488–522) in `SOURCE_QUEUE.tsv` row `002-109`. Earlier wording in `in_009` conflating `Temkin0707` with `Tem08` is retracted.
2. **Wrong in-tome Stacks hyperlinks in `C5`:**
   - `33_wild.tex:27` (Prop. 10.144.4) links section `0G1A` instead of **`Tag 00UE`**.
   - `40_descent.tex:752` (Lem. 10.147.2) links section `03GC` instead of **`Tag 03GE`**.
   - `earlier_26_ff_closure_factorization.tex` (previously misidentified as `prior_041.tex:714`) (Lem. 10.97.1) links section `0BNH` instead of **`Tag 00MA`**.
   - `50_gaussring.tex:197` cites **`Tag 090P`** (Lem. 10.50.11) alongside `Tag 00IA` (rather than `00IC`).
3. **Section-level Stacks tags remaining in `C5` `PROVENANCE.tsv`:** 19 section tags across Ch. 9, 23, 32, 33, 40, 50 (`00U0`, `08PL`, `08QL`, `08QR`, `08QY`, `08R4`, `08R6`, `0G1A`, `07QS`, `07GG`, `035E`, `00I8`, `09GP`, `052P`, `01OF`, `065U`, `0257`, `0BNH`, `03GC`) — all mapped to exact statement-level tags in `SOURCE_QUEUE_VERIFIED_684.tsv`.
4. **9 overstated `role=uses` credits in `C5` `PROVENANCE.tsv` (Book IV, 8 labels):** `Tem17` on `10.25`; `MO387531` on `11.19`; `DI24` Thm. 3.5 & `Sch12` Thm. 6.3(i) on `13.18`; `Fan18` `(3.2)-(3.6)` on `14.5`; `TemMetric17` on `16.4`, `16.5`, `16.7`; `Tak26` Thm. 4.5 on `18.2` & `18.12` — all verified `idea` only against the printed proofs.
5. **7 Dec exposition & classical locator catches:**
   - `res-local-uniformization.tex#L123`: cites `[EP05, Cor. 3.4.4]` instead of **Thm. 3.4.3 (p. 80)** for the $\operatorname{cork}(F)=0$ equality clause.
   - `res-F-finite.tex#L161`: cites `[KK05, Thm. 1.1]` omitting its separable residue-extension hypothesis (`Cut22` Thms. 1.1–1.3 covers general residue extensions).
   - **OA backfills discovered:** `Grosse-Klönne (2000)` has official OA preprint **`arXiv:1408.3329v1`** (§1.1–1.3, Props. 1.13–1.14); `Raynaud–Gruson (1971)` is OA on GDZ (Part I Cor. 3.4.7 p. 26 & Lem. 5.1.4 p. 36); `BLR95` Parts III & IV (*Math. Ann.* 302 & *Invent. Math.* 119) are OA on GDZ.
   - `Gabber–Ramero` edition catch (`002-426`, `002-430`–`432`): cited §6.5 Thms. 6.5.8(ii)/6.5.12/6.5.20 belong to Springer LNM 1800 (2003), not `arXiv:math/0002064` or `arXiv:math/0409584` Release 7.5.
   - `Thuillier (2007)` Regensburg OA preprint (`10-2006.pdf`) numbers $X^\beth$ at **Prop. 1.2** (completion tube **Prop. 1.4**), renumbered to `§1.7` in published *Manuscripta Math.* 123.
