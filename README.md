# msha-underground-location-severity

Location composition and within-location severe injury share of underground injuries in United States underground mines, MSHA 2000–2024.

- Target journal: China Safety Science Journal (中国安全科学学报).
- Manuscript version: v5 (stage 3), 298 lines, 45,765 bytes, SHA-256 b32d35743aed8fd71b655d745c1e466c9c0be238fe5086364dab4a1ffc619fd1.
- Contact: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID 0009-0002-9609-2968.

## What this repository contains

This is a reproducibility archive for a descriptive ecological analysis of 55,221 underground injuries reported to the U.S. Mine Safety and Health Administration (MSHA) in 2005–2024, with 2000–2024 used for rate trends. It contains aggregate derived tables, analysis scripts, results, figures, and the Chinese manuscript, plus the audit trail (Gate B adversarial review records, numeric reconciliation, STROBE checklist, revision notes). Raw accident-level records and the 28 MB record-level derived table (`msah_ug_injuries_2000_2024.csv`) are NOT redistributed here; both are derived from publicly available MSHA Open Government Data (Accidents and MinesProdYearly annual datasets) and can be rebuilt from those files with `scripts/build_stage2_panel.py`.

| Path | Contents |
|---|---|
| `manuscript/` | Manuscript v5, revision notes v5, numeric traceability, STROBE checklist (Chinese, 31/31 reported), supplementary Table S1 (data screening flow), innovation assessment, target-journal selection and scope alignment, journal self-citation verification, quality gate report, Gate B adversarial review records v1, v3 and v4 (four vendors; cleared P0) |
| `data/` | Aggregate derived tables: location primary table, method primary table, location-year panel 2005–2024 (160 rows = 20 years x 8 locations), location-classification cross-tab, location-method cross-tab, underground work-hours 2000–2024, plus stage 2 data dictionary, analysis plan and results narrative |
| `results/` | Stage 2 `results_stage2.json`, independent verification `verify_stage2_result.json` (262 assertions passed, 0 failed), and v5 numeric reconciliation `check_numbers_v05.json` (100 assertions passed, 0 failed) |
| `figures/` | Figure 1–3 at 600 dpi PNG and RGB LZW TIFF, source CSVs, `figure_sources.json`, `figure_captions.md`, `verify_figures.json` |
| `scripts/` | Stage 1 feasibility check, Stage 2 panel build / analysis / independent verification, figure generation, v5 manuscript builder, number reconciliation library and v5 runner, and gate runner |
| `docs/` | MSHA official data access routes and query notes, and `data_manifest.md` with bytes and SHA-256 of every manuscript, data, results, figure and script file in this repository |

## Key results (2005–2024 primary window unless stated)

- Primary window: 55,221 underground injuries, 893 severe (01 + 02; 1.62%), 313 fatal (01; 0.57%).
- Last open crosscut 22,765 (41.23%) and working face 20,579 (37.27%) accounted for 78.49% of injuries; intersections 6,091 (11.03%).
- Intersections had a severe injury share of 2.58% versus 1.58% at the working face (325 severe among 20,579 face injuries), a severe-share ratio of 1.632 (Katz 95% CI 1.352–1.970; not multiple-comparison corrected; 2x2 chi-square p=2.78e-07, 5-test Bonferroni p=1.39e-06; Fisher Bonferroni p=3.75e-06), and the highest fatal share among the six main locations (1.17%).
- The intersection excess was numerically concentrated in coal mines (coal: intersections 2.65% vs working face 1.53%; metal/non-metal: 1.94% vs 1.92%; location x mine-type interaction p=0.1590, not statistically significant) and close to zero in metal/non-metal mines; the interaction does not support effect modification.
- Among 71 fatal intersection injuries, ignition or explosion of gas or dust (26; 36.62%) and powered haulage (24; 33.80%) led; among 97 fatal face injuries, roof or back falls (32; 32.99%) and rib or face falls (26; 26.80%) led.
- Injuries per 200,000 underground work-hours declined from 12.289 in 2000 to 4.444 in 2024 (-63.8%; log-linear annual change -3.96%, 95% CI -4.45% to -3.47%).
- From 2005 to 2024, the intersection share rose 1.053% per year (p=5.98e-06) and the last open crosscut share fell 1.525% per year (p=1.98e-35).
- A coding break in 2003–2004 for `UG_LOCATION_CD` (last open crosscut 0/1/2/317/1,571/1,851 in 2000–2005) led to restricting the main composition window to 2005–2024.
- Mining method is reported descriptively only (no formal method-level severity test). Location-level work-hour denominators are unavailable, so within-location severe and fatal shares are descriptive burden measures, not location-specific incidence rates or exposure-adjusted risk differences; location-level share change may also reflect work-hour distribution or reporting change.

## Reproduce

1. Download the MSHA Open Government Data annual files `Accidents.zip` and `MinesProdYearly.zip` (2000–2024) from https://arlweb.msha.gov/OpenGovernmentData/DataSets/ (accessed 2026-12-26).
2. Run `scripts/build_stage2_panel.py` to rebuild the derived tables and record-level filtered CSV.
3. Run `scripts/analysis_stage2.py` and `scripts/verify_stage2.py` to reproduce `results/results_stage2.json` and the 262 assertion checks.
4. Run `scripts/make_figures_v1.py` for Figure 1–3 and `scripts/check_numbers_v05.py` for the 100-assertion numeric reconciliation.

Analysis was performed in Python 3.14 (NumPy, pandas, SciPy, matplotlib, Pillow). All scripts and results are provided as-is for review.

## Limitations

Descriptive ecological analysis of administrative reports. No location-level work-hour denominator, no causal inference, no individual risk estimation. Mining method has 6.03% missing values (66.4% concentrated in the last open crosscut). Fatal counts in subgroups are small. 2025–2026 records were excluded as incomplete. Data may be revised retrospectively by MSHA; this archive reflects the 2026-12-26 local cache. Associations are based on large samples and small Cramér's V values, so p values should not be over-interpreted.
