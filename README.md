# msha-underground-location-severity

Location composition and within-location severe injury share of underground injuries in United States underground mines, MSHA 2000–2024.

- Target journal: Mining Safety & Environmental Protection (《矿业安全与环保》, ISSN 1008-4495, CN 50-1062/TD; Peking University Core + China Science and Technology Core + RCCSE).
- Manuscript version: v7 (stage 3 Chinese submission manuscript, 266 lines). Submitted file: 34,780 bytes, SHA-256 3687efb207ff321970299c04c92b93d49e02d6293f4a847e7aeea8609ad80682. Public copy in this repository: 34476 bytes, SHA-256 aecb0c61fa4699bb6489bf2e2b505fccb36fe82babef55fc9253fc65d5d993a1.
- Public-copy privacy note: the journal submission form requires the first author's phone number and in-school status in the author biography; both were removed from the author-bio line in the public copy. The typeset submission DOCX/PDF also contain the contact details and are kept in the submission package rather than redistributed here.
- Contact: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID 0009-0002-9609-2968.

## What this repository contains

This is a reproducibility archive for a descriptive ecological analysis of 55,221 underground injuries reported to the U.S. Mine Safety and Health Administration (MSHA) in 2005–2024, with 2000–2024 used for rate trends. It contains aggregate derived tables, analysis scripts, results, figures, the Chinese manuscript, the source-file attachment package, and the audit trail (Gate B adversarial review records, numeric reconciliation, STROBE checklist, layout checks, Gate A page-by-page record, Gate C mechanical check). Raw accident-level records and the 28 MB record-level derived table (`msah_ug_injuries_2000_2024.csv`) are NOT redistributed here; both are derived from publicly available MSHA Open Government Data (Accidents and MinesProdYearly annual datasets) and can be rebuilt from those files with `scripts/build_stage2_panel.py`.

| Path | Contents |
|---|---|
| `manuscript/` | Manuscript v7 (public copy, contact details redacted), numeric reconciliation v7 (73 assertions passed, 0 failed), STROBE checklist v7 (Chinese, 31/31 applicable items reported), supplementary Table S1 (data screening flow), Gate B adversarial review records v6 and v7 (four vendors each; cleared P0), layout verification record and JSON, Gate A page-by-page record (7 pages), Gate C mechanical check record, source-file package verification record, re-submission journal evaluation and lock check, authorship eligibility verification, journal self-citation verification (3 verified), v6 manuscript record, innovation assessment, quality gate report |
| `data/` | Aggregate derived tables: location primary table, method primary table, location-year panel 2005–2024 (160 rows = 20 years x 8 locations), location-classification cross-tab, location-method cross-tab, underground work-hours 2000–2024, plus stage 2 data dictionary, analysis plan and results narrative |
| `results/` | Stage 2 `results_stage2.json`, independent verification `verify_stage2_result.json` (262 assertions passed, 0 failed), v7 numeric reconciliation `check_v7_numbers.json` (73 assertions passed, 0 failed), layout verification, source-package verification, grayscale figure metadata and source-package build metadata |
| `figures/` | Figure 1–3 at 600 dpi PNG and TIF (RGB submission set) plus `figures/kyhb_gray/` (600 dpi grayscale L-mode PNG and TIF used in the journal layout), source CSVs, `figure_sources.json`, `figure_captions.md`, `verify_figures.json` |
| `scripts/` | Stage 1 feasibility check, Stage 2 panel build / analysis / independent verification, figure generation, v7 manuscript builder, numeric reconciliation library and v7 runner (73 assertions), journal layout builder, PDF converter, layout verifier, source-package builder and verifier, gate runners, Gate B prompt and runner, self-citation collector, lock checker |
| `submission/` | `王呈瑄_图表源文件.zip`: the journal attachment package (three grayscale figures in PNG and TIF with source CSVs and captions, six table bodies as xlsx and CSV, README manifest; 20 files, 1,083,071 bytes) |
| `docs/` | MSHA official data access routes and query notes, and `data_manifest.md` with bytes and SHA-256 of every manuscript, data, results, figure, script and submission file in this repository |

## Key results (2005–2024 primary window unless stated)

- Primary window: 55,221 underground injuries, 893 severe (01 + 02; 1.62%), 313 fatal (01; 0.57%).
- Last open crosscut 22,765 (41.23%) and working face 20,579 (37.27%) accounted for 78.49% of injuries; intersections 6,091 (11.03%).
- Intersections had a severe injury share of 2.58% versus 1.58% at the working face (325 severe among 20,579 face injuries), a severe-share ratio of 1.632 (Katz 95% CI 1.352–1.970; not multiple-comparison corrected; 2x2 chi-square p=2.78e-07, 5-test Bonferroni p=1.39e-06; Fisher Bonferroni p=3.75e-06), and the highest fatal share among the six main locations (1.17%).
- The intersection excess was numerically concentrated in coal mines (coal: intersections 2.65% vs working face 1.53%; metal/non-metal: 1.94% vs 1.92%; location x mine-type interaction p=0.1590, not statistically significant) and close to zero in metal/non-metal mines; the interaction does not support effect modification.
- Among 71 fatal intersection injuries, ignition or explosion of gas or dust (26; 36.62%) and powered haulage (24; 33.80%) led; among 97 fatal face injuries, roof or back falls (32; 32.99%) and rib or face falls (26; 26.80%) led.
- Injuries per 200,000 underground work-hours declined from 12.289 in 2000 to 4.444 in 2024 (-63.8%; log-linear annual change -3.96%, 95% CI -4.45% to -3.47%).
- From 2005 to 2024, the intersection share rose at a relative annual rate of 1.053% (p=5.98e-06) and the last open crosscut share fell at 1.525% per year (p=1.98e-35).
- A coding break in 2003–2004 for `UG_LOCATION_CD` (last open crosscut 0/1/2/317/1,571/1,851 in 2000–2005) led to restricting the main composition window to 2005–2024.
- Mining method is reported descriptively only (no formal method-level severity test). Location-level work-hour denominators are unavailable, so within-location severe and fatal shares are descriptive burden measures, not location-specific incidence rates or exposure-adjusted risk differences; location-level share change may also reflect work-hour distribution or reporting change.

## Reproduce

1. Download the MSHA Open Government Data annual files `Accidents.zip` and `MinesProdYearly.zip` (2000–2024) from https://arlweb.msha.gov/OpenGovernmentData/DataSets/ (accessed 2026-12-26).
2. Run `scripts/build_stage2_panel.py` to rebuild the derived tables and record-level filtered CSV.
3. Run `scripts/analysis_stage2.py` and `scripts/verify_stage2.py` to reproduce `results/results_stage2.json` and the 262 assertion checks.
4. Run `scripts/make_figures_v1.py` for Figure 1–3, `scripts/build_manuscript_zh_v7.py` for the manuscript builder, and `scripts/check_v7_numbers.py` for the 73-assertion numeric reconciliation.
5. Journal layout and attachment checks: `scripts/build_zh_kyhb_docx_v7.py`, `scripts/convert_zh_kyhb_pdf_v7.py`, `scripts/verify_zh_kyhb_layout_v7.py`, `scripts/build_kyhb_source_package_v7.py`, `scripts/verify_kyhb_source_package_v7.py`.

Analysis was performed in Python 3.14 (NumPy, pandas, SciPy, matplotlib, Pillow). All scripts and results are provided as-is for review.

## Limitations

Descriptive ecological analysis of administrative reports. No location-level work-hour denominator, no causal inference, no individual risk estimation. Mining method has 6.03% missing values (66.4% concentrated in the last open crosscut). Fatal counts in subgroups are small. 2025–2026 records were excluded as incomplete. Data may be revised retrospectively by MSHA; this archive reflects the 2026-12-26 local cache. Associations are based on large samples and small Cramér's V values, so p values should not be over-interpreted.
