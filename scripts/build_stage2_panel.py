# -*- coding: utf-8 -*-
"""round-016 候选 1 阶段 2 数据构建：从 MSHA OGD 原始缓存生成派生面板。

输入（只读）：
  _src/round014_radar/_cache_msha/Accidents.zip
  _src/round014_radar/_cache_msha/MinesProdYearly.zip
输出（阶段2-MSHA地下位置方法/）：
  msah_ug_injuries_2000_2024.csv
  underground_hours_2000_2024.csv
  location_year_panel_2005_2024.csv
  location_primary_table.csv
  method_primary_table.csv
  location_classification_2005_2024.csv
  location_method_2005_2024.csv
  build_meta.json
"""
import csv
import hashlib
import io
import json
import math
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIPE = HERE.parent.parent.parent
MSHA = PIPE / "_src" / "round014_radar" / "_cache_msha"
OUT = PIPE / "阶段2-MSHA地下位置方法"
OUT.mkdir(parents=True, exist_ok=True)
Y0, Y1 = 2000, 2024
W0, W1 = 2005, 2024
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
        return [None, None]
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denom
    return [round(100 * (center - half), 2), round(100 * (center + half), 2)]


def write_csv(path, rows, fieldnames):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fieldnames})


def main():
    A = load("Accidents.zip", "Accidents.txt")
    M = load("MinesProdYearly.zip", "MinesProdYearly.txt")

    allw = [r for r in A if Y0 <= int(r["CAL_YR"]) <= Y1]
    inj = [r for r in allw if r["DEGREE_INJURY_CD"] in INJ_CODES]
    ug = [r for r in inj if r["SUBUNIT"] == "UNDERGROUND"]
    w = [r for r in ug if W0 <= int(r["CAL_YR"]) <= W1]

    # 1. injury-level derived table (78,451 rows)
    fields = ["DOCUMENT_NO", "MINE_ID", "CAL_YR", "CAL_QTR", "COAL_METAL_IND", "SUBUNIT_CD",
              "DEGREE_INJURY_CD", "DEGREE_INJURY", "severe_01_02", "fatal_01",
              "UG_LOCATION_CD", "UG_LOCATION", "UG_MINING_METHOD_CD", "UG_MINING_METHOD",
              "CLASSIFICATION_CD", "CLASSIFICATION", "ACCIDENT_TYPE_CD", "ACCIDENT_TYPE",
              "OCCUPATION_CD", "OCCUPATION", "ACTIVITY_CD", "ACTIVITY",
              "INJURY_SOURCE_CD", "INJURY_SOURCE", "NATURE_INJURY_CD", "NATURE_INJURY",
              "INJ_BODY_PART_CD", "INJ_BODY_PART", "TOT_EXPER", "MINE_EXPER", "JOB_EXPER",
              "DAYS_LOST", "DAYS_RESTRICT", "SCHEDULE_CHARGE"]
    rows = []
    for r in ug:
        rows.append({
            "DOCUMENT_NO": r.get("DOCUMENT_NO", ""), "MINE_ID": r.get("MINE_ID", ""),
            "CAL_YR": int(r["CAL_YR"]), "CAL_QTR": r.get("CAL_QTR", ""),
            "COAL_METAL_IND": r.get("COAL_METAL_IND", ""), "SUBUNIT_CD": r.get("SUBUNIT_CD", ""),
            "DEGREE_INJURY_CD": r.get("DEGREE_INJURY_CD", ""), "DEGREE_INJURY": r.get("DEGREE_INJURY", ""),
            "severe_01_02": int(r["DEGREE_INJURY_CD"] in SEV_CODES),
            "fatal_01": int(r["DEGREE_INJURY_CD"] == "01"),
            "UG_LOCATION_CD": r.get("UG_LOCATION_CD", ""), "UG_LOCATION": r.get("UG_LOCATION", ""),
            "UG_MINING_METHOD_CD": r.get("UG_MINING_METHOD_CD", ""), "UG_MINING_METHOD": r.get("UG_MINING_METHOD", ""),
            "CLASSIFICATION_CD": r.get("CLASSIFICATION_CD", ""), "CLASSIFICATION": r.get("CLASSIFICATION", ""),
            "ACCIDENT_TYPE_CD": r.get("ACCIDENT_TYPE_CD", ""), "ACCIDENT_TYPE": r.get("ACCIDENT_TYPE", ""),
            "OCCUPATION_CD": r.get("OCCUPATION_CD", ""), "OCCUPATION": r.get("OCCUPATION", ""),
            "ACTIVITY_CD": r.get("ACTIVITY_CD", ""), "ACTIVITY": r.get("ACTIVITY", ""),
            "INJURY_SOURCE_CD": r.get("INJURY_SOURCE_CD", ""), "INJURY_SOURCE": r.get("INJURY_SOURCE", ""),
            "NATURE_INJURY_CD": r.get("NATURE_INJURY_CD", ""), "NATURE_INJURY": r.get("NATURE_INJURY", ""),
            "INJ_BODY_PART_CD": r.get("INJ_BODY_PART_CD", ""), "INJ_BODY_PART": r.get("INJ_BODY_PART", ""),
            "TOT_EXPER": r.get("TOT_EXPER", ""), "MINE_EXPER": r.get("MINE_EXPER", ""),
            "JOB_EXPER": r.get("JOB_EXPER", ""), "DAYS_LOST": r.get("DAYS_LOST", ""),
            "DAYS_RESTRICT": r.get("DAYS_RESTRICT", ""), "SCHEDULE_CHARGE": r.get("SCHEDULE_CHARGE", ""),
        })
    write_csv(OUT / "msah_ug_injuries_2000_2024.csv", rows, fields)

    # 2. underground hours by year 2000-2024
    hrs_all = defaultdict(int)
    hrs_ug = defaultdict(int)
    hrs_c = defaultdict(int)
    hrs_m = defaultdict(int)
    mine_years = defaultdict(set)
    for r in M:
        yy = int(r["CALENDAR_YR"])
        if not (Y0 <= yy <= Y1):
            continue
        h = int(r["ANNUAL_HRS"]) if (r.get("ANNUAL_HRS") or "").isdigit() else 0
        hrs_all[yy] += h
        if r["SUBUNIT_CD"] == "01":
            hrs_ug[yy] += h
            mine_years[yy].add(r["MINE_ID"])
            if r["C_M_IND"] == "C":
                hrs_c[yy] += h
            elif r["C_M_IND"] == "M":
                hrs_m[yy] += h
    years = list(range(Y0, Y1 + 1))
    hrs_rows = [{"year": y, "all_hours": hrs_all[y], "ug_hours": hrs_ug[y],
                 "ug_coal_hours": hrs_c[y], "ug_metal_hours": hrs_m[y],
                 "ug_mines_with_hours": len(mine_years[y])} for y in years]
    write_csv(OUT / "underground_hours_2000_2024.csv", hrs_rows,
              ["year", "all_hours", "ug_hours", "ug_coal_hours", "ug_metal_hours", "ug_mines_with_hours"])

    # 3. location x year panel 2005-2024
    loc_order = ["LAST OPEN CROSSCUT", "FACE", "INTERSECTION", "VERTICAL SHAFT", "SLOPE/INCLINED SHAFT",
                 "UNDERGROUND SHOP/OFFICE", "OTHER", "NOT MARKED"]
    ly_rows = []
    for y in range(W0, W1 + 1):
        for loc in loc_order:
            sub = [r for r in w if int(r["CAL_YR"]) == y and r["UG_LOCATION"] == loc]
            ly_rows.append({
                "year": y, "location": loc, "n": len(sub),
                "severe_01_02": sum(1 for r in sub if r["DEGREE_INJURY_CD"] in SEV_CODES),
                "fatal_01": sum(1 for r in sub if r["DEGREE_INJURY_CD"] == "01"),
                "coal_n": sum(1 for r in sub if r["COAL_METAL_IND"] == "C"),
                "metal_n": sum(1 for r in sub if r["COAL_METAL_IND"] == "M"),
            })
    write_csv(OUT / "location_year_panel_2005_2024.csv", ly_rows,
              ["year", "location", "n", "severe_01_02", "fatal_01", "coal_n", "metal_n"])

    # 4. location primary table 2005-2024
    primary_loc = []
    for loc in loc_order:
        sub = [r for r in w if r["UG_LOCATION"] == loc]
        n = len(sub)
        sev = sum(1 for r in sub if r["DEGREE_INJURY_CD"] in SEV_CODES)
        fat = sum(1 for r in sub if r["DEGREE_INJURY_CD"] == "01")
        byy = Counter(int(r["CAL_YR"]) for r in sub)
        coal = sum(1 for r in sub if r["COAL_METAL_IND"] == "C")
        metal = sum(1 for r in sub if r["COAL_METAL_IND"] == "M")
        primary_loc.append({
            "location": loc, "n": n, "share_pct": pct(n, len(w)),
            "share_ci95_low": wilson(n, len(w))[0], "share_ci95_high": wilson(n, len(w))[1],
            "severe_01_02": sev, "severe_pct": pct(sev, n),
            "severe_ci95_low": wilson(sev, n)[0], "severe_ci95_high": wilson(sev, n)[1],
            "fatal_01": fat, "fatal_pct": pct(fat, n),
            "fatal_ci95_low": wilson(fat, n)[0], "fatal_ci95_high": wilson(fat, n)[1],
            "coal_n": coal, "coal_pct": pct(coal, n), "metal_n": metal, "metal_pct": pct(metal, n),
            "y2005": byy.get(2005, 0), "y2015": byy.get(2015, 0), "y2024": byy.get(2024, 0),
            "change_2005_2024_pct": round(100.0 * (byy.get(2024, 0) - byy.get(2005, 0)) / byy.get(2005, 0), 1)
            if byy.get(2005, 0) else "",
        })
    # TOTAL row
    tot_sev = sum(1 for r in w if r["DEGREE_INJURY_CD"] in SEV_CODES)
    tot_fat = sum(1 for r in w if r["DEGREE_INJURY_CD"] == "01")
    tot_coal = sum(1 for r in w if r["COAL_METAL_IND"] == "C")
    tot_metal = sum(1 for r in w if r["COAL_METAL_IND"] == "M")
    primary_loc.append({
        "location": "TOTAL", "n": len(w), "share_pct": 100.0, "share_ci95_low": 100.0, "share_ci95_high": 100.0,
        "severe_01_02": tot_sev, "severe_pct": pct(tot_sev, len(w)),
        "severe_ci95_low": wilson(tot_sev, len(w))[0], "severe_ci95_high": wilson(tot_sev, len(w))[1],
        "fatal_01": tot_fat, "fatal_pct": pct(tot_fat, len(w)),
        "fatal_ci95_low": wilson(tot_fat, len(w))[0], "fatal_ci95_high": wilson(tot_fat, len(w))[1],
        "coal_n": tot_coal, "coal_pct": pct(tot_coal, len(w)), "metal_n": tot_metal, "metal_pct": pct(tot_metal, len(w)),
        "y2005": sum(1 for r in w if int(r["CAL_YR"]) == 2005),
        "y2015": sum(1 for r in w if int(r["CAL_YR"]) == 2015),
        "y2024": sum(1 for r in w if int(r["CAL_YR"]) == 2024),
        "change_2005_2024_pct": round(100.0 * (sum(1 for r in w if int(r["CAL_YR"]) == 2024) -
                                               sum(1 for r in w if int(r["CAL_YR"]) == 2005)) /
                                       sum(1 for r in w if int(r["CAL_YR"]) == 2005), 1),
    })
    write_csv(OUT / "location_primary_table.csv", primary_loc,
              ["location", "n", "share_pct", "share_ci95_low", "share_ci95_high",
               "severe_01_02", "severe_pct", "severe_ci95_low", "severe_ci95_high",
               "fatal_01", "fatal_pct", "fatal_ci95_low", "fatal_ci95_high",
               "coal_n", "coal_pct", "metal_n", "metal_pct", "y2005", "y2015", "y2024", "change_2005_2024_pct"])

    # 5. method primary table
    mth_vals = [k for k, _ in Counter(r["UG_MINING_METHOD"] for r in w).most_common()]
    method_rows = []
    for mth in mth_vals:
        sub = [r for r in w if r["UG_MINING_METHOD"] == mth]
        n = len(sub)
        sev = sum(1 for r in sub if r["DEGREE_INJURY_CD"] in SEV_CODES)
        fat = sum(1 for r in sub if r["DEGREE_INJURY_CD"] == "01")
        byy = Counter(int(r["CAL_YR"]) for r in sub)
        method_rows.append({
            "method": mth, "n": n, "share_pct": pct(n, len(w)),
            "share_ci95_low": wilson(n, len(w))[0], "share_ci95_high": wilson(n, len(w))[1],
            "severe_01_02": sev, "severe_pct": pct(sev, n),
            "severe_ci95_low": wilson(sev, n)[0], "severe_ci95_high": wilson(sev, n)[1],
            "fatal_01": fat, "fatal_pct": pct(fat, n),
            "y2005": byy.get(2005, 0), "y2015": byy.get(2015, 0), "y2024": byy.get(2024, 0),
            "change_2005_2024_pct": round(100.0 * (byy.get(2024, 0) - byy.get(2005, 0)) / byy.get(2005, 0), 1)
            if byy.get(2005, 0) else "",
        })
    write_csv(OUT / "method_primary_table.csv", method_rows,
              ["method", "n", "share_pct", "share_ci95_low", "share_ci95_high",
               "severe_01_02", "severe_pct", "severe_ci95_low", "severe_ci95_high",
               "fatal_01", "fatal_pct", "y2005", "y2015", "y2024", "change_2005_2024_pct"])

    # 6. location x classification and location x method (primary window)
    lc = Counter((r["UG_LOCATION"], r["CLASSIFICATION"]) for r in w)
    lc_rows = [{"location": k[0], "classification": k[1], "n": v,
                "severe_01_02": sum(1 for r in w if r["UG_LOCATION"] == k[0] and r["CLASSIFICATION"] == k[1]
                                    and r["DEGREE_INJURY_CD"] in SEV_CODES),
                "fatal_01": sum(1 for r in w if r["UG_LOCATION"] == k[0] and r["CLASSIFICATION"] == k[1]
                                and r["DEGREE_INJURY_CD"] == "01")}
               for k, v in lc.most_common()]
    write_csv(OUT / "location_classification_2005_2024.csv", lc_rows,
              ["location", "classification", "n", "severe_01_02", "fatal_01"])
    lm = Counter((r["UG_LOCATION"], r["UG_MINING_METHOD"]) for r in w)
    lm_rows = [{"location": k[0], "method": k[1], "n": v} for k, v in lm.most_common()]
    write_csv(OUT / "location_method_2005_2024.csv", lm_rows, ["location", "method", "n"])

    # meta
    def sha(p):
        return hashlib.sha256(p.read_bytes()).hexdigest()

    meta = {
        "source": "MSHA Open Government Data: Accidents.zip + MinesProdYearly.zip (local cache 2026-12-26)",
        "window_raw": "2000-2024", "primary_window": "2005-2024",
        "counts": {"accidents_2000_2024": len(allw), "injuries_2000_2024": len(inj),
                   "underground_injuries_2000_2024": len(ug), "primary_underground_2005_2024": len(w)},
        "outputs": {p.name: {"bytes": p.stat().st_size, "sha256": sha(p)} for p in sorted(OUT.glob("*.csv"))},
    }
    (OUT / "build_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(meta["counts"], ensure_ascii=False))
    print("files:")
    for name, info in meta["outputs"].items():
        print(name, info["bytes"], info["sha256"][:12])


if __name__ == "__main__":
    main()
