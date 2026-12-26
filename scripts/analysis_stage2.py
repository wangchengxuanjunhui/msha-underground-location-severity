# -*- coding: utf-8 -*-
"""round-016 候选 1 阶段 2 主分析与敏感性（只读派生 CSV，输出 results_stage2.json 与 结果.md）。"""
import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import statsmodels.api as sm
from scipy import stats

HERE = Path(__file__).resolve().parent
PIPE = HERE.parent.parent.parent
D2 = PIPE / "阶段2-MSHA地下位置方法"
Z = 1.959963984540054
SEV_CODES = {"01", "02"}
BROAD_SEV = {"01", "02", "03", "04"}
GC_CODES = ("FALL OF ROOF OR BACK", "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL")
LOC_ORDER = ["LAST OPEN CROSSCUT", "FACE", "INTERSECTION", "VERTICAL SHAFT", "SLOPE/INCLINED SHAFT",
             "UNDERGROUND SHOP/OFFICE", "OTHER", "NOT MARKED"]
MISSING_METHOD = {"No Value Found", "", "?", "NO VALUE FOUND", "NO VALUE FOUND "}


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def pct(a, b):
    return round(100.0 * a / b, 2) if b else None


def wilson(k, n, z=Z):
    if n == 0:
        return [None, None]
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denom
    return [round(100 * (center - half), 2), round(100 * (center + half), 2)]


def chi2_cramers(table):
    arr = np.array(table, dtype=float)
    arr = arr[arr.sum(axis=1) > 0]
    arr = arr[:, arr.sum(axis=0) > 0]
    if arr.shape[0] < 2 or arr.shape[1] < 2:
        return None
    chi2, p, dof, ex = stats.chi2_contingency(arr, correction=False)
    n = arr.sum()
    v = math.sqrt(chi2 / (n * (min(arr.shape) - 1)))
    return {"chi2": round(float(chi2), 3), "df": int(dof), "p": float(p),
            "cramer_v": round(float(v), 4), "n": int(n), "min_expected": round(float(ex.min()), 3)}


def ols_loglin(years, values):
    x = np.array(years, dtype=float)
    y = np.log(np.array(values, dtype=float))
    X = sm.add_constant(x)
    m = sm.OLS(y, X).fit()
    b = m.params[1]
    ci = m.conf_int()[1]
    return {"slope": round(float(b), 6),
            "annual_change_pct": round(float((math.exp(b) - 1) * 100), 3),
            "ci95_pct": [round(float((math.exp(ci[0]) - 1) * 100), 3),
                         round(float((math.exp(ci[1]) - 1) * 100), 3)],
            "p": float(m.pvalues[1]), "r2": round(float(m.rsquared), 4), "n_years": len(years)}


def poisson_trend(years, counts, offset):
    x = np.array(years, dtype=float)
    y = np.array(counts, dtype=float)
    m = sm.GLM(y, sm.add_constant(x), family=sm.families.Poisson(), offset=np.log(np.array(offset, dtype=float))).fit()
    b = m.params[1]
    ci = m.conf_int()[1]
    return {"annual_change_pct": round(float((math.exp(b) - 1) * 100), 3),
            "ci95_pct": [round(float((math.exp(ci[0]) - 1) * 100), 3),
                         round(float((math.exp(ci[1]) - 1) * 100), 3)],
            "p": float(m.pvalues[1])}


def main():
    inj = read_csv(D2 / "msah_ug_injuries_2000_2024.csv")
    hrs = read_csv(D2 / "underground_hours_2000_2024.csv")
    loc_tbl = read_csv(D2 / "location_primary_table.csv")
    mth_tbl = read_csv(D2 / "method_primary_table.csv")
    lc_tbl = read_csv(D2 / "location_classification_2005_2024.csv")
    lm_tbl = read_csv(D2 / "location_method_2005_2024.csv")
    ly_tbl = read_csv(D2 / "location_year_panel_2005_2024.csv")

    # numeric conversion
    for r in inj:
        r["year"] = int(r["CAL_YR"])
        r["severe"] = r["DEGREE_INJURY_CD"] in SEV_CODES
        r["broad_severe"] = r["DEGREE_INJURY_CD"] in BROAD_SEV
        r["fatal"] = r["DEGREE_INJURY_CD"] == "01"
        r["coal"] = r["COAL_METAL_IND"] == "C"
        r["metal"] = r["COAL_METAL_IND"] == "M"
        r["method_missing"] = r["UG_MINING_METHOD"] in MISSING_METHOD

    w = [r for r in inj if 2005 <= r["year"] <= 2024]
    assert len(w) == 55221 and len(inj) == 78451

    # convert numeric table cols
    for r in loc_tbl:
        for k in ("n", "severe_01_02", "fatal_01", "coal_n", "metal_n", "y2005", "y2015", "y2024"):
            r[k] = int(r[k])
        for k in ("share_pct", "severe_pct", "fatal_pct", "coal_pct", "metal_pct",
                  "share_ci95_low", "share_ci95_high", "severe_ci95_low", "severe_ci95_high",
                  "fatal_ci95_low", "fatal_ci95_high"):
            r[k] = float(r[k])
    for r in mth_tbl:
        for k in ("n", "severe_01_02", "fatal_01", "y2005", "y2015", "y2024"):
            r[k] = int(r[k])
        for k in ("share_pct", "severe_pct", "fatal_pct", "share_ci95_low", "share_ci95_high",
                  "severe_ci95_low", "severe_ci95_high"):
            r[k] = float(r[k])
    for r in ly_tbl:
        for k in ("year", "n", "severe_01_02", "fatal_01", "coal_n", "metal_n"):
            r[k] = int(r[k])
    for r in hrs:
        for k in ("year", "all_hours", "ug_hours", "ug_coal_hours", "ug_metal_hours", "ug_mines_with_hours"):
            r[k] = int(r[k])

    loc_rows = [r for r in loc_tbl if r["location"] != "TOTAL"]
    total_row = next(r for r in loc_tbl if r["location"] == "TOTAL")

    out = {
        "study": "round-016 candidate 1: MSHA underground mine injury location and mining method, 2000-2024",
        "definitions": {
            "injury": "DEGREE_INJURY_CD in 01-07,10",
            "severe": "DEGREE_INJURY_CD in 01,02",
            "underground": "SUBUNIT == UNDERGROUND (SUBUNIT_CD 01)",
            "primary_window": "2005-2024 (position composition); 2000-2024 (rate trend)",
            "location_denominator": "no location-specific hours denominator; shares and within-location severity only",
        },
        "sample_flow": {
            "accidents_2000_2024": 265442, "injuries_2000_2024": 232721,
            "underground_2000_2024": len(inj), "primary_underground_2005_2024": len(w),
            "primary_severe": sum(1 for r in w if r["severe"]), "primary_fatal": sum(1 for r in w if r["fatal"]),
            "primary_coal": sum(1 for r in w if r["coal"]), "primary_metal": sum(1 for r in w if r["metal"]),
            "severe_pct": pct(sum(1 for r in w if r["severe"]), len(w)),
            "fatal_pct": pct(sum(1 for r in w if r["fatal"]), len(w)),
            "severe_ci95_pct": wilson(sum(1 for r in w if r["severe"]), len(w)),
            "fatal_ci95_pct": wilson(sum(1 for r in w if r["fatal"]), len(w)),
        },
        "primary_location_table": loc_rows,
        "primary_total": total_row,
        "primary_method_table": mth_tbl,
    }

    # ---- 1. severity tests across locations (primary window) ----
    def sev_test(rows):
        tab = [[r["severe_01_02"], r["n"] - r["severe_01_02"]] for r in rows if r["n"] > 0]
        return chi2_cramers(tab)

    all_locs = [r for r in loc_rows if r["n"] > 0]
    main_locs = [r for r in loc_rows if r["location"] not in ("OTHER", "NOT MARKED")]
    face = next(r for r in loc_rows if r["location"] == "FACE")
    pair = []
    for r in main_locs:
        if r["location"] == "FACE":
            continue
        tab = [[face["severe_01_02"], face["n"] - face["severe_01_02"]],
               [r["severe_01_02"], r["n"] - r["severe_01_02"]]]
        chi2, p, dof, ex = stats.chi2_contingency(tab, correction=False)
        orr, p_f = stats.fisher_exact(tab)
        pair.append({
            "location": r["location"], "n": r["n"], "severe_01_02": r["severe_01_02"],
            "severe_pct": r["severe_pct"], "face_severe_pct": face["severe_pct"],
            "risk_ratio_vs_face": round((r["severe_01_02"] / r["n"]) / (face["severe_01_02"] / face["n"]), 3),
            "chi2_p": float(p), "fisher_p": float(p_f),
            "p_bonferroni_5": min(1.0, float(p) * 5),
            "p_fisher_bonferroni_5": min(1.0, float(p_f) * 5),
        })
    # all 7 others sensitivity (includes OTHER & NOT MARKED)
    pair_all = []
    for r in all_locs:
        if r["location"] == "FACE":
            continue
        tab = [[face["severe_01_02"], face["n"] - face["severe_01_02"]],
               [r["severe_01_02"], r["n"] - r["severe_01_02"]]]
        chi2, p, dof, ex = stats.chi2_contingency(tab, correction=False)
        orr, p_f = stats.fisher_exact(tab)
        pair_all.append({"location": r["location"], "risk_ratio_vs_face":
                         round((r["severe_01_02"] / r["n"]) / (face["severe_01_02"] / face["n"]), 3),
                         "chi2_p": float(p), "p_bonferroni_7": min(1.0, float(p) * 7),
                         "fisher_p": float(p_f), "p_fisher_bonferroni_7": min(1.0, float(p_f) * 7)})
    out["severe_tests"] = {
        "all_8_locations": sev_test(all_locs),
        "excl_other_not_marked_6": sev_test(main_locs),
        "pairwise_vs_face_5_main": pair,
        "pairwise_vs_face_all_7_sensitivity": pair_all,
        "intersection_vs_face": next(p for p in pair if p["location"] == "INTERSECTION"),
    }

    # ---- 2. location x classification / method ----
    cls_tab = {}
    for r in lc_tbl:
        cls_tab.setdefault(r["location"], Counter())[r["classification"]] = int(r["n"])
    cls_list = sorted({r["classification"] for r in lc_tbl})
    tab_lc = [[cls_tab.get(l, Counter()).get(c, 0) for c in cls_list] for l in LOC_ORDER]
    mth_list = sorted({r["UG_MINING_METHOD"] for r in w})
    lm_tab = {}
    for r in lm_tbl:
        lm_tab.setdefault(r["location"], Counter())[r["method"]] = int(r["n"])
    tab_lm = [[lm_tab.get(l, Counter()).get(m, 0) for m in mth_list] for l in LOC_ORDER]
    out["association_tests"] = {
        "location_x_classification_primary": chi2_cramers(tab_lc),
        "location_x_method_primary": chi2_cramers(tab_lm),
    }
    out["location_x_classification_top20"] = [
        {"location": r["location"], "classification": r["classification"], "n": int(r["n"]),
         "severe_01_02": int(r["severe_01_02"]), "fatal_01": int(r["fatal_01"])}
        for r in sorted(lc_tbl, key=lambda x: -int(x["n"]))[:20]]
    out["location_x_method_top20"] = [
        {"location": r["location"], "method": r["method"], "n": int(r["n"])}
        for r in sorted(lm_tbl, key=lambda x: -int(x["n"]))[:20]]
    # top 5 classifications per location (main 6)
    out["top_classifications_by_location"] = {}
    for loc in LOC_ORDER:
        rows = [r for r in lc_tbl if r["location"] == loc]
        rows = sorted(rows, key=lambda x: -int(x["n"]))[:5]
        out["top_classifications_by_location"][loc] = [
            {"classification": r["classification"], "n": int(r["n"]),
             "severe_01_02": int(r["severe_01_02"]), "fatal_01": int(r["fatal_01"])} for r in rows]
    # fatal classification composition by location
    out["fatal_classification_by_location"] = {}
    for loc in LOC_ORDER:
        sub = [r for r in w if r["UG_LOCATION"] == loc and r["fatal"]]
        c = Counter(r["CLASSIFICATION"] for r in sub)
        out["fatal_classification_by_location"][loc] = {
            "fatal_n": len(sub), "top": [{"classification": k, "n": v, "pct_of_fatal": pct(v, len(sub))}
                                          for k, v in c.most_common(6)]}

    # ---- 3. coal vs metal ----
    coal = [r for r in w if r["coal"]]
    metal = [r for r in w if r["metal"]]
    tab_cm_loc = [[sum(1 for r in coal if r["UG_LOCATION"] == l), sum(1 for r in metal if r["UG_LOCATION"] == l)]
                  for l in LOC_ORDER]
    out["coal_metal"] = {
        "n_coal": len(coal), "n_metal": len(metal),
        "location_distribution_test": chi2_cramers(tab_cm_loc),
        "coal_locations": {k: {"n": v, "pct": pct(v, len(coal))} for k, v in
                           Counter(r["UG_LOCATION"] for r in coal).most_common()},
        "metal_locations": {k: {"n": v, "pct": pct(v, len(metal))} for k, v in
                            Counter(r["UG_LOCATION"] for r in metal).most_common()},
    }
    for label, sub in (("coal", coal), ("metal", metal)):
        di = {}
        for loc in LOC_ORDER:
            s = [r for r in sub if r["UG_LOCATION"] == loc]
            di[loc] = {"n": len(s), "severe": sum(1 for r in s if r["severe"]),
                       "severe_pct": pct(sum(1 for r in s if r["severe"]), len(s))}
        out["coal_metal"][label + "_by_location"] = di
    # interaction logistic on main 6 locations, coal+metal
    try:
        rows = [r for r in w if r["coal"] or r["metal"]]
        rows = [r for r in rows if r["UG_LOCATION"] not in ("OTHER", "NOT MARKED")]
        import pandas as pd
        df = pd.DataFrame({
            "severe": [int(r["severe"]) for r in rows],
            "loc": [r["UG_LOCATION"] for r in rows],
            "cm": [r["COAL_METAL_IND"] for r in rows],
        })
        import statsmodels.formula.api as smf
        m_full = smf.logit("severe ~ C(loc) * C(cm)", data=df).fit(disp=False, maxiter=200)
        m_main = smf.logit("severe ~ C(loc) + C(cm)", data=df).fit(disp=False, maxiter=200)
        lr = 2 * (m_full.llf - m_main.llf)
        df_diff = m_full.df_model - m_main.df_model
        out["coal_metal"]["logit_interaction"] = {
            "n": len(rows), "lr_chi2": round(float(lr), 3), "df": int(df_diff),
            "p": float(stats.chi2.sf(lr, df_diff)),
            "note": "logit severe ~ location * coal/metal, main 6 locations, complete separation not present",
        }
    except Exception as e:  # pragma: no cover
        out["coal_metal"]["logit_interaction"] = {"error": str(e)}

    # ---- 4. ground control ----
    wgc = [r for r in w if r["CLASSIFICATION"] in GC_CODES]
    by_year_gc = Counter(r["year"] for r in wgc)
    gc = {
        "n": len(wgc), "severe_01_02": sum(1 for r in wgc if r["severe"]),
        "fatal_01": sum(1 for r in wgc if r["fatal"]),
        "location": dict(Counter(r["UG_LOCATION"] for r in wgc).most_common()),
        "location_pct": {k: pct(v, len(wgc)) for k, v in Counter(r["UG_LOCATION"] for r in wgc).most_common()},
        "method": dict(Counter(r["UG_MINING_METHOD"] for r in wgc).most_common()),
        "method_pct": {k: pct(v, len(wgc)) for k, v in Counter(r["UG_MINING_METHOD"] for r in wgc).most_common()},
        "by_year": {str(y): by_year_gc.get(y, 0) for y in range(2005, 2025)},
        "trend_loglin_2005_2024": ols_loglin(list(range(2005, 2025)), [by_year_gc.get(y, 0) for y in range(2005, 2025)]),
        "by_classification": dict(Counter(r["CLASSIFICATION"] for r in wgc).most_common()),
    }
    out["ground_control_primary"] = gc

    # ---- 5. annual series and rate trends 2000-2024 ----
    ug_by_year = Counter(r["year"] for r in inj)
    ugc_by_year = Counter(r["year"] for r in inj if r["coal"])
    ugm_by_year = Counter(r["year"] for r in inj if r["metal"])
    hmap = {r["year"]: r for r in hrs}
    series = []
    for y in range(2000, 2025):
        h = hmap[y]
        series.append({
            "year": y, "ug_injuries": ug_by_year.get(y, 0), "ug_hours": h["ug_hours"],
            "rate_per_200k_h": round(ug_by_year.get(y, 0) / h["ug_hours"] * 200000, 3) if h["ug_hours"] else None,
            "coal_injuries": ugc_by_year.get(y, 0), "coal_hours": h["ug_coal_hours"],
            "coal_rate": round(ugc_by_year.get(y, 0) / h["ug_coal_hours"] * 200000, 3) if h["ug_coal_hours"] else None,
            "metal_injuries": ugm_by_year.get(y, 0), "metal_hours": h["ug_metal_hours"],
            "metal_rate": round(ugm_by_year.get(y, 0) / h["ug_metal_hours"] * 200000, 3) if h["ug_metal_hours"] else None,
        })
    out["annual_series_2000_2024"] = series
    years = list(range(2000, 2025))
    rate_vals = [s["rate_per_200k_h"] for s in series]
    inj_vals = [s["ug_injuries"] for s in series]
    hvals = [s["ug_hours"] for s in series]

    def sub_idx(cond):
        return [i for i, y in enumerate(years) if cond(y)]

    def sub_trend(cond):
        idx = sub_idx(cond)
        return ols_loglin([years[i] for i in idx], [rate_vals[i] for i in idx])

    out["rate_trends"] = {
        "log_linear_rate_2000_2024": ols_loglin(years, rate_vals),
        "log_linear_injuries_2000_2024": ols_loglin(years, inj_vals),
        "poisson_offset_hours_2000_2024": poisson_trend(years, inj_vals, hvals),
        "log_linear_rate_2000_2019": sub_trend(lambda y: y <= 2019),
        "log_linear_rate_excl_2020": sub_trend(lambda y: y != 2020),
        "log_linear_rate_2005_2024": sub_trend(lambda y: y >= 2005),
        "rate_2000_2010_2020_2024": {str(y): next(s["rate_per_200k_h"] for s in series if s["year"] == y)
                                     for y in (2000, 2010, 2019, 2020, 2024)},
        "injuries_2000_2010_2019_2020_2024": {str(y): ug_by_year.get(y, 0) for y in (2000, 2010, 2019, 2020, 2024)},
        "hours_2000_2024": {"2000": hmap[2000]["ug_hours"], "2024": hmap[2024]["ug_hours"],
                            "change_pct": round(100.0 * (hmap[2024]["ug_hours"] - hmap[2000]["ug_hours"]) / hmap[2000]["ug_hours"], 1)},
        "injury_change_2000_2024_pct": round(100.0 * (ug_by_year[2024] - ug_by_year[2000]) / ug_by_year[2000], 1),
        "rate_change_2000_2024_pct": round(100.0 * (rate_vals[-1] - rate_vals[0]) / rate_vals[0], 1),
    }

    # ---- 6. share Poisson trends 2005-2024 ----
    wy = list(range(2005, 2025))
    tot = [sum(1 for r in w if r["year"] == y) for y in wy]
    share_trends = {}
    for loc in LOC_ORDER:
        cnt = [sum(1 for r in w if r["year"] == y and r["UG_LOCATION"] == loc) for y in wy]
        if sum(cnt) >= 100:
            share_trends[loc] = poisson_trend(wy, cnt, tot)
    out["share_trends_2005_2024_poisson"] = share_trends

    # ---- 7. sensitivity ----
    def summary(sub):
        loc_c = Counter(r["UG_LOCATION"] for r in sub)
        def ls(loc):
            s = [r for r in sub if r["UG_LOCATION"] == loc]
            return {"n": len(s), "share_pct": pct(len(s), len(sub)),
                    "severe": sum(1 for r in s if r["severe"]),
                    "severe_pct": pct(sum(1 for r in s if r["severe"]), len(s))}
        return {"n": len(sub), "severe_total": sum(1 for r in sub if r["severe"]),
                "severe_pct": pct(sum(1 for r in sub if r["severe"]), len(sub)),
                "fatal_total": sum(1 for r in sub if r["fatal"]),
                "location_shares_pct": {k: pct(v, len(sub)) for k, v in loc_c.most_common()},
                "intersection": ls("INTERSECTION"), "face": ls("FACE"),
                "last_open_crosscut": ls("LAST OPEN CROSSCUT"),
                "not_marked_n": loc_c.get("NOT MARKED", 0)}

    nearface = [r for r in w if r["UG_LOCATION"] in ("FACE", "LAST OPEN CROSSCUT")]
    out["sensitivity"] = {
        "S1_excl_not_marked": summary([r for r in w if r["UG_LOCATION"] != "NOT MARKED"]),
        "S2_excl_missing_method": summary([r for r in w if not r["method_missing"]]),
        "S3a_coal_only": summary(coal),
        "S3b_metal_only": summary(metal),
        "S4_excl_2020": summary([r for r in w if r["year"] != 2020]),
        "S5_near_face_combined": {
            "n": len(nearface), "share_pct": pct(len(nearface), len(w)),
            "severe": sum(1 for r in nearface if r["severe"]),
            "severe_pct": pct(sum(1 for r in nearface if r["severe"]), len(nearface)),
            "severe_ci95_pct": wilson(sum(1 for r in nearface if r["severe"]), len(nearface)),
        },
        "S6_alt_window_2004_2024": summary([r for r in inj if 2004 <= r["year"] <= 2024]),
        "S7_excl_other_not_marked": summary([r for r in w if r["UG_LOCATION"] not in ("OTHER", "NOT MARKED")]),
        "S8_broad_severe_01_04": {
            "n": len(w), "broad_severe": sum(1 for r in w if r["broad_severe"]),
            "broad_severe_pct": pct(sum(1 for r in w if r["broad_severe"]), len(w)),
            "by_location": {loc: {"n": sum(1 for r in w if r["UG_LOCATION"] == loc),
                                  "broad_severe": sum(1 for r in w if r["UG_LOCATION"] == loc and r["broad_severe"]),
                                  "broad_severe_pct": pct(sum(1 for r in w if r["UG_LOCATION"] == loc and r["broad_severe"]),
                                                          sum(1 for r in w if r["UG_LOCATION"] == loc))}
                            for loc in LOC_ORDER},
        },
    }
    # 2020 annual counts / severe
    out["yearly_primary_2020_check"] = {
        "year": 2020, "n": sum(1 for r in w if r["year"] == 2020),
        "severe": sum(1 for r in w if r["year"] == 2020 and r["severe"]),
        "severe_pct": pct(sum(1 for r in w if r["year"] == 2020 and r["severe"]),
                          sum(1 for r in w if r["year"] == 2020)),
        "by_location": {loc: sum(1 for r in w if r["year"] == 2020 and r["UG_LOCATION"] == loc) for loc in LOC_ORDER},
    }
    # DEGREE distribution by year (primary), severe share range
    by_year_sev = {}
    for y in range(2005, 2025):
        sub = [r for r in w if r["year"] == y]
        by_year_sev[str(y)] = {"n": len(sub), "severe": sum(1 for r in sub if r["severe"]),
                               "severe_pct": pct(sum(1 for r in sub if r["severe"]), len(sub))}
    out["severe_by_year_2005_2024"] = by_year_sev

    # ---- 8. experience profile (descriptive) ----
    exp_missing = sum(1 for r in w if not (r.get("TOT_EXPER") or "").strip() or r["TOT_EXPER"].strip() == "?")
    exp_cat = {}
    for loc in ("FACE", "INTERSECTION", "LAST OPEN CROSSCUT"):
        sub = [r for r in w if r["UG_LOCATION"] == loc]
        cats = Counter()
        for r in sub:
            v = r.get("TOT_EXPER", "").strip()
            if v in ("", "?", "NO VALUE FOUND"):
                cats["missing"] += 1
            else:
                try:
                    x = float(v)
                    if x < 1:
                        cats["<1"] += 1
                    elif x < 5:
                        cats["1-4"] += 1
                    elif x < 10:
                        cats["5-9"] += 1
                    else:
                        cats[">=10"] += 1
                except ValueError:
                    cats["missing"] += 1
        exp_cat[loc] = dict(cats)
    out["experience_profile"] = {
        "tot_exper_missing_n": exp_missing, "tot_exper_missing_pct": pct(exp_missing, len(w)),
        "by_location_3": exp_cat,
    }

    # write JSON
    (D2 / "results_stage2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("results_stage2.json written")

    # ---- build 结果.md ----
    L = []
    L.append("# 阶段 2 结果 · round-016 候选 1（美国地下矿山伤害发生位置与采矿方法，MSHA 2000–2024）")
    L.append("")
    L.append("## 1. 样本与口径")
    L.append("")
    L.append(f"2000–2024 年 MSHA 事故记录 265,442 条，伤害口径 232,721 条，其中井下伤害 {len(inj):,} 条。位置构成主窗口 2005–2024 年井下伤害 {len(w):,} 条，严重伤害 {out['sample_flow']['primary_severe']:,} 条（{out['sample_flow']['severe_pct']}%，95% CI {out['sample_flow']['severe_ci95_pct'][0]}–{out['sample_flow']['severe_ci95_pct'][1]}），死亡 {out['sample_flow']['primary_fatal']:,} 条（{out['sample_flow']['fatal_pct']}%，95% CI {out['sample_flow']['fatal_ci95_pct'][0]}–{out['sample_flow']['fatal_ci95_pct'][1]}）。严重定义为 DEGREE_INJURY_CD 01 与 02。井下伤害不含位置特异工时分母，位置层面只报告构成比与位置内严重占比和死亡占比，不计算位置特异率。")
    L.append("")
    L.append("## 2. 主窗口位置构成与严重度")
    L.append("")
    L.append("| 位置 | 例数 | 构成%（95% CI） | 严重 01+02（%） | 死亡（%） | 煤矿% | 2005→2024 变化% |")
    L.append("|---|---:|---:|---:|---:|---:|---:|")
    for r in loc_rows:
        L.append(f"| {r['location']} | {r['n']:,} | {r['share_pct']:.2f}（{r['share_ci95_low']:.2f}–{r['share_ci95_high']:.2f}） | "
                 f"{r['severe_01_02']:,}（{r['severe_pct']:.2f}） | {r['fatal_01']:,}（{r['fatal_pct']:.2f}） | "
                 f"{r['coal_pct']:.2f} | {r['change_2005_2024_pct']} |")
    L.append("")
    st = out["severe_tests"]
    iv = st["intersection_vs_face"]
    L.append(f"位置间严重占比整体检验（8 类）chi2={st['all_8_locations']['chi2']}，df={st['all_8_locations']['df']}，p={st['all_8_locations']['p']:.2e}，Cramér V={st['all_8_locations']['cramer_v']}。剔除 OTHER 与 NOT MARKED 后 6 类 chi2={st['excl_other_not_marked_6']['chi2']}，df={st['excl_other_not_marked_6']['df']}，p={st['excl_other_not_marked_6']['p']:.2e}，V={st['excl_other_not_marked_6']['cramer_v']}。")
    L.append("")
    L.append(f"交叉点严重占比 {iv['severe_pct']}% 为工作面 {iv['face_severe_pct']}% 的 {iv['risk_ratio_vs_face']} 倍，2×2 chi2 p={iv['chi2_p']:.2e}，5 次 Bonferroni 校正 p={iv['p_bonferroni_5']:.2e}，Fisher 校正 p={iv['p_fisher_bonferroni_5']:.2e}。")
    L.append("")
    L.append("## 3. 采矿方法")
    L.append("")
    L.append("| 方法 | 例数 | 构成% | 严重（%） | 死亡（%） | 2005→2024 变化% |")
    L.append("|---|---:|---:|---:|---:|---:|")
    for r in mth_tbl:
        L.append(f"| {r['method']} | {r['n']:,} | {r['share_pct']:.2f} | {r['severe_01_02']:,}（{r['severe_pct']:.2f}） | "
                 f"{r['fatal_01']:,}（{r['fatal_pct']:.2f}） | {r['change_2005_2024_pct']} |")
    L.append("")
    L.append(f"位置与事故类别整体关联 chi2={out['association_tests']['location_x_classification_primary']['chi2']:,}，df={out['association_tests']['location_x_classification_primary']['df']}，V={out['association_tests']['location_x_classification_primary']['cramer_v']}。位置与采矿方法整体关联 chi2={out['association_tests']['location_x_method_primary']['chi2']:,}，df={out['association_tests']['location_x_method_primary']['df']}，V={out['association_tests']['location_x_method_primary']['cramer_v']}。")
    L.append("")
    L.append("## 4. 事故类别、死亡构成与顶板片帮")
    L.append("")
    for loc in ("FACE", "LAST OPEN CROSSCUT", "INTERSECTION"):
        top = out["top_classifications_by_location"][loc]
        L.append(f"- {loc} 前五类：" + "，".join(f"{x['classification']} {x['n']:,}" for x in top) + "。")
    L.append("")
    for loc in ("FACE", "LAST OPEN CROSSCUT", "INTERSECTION"):
        fc = out["fatal_classification_by_location"][loc]
        L.append(f"- {loc} 死亡 {fc['fatal_n']} 例：" + "，".join(f"{x['classification']} {x['n']} 例（{x['pct_of_fatal']}%）" for x in fc["top"][:4]) + "。")
    L.append("")
    L.append(f"顶板垮落与片帮合计 {gc['n']:,} 条，严重 {gc['severe_01_02']} 条，死亡 {gc['fatal_01']} 条。位置首位 FACE {gc['location'].get('FACE', 0):,} 条（{gc['location_pct'].get('FACE', 0)}%），LAST OPEN CROSSCUT {gc['location'].get('LAST OPEN CROSSCUT', 0):,} 条（{gc['location_pct'].get('LAST OPEN CROSSCUT', 0)}%），INTERSECTION {gc['location'].get('INTERSECTION', 0):,} 条（{gc['location_pct'].get('INTERSECTION', 0)}%）。方法首位 Continuous Mining {gc['method'].get('Continuous Mining', 0):,} 条（{gc['method_pct'].get('Continuous Mining', 0)}%）。2005–2024 年年变化 {gc['trend_loglin_2005_2024']['annual_change_pct']}%（95% CI {gc['trend_loglin_2005_2024']['ci95_pct'][0]} 至 {gc['trend_loglin_2005_2024']['ci95_pct'][1]}）。")
    L.append("")
    L.append("## 5. 井下伤害率与份额趋势")
    L.append("")
    L.append(f"2000–2024 年井下伤害 {ug_by_year[2000]:,} 降至 {ug_by_year[2024]:,}（{out['rate_trends']['injury_change_2000_2024_pct']}%），井下工时 {hmap[2000]['ug_hours']:,} 降至 {hmap[2024]['ug_hours']:,} 小时（{out['rate_trends']['hours_2000_2024']['change_pct']}%），每 20 万工时伤害率 {rate_vals[0]} 降至 {rate_vals[-1]}（{out['rate_trends']['rate_change_2000_2024_pct']}%）。")
    rt = out["rate_trends"]
    L.append("")
    L.append(f"对数线性率趋势 2000–2024 年年变化 {rt['log_linear_rate_2000_2024']['annual_change_pct']}%（95% CI {rt['log_linear_rate_2000_2024']['ci95_pct'][0]} 至 {rt['log_linear_rate_2000_2024']['ci95_pct'][1]}，R²={rt['log_linear_rate_2000_2024']['r2']}）。Poisson 工时偏移模型年变化 {rt['poisson_offset_hours_2000_2024']['annual_change_pct']}%（95% CI {rt['poisson_offset_hours_2000_2024']['ci95_pct'][0]} 至 {rt['poisson_offset_hours_2000_2024']['ci95_pct'][1]}）。敏感性：2000–2019 年 {rt['log_linear_rate_2000_2019']['annual_change_pct']}%，剔除 2020 年 {rt['log_linear_rate_excl_2020']['annual_change_pct']}%，2005–2024 年 {rt['log_linear_rate_2005_2024']['annual_change_pct']}%。")
    L.append("")
    L.append("2005–2024 年位置份额 Poisson 趋势（以总井下伤害为偏移）：")
    for loc in ("INTERSECTION", "FACE", "LAST OPEN CROSSCUT"):
        s = share_trends[loc]
        L.append(f"- {loc}：年变化 {s['annual_change_pct']}%（95% CI {s['ci95_pct'][0]} 至 {s['ci95_pct'][1]}，p={s['p']:.2e}）。")
    L.append("")
    L.append("## 6. 煤矿与金属非金属")
    L.append("")
    cm = out["coal_metal"]
    L.append(f"主窗口煤矿 {cm['n_coal']:,} 条，金属非金属 {cm['n_metal']:,} 条。位置分布差异 chi2={cm['location_distribution_test']['chi2']:,}，df={cm['location_distribution_test']['df']}，V={cm['location_distribution_test']['cramer_v']}。")
    for label in ("coal", "metal"):
        di = cm[label + "_by_location"]
        L.append(f"- {label}：FACE {di['FACE']['severe_pct']}%，LAST OPEN CROSSCUT {di['LAST OPEN CROSSCUT']['severe_pct']}%，INTERSECTION {di['INTERSECTION']['severe_pct']}%（n={di['INTERSECTION']['n']}）。")
    if "logit_interaction" in cm:
        li = cm["logit_interaction"]
        L.append(f"严重伤害 logistic 位置与矿种交互 LRT chi2={li['lr_chi2']}，df={li['df']}，p={li['p']:.4f}（n={li['n']:,}）。")
    L.append("")
    L.append("## 7. 敏感性")
    L.append("")
    for k, v in out["sensitivity"].items():
        if k == "S8_broad_severe_01_04":
            L.append(f"- {k}：宽口径严重 {v['broad_severe']:,} 条（{v['broad_severe_pct']}%）。")
        elif "intersection" in v:
            L.append(f"- {k}：n={v['n']:,}，严重 {v['severe_pct']}%，交叉点 {v['intersection']['share_pct']}%（严重 {v['intersection']['severe_pct']}%），工作面严重 {v['face']['severe_pct']}%。")
        else:
            L.append(f"- {k}：n={v['n']:,}，占比 {v['share_pct']}%，严重 {v['severe_pct']}%（95% CI {v['severe_ci95_pct'][0]} 至 {v['severe_ci95_pct'][1]}）。")
    L.append("")
    L.append("## 8. 口径提示")
    L.append("")
    L.append("- 2003–2004 年 UG_LOCATION 编码断点已核查，位置构成为 2005–2024 年主窗口，2004–2024 年替代窗口见敏感性 S6。")
    L.append("- 位置层面没有工时分母，Location share 与位置内严重占比是描述性负担指标，不能当作位置特异伤害率。")
    L.append("- 采矿方法缺失 2005–2024 年 3,332 条（6.03%），集中在 LAST OPEN CROSSCUT，敏感性 S2 剔除缺失后交叉点与工作面严重占比见上。")
    L.append("- 严重占比为描述性关联，未调整年龄、工龄、任务类型与报告习惯，不作因果推断。")
    L.append("")
    (D2 / "结果.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("结果.md written")
    print("summary:", json.dumps(out["sample_flow"], ensure_ascii=False))
    print("severe test:", json.dumps(st["intersection_vs_face"], ensure_ascii=False))
    print("gc:", gc["n"], gc["severe_01_02"], gc["fatal_01"])
    print("rate:", rt["log_linear_rate_2000_2024"], rt["poisson_offset_hours_2000_2024"])
    print("share:", share_trends.get("INTERSECTION"), share_trends.get("LAST OPEN CROSSCUT"))
    print("interaction:", cm.get("logit_interaction"))


if __name__ == "__main__":
    main()
