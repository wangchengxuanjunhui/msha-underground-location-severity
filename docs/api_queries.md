# MSHA data access notes

- Source portal: https://www.msha.gov/data-and-reports/data-sources
- Open Government Data file index: https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp
- Data set base URL: https://arlweb.msha.gov/OpenGovernmentData/DataSets/
- Files used:
  - Accidents.zip (`Accidents.txt`, `Accidents_Definition_File.txt`)
  - MinesProdYearly.zip (`MinesProdYearly.txt`, `MinesProdYearly_Definition_File.txt`)
- Download date: 2026-12-26 (local read-only cache `_src/round014_radar/_cache_msha/`).
- Analysis window: 2000–2024 (2025 and 2026 excluded because records are incomplete and subject to reporting lag).
- Primary location window: 2005–2024 due to the 2003–2004 `UG_LOCATION_CD` coding break.
- Record-level derived CSV (78,451 underground injury rows, 28,040,302 bytes) is not redistributed here; it is rebuilt by `scripts/build_stage2_panel.py` from the MSHA annual files above.
- Key fields: `DEGREE_INJURY_CD` (01–07 and 10 = injury; 01 death; 02 permanent total/partial disability), `SUBUNIT` / `SUBUNIT_CD` (01 = underground), `UG_LOCATION_CD` / `UG_LOCATION` (8 categories), `UG_MINING_METHOD`, `CLASSIFICATION`, `COAL_METAL_IND`, `CAL_YR`, `CALENDAR_YR`, `ANNUAL_HRS`.
