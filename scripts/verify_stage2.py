# -*- coding: utf-8 -*-
"""round-016 候选 1 阶段 2 独立核验：直接从原始 MSHA zip 复算并对照 results_stage2.json 与派生 CSV。"""
import csv
import io
import json
import math
import zipfile
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
PIPE = HERE.parent.parent.parent
MSHA = PIPE / "_src" / "round014_radar" / "_cache_msha"
D2 = PIPE / "阶段2-MSHA地下位置方法"
Y0, Y1 = 2000, 2024
W0, W1 = 2005, 2024
INJ = {"01", "02", "03", "04", "05", "06", "07", "10"}
SEV = {"01", "02"}
Z = 1.959963984540054

checks = []


def chk(name, got, exp, tol=1e-6):
    ok = False
    if isinstance(exp, (int, float)) and isinstance(got, (int, float)) and not isinstance(exp, bool):
        ok = abs(float(got) - float(exp)) <= tol
    elif isinstance(exp, (list, tuple)) and isinstance(got, (list, tuple)) and len(got) == len(exp):
        ok = all(abs(float(a) - float(b)) <= tol for a, b in zip(got, exp))
    else:
        ok = got == exp
    checks.append({"name": name, "ok": bool(ok), "got": got, "expected": exp})


def load(zipname, inner):
    z = zipfile.ZipFile(MSHA / zipname)
    with z.open(inner) as f:
        return list(csv.DictReader(io.TextIOWrapper(f, encoding="latin-1"), delimiter="|"))


def pct(a, b):
    return round(100.0 * a / b, 2) if b else None


def wilson(k, n):
    if n == 0:
        return [None, None]
    p = k / n
    denom = 1 + Z * Z / n
    center = (p + Z * Z / (2 * n)) / denom
    half = Z * math.sqrt((p * (1 - p) + Z * Z / (4 * n)) / n) / denom
    return [round(100 * (center - half), 2), round(100 * (center + half), 2)]


def main():
    A = load("Accidents.zip", "Accidents.txt")
    M = load("MinesProdYearly.zip", "MinesProdYearly.txt")
    res = json.loads((D2 / "results_stage2.json").read_text(encoding="utf-8"))
    loc_csv = list(csv.DictReader(open(D2 / "location_primary_table.csv", encoding="utf-8")))
    mth_csv = list(csv.DictReader(open(D2 / "method_primary_table.csv", encoding="utf-8")))
    ly_csv = list(csv.DictReader(open(D2 / "location_year_panel_2005_2024.csv", encoding="utf-8")))
    hrs_csv = list(csv.DictReader(open(D2 / "underground_hours_2000_2024.csv", encoding="utf-8")))
    inj_csv = list(csv.DictReader(open(D2 / "msah_ug_injuries_2000_2024.csv", encoding="utf-8")))

    allw = [r for r in A if Y0 <= int(r["CAL_YR"]) <= Y1]
    inj = [r for r in allw if r["DEGREE_INJURY_CD"] in INJ]
    ug = [r for r in inj if r["SUBUNIT"] == "UNDERGROUND"]
    w = [r for r in ug if W0 <= int(r["CAL_YR"]) <= W1]

    # ---- A. raw counts and integrity ----
    chk("raw_accidents", len(allw), 265442)
    chk("raw_injuries", len(inj), 232721)
    chk("raw_ug", len(ug), 78451)
    chk("raw_primary", len(w), 55221)
    chk("inj_csv_rows", len(inj_csv), 78451)
    chk("inj_csv_docs_unique", len({r["DOCUMENT_NO"] for r in inj_csv}), 78451)
    chk("primary_severe", sum(1 for r in w if r["DEGREE_INJURY_CD"] in SEV), 893)
    chk("primary_fatal", sum(1 for r in w if r["DEGREE_INJURY_CD"] == "01"), 313)
    chk("primary_coal", sum(1 for r in w if r["COAL_METAL_IND"] == "C"), 47304)
    chk("primary_metal", sum(1 for r in w if r["COAL_METAL_IND"] == "M"), 7917)
    chk("json_primary_n", res["sample_flow"]["primary_underground_2005_2024"], 55221)
    chk("json_severe", res["sample_flow"]["primary_severe"], 893)
    chk("json_fatal", res["sample_flow"]["primary_fatal"], 313)
    chk("json_severe_pct", res["sample_flow"]["severe_pct"], round(100 * 893 / 55221, 2))
    chk("json_fatal_pct", res["sample_flow"]["fatal_pct"], round(100 * 313 / 55221, 2))
    chk("json_injuries_2000_2024", res["sample_flow"]["injuries_2000_2024"], 232721)

    # ---- B. coding break ----
    lo_by = Counter(int(r["CAL_YR"]) for r in ug if r["UG_LOCATION"] == "LAST OPEN CROSSCUT")
    for y, exp in [(2000, 0), (2001, 1), (2002, 2), (2003, 317), (2004, 1571), (2005, 1851)]:
        chk(f"coding_break_loc_{y}", lo_by.get(y, 0), exp)

    # ---- C. primary location table ----
    loc_order = ["LAST OPEN CROSSCUT", "FACE", "INTERSECTION", "VERTICAL SHAFT", "SLOPE/INCLINED SHAFT",
                 "UNDERGROUND SHOP/OFFICE", "OTHER", "NOT MARKED"]
    for loc in loc_order:
        sub = [r for r in w if r["UG_LOCATION"] == loc]
        n = len(sub)
        sev = sum(1 for r in sub if r["DEGREE_INJURY_CD"] in SEV)
        fat = sum(1 for r in sub if r["DEGREE_INJURY_CD"] == "01")
        coal = sum(1 for r in sub if r["COAL_METAL_IND"] == "C")
        row = next(r for r in loc_csv if r["location"] == loc)
        chk(f"loc_{loc}_n", int(row["n"]), n)
        chk(f"loc_{loc}_sev", int(row["severe_01_02"]), sev)
        chk(f"loc_{loc}_fat", int(row["fatal_01"]), fat)
        chk(f"loc_{loc}_coal", int(row["coal_n"]), coal)
        chk(f"loc_{loc}_share", float(row["share_pct"]), pct(n, len(w)), 1e-9)
        chk(f"loc_{loc}_sev_pct", float(row["severe_pct"]), pct(sev, n), 1e-9)
        chk(f"loc_{loc}_share_ci", [float(row["share_ci95_low"]), float(row["share_ci95_high"])], wilson(n, len(w)), 1e-9)
        chk(f"loc_{loc}_sev_ci", [float(row["severe_ci95_low"]), float(row["severe_ci95_high"])], wilson(sev, n), 1e-9)
        jrow = next(r for r in res["primary_location_table"] if r["location"] == loc)
        chk(f"json_loc_{loc}_n", jrow["n"], n)
        chk(f"json_loc_{loc}_sev", jrow["severe_01_02"], sev)
        chk(f"json_loc_{loc}_fat", jrow["fatal_01"], fat)
    chk("loc_sum_equals_primary", sum(int(r["n"]) for r in loc_csv if r["location"] != "TOTAL"), len(w))
    chk("loc_sev_sum", sum(int(r["severe_01_02"]) for r in loc_csv if r["location"] != "TOTAL"), 893)
    chk("loc_fat_sum", sum(int(r["fatal_01"]) for r in loc_csv if r["location"] != "TOTAL"), 313)
    chk("loc_share_sum", round(sum(float(r["share_pct"]) for r in loc_csv if r["location"] != "TOTAL"), 2), 100.0, 0.02)
    chk("total_row_n", int(next(r for r in loc_csv if r["location"] == "TOTAL")["n"]), 55221)
    # panel sums
    chk("ly_rows", len(ly_csv), 20 * 8)
    chk("ly_n_sum", sum(int(r["n"]) for r in ly_csv), 55221)
    chk("ly_sev_sum", sum(int(r["severe_01_02"]) for r in ly_csv), 893)
    chk("ly_fat_sum", sum(int(r["fatal_01"]) for r in ly_csv), 313)
    for y in range(2005, 2025):
        chk(f"ly_year_{y}_n", sum(int(r["n"]) for r in ly_csv if int(r["year"]) == y),
            sum(1 for r in w if int(r["CAL_YR"]) == y))

    # ---- D. severity tests ----
    face_n = sum(1 for r in w if r["UG_LOCATION"] == "FACE")
    face_s = sum(1 for r in w if r["UG_LOCATION"] == "FACE" and r["DEGREE_INJURY_CD"] in SEV)
    inter_n = sum(1 for r in w if r["UG_LOCATION"] == "INTERSECTION")
    inter_s = sum(1 for r in w if r["UG_LOCATION"] == "INTERSECTION" and r["DEGREE_INJURY_CD"] in SEV)
    tab = [[face_s, face_n - face_s], [inter_s, inter_n - inter_s]]
    chi2, p, dof, ex = stats.chi2_contingency(tab, correction=False)
    orr, pf = stats.fisher_exact(tab)
    iv = res["severe_tests"]["intersection_vs_face"]
    chk("iv_chi2_p", iv["chi2_p"], float(p), 1e-12)
    chk("iv_fisher_p", iv["fisher_p"], float(pf), 1e-12)
    chk("iv_p_bonf5", iv["p_bonferroni_5"], min(1.0, float(p) * 5), 1e-12)
    chk("iv_rr", iv["risk_ratio_vs_face"], round((inter_s / inter_n) / (face_s / face_n), 3), 1e-9)
    # all 8 table
    tab8 = [[sum(1 for r in w if r["UG_LOCATION"] == l and r["DEGREE_INJURY_CD"] in SEV),
             sum(1 for r in w if r["UG_LOCATION"] == l and r["DEGREE_INJURY_CD"] not in SEV)] for l in loc_order]
    c8, p8, d8, e8 = stats.chi2_contingency(np.array(tab8), correction=False)
    v8 = math.sqrt(c8 / (len(w) * (min(8, 2) - 1)))
    chk("sev8_chi2", res["severe_tests"]["all_8_locations"]["chi2"], round(float(c8), 3), 0.002)
    chk("sev8_v", res["severe_tests"]["all_8_locations"]["cramer_v"], round(float(v8), 4), 1e-9)
    chk("sev8_df", res["severe_tests"]["all_8_locations"]["df"], int(d8))
    # 6 excluding small
    loc6 = [l for l in loc_order if l not in ("OTHER", "NOT MARKED")]
    tab6 = [[sum(1 for r in w if r["UG_LOCATION"] == l and r["DEGREE_INJURY_CD"] in SEV),
             sum(1 for r in w if r["UG_LOCATION"] == l and r["DEGREE_INJURY_CD"] not in SEV)] for l in loc6]
    c6, p6, d6, e6 = stats.chi2_contingency(np.array(tab6), correction=False)
    chk("sev6_chi2", res["severe_tests"]["excl_other_not_marked_6"]["chi2"], round(float(c6), 3), 0.002)
    chk("sev6_df", res["severe_tests"]["excl_other_not_marked_6"]["df"], int(d6))

    # ---- E. method table ----
    for m in ["Continuous Mining", "Longwall", "Conventional Stoping", "Other", "NO VALUE FOUND",
              "Caving", "Hand", "Shortwall"]:
        sub = [r for r in w if r["UG_MINING_METHOD"] == m]
        row = next(r for r in mth_csv if r["method"] == m)
        chk(f"mth_{m}_n", int(row["n"]), len(sub))
        chk(f"mth_{m}_sev", int(row["severe_01_02"]), sum(1 for r in sub if r["DEGREE_INJURY_CD"] in SEV))
        chk(f"mth_{m}_fat", int(row["fatal_01"]), sum(1 for r in sub if r["DEGREE_INJURY_CD"] == "01"))
    chk("mth_sum_n", sum(int(r["n"]) for r in mth_csv), len(w))
    chk("mth_share_sum", round(sum(float(r["share_pct"]) for r in mth_csv), 2), 100.0, 0.05)

    # ---- F. association tests ----
    cls = sorted({r["CLASSIFICATION"] for r in w})
    tab_lc = [[sum(1 for r in w if r["UG_LOCATION"] == l and r["CLASSIFICATION"] == c) for c in cls] for l in loc_order]
    c_lc, p_lc, d_lc, e_lc = stats.chi2_contingency(np.array(tab_lc), correction=False)
    v_lc = math.sqrt(c_lc / (len(w) * (min(len(loc_order), len(cls)) - 1)))
    chk("assoc_lc_chi2", res["association_tests"]["location_x_classification_primary"]["chi2"], round(float(c_lc), 3), 0.01)
    chk("assoc_lc_v", res["association_tests"]["location_x_classification_primary"]["cramer_v"], round(float(v_lc), 4), 1e-9)
    mths = sorted({r["UG_MINING_METHOD"] for r in w})
    tab_lm = [[sum(1 for r in w if r["UG_LOCATION"] == l and r["UG_MINING_METHOD"] == m) for m in mths] for l in loc_order]
    c_lm, p_lm, d_lm, e_lm = stats.chi2_contingency(np.array(tab_lm), correction=False)
    v_lm = math.sqrt(c_lm / (len(w) * (min(len(loc_order), len(mths)) - 1)))
    chk("assoc_lm_chi2", res["association_tests"]["location_x_method_primary"]["chi2"], round(float(c_lm), 3), 0.01)
    chk("assoc_lm_v", res["association_tests"]["location_x_method_primary"]["cramer_v"], round(float(v_lm), 4), 1e-9)

    # ---- G. ground control ----
    gc_codes = {"FALL OF ROOF OR BACK", "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL"}
    gc = [r for r in w if r["CLASSIFICATION"] in gc_codes]
    chk("gc_n", res["ground_control_primary"]["n"], len(gc))
    chk("gc_sev", res["ground_control_primary"]["severe_01_02"], sum(1 for r in gc if r["DEGREE_INJURY_CD"] in SEV))
    chk("gc_fat", res["ground_control_primary"]["fatal_01"], sum(1 for r in gc if r["DEGREE_INJURY_CD"] == "01"))
    chk("gc_face", res["ground_control_primary"]["location"]["FACE"], sum(1 for r in gc if r["UG_LOCATION"] == "FACE"))
    chk("gc_loc", res["ground_control_primary"]["location"]["LAST OPEN CROSSCUT"], sum(1 for r in gc if r["UG_LOCATION"] == "LAST OPEN CROSSCUT"))
    chk("gc_inter", res["ground_control_primary"]["location"]["INTERSECTION"], sum(1 for r in gc if r["UG_LOCATION"] == "INTERSECTION"))
    chk("gc_cont", res["ground_control_primary"]["method"]["Continuous Mining"], sum(1 for r in gc if r["UG_MINING_METHOD"] == "Continuous Mining"))
    chk("gc_growth", res["ground_control_primary"]["trend_loglin_2005_2024"]["annual_change_pct"],
        round((math.exp(np.polyfit(list(range(2005, 2025)), np.log([sum(1 for r in gc if int(r["CAL_YR"]) == y) for y in range(2005, 2025)]), 1)[0]) - 1) * 100, 3), 0.002)

    # ---- H. hours & rates ----
    hrs = Counter()
    for r in M:
        yy = int(r["CALENDAR_YR"])
        if Y0 <= yy <= Y1 and r["SUBUNIT_CD"] == "01":
            hrs[yy] += int(r["ANNUAL_HRS"]) if (r.get("ANNUAL_HRS") or "").isdigit() else 0
    chk("hours_2000", hrs[2000], 88305822)
    chk("hours_2024", hrs[2024], 73363095)
    chk("hours_total", sum(hrs.values()), 2320935085)
    by_year = Counter(int(r["CAL_YR"]) for r in ug)
    chk("inj_2000", by_year[2000], 5426)
    chk("inj_2024", by_year[2024], 1630)
    chk("rate_2000", round(by_year[2000] / hrs[2000] * 200000, 3), 12.289)
    chk("rate_2024", round(by_year[2024] / hrs[2024] * 200000, 3), 4.444)
    chk("rate_2010", next(s["rate_per_200k_h"] for s in res["annual_series_2000_2024"] if s["year"] == 2010), 6.167)
    chk("rate_2020", next(s["rate_per_200k_h"] for s in res["annual_series_2000_2024"] if s["year"] == 2020), 4.484)
    chk("trend_rate_pct", res["rate_trends"]["log_linear_rate_2000_2024"]["annual_change_pct"], -3.96)
    chk("trend_rate_r2", res["rate_trends"]["log_linear_rate_2000_2024"]["r2"], 0.9206, 0.0002)
    chk("trend_pois_pct", res["rate_trends"]["poisson_offset_hours_2000_2024"]["annual_change_pct"], -4.354, 0.002)
    chk("trend_excl2020_pct", res["rate_trends"]["log_linear_rate_excl_2020"]["annual_change_pct"], -3.94, 0.02)
    chk("trend_2005_pct", res["rate_trends"]["log_linear_rate_2005_2024"]["annual_change_pct"], -3.08, 0.02)
    chk("rate_change_pct", res["rate_trends"]["rate_change_2000_2024_pct"], -63.8)
    chk("hours_change_pct", res["rate_trends"]["hours_2000_2024"]["change_pct"], -16.9)

    # ---- I. share trends ----
    wy = list(range(2005, 2025))
    tot = np.array([sum(1 for r in w if int(r["CAL_YR"]) == y) for y in wy], dtype=float)
    inter = np.array([sum(1 for r in w if int(r["CAL_YR"]) == y and r["UG_LOCATION"] == "INTERSECTION") for y in wy], dtype=float)
    cross = np.array([sum(1 for r in w if int(r["CAL_YR"]) == y and r["UG_LOCATION"] == "LAST OPEN CROSSCUT") for y in wy], dtype=float)
    face = np.array([sum(1 for r in w if int(r["CAL_YR"]) == y and r["UG_LOCATION"] == "FACE") for y in wy], dtype=float)
    import statsmodels.api as sm
    for label, arr, key, exp in [("inter", inter, "INTERSECTION", 1.053), ("cross", cross, "LAST OPEN CROSSCUT", -1.525),
                                 ("face", face, "FACE", 0.53)]:
        m = sm.GLM(arr, sm.add_constant(np.array(wy, dtype=float)), family=sm.families.Poisson(),
                   offset=np.log(tot)).fit()
        chk(f"share_{label}_pct", res["share_trends_2005_2024_poisson"][key]["annual_change_pct"], exp, 0.01)
        chk(f"share_{label}_p", res["share_trends_2005_2024_poisson"][key]["p"], float(m.pvalues[1]), 1e-9)

    # ---- J. sensitivity ----
    sens = res["sensitivity"]
    chk("S1_n", sens["S1_excl_not_marked"]["n"], sum(1 for r in w if r["UG_LOCATION"] != "NOT MARKED"))
    chk("S2_n", sens["S2_excl_missing_method"]["n"], sum(1 for r in w if r["UG_MINING_METHOD"] not in {"No Value Found", "", "?", "NO VALUE FOUND"}))
    chk("S3a_n", sens["S3a_coal_only"]["n"], 47304)
    chk("S3b_n", sens["S3b_metal_only"]["n"], 7917)
    chk("S4_n", sens["S4_excl_2020"]["n"], sum(1 for r in w if int(r["CAL_YR"]) != 2020))
    chk("S5_n", sens["S5_near_face_combined"]["n"], sum(1 for r in w if r["UG_LOCATION"] in ("FACE", "LAST OPEN CROSSCUT")))
    chk("S5_sev", sens["S5_near_face_combined"]["severe"], sum(1 for r in w if r["UG_LOCATION"] in ("FACE", "LAST OPEN CROSSCUT") and r["DEGREE_INJURY_CD"] in SEV))
    chk("S6_n", sens["S6_alt_window_2004_2024"]["n"], sum(1 for r in ug if 2004 <= int(r["CAL_YR"]) <= 2024))
    chk("S7_n", sens["S7_excl_other_not_marked"]["n"], sum(1 for r in w if r["UG_LOCATION"] not in ("OTHER", "NOT MARKED")))
    chk("S8_broad", sens["S8_broad_severe_01_04"]["broad_severe"], sum(1 for r in w if r["DEGREE_INJURY_CD"] in {"01", "02", "03", "04"}))
    chk("S1_inter_sev_pct", sens["S1_excl_not_marked"]["intersection"]["severe_pct"],
        pct(sum(1 for r in w if r["UG_LOCATION"] == "INTERSECTION" and r["DEGREE_INJURY_CD"] in SEV), inter_n))
    chk("S2_inter_sev_pct", sens["S2_excl_missing_method"]["intersection"]["severe_pct"],
        pct(sum(1 for r in w if r["UG_LOCATION"] == "INTERSECTION" and r["UG_MINING_METHOD"] not in {"No Value Found", "", "?", "NO VALUE FOUND"} and r["DEGREE_INJURY_CD"] in SEV),
            sum(1 for r in w if r["UG_LOCATION"] == "INTERSECTION" and r["UG_MINING_METHOD"] not in {"No Value Found", "", "?", "NO VALUE FOUND"})))

    # ---- K. coal/metal ----
    cm = res["coal_metal"]
    chk("cm_coal_n", cm["n_coal"], 47304)
    chk("cm_metal_n", cm["n_metal"], 7917)
    coal_inter = [r for r in w if r["COAL_METAL_IND"] == "C" and r["UG_LOCATION"] == "INTERSECTION"]
    metal_inter = [r for r in w if r["COAL_METAL_IND"] == "M" and r["UG_LOCATION"] == "INTERSECTION"]
    chk("cm_coal_inter_n", cm["coal_by_location"]["INTERSECTION"]["n"], len(coal_inter))
    chk("cm_coal_inter_sev", cm["coal_by_location"]["INTERSECTION"]["severe"], sum(1 for r in coal_inter if r["DEGREE_INJURY_CD"] in SEV))
    chk("cm_metal_inter_n", cm["metal_by_location"]["INTERSECTION"]["n"], len(metal_inter))
    chk("cm_metal_inter_sev", cm["metal_by_location"]["INTERSECTION"]["severe"], sum(1 for r in metal_inter if r["DEGREE_INJURY_CD"] in SEV))
    if "logit_interaction" in cm:
        li = cm["logit_interaction"]
        chk("cm_logit_df", li["df"], 5)
        chk("cm_logit_p_gt_005", li["p"] > 0.05, True)

    # ---- L. annual severe and 2020 ----
    chk("year2020_n", res["yearly_primary_2020_check"]["n"], sum(1 for r in w if int(r["CAL_YR"]) == 2020))
    chk("year2020_sev", res["yearly_primary_2020_check"]["severe"], sum(1 for r in w if int(r["CAL_YR"]) == 2020 and r["DEGREE_INJURY_CD"] in SEV))
    for y in range(2005, 2025):
        chk(f"yearly_sev_{y}", res["severe_by_year_2005_2024"][str(y)]["severe"],
            sum(1 for r in w if int(r["CAL_YR"]) == y and r["DEGREE_INJURY_CD"] in SEV))
    # top cell check
    top = Counter((r["UG_LOCATION"], r["CLASSIFICATION"]) for r in w).most_common(1)[0]
    chk("top_cell_count", res["location_x_classification_top20"][0]["n"], top[1])
    chk("top_cell_loc", res["location_x_classification_top20"][0]["location"], top[0][0])
    chk("top_cell_cls", res["location_x_classification_top20"][0]["classification"], top[0][1])

    # ---- M. file structure ----
    for fn in ["数据字典.md", "分析计划.md", "结果.md", "location_year_panel_2005_2024.csv",
               "location_primary_table.csv", "method_primary_table.csv", "underground_hours_2000_2024.csv"]:
        chk(f"file_exists_{fn}", (D2 / fn).exists(), True)
    chk("hours_csv_rows", len(hrs_csv), 25)
    chk("hours_csv_sum", sum(int(r["ug_hours"]) for r in hrs_csv), 2320935085)

    failures = [c for c in checks if not c["ok"]]
    out = {"total": len(checks), "pass": len(checks) - len(failures), "fail": len(failures),
           "failures": failures, "checks": checks}
    (D2 / "verify_stage2_result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"TOTAL {len(checks)} PASS {len(checks) - len(failures)} FAIL {len(failures)}")
    for c in failures:
        print("FAIL", c)
    assert not failures


if __name__ == "__main__":
    main()
