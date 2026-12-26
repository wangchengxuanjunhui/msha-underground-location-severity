# -*- coding: utf-8 -*-
"""round-016 候选 1 阶段 1 可行性与字段口径核验（只读本地 MSHA OGD 缓存）。

候选：美国地下矿山伤害发生位置与采矿方法（MSHA 2000–2024）
输入：_src/round014_radar/_cache_msha/Accidents.zip, MinesProdYearly.zip
输出：阶段1-MSHA地下位置方法/stage1_msha_loc_check.json
"""
import io
import csv
import json
import math
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats
import statsmodels.api as sm

HERE = Path(__file__).resolve().parent
PIPE = HERE.parent.parent
MSHA = PIPE / "_src" / "round014_radar" / "_cache_msha"
OUT_DIR = PIPE / "阶段1-MSHA地下位置方法"
OUT_DIR.mkdir(parents=True, exist_ok=True)
Y0, Y1 = 2000, 2024
INJ_CODES = ("01", "02", "03", "04", "05", "06", "07", "10")
SEV_CODES = ("01", "02")
Z = 1.959963984540054


def load(zipname, inner):
    z = zipfile.ZipFile(MSHA / zipname)
    with z.open(inner) as f:
        return list(csv.DictReader(io.TextIOWrapper(f, encoding="latin-1"), delimiter="|"))


def pct(a, b):
    return round(100.0 * a / b, 2) if b else None


def wilson(k, n, z=Z):
    if n == 0:
        return None
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denom
    return [round(100 * (center - half), 2), round(100 * (center + half), 2)]


def chi2_cramers(table):
    """table: list of lists of counts."""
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
    """log-linear regression ln(y) = a + b*year; return annual % change and 95% CI."""
    x = np.array(years, dtype=float)
    y = np.log(np.array(values, dtype=float))
    X = sm.add_constant(x)
    m = sm.OLS(y, X).fit()
    b = m.params[1]
    ci = m.conf_int()[1]
    return {
        "slope": round(float(b), 6),
        "annual_change_pct": round(float((math.exp(b) - 1) * 100), 3),
        "ci95_pct": [round(float((math.exp(ci[0]) - 1) * 100), 3),
                     round(float((math.exp(ci[1]) - 1) * 100), 3)],
        "p": float(m.pvalues[1]), "r2": round(float(m.rsquared), 4), "n_years": len(years),
    }


def main():
    A = load("Accidents.zip", "Accidents.txt")
    M = load("MinesProdYearly.zip", "MinesProdYearly.txt")

    allw = [r for r in A if Y0 <= int(r["CAL_YR"]) <= Y1]
    inj = [r for r in allw if r["DEGREE_INJURY_CD"] in INJ_CODES]
    ug = [r for r in inj if r["SUBUNIT"] == "UNDERGROUND"]

    out = {
        "source": "MSHA Open Government Data, Accidents.zip + MinesProdYearly.zip (cached at _src/round014_radar/_cache_msha/)",
        "window": "2000-2024; 2025-2026 records present but excluded",
        "definition": {
            "injury": "DEGREE_INJURY_CD in 01-07,10",
            "severe": "DEGREE_INJURY_CD in 01(fatality),02(permanent total/partial disability)",
            "underground": "SUBUNIT == UNDERGROUND (SUBUNIT_CD 01)",
            "location_field": "UG_LOCATION / UG_LOCATION_CD",
            "method_field": "UG_MINING_METHOD / UG_MINING_METHOD_CD",
        },
    }

    # ---------- 0. structure & integrity checks ----------
    locs_ug = Counter(r["UG_LOCATION"] for r in ug)
    locs_noncoded = [k for k in locs_ug if k in ("", "?", "No Value Found", "NO VALUE FOUND")]
    loc_codes = sorted(set(r.get("UG_LOCATION_CD", "") for r in ug))
    method_vals = Counter(r["UG_MINING_METHOD"] for r in ug)
    method_missing = sum(v for k, v in method_vals.items() if k in ("No Value Found", "", "?", "NO VALUE FOUND"))
    # whether UG_LOCATION populated for non-underground records
    nonug_with_loc = sum(1 for r in inj if r["SUBUNIT"] != "UNDERGROUND"
                         and (r.get("UG_LOCATION") not in ("", "No Value Found", "NO VALUE FOUND", "?", None)))
    out["integrity"] = {
        "accident_rows_2000_2024": len(allw),
        "injury_records_2000_2024": len(inj),
        "underground_injury_records": len(ug),
        "location_sum_equals_ug_total": sum(locs_ug.values()) == len(ug),
        "location_codes": loc_codes,
        "location_missing_blank_or_invalid": sum(v for k, v in locs_ug.items() if k in ("", "?", "No Value Found", "NO VALUE FOUND")),
        "not_marked_location_n": int(locs_ug.get("NOT MARKED", 0)),
        "not_marked_location_share_pct": pct(locs_ug.get("NOT MARKED", 0), len(ug)),
        "method_values": dict(method_vals.most_common()),
        "method_missing_n": method_missing,
        "method_missing_share_pct": pct(method_missing, len(ug)),
        "non_underground_injury_with_ug_location": nonug_with_loc,
    }

    # coal vs metal
    cm = Counter(r["COAL_METAL_IND"] for r in ug)
    out["coal_metal"] = dict(cm)
    out["ug_share_of_all_injuries_pct"] = pct(len(ug), len(inj))

    # ---------- 1. location table ----------
    loc_names = [k for k, _ in locs_ug.most_common()]
    loc_rows = []
    for loc in loc_names:
        sub = [r for r in ug if r["UG_LOCATION"] == loc]
        n = len(sub)
        sev = sum(1 for r in sub if r["DEGREE_INJURY_CD"] in SEV_CODES)
        fat = sum(1 for r in sub if r["DEGREE_INJURY_CD"] == "01")
        by_year = Counter(int(r["CAL_YR"]) for r in sub)
        coal_n = sum(1 for r in sub if r["COAL_METAL_IND"] == "C")
        top_cls = Counter(r["CLASSIFICATION"] for r in sub).most_common(3)
        top_mth = Counter(r["UG_MINING_METHOD"] for r in sub).most_common(3)
        loc_rows.append({
            "location": loc, "n": n, "share_pct": pct(n, len(ug)),
            "share_ci95_pct": wilson(n, len(ug)),
            "severe_01_02": sev, "severe_pct": pct(sev, n),
            "severe_ci95_pct": wilson(sev, n),
            "fatal": fat, "fatal_pct": pct(fat, n), "fatal_ci95_pct": wilson(fat, n),
            "coal_n": coal_n, "coal_pct": pct(coal_n, n),
            "y2000": by_year.get(2000, 0), "y2010": by_year.get(2010, 0),
            "y2020": by_year.get(2020, 0), "y2024": by_year.get(2024, 0),
            "change_2000_2024_pct": (round(100.0 * (by_year.get(2024, 0) - by_year.get(2000, 0)) / by_year.get(2000, 0), 1)
                                     if by_year.get(2000, 0) else None),
            "top_classification": [{"classification": k, "n": v} for k, v in top_cls],
            "top_method": [{"method": k, "n": v} for k, v in top_mth],
        })
    out["location_table"] = loc_rows

    # ---------- 2. method table ----------
    mth_rows = []
    for mth, n in method_vals.most_common():
        sub = [r for r in ug if r["UG_MINING_METHOD"] == mth]
        sev = sum(1 for r in sub if r["DEGREE_INJURY_CD"] in SEV_CODES)
        fat = sum(1 for r in sub if r["DEGREE_INJURY_CD"] == "01")
        by_year = Counter(int(r["CAL_YR"]) for r in sub)
        mth_rows.append({
            "method": mth, "n": n, "share_pct": pct(n, len(ug)),
            "share_ci95_pct": wilson(n, len(ug)),
            "severe_01_02": sev, "severe_pct": pct(sev, n), "severe_ci95_pct": wilson(sev, n),
            "fatal": fat, "fatal_pct": pct(fat, n),
            "y2000": by_year.get(2000, 0), "y2024": by_year.get(2024, 0),
            "change_2000_2024_pct": (round(100.0 * (by_year.get(2024, 0) - by_year.get(2000, 0)) / by_year.get(2000, 0), 1)
                                     if by_year.get(2000, 0) else None),
        })
    out["method_table"] = mth_rows

    # ---------- 3. location x classification / method ----------
    lc = Counter((r["UG_LOCATION"], r["CLASSIFICATION"]) for r in ug)
    out["location_x_classification_top20"] = [
        {"location": k[0], "classification": k[1], "n": v} for k, v in lc.most_common(20)]
    lm = Counter((r["UG_LOCATION"], r["UG_MINING_METHOD"]) for r in ug)
    out["location_x_method_top20"] = [
        {"location": k[0], "method": k[1], "n": v} for k, v in lm.most_common(20)]

    # association tests: location x classification (all categories), location x method, coal/metal x location
    loc_list = sorted(set(r["UG_LOCATION"] for r in ug))
    cls_list = sorted(set(r["CLASSIFICATION"] for r in ug))
    mth_list = sorted(set(r["UG_MINING_METHOD"] for r in ug))
    tab_lc = [[sum(1 for r in ug if r["UG_LOCATION"] == l and r["CLASSIFICATION"] == c) for c in cls_list] for l in loc_list]
    tab_lm = [[sum(1 for r in ug if r["UG_LOCATION"] == l and r["UG_MINING_METHOD"] == mm) for mm in mth_list] for l in loc_list]
    cm_list = ["C", "M", "N"]
    cm_list = [x for x in cm_list if x in cm]
    tab_cml = [[sum(1 for r in ug if r["UG_LOCATION"] == l and r["COAL_METAL_IND"] == x) for x in cm_list] for l in loc_list]
    out["tests"] = {
        "location_x_classification": chi2_cramers(tab_lc),
        "location_x_method": chi2_cramers(tab_lm),
        "coal_metal_x_location": chi2_cramers(tab_cml),
    }

    # severe proportion across locations: chi-square 2x8 (severe vs non-severe), main = all 8; sensitivity excludes NOT MARKED
    def sev_test(rows):
        tab = [[r["severe_01_02"], r["n"] - r["severe_01_02"]] for r in rows]
        return chi2_cramers(tab)

    out["tests"]["severe_proportion_all_locations"] = sev_test(loc_rows)
    out["tests"]["severe_proportion_excl_not_marked"] = sev_test([r for r in loc_rows if r["location"] != "NOT MARKED"])

    # pairwise vs FACE (2x2 chi-square/Fisher, Bonferroni 7 comparisons)
    face = next(r for r in loc_rows if r["location"] == "FACE")
    pair = []
    others = [r for r in loc_rows if r["location"] not in ("FACE", "NOT MARKED")]
    for r in others:
        tab = [[face["severe_01_02"], face["n"] - face["severe_01_02"]],
               [r["severe_01_02"], r["n"] - r["severe_01_02"]]]
        chi2, p, dof, ex = stats.chi2_contingency(tab, correction=False)
        # Fisher exact (two-sided) for 2x2
        orr, p_f = stats.fisher_exact(tab)
        pair.append({
            "location": r["location"], "severe_pct": r["severe_pct"], "face_severe_pct": face["severe_pct"],
            "risk_ratio": round((r["severe_01_02"] / r["n"]) / (face["severe_01_02"] / face["n"]), 3)
            if face["severe_01_02"] else None,
            "chi2_p": float(p), "fisher_p": float(p_f),
            "p_bonferroni": min(1.0, float(p) * len(others)),
            "p_fisher_bonferroni": min(1.0, float(p_f) * len(others)),
        })
    out["tests"]["pairwise_vs_face_severe"] = pair

    # ---------- 4. missingness / NOT MARKED concentration ----------
    nm = [r for r in ug if r["UG_LOCATION"] == "NOT MARKED"]
    mm = [r for r in ug if r["UG_MINING_METHOD"] in ("No Value Found", "", "?", "NO VALUE FOUND")]
    nm_by_year = Counter(int(r["CAL_YR"]) for r in nm)
    mm_by_year = Counter(int(r["CAL_YR"]) for r in mm)
    out["missing_profile"] = {
        "not_marked_location": {
            "n": len(nm), "by_year": {str(y): nm_by_year.get(y, 0) for y in range(Y0, Y1 + 1) if nm_by_year.get(y, 0)},
            "by_commodity": dict(Counter(r["COAL_METAL_IND"] for r in nm)),
            "by_subunit": dict(Counter(r["SUBUNIT"] for r in nm)),
        },
        "missing_method": {
            "n": len(mm), "by_year": {str(y): mm_by_year.get(y, 0) for y in range(Y0, Y1 + 1) if mm_by_year.get(y, 0)},
            "by_commodity": dict(Counter(r["COAL_METAL_IND"] for r in mm)),
            "by_subunit": dict(Counter(r["SUBUNIT"] for r in mm)),
        },
    }

    # ---------- 5. ground control (roof/rib) ----------
    gc_codes = ("FALL OF ROOF OR BACK", "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL")
    gc_all = [r for r in inj if r["CLASSIFICATION"] in gc_codes]
    gc_ug = [r for r in ug if r["CLASSIFICATION"] in gc_codes]
    out["ground_control"] = {
        "all_injury_universe": {"n": len(gc_all),
                                "roof_fall": sum(1 for r in gc_all if r["CLASSIFICATION"] == gc_codes[0]),
                                "rib_face_fall": sum(1 for r in gc_all if r["CLASSIFICATION"] == gc_codes[1]),
                                "coal": sum(1 for r in gc_all if r["COAL_METAL_IND"] == "C"),
                                "severe_01_02": sum(1 for r in gc_all if r["DEGREE_INJURY_CD"] in SEV_CODES)},
        "underground": {
            "n": len(gc_ug),
            "severe_01_02": sum(1 for r in gc_ug if r["DEGREE_INJURY_CD"] in SEV_CODES),
            "location": dict(Counter(r["UG_LOCATION"] for r in gc_ug).most_common()),
            "method": dict(Counter(r["UG_MINING_METHOD"] for r in gc_ug).most_common()),
            "by_year_2000_2010_2020_2024": {str(y): sum(1 for r in gc_ug if int(r["CAL_YR"]) == y) for y in (2000, 2010, 2020, 2024)},
        },
    }

    # ---------- 6. annual series + hours + rate ----------
    # hours
    hrs_all = defaultdict(int)
    hrs_ug = defaultdict(int)
    hrs_ug_c = defaultdict(int)
    hrs_ug_m = defaultdict(int)
    m_years = set()
    for r in M:
        yy = int(r["CALENDAR_YR"])
        if not (Y0 <= yy <= Y1):
            continue
        m_years.add(yy)
        h = int(r["ANNUAL_HRS"]) if (r.get("ANNUAL_HRS") or "").isdigit() else 0
        hrs_all[yy] += h
        if r["SUBUNIT_CD"] == "01":
            hrs_ug[yy] += h
            if r["C_M_IND"] == "C":
                hrs_ug_c[yy] += h
            elif r["C_M_IND"] == "M":
                hrs_ug_m[yy] += h
    ug_by_year = Counter(int(r["CAL_YR"]) for r in ug)
    ugc_by_year = Counter(int(r["CAL_YR"]) for r in ug if r["COAL_METAL_IND"] == "C")
    ugm_by_year = Counter(int(r["CAL_YR"]) for r in ug if r["COAL_METAL_IND"] == "M")
    years = list(range(Y0, Y1 + 1))
    series = []
    for y in years:
        rate = round(ug_by_year.get(y, 0) / hrs_ug[y] * 200000, 3) if hrs_ug.get(y) else None
        rate_c = round(ugc_by_year.get(y, 0) / hrs_ug_c[y] * 200000, 3) if hrs_ug_c.get(y) else None
        rate_m = round(ugm_by_year.get(y, 0) / hrs_ug_m[y] * 200000, 3) if hrs_ug_m.get(y) else None
        series.append({"year": y, "ug_injuries": ug_by_year.get(y, 0), "ug_hours": hrs_ug.get(y, 0),
                       "rate_per_200k_h": rate, "coal_injuries": ugc_by_year.get(y, 0),
                       "coal_rate": rate_c, "metal_injuries": ugm_by_year.get(y, 0), "metal_rate": rate_m})
    out["annual_series"] = series
    out["hours"] = {"years_present_in_MinesProdYearly": len(m_years),
                    "total_all_hours_2000_2024": sum(hrs_all.values()),
                    "total_ug_hours_2000_2024": sum(hrs_ug.values()),
                    "ug_coal_hours_2000_2024": sum(hrs_ug_c.values()),
                    "ug_metal_hours_2000_2024": sum(hrs_ug_m.values())}

    # trend models
    rate_vals = [s["rate_per_200k_h"] for s in series]
    inj_vals = [s["ug_injuries"] for s in series]
    # log-linear on rate
    rate_trend = ols_loglin(years, rate_vals)
    inj_trend = ols_loglin(years, inj_vals)
    # Poisson with offset log(hours)
    x = np.array(years, dtype=float)
    yv = np.array(inj_vals, dtype=float)
    off = np.log(np.array([hrs_ug[y] for y in years], dtype=float))
    pois = sm.GLM(yv, sm.add_constant(x), family=sm.families.Poisson(), offset=off).fit()
    b = pois.params[1]
    ci = pois.conf_int()[1]
    # sensitivity: 2000-2019, exclude 2020
    idx_19 = [i for i, y in enumerate(years) if y <= 2019]
    rate_trend_19 = ols_loglin([years[i] for i in idx_19], [rate_vals[i] for i in idx_19])
    idx_no20 = [i for i, y in enumerate(years) if y != 2020]
    rate_trend_no20 = ols_loglin([years[i] for i in idx_no20], [rate_vals[i] for i in idx_no20])
    out["trend"] = {
        "log_linear_rate_2000_2024": rate_trend,
        "log_linear_injuries_2000_2024": inj_trend,
        "poisson_with_offset_ug_hours_2000_2024": {
            "annual_change_pct": round(float((math.exp(b) - 1) * 100), 3),
            "ci95_pct": [round(float((math.exp(ci[0]) - 1) * 100), 3), round(float((math.exp(ci[1]) - 1) * 100), 3)],
            "p": float(pois.pvalues[1]),
        },
        "sensitivity_rate_2000_2019": rate_trend_19,
        "sensitivity_rate_excl_2020": rate_trend_no20,
        "rate_2000_2010_2020_2024": {str(y): next(s["rate_per_200k_h"] for s in series if s["year"] == y)
                                     for y in (2000, 2010, 2020, 2024)},
        "injuries_2000_2010_2020_2024": {str(y): ug_by_year.get(y, 0) for y in (2000, 2010, 2020, 2024)},
        "change_2000_2024_injuries_pct": round(100.0 * (ug_by_year[2024] - ug_by_year[2000]) / ug_by_year[2000], 1),
        "change_2000_2024_hours_pct": round(100.0 * (hrs_ug[2024] - hrs_ug[2000]) / hrs_ug[2000], 1),
        "change_2000_2024_rate_pct": round(100.0 * (rate_vals[-1] - rate_vals[0]) / rate_vals[0], 1),
    }

    # ---------- 7. sensitivity analyses ----------
    def summary(sub, total):
        loc_c = Counter(r["UG_LOCATION"] for r in sub)
        inter = [r for r in sub if r["UG_LOCATION"] == "INTERSECTION"]
        face_s = [r for r in sub if r["UG_LOCATION"] == "FACE"]
        sev_i = sum(1 for r in inter if r["DEGREE_INJURY_CD"] in SEV_CODES)
        sev_f = sum(1 for r in face_s if r["DEGREE_INJURY_CD"] in SEV_CODES)
        return {"n": len(sub), "intersection_n": len(inter), "intersection_share_pct": pct(len(inter), len(sub)),
                "intersection_severe_pct": pct(sev_i, len(inter)), "face_severe_pct": pct(sev_f, len(face_s)),
                "not_marked_share_pct": pct(loc_c.get("NOT MARKED", 0), len(sub)),
                "top_locations": {k: pct(v, len(sub)) for k, v in loc_c.most_common(5)}}

    excl_nm = [r for r in ug if r["UG_LOCATION"] != "NOT MARKED"]
    excl_mm = [r for r in ug if r["UG_MINING_METHOD"] not in ("No Value Found", "", "?", "NO VALUE FOUND")]
    coal = [r for r in ug if r["COAL_METAL_IND"] == "C"]
    metal = [r for r in ug if r["COAL_METAL_IND"] == "M"]
    no20 = [r for r in ug if int(r["CAL_YR"]) != 2020]
    nearface = [r for r in ug if r["UG_LOCATION"] in ("FACE", "LAST OPEN CROSSCUT")]
    nearface_sev = sum(1 for r in nearface if r["DEGREE_INJURY_CD"] in SEV_CODES)

    out["sensitivity"] = {
        "S1_excl_not_marked": summary(excl_nm, len(ug)),
        "S2_excl_missing_method": summary(excl_mm, len(ug)),
        "S3a_coal_only": summary(coal, len(coal)),
        "S3b_metal_nonmetal_only": summary(metal, len(metal)),
        "S4_excl_2020": summary(no20, len(ug)),
        "S5_face_plus_last_open_crosscut": {"n": len(nearface), "share_pct": pct(len(nearface), len(ug)),
                                             "severe": nearface_sev, "severe_pct": pct(nearface_sev, len(nearface)),
                                             "severe_ci95_pct": wilson(nearface_sev, len(nearface))},
    }
    # severity test excluding 2020
    tab_s4 = [[sum(1 for r in no20 if r["UG_LOCATION"] == l and r["DEGREE_INJURY_CD"] in SEV_CODES),
               sum(1 for r in no20 if r["UG_LOCATION"] == l and r["DEGREE_INJURY_CD"] not in SEV_CODES)]
              for l in loc_list if l != "NOT MARKED"]
    out["sensitivity"]["S4_excl_2020_severe_test"] = chi2_cramers(tab_s4)

    # coal vs metal location test (exclude missing commodity)
    tab_cm_loc = [[sum(1 for r in coal if r["UG_LOCATION"] == l), sum(1 for r in metal if r["UG_LOCATION"] == l)]
                  for l in loc_list]
    out["sensitivity"]["coal_vs_metal_location_test"] = chi2_cramers(tab_cm_loc)

    # 2010–2024 stability: location shares early vs late period
    early = [r for r in ug if 2000 <= int(r["CAL_YR"]) <= 2004]
    late = [r for r in ug if 2020 <= int(r["CAL_YR"]) <= 2024]
    out["sensitivity"]["period_2000_2004_vs_2020_2024"] = {
        "early_n": len(early), "late_n": len(late),
        "early_shares": {k: pct(v, len(early)) for k, v in Counter(r["UG_LOCATION"] for r in early).most_common()},
        "late_shares": {k: pct(v, len(late)) for k, v in Counter(r["UG_LOCATION"] for r in late).most_common()},
        "early_severe_pct": pct(sum(1 for r in early if r["DEGREE_INJURY_CD"] in SEV_CODES), len(early)),
        "late_severe_pct": pct(sum(1 for r in late if r["DEGREE_INJURY_CD"] in SEV_CODES), len(late)),
    }

    # ---------- 8. fatal & severe case counts by location x year summary ----------
    out["summary"] = {
        "severe_total": sum(1 for r in ug if r["DEGREE_INJURY_CD"] in SEV_CODES),
        "severe_pct": pct(sum(1 for r in ug if r["DEGREE_INJURY_CD"] in SEV_CODES), len(ug)),
        "fatal_total": sum(1 for r in ug if r["DEGREE_INJURY_CD"] == "01"),
        "fatal_pct": pct(sum(1 for r in ug if r["DEGREE_INJURY_CD"] == "01"), len(ug)),
        "intersection_share_pct": pct(locs_ug["INTERSECTION"], len(ug)),
        "intersection_severe_pct": pct(sum(1 for r in ug if r["UG_LOCATION"] == "INTERSECTION" and r["DEGREE_INJURY_CD"] in SEV_CODES),
                                       locs_ug["INTERSECTION"]),
        "face_share_pct": pct(locs_ug["FACE"], len(ug)),
        "face_severe_pct": pct(sum(1 for r in ug if r["UG_LOCATION"] == "FACE" and r["DEGREE_INJURY_CD"] in SEV_CODES),
                               locs_ug["FACE"]),
        "face_plus_crosscut_share_pct": pct(locs_ug["FACE"] + locs_ug["LAST OPEN CROSSCUT"], len(ug)),
    }

    # ---------- 9. coding break diagnosis ----------
    cross_y = Counter(int(r["CAL_YR"]) for r in ug if r["UG_LOCATION"] == "LAST OPEN CROSSCUT")
    other_y = Counter(int(r["CAL_YR"]) for r in ug if r["UG_LOCATION"] == "OTHER")
    nm_y = Counter(int(r["CAL_YR"]) for r in ug if r["UG_LOCATION"] == "NOT MARKED")
    pre_break = [r for r in ug if int(r["CAL_YR"]) <= 2003]
    post_break = [r for r in ug if int(r["CAL_YR"]) >= 2005]
    out["coding_break"] = {
        "note": "UG_LOCATION 的 LAST OPEN CROSSCUT 2000-2002 年仅 0/1/2 条，2003 年 317 条，2004 年 1,571 条；同期 OTHER 从 1,727 降至 170 再至 3、NOT MARKED 从 942 降至 53 再至 4，显示 2003-2004 年 MSHA 调整了位置编码口径。位置构成比较的主窗口应为 2005-2024，2000-2024 只作全期敏感性。",
        "last_open_crosscut_by_year": {str(y): cross_y.get(y, 0) for y in years},
        "other_by_year": {str(y): other_y.get(y, 0) for y in years},
        "not_marked_by_year": {str(y): nm_y.get(y, 0) for y in years},
        "pre_2004_n": len(pre_break), "post_2005_n": len(post_break),
        "pre_2004_shares_pct": {k: pct(v, len(pre_break)) for k, v in Counter(r["UG_LOCATION"] for r in pre_break).most_common()},
        "post_2005_shares_pct": {k: pct(v, len(post_break)) for k, v in Counter(r["UG_LOCATION"] for r in post_break).most_common()},
    }

    # ---------- 10. primary window 2005-2024 ----------
    w = post_break
    w_locs = [k for k, _ in Counter(r["UG_LOCATION"] for r in w).most_common()]
    w_rows = []
    for loc in w_locs:
        sub = [r for r in w if r["UG_LOCATION"] == loc]
        n = len(sub)
        sev = sum(1 for r in sub if r["DEGREE_INJURY_CD"] in SEV_CODES)
        fat = sum(1 for r in sub if r["DEGREE_INJURY_CD"] == "01")
        byy = Counter(int(r["CAL_YR"]) for r in sub)
        w_rows.append({
            "location": loc, "n": n, "share_pct": pct(n, len(w)), "share_ci95_pct": wilson(n, len(w)),
            "severe_01_02": sev, "severe_pct": pct(sev, n), "severe_ci95_pct": wilson(sev, n),
            "fatal": fat, "fatal_pct": pct(fat, n), "fatal_ci95_pct": wilson(fat, n),
            "coal_n": sum(1 for r in sub if r["COAL_METAL_IND"] == "C"),
            "coal_pct": pct(sum(1 for r in sub if r["COAL_METAL_IND"] == "C"), n),
            "y2005": byy.get(2005, 0), "y2015": byy.get(2015, 0), "y2024": byy.get(2024, 0),
            "change_2005_2024_pct": (round(100.0 * (byy.get(2024, 0) - byy.get(2005, 0)) / byy.get(2005, 0), 1)
                                     if byy.get(2005, 0) else None),
            "top_classification": [{"classification": k, "n": v}
                                   for k, v in Counter(r["CLASSIFICATION"] for r in sub).most_common(3)],
            "top_method": [{"method": k, "n": v}
                           for k, v in Counter(r["UG_MINING_METHOD"] for r in sub).most_common(3)],
        })
    w_sev_test = chi2_cramers([[r["severe_01_02"], r["n"] - r["severe_01_02"]] for r in w_rows])
    w_sev_test_excl = chi2_cramers([[r["severe_01_02"], r["n"] - r["severe_01_02"]] for r in w_rows
                                    if r["location"] not in ("NOT MARKED", "OTHER")])
    w_face = next(r for r in w_rows if r["location"] == "FACE")
    w_pair = []
    w_others = [r for r in w_rows if r["location"] not in ("FACE", "NOT MARKED", "OTHER")]
    for r in w_others:
        tab = [[w_face["severe_01_02"], w_face["n"] - w_face["severe_01_02"]],
               [r["severe_01_02"], r["n"] - r["severe_01_02"]]]
        chi2, p, dof, ex = stats.chi2_contingency(tab, correction=False)
        orr, p_f = stats.fisher_exact(tab)
        w_pair.append({"location": r["location"], "severe_pct": r["severe_pct"],
                       "face_severe_pct": w_face["severe_pct"],
                       "risk_ratio": round((r["severe_01_02"] / r["n"]) / (w_face["severe_01_02"] / w_face["n"]), 3),
                       "chi2_p": float(p), "fisher_p": float(p_f),
                       "p_bonferroni": min(1.0, float(p) * len(w_others)),
                       "p_fisher_bonferroni": min(1.0, float(p_f) * len(w_others))})
    w_coal = [r for r in w if r["COAL_METAL_IND"] == "C"]
    w_metal = [r for r in w if r["COAL_METAL_IND"] == "M"]
    w_loc_list = sorted(set(r["UG_LOCATION"] for r in w))
    w_cm_test = chi2_cramers([[sum(1 for r in w_coal if r["UG_LOCATION"] == l),
                              sum(1 for r in w_metal if r["UG_LOCATION"] == l)] for l in w_loc_list])
    # intersection share trend 2005-2024 (Poisson with log total offset)
    wy = list(range(2005, 2025))
    inter_n = np.array([sum(1 for r in w if int(r["CAL_YR"]) == y and r["UG_LOCATION"] == "INTERSECTION")
                        for y in wy], dtype=float)
    tot_n = np.array([sum(1 for r in w if int(r["CAL_YR"]) == y) for y in wy], dtype=float)
    cross_n = np.array([sum(1 for r in w if int(r["CAL_YR"]) == y and r["UG_LOCATION"] == "LAST OPEN CROSSCUT")
                        for y in wy], dtype=float)
    face_n = np.array([sum(1 for r in w if int(r["CAL_YR"]) == y and r["UG_LOCATION"] == "FACE")
                       for y in wy], dtype=float)
    wy_arr = np.array(wy, dtype=float)

    def share_pois(counts, tot):
        m = sm.GLM(counts, sm.add_constant(wy_arr), family=sm.families.Poisson(), offset=np.log(tot)).fit()
        b = m.params[1]
        ci = m.conf_int()[1]
        return {"annual_change_pct": round(float((math.exp(b) - 1) * 100), 3),
                "ci95_pct": [round(float((math.exp(ci[0]) - 1) * 100), 3),
                             round(float((math.exp(ci[1]) - 1) * 100), 3)],
                "p": float(m.pvalues[1])}

    out["primary_window_2005_2024"] = {
        "n": len(w), "severe_01_02": sum(1 for r in w if r["DEGREE_INJURY_CD"] in SEV_CODES),
        "fatal": sum(1 for r in w if r["DEGREE_INJURY_CD"] == "01"),
        "location_table": w_rows,
        "severe_proportion_test_all": w_sev_test,
        "severe_proportion_test_excl_small": w_sev_test_excl,
        "pairwise_vs_face_severe": w_pair,
        "coal_metal_location_test": w_cm_test,
        "coal": {"n": len(w_coal), "top_locations": {k: pct(v, len(w_coal))
                                                    for k, v in Counter(r["UG_LOCATION"] for r in w_coal).most_common()}},
        "metal": {"n": len(w_metal), "top_locations": {k: pct(v, len(w_metal))
                                                      for k, v in Counter(r["UG_LOCATION"] for r in w_metal).most_common()}},
        "share_trend_2005_2024_poisson": {
            "intersection_vs_total": share_pois(inter_n, tot_n),
            "last_open_crosscut_vs_total": share_pois(cross_n, tot_n),
            "face_vs_total": share_pois(face_n, tot_n),
        },
    }
    # primary-window method table, location x classification, ground control
    w_mth = Counter(r["UG_MINING_METHOD"] for r in w)
    w_mth_rows = []
    for mth, n in w_mth.most_common():
        sub = [r for r in w if r["UG_MINING_METHOD"] == mth]
        sev = sum(1 for r in sub if r["DEGREE_INJURY_CD"] in SEV_CODES)
        fat = sum(1 for r in sub if r["DEGREE_INJURY_CD"] == "01")
        byy = Counter(int(r["CAL_YR"]) for r in sub)
        w_mth_rows.append({"method": mth, "n": n, "share_pct": pct(n, len(w)),
                           "share_ci95_pct": wilson(n, len(w)),
                           "severe_01_02": sev, "severe_pct": pct(sev, n),
                           "fatal": fat, "fatal_pct": pct(fat, n),
                           "y2005": byy.get(2005, 0), "y2024": byy.get(2024, 0),
                           "change_2005_2024_pct": (round(100.0 * (byy.get(2024, 0) - byy.get(2005, 0)) / byy.get(2005, 0), 1)
                                                    if byy.get(2005, 0) else None)})
    out["primary_window_2005_2024"]["method_table"] = w_mth_rows
    out["primary_window_2005_2024"]["location_x_classification_top20"] = [
        {"location": k[0], "classification": k[1], "n": v}
        for k, v in Counter((r["UG_LOCATION"], r["CLASSIFICATION"]) for r in w).most_common(20)]
    out["primary_window_2005_2024"]["location_x_method_top20"] = [
        {"location": k[0], "method": k[1], "n": v}
        for k, v in Counter((r["UG_LOCATION"], r["UG_MINING_METHOD"]) for r in w).most_common(20)]
    w_gc = [r for r in w if r["CLASSIFICATION"] in gc_codes]
    out["primary_window_2005_2024"]["ground_control"] = {
        "n": len(w_gc), "severe_01_02": sum(1 for r in w_gc if r["DEGREE_INJURY_CD"] in SEV_CODES),
        "fatal": sum(1 for r in w_gc if r["DEGREE_INJURY_CD"] == "01"),
        "location": dict(Counter(r["UG_LOCATION"] for r in w_gc).most_common()),
        "method": dict(Counter(r["UG_MINING_METHOD"] for r in w_gc).most_common()),
        "by_year_2005_2010_2020_2024": {str(y): sum(1 for r in w_gc if int(r["CAL_YR"]) == y)
                                        for y in (2005, 2010, 2020, 2024)},
    }
    # primary-window pairwise severe, coal/metal already in w_pair; fatal class by location
    out["primary_window_2005_2024"]["fatal_class_by_location"] = {
        loc: dict(Counter(r["CLASSIFICATION"] for r in w
                          if r["UG_LOCATION"] == loc and r["DEGREE_INJURY_CD"] == "01").most_common(5))
        for loc in w_locs}

    out_path = OUT_DIR / "stage1_msha_loc_check.json"
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("written", out_path, out_path.stat().st_size)

    # console summary
    print("\n== integrity ==")
    print(json.dumps(out["integrity"], ensure_ascii=False, indent=1))
    print("\n== locations ==")
    for r in loc_rows:
        print(f"{r['location']:<28} n={r['n']:>6} share={r['share_pct']:>5}% CI={r['share_ci95_pct']} "
              f"sev={r['severe_01_02']:>4} ({r['severe_pct']}%) CI={r['severe_ci95_pct']} fat={r['fatal']:>3} "
              f"({r['fatal_pct']}%) coal={r['coal_pct']}% 2000={r['y2000']} 2024={r['y2024']} chg={r['change_2000_2024_pct']}")
    print("\n== methods ==")
    for r in mth_rows:
        print(f"{r['method']:<26} n={r['n']:>6} share={r['share_pct']}% sev={r['severe_pct']}% fat={r['fatal']} 2000={r['y2000']} 2024={r['y2024']}")
    print("\n== tests ==")
    for k, v in out["tests"].items():
        if k == "pairwise_vs_face_severe":
            print("pairwise vs FACE:")
            for p in v:
                print("  ", p)
        else:
            print(k, v)
    print("\n== missing ==")
    print(json.dumps(out["missing_profile"], ensure_ascii=False)[:1200])
    print("\n== trend ==")
    print(json.dumps(out["trend"], ensure_ascii=False, indent=1))
    print("\n== sensitivity ==")
    for k, v in out["sensitivity"].items():
        print(k, v)
    print("\n== summary ==")
    print(json.dumps(out["summary"], ensure_ascii=False))
    print("\n== coding break ==")
    print(json.dumps(out["coding_break"], ensure_ascii=False, indent=1)[:1800])
    print("\n== primary window 2005-2024 ==")
    for r in out["primary_window_2005_2024"]["location_table"]:
        print(f"{r['location']:<26} n={r['n']:>6} share={r['share_pct']}% CI={r['share_ci95_pct']} "
              f"sev={r['severe_01_02']:>4} ({r['severe_pct']}%) CI={r['severe_ci95_pct']} fat={r['fatal']:>3} "
              f"coal={r['coal_pct']}% 2005={r['y2005']} 2024={r['y2024']} chg={r['change_2005_2024_pct']}")
    print("severe test", out["primary_window_2005_2024"]["severe_proportion_test_all"])
    print("severe test excl small", out["primary_window_2005_2024"]["severe_proportion_test_excl_small"])
    for p in out["primary_window_2005_2024"]["pairwise_vs_face_severe"]:
        print("  pair", p)
    print("coal/metal test", out["primary_window_2005_2024"]["coal_metal_location_test"])
    print("coal", out["primary_window_2005_2024"]["coal"])
    print("metal", out["primary_window_2005_2024"]["metal"])
    print("share trends", json.dumps(out["primary_window_2005_2024"]["share_trend_2005_2024_poisson"], ensure_ascii=False))


if __name__ == "__main__":
    main()
