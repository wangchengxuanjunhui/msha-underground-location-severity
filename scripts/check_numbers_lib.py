# -*- coding: utf-8 -*-
"""Number reconciliation library for round-016 candidate 1 (MSHA underground location & method).

Reads the manuscript and the stage-2 results / figure sources, and returns a
list of assertion records. Used by check_numbers_v01.py (v1) and
check_numbers_v02.py (v2 + version checks).
"""
import csv
import hashlib
import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = ROOT / "阶段2-MSHA地下位置方法"
S3 = ROOT / "阶段3-MSHA地下位置方法"
SRC = ROOT / "_src" / "round016_msha_loc"
MINUS = "\u2212"

V1 = S3 / "Manuscript_zh_v1_中国安全科学学报.md"
V2 = S3 / "Manuscript_zh_v2_中国安全科学学报.md"
V3 = S3 / "Manuscript_zh_v3_中国安全科学学报.md"
V4 = S3 / "Manuscript_zh_v4_中国安全科学学报.md"
V5 = S3 / "Manuscript_zh_v5_中国安全科学学报.md"


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def nfmt(n):
    return f"{int(n):,}".replace(",", " ")


def ns(s):
    return re.sub(r"\s+", "", s).replace("\u00a0", "")


def sgn(x, nd=3):
    v = f"{abs(x):.{nd}f}"
    return (MINUS if x < 0 else "") + v


def pct(x, nd=2):
    return f"{x:.{nd}f}"


def pf(x):
    if x < 1e-3:
        return f"{x:.2e}"
    return f"{x:.3f}"


def load_csv(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


CN_CLS = {
    "HANDLING OF MATERIALS": "物料搬运",
    "MACHINERY": "机械",
    "FALL OF ROOF OR BACK": "顶板垮落",
    "SLIP OR FALL OF PERSON": "人员滑倒",
    "HANDTOOLS (NONPOWERED)": "手动工具",
    "POWERED HAULAGE": "动力运输",
    "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL": "片帮",
    "IGNITION OR EXPLOSION OF GAS OR DUST": "瓦斯煤尘爆炸",
}

LOC_CN = {
    "LAST OPEN CROSSCUT": "最后开放横川",
    "FACE": "工作面",
    "INTERSECTION": "交叉点",
    "VERTICAL SHAFT": "竖井",
    "SLOPE/INCLINED SHAFT": "斜井",
    "UNDERGROUND SHOP/OFFICE": "地下车间与办公室",
}


def run_checks(md_path, include_v2=False, version="v1", include_v3=False, include_v4=False, include_v5=False):
    text = Path(md_path).read_text(encoding="utf-8")
    t = ns(text)
    lines = text.splitlines()
    res = load_json(S2 / "results_stage2.json")
    vstage2 = load_json(S2 / "verify_stage2_result.json")
    figsrc = load_json(S3 / "figures" / "figure_sources.json")
    inj = load_csv(S2 / "msah_ug_injuries_2000_2024.csv")
    hours = load_csv(S2 / "underground_hours_2000_2024.csv")
    locyear = load_csv(S2 / "location_year_panel_2005_2024.csv")

    checks = []

    def add(group, name, cond, detail=""):
        checks.append({
            "group": group,
            "name": name,
            "status": "PASS" if bool(cond) else "FAIL",
            "detail": detail,
        })

    # ================= A. data & version =================
    sf = res["sample_flow"]
    all_n = len(inj)
    all_sev = sum(int(r["severe_01_02"]) for r in inj)
    all_fat = sum(int(r["fatal_01"]) for r in inj)
    prim_rows = [r for r in inj if 2005 <= int(r["CAL_YR"]) <= 2024]
    prim_n = len(prim_rows)
    prim_sev = sum(int(r["severe_01_02"]) for r in prim_rows)
    prim_fat = sum(int(r["fatal_01"]) for r in prim_rows)
    prim_coal = sum(1 for r in prim_rows if r["COAL_METAL_IND"] == "C")
    prim_metal = sum(1 for r in prim_rows if r["COAL_METAL_IND"] == "M")

    add("A", "A1 sample_flow 与原始 CSV 一致（265442/232721/78451/55221/893/313/47304/7917）",
        sf["accidents_2000_2024"] == 265442 and sf["injuries_2000_2024"] == 232721
        and sf["underground_2000_2024"] == 78451 and sf["primary_underground_2005_2024"] == 55221
        and sf["primary_severe"] == 893 and sf["primary_fatal"] == 313
        and sf["primary_coal"] == 47304 and sf["primary_metal"] == 7917
        and all_n == 78451 and prim_n == 55221 and prim_sev == 893 and prim_fat == 313
        and prim_coal == 47304 and prim_metal == 7917,
        f"all={all_n} prim={prim_n} sev={prim_sev} fat={prim_fat} coal={prim_coal} metal={prim_metal}")

    add("A", "A2 全期严重 1218（1.55%）与死亡 430（0.55%）",
        all_sev == 1218 and all_fat == 430
        and round(all_sev / all_n * 100, 2) == 1.55 and round(all_fat / all_n * 100, 2) == 0.55
        and "1 218 条（1.55%）" in text and "430 条（0.55%）" in text,
        f"{all_sev} {all_sev/all_n*100:.4f} {all_fat} {all_fat/all_n*100:.4f}")

    add("A", "A3 文本样本流数字：265442/232721/78451/33.71%/55221/893/1.62%/313/0.57%/47304/85.66%/7917/14.34%",
        all(x in t for x in ["265442", "232721", "78451", "33.71%", "55221", "893", "1.62%",
                             "313", "0.57%", "47304", "85.66%", "7917", "14.34%"]),
        "")

    hsum = sum(int(r["ug_hours"]) for r in hours)
    h2000 = int(hours[0]["ug_hours"])
    h2024 = int(hours[-1]["ug_hours"])
    add("A", "A4 井下工时 2320935085；2000 88305822；2024 73363095（−16.9%）",
        hsum == 2320935085 and h2000 == 88305822 and h2024 == 73363095
        and round((h2024 - h2000) / h2000 * 100, 1) == -16.9
        and "2 320 935 085 小时" in text and "88 305 822 小时" in text
        and "73 363 095 小时" in text and "−16.9%" in text,
        f"sum={hsum} delta={(h2024-h2000)/h2000*100:.2f}")

    # location panel closure 2005-2024
    annual = {r["year"]: r for r in res["annual_series_2000_2024"]}
    by_year = {}
    for r in locyear:
        by_year.setdefault(int(r["year"]), []).append(r)
    ok_close = True
    for y in range(2005, 2025):
        rs = by_year.get(y, [])
        if len(rs) != 8:
            ok_close = False
            continue
        if sum(int(x["n"]) for x in rs) != annual[y]["ug_injuries"]:
            ok_close = False
        if sum(int(x["severe_01_02"]) for x in rs) != sum(
                1 for rr in prim_rows if int(rr["CAL_YR"]) == y and int(rr["severe_01_02"]) == 1):
            ok_close = False
        if sum(int(x["fatal_01"]) for x in rs) != sum(
                1 for rr in prim_rows if int(rr["CAL_YR"]) == y and int(rr["fatal_01"]) == 1):
            ok_close = False
    add("A", "A5 location_year_panel 160 行＝20 年×8 类，逐年行和等于年度井下伤害/严重/死亡",
        len(locyear) == 160 and ok_close, f"rows={len(locyear)}")

    # coding break 2000-2005
    yr_cnt = {}
    for y in range(2000, 2006):
        c = Counter(r["UG_LOCATION"] for r in inj if int(r["CAL_YR"]) == y)
        yr_cnt[y] = c
    loc_break = [yr_cnt[y]["LAST OPEN CROSSCUT"] for y in range(2000, 2006)]
    other_2000 = yr_cnt[2000]["OTHER"]
    other_2005 = yr_cnt[2005]["OTHER"]
    nm_2000 = yr_cnt[2000]["NOT MARKED"]
    nm_2005 = yr_cnt[2005]["NOT MARKED"]
    other_nm_2005_2024 = sum(1 for r in prim_rows if r["UG_LOCATION"] in ("OTHER", "NOT MARKED"))
    add("A", "A6 位置编码断点 2000—2005 与 2005 年后 OTHER+NOT MARKED=65",
        loc_break == [0, 1, 2, 317, 1571, 1851] and other_2000 == 1727 and other_2005 == 3
        and nm_2000 == 942 and nm_2005 == 4 and other_nm_2005_2024 == 65
        and "0、1、2 条" in text and "2003 年 317 条" in text and "2004 年 1 571 条" in text
        and "2005 年 1 851 条" in text and "由 1 727 条降至 3 条" in text
        and "由 942 条降至 4 条" in text and "合计仅 65 条" in text,
        f"break={loc_break} other={other_2000}->{other_2005} nm={nm_2000}->{nm_2005} post={other_nm_2005_2024}")

    miss = [r for r in prim_rows if r["UG_MINING_METHOD"] == "NO VALUE FOUND"]
    ml = Counter(r["UG_LOCATION"] for r in miss)
    miss_pct = round(len(miss) / len(prim_rows) * 100, 2)
    loc_share_missing = round(ml["LAST OPEN CROSSCUT"] / len(miss) * 100, 1)
    face_share_missing = round(ml["FACE"] / len(miss) * 100, 1)
    add("A", "A7 采矿方法缺失 3332（6.03%），66.4% 在最后开放横川、17.7% 在工作面",
        len(miss) == 3332 and miss_pct == 6.03 and loc_share_missing == 66.4 and face_share_missing == 17.7
        and "3 332 条（6.03%）" in text and "66.4%" in text and "17.7%" in text,
        f"{len(miss)} {miss_pct} {ml['LAST OPEN CROSSCUT']} {loc_share_missing} {face_share_missing}")

    cls_n = len(set(r["CLASSIFICATION"] for r in prim_rows))
    meth_n = len(set(r["UG_MINING_METHOD"] for r in prim_rows))
    loc_n = len(set(r["UG_LOCATION"] for r in prim_rows))
    add("A", "A8 8 类位置、8 类方法、27 类事故类别（df=182 与 df=49）",
        loc_n == 8 and meth_n == 8 and cls_n == 27
        and res["association_tests"]["location_x_classification_primary"]["df"] == (8 - 1) * (cls_n - 1) == 182
        and res["association_tests"]["location_x_method_primary"]["df"] == (8 - 1) * (meth_n - 1) == 49,
        f"loc={loc_n} meth={meth_n} cls={cls_n}")

    add("A", "A9 阶段 2 独立核验 262 项 PASS 262、FAIL 0",
        vstage2["total"] == 262 and vstage2["pass"] == 262 and vstage2["fail"] == 0,
        f"{vstage2['total']}/{vstage2['pass']}/{vstage2['fail']}")

    rs_sha = sha256(S2 / "results_stage2.json")
    add("A", "A10 results_stage2.json SHA-256 与 figure_sources.json 登记一致",
        figsrc["inputs"]["results_stage2.json"] == rs_sha
        and rs_sha.startswith("a0656033") and rs_sha.endswith("d4a8"),
        rs_sha)

    y20 = res["yearly_primary_2020_check"]
    add("A", "A11 2020 年 1441 例、严重 28 例（1.94%）；2010 与 2019 年率 6.167 与 4.839",
        y20["n"] == 1441 and y20["severe"] == 28 and y20["severe_pct"] == 1.94
        and res["rate_trends"]["rate_2000_2010_2020_2024"] == {"2000": 12.289, "2010": 6.167, "2019": 4.839, "2020": 4.484, "2024": 4.444}
        and "2020 年井下伤害 1 441 例，严重 28 例（1.94%）" in text
        and "2010 年与 2019 年伤害率分别为 6.167 与 4.839" in text,
        str(y20["severe_pct"]))

    # ================= B. Table 1 =================
    for r in res["primary_location_table"]:
        row = (f"| {r['location']} | {nfmt(r['n'])} | {pct(r['share_pct'])}（{pct(r['share_ci95_low'])}—{pct(r['share_ci95_high'])}） "
               f"| {r['severe_01_02']} | {pct(r['severe_pct'])}（{pct(r['severe_ci95_low'])}—{pct(r['severe_ci95_high'])}） "
               f"| {r['fatal_01']} | {pct(r['fatal_pct'])}（{pct(r['fatal_ci95_low'])}—{pct(r['fatal_ci95_high'])}） "
               f"| {pct(r['coal_pct'])} |")
        add("B", f"B 表1行 {r['location']}", ns(row) in t, row)

    pt = res["primary_total"]
    tot_row = (f"| 合计 | {nfmt(pt['n'])} | 100.00 | {pt['severe_01_02']} | {pct(pt['severe_pct'])}（{pct(pt['severe_ci95_low'])}—{pct(pt['severe_ci95_high'])}） "
               f"| {pt['fatal_01']} | {pct(pt['fatal_pct'])}（{pct(pt['fatal_ci95_low'])}—{pct(pt['fatal_ci95_high'])}） | {pct(pt['coal_pct'])} |")
    add("B", "B 表1合计行", ns(tot_row) in t, tot_row)

    l3 = ["LAST OPEN CROSSCUT", "FACE", "INTERSECTION"]
    byloc = {r["location"]: r for r in res["primary_location_table"]}
    n3 = sum(byloc[x]["n"] for x in l3)
    sh3 = round(n3 / pt["n"] * 100, 2)
    add("B", "B 三者合计 49435 例（89.52%），非 89.53%",
        n3 == 49435 and sh3 == 89.52
        and "三者合计49435例（89.52%）" in t and "89.53" not in t,
        f"n={n3} share={sh3} has8953={'89.53' in t}")

    s5 = res["sensitivity"]["S5_near_face_combined"]
    add("B", "B 近工作面合并 43344 例（78.49%），严重 628（1.45%，CI 1.34—1.57）",
        s5["n"] == 43344 and s5["share_pct"] == 78.49 and s5["severe"] == 628
        and s5["severe_pct"] == 1.45 and s5["severe_ci95_pct"] == [1.34, 1.57]
        and "43 344 例（78.49%）" in text and "近工作面严重占比 1.45%（95% CI 1.34% 至 1.57%）" in text,
        str(s5))

    add("B", "B 2005 年 4102 例降至 2024 年 1630 例（−60.3%）",
        pt["y2005"] == 4102 and pt["y2024"] == 1630 and str(pt["change_2005_2024_pct"]) == "-60.3"
        and round((1630 - 4102) / 4102 * 100, 1) == -60.3
        and "由 2005 年 4 102 例降至 2024 年 1 630 例（−60.3%）" in text,
        f"{pt['y2005']}->{pt['y2024']} {pt['change_2005_2024_pct']}")

    # ================= C. Table 2 =================
    for r in res["primary_method_table"]:
        chg = str(r["change_2005_2024_pct"]).replace("-", MINUS)
        row = (f"| {r['method']} | {nfmt(r['n'])} | {pct(r['share_pct'])}（{pct(r['share_ci95_low'])}—{pct(r['share_ci95_high'])}） "
               f"| {r['severe_01_02']} | {pct(r['severe_pct'])}（{pct(r['severe_ci95_low'])}—{pct(r['severe_ci95_high'])}） "
               f"| {r['fatal_01']}（{pct(r['fatal_pct'])}） | {chg} |")
        add("C", f"C 表2行 {r['method']}", ns(row) in t, row)

    mtot = f"| 合计 | {nfmt(pt['n'])} | 100.00 | {pt['severe_01_02']} | {pct(pt['severe_pct'])}（{pct(pt['severe_ci95_low'])}—{pct(pt['severe_ci95_high'])}） | {pt['fatal_01']}（{pct(pt['fatal_pct'])}） | {MINUS}60.3 |"
    add("C", "C 表2合计行", ns(mtot) in t, mtot)

    bm = {r["method"]: r for r in res["primary_method_table"]}
    rest_share = round(sum(bm[k]["share_pct"] for k in ["Other", "NO VALUE FOUND", "Caving", "Hand", "Shortwall"]), 2)
    add("C", "C 连续采煤机 63.30%/长壁 14.93%/传统 8.09%，其余与缺失合计 13.67%（不足 15%）",
        bm["Continuous Mining"]["share_pct"] == 63.3 and bm["Longwall"]["share_pct"] == 14.93
        and bm["Conventional Stoping"]["share_pct"] == 8.09 and rest_share == 13.67 and rest_share < 15
        and "连续采煤机为主（34 956 例，63.30%）" in text and "长壁 8 243 例（14.93%）" in text
        and "传统落矿 4 467 例（8.09%）" in text and "其余类别与缺失合计不足 15%" in text
        and "连续采煤机严重占比 1.53%，长壁 1.69%，崩落 3.75%（240 例，7 例死亡）" in text,
        f"rest={rest_share}")

    a1 = res["association_tests"]["location_x_classification_primary"]
    a2 = res["association_tests"]["location_x_method_primary"]
    add("C", "C 位置×事故类别 chi2 7655.955 df182 V 0.1407；位置×方法 7282.360 df49 V 0.1373",
        round(a1["chi2"], 3) == 7655.955 and a1["df"] == 182 and a1["cramer_v"] == 0.1407
        and round(a2["chi2"], 3) == 7282.36 and a2["df"] == 49 and a2["cramer_v"] == 0.1373
        and "位置与事故类别显著关联（卡方 7 655.955，df=182，p<0.001，V=0.1407）" in text
        and "位置与采矿方法同样显著关联（卡方 7 282.360，df=49，p<0.001，V=0.1373）" in text,
        f"{a1['chi2']} {a2['chi2']}")

    top = res["top_classifications_by_location"]
    s_face = "、".join(f"{CN_CLS[x['classification']]} {nfmt(x['n'])} 例" for x in top["FACE"][:4]) + "与" + f"{CN_CLS[top['FACE'][4]['classification']]} {nfmt(top['FACE'][4]['n'])} 例"
    s_last = "、".join(f"{CN_CLS[x['classification']]} {nfmt(x['n'])} 例" for x in top["LAST OPEN CROSSCUT"][:4]) + "与" + f"{CN_CLS[top['LAST OPEN CROSSCUT'][4]['classification']]} {nfmt(top['LAST OPEN CROSSCUT'][4]['n'])} 例"
    s_int = "、".join(f"{CN_CLS[x['classification']]} {nfmt(x['n'])} 例" for x in top["INTERSECTION"][:4]) + "与" + f"{CN_CLS[top['INTERSECTION'][4]['classification']]} {nfmt(top['INTERSECTION'][4]['n'])} 例"
    add("C", "C 三位置前五事故类别逐项",
        s_face in text and s_last in text and s_int in text
        and [x["classification"] for x in top["FACE"]] == ["HANDLING OF MATERIALS", "MACHINERY", "FALL OF ROOF OR BACK", "SLIP OR FALL OF PERSON", "HANDTOOLS (NONPOWERED)"]
        and top["INTERSECTION"][1]["classification"] == "POWERED HAULAGE"
        and top["LAST OPEN CROSSCUT"][3]["classification"] == "POWERED HAULAGE",
        s_face[:40])

    fat = res["fatal_classification_by_location"]
    def fentry(loc, clsname):
        for x in fat[loc]["top"]:
            if x["classification"] == clsname:
                return x
        return None
    fi = fentry("INTERSECTION", "IGNITION OR EXPLOSION OF GAS OR DUST")
    fp = fentry("INTERSECTION", "POWERED HAULAGE")
    fr = fentry("INTERSECTION", "FALL OF ROOF OR BACK")
    ff = fentry("FACE", "FALL OF ROOF OR BACK")
    frb = fentry("FACE", "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL")
    fm = fentry("FACE", "MACHINERY")
    fph = fentry("FACE", "POWERED HAULAGE")
    lp = fentry("LAST OPEN CROSSCUT", "POWERED HAULAGE")
    li = fentry("LAST OPEN CROSSCUT", "IGNITION OR EXPLOSION OF GAS OR DUST")
    lm = fentry("LAST OPEN CROSSCUT", "MACHINERY")
    ok_fat = all(x is not None for x in [fi, fp, fr, ff, frb, fm, fph, lp, li, lm])
    exp_i = f"瓦斯煤尘爆炸 {nfmt(fi['n'])} 例（{pct(fi['pct_of_fatal'])}%）与动力运输 {nfmt(fp['n'])} 例（{pct(fp['pct_of_fatal'])}%）居前，顶板垮落 {nfmt(fr['n'])} 例（{pct(fr['pct_of_fatal'])}%）居第三"
    exp_f = f"顶板垮落 {nfmt(ff['n'])} 例（{pct(ff['pct_of_fatal'])}%）与片帮 {nfmt(frb['n'])} 例（{pct(frb['pct_of_fatal'])}%）居前，机械 {nfmt(fm['n'])} 例（{pct(fm['pct_of_fatal'])}%）与动力运输 {nfmt(fph['n'])} 例（{pct(fph['pct_of_fatal'])}%）随后"
    exp_l = f"动力运输 {nfmt(lp['n'])} 例（{pct(lp['pct_of_fatal'])}%）居首，瓦斯煤尘爆炸 {nfmt(li['n'])} 例（{pct(li['pct_of_fatal'])}%）与机械 {nfmt(lm['n'])} 例（{pct(lm['pct_of_fatal'])}%）随后"
    add("C", "C 三类位置死亡事故类别构成逐项",
        ok_fat and exp_i in text and exp_f in text and exp_l in text
        and fat["FACE"]["fatal_n"] == 97 and fat["LAST OPEN CROSSCUT"]["fatal_n"] == 111 and fat["INTERSECTION"]["fatal_n"] == 71,
        f"{ff and ff['n']}")

    add("C", "C 崩落法 240 例、严重 9（3.75%）、死亡 7（2.92%）",
        bm["Caving"]["n"] == 240 and bm["Caving"]["severe_01_02"] == 9 and bm["Caving"]["severe_pct"] == 3.75
        and bm["Caving"]["fatal_01"] == 7 and bm["Caving"]["fatal_pct"] == 2.92,
        "")

    # ================= D. Table 3 =================
    if version in ("v4", "v5"):
        panel_a = {
            "INTERSECTION": "| INTERSECTION | 157 | 2.58 | 1.632（1.352—1.970） | 2.78e-07 | 3.75e-06 | 1.39e-06 |",
            "LAST OPEN CROSSCUT": "| LAST OPEN CROSSCUT | 303 | 1.33 | 0.843（0.721—0.984） | 0.0308 | 0.1643 | 0.1538 |",
            "VERTICAL SHAFT": "| VERTICAL SHAFT | 49 | 1.80 | 1.140（0.846—1.535） | 0.389 | 1.000 | 1.000 |",
            "SLOPE/INCLINED SHAFT": "| SLOPE/INCLINED SHAFT | 32 | 1.70 | 1.078（0.752—1.546） | 0.681 | 1.000 | 1.000 |",
            "UNDERGROUND SHOP/OFFICE": "| UNDERGROUND SHOP/OFFICE | 18 | 1.61 | 1.018（0.636—1.629） | 0.942 | 1.000 | 1.000 |",
        }
        if version == "v5":
            panel_a["FACE"] = "| FACE（参照） | 325 | 1.58 | 1.000 | — | — | — |"
    else:
        panel_a = {
            "INTERSECTION": "| INTERSECTION | 157 | 2.58 | 1.632 | 2.78e-07 | 1.39e-06 |",
            "LAST OPEN CROSSCUT": "| LAST OPEN CROSSCUT | 303 | 1.33 | 0.843 | 0.0308 | 0.1538 |",
            "VERTICAL SHAFT": "| VERTICAL SHAFT | 49 | 1.80 | 1.140 | 0.389 | 1.000 |",
            "SLOPE/INCLINED SHAFT": "| SLOPE/INCLINED SHAFT | 32 | 1.70 | 1.078 | 0.681 | 1.000 |",
            "UNDERGROUND SHOP/OFFICE": "| UNDERGROUND SHOP/OFFICE | 18 | 1.61 | 1.018 | 0.942 | 1.000 |",
        }
    pw = {x["location"]: x for x in res["severe_tests"]["pairwise_vs_face_5_main"]}
    ok_a = True
    for loc, row in panel_a.items():
        if ns(row) not in t:
            ok_a = False
    add("D", "D1 表3 Panel A 五行逐格（RR/卡方 p/Bonferroni p）",
        ok_a and len(pw) == 5
        and abs(pw["INTERSECTION"]["chi2_p"] - 2.78e-7) < 1e-8
        and abs(pw["INTERSECTION"]["p_bonferroni_5"] - 1.39e-6) < 1e-8
        and round(pw["INTERSECTION"]["risk_ratio_vs_face"], 3) == 1.632
        and round(pw["LAST OPEN CROSSCUT"]["chi2_p"], 4) == 0.0308
        and round(pw["LAST OPEN CROSSCUT"]["p_bonferroni_5"], 4) == 0.1538
        and round(pw["VERTICAL SHAFT"]["chi2_p"], 3) == 0.389
        and round(pw["VERTICAL SHAFT"]["risk_ratio_vs_face"], 3) == 1.140
        and round(pw["SLOPE/INCLINED SHAFT"]["risk_ratio_vs_face"], 3) == 1.078
        and round(pw["UNDERGROUND SHOP/OFFICE"]["risk_ratio_vs_face"], 3) == 1.018,
        "")

    cm = res["coal_metal"]
    ok_b = True
    for loc in ["FACE", "LAST OPEN CROSSCUT", "INTERSECTION", "VERTICAL SHAFT", "SLOPE/INCLINED SHAFT", "UNDERGROUND SHOP/OFFICE"]:
        c = cm["coal_by_location"][loc]
        m = cm["metal_by_location"][loc]
        row = f"| {loc} | {nfmt(c['n'])} | {pct(c['severe_pct'])} | {nfmt(m['n'])} | {pct(m['severe_pct'])} |"
        if ns(row) not in t:
            ok_b = False
    add("D", "D2 表3 Panel B 六行逐格（煤矿与金属非金属分层）",
        ok_b and cm["coal_by_location"]["INTERSECTION"]["severe_pct"] == 2.65
        and cm["metal_by_location"]["INTERSECTION"]["severe_pct"] == 1.94
        and cm["metal_by_location"]["FACE"]["severe_pct"] == 1.92,
        "")

    t8 = res["severe_tests"]["all_8_locations"]
    t6 = res["severe_tests"]["excl_other_not_marked_6"]
    it = res["severe_tests"]["intersection_vs_face"]
    ld = cm["location_distribution_test"]
    li_ = cm["logit_interaction"]
    add("D", "D3 全局检验与交互：109.613/48.228/3655.177/7.95 与 p、V、n=55156 逐项",
        round(t8["chi2"], 3) == 109.613 and t8["df"] == 7 and pct(t8["p"] * 1e20) == "1.10"
        and t8["cramer_v"] == 0.0446
        and round(t6["chi2"], 3) == 48.228 and t6["df"] == 5 and round(t6["p"] * 1e9, 2) == 3.19
        and t6["cramer_v"] == 0.0296
        and round(ld["chi2"], 3) == 3655.177 and ld["df"] == 7 and ld["cramer_v"] == 0.2573
        and li_["lr_chi2"] == 7.95 and li_["df"] == 5 and round(li_["p"], 4) == 0.159 and li_["n"] == 55156
        and "8×2 卡方 109.613，df=7，p=1.10e-20，Cramér V=0.0446" in text
        and "6×2 卡方 48.228，df=5，p=3.19e-09，V=0.0296" in text
        and "卡方 3 655.177，df=7，p<0.001，V=0.2573" in text
        and "似然比卡方 7.95，df=5，p=0.1590，n=55 156" in text,
        f"{t8['chi2']} {t6['chi2']} {ld['chi2']} {li_['lr_chi2']}")

    add("D", "D4 主比较 5 次与敏感性 7 次（含 OTHER/NOT MARKED）；Fisher 校正 3.75e-06",
        len(res["severe_tests"]["pairwise_vs_face_all_7_sensitivity"]) == 7
        and f"{it['p_fisher_bonferroni_5']:.2e}" == "3.75e-06"
        and "Fisher 校正 p=3.75e-06" in text and "7 次比较" in text,
        str(it["p_fisher_bonferroni_5"]))

    # ================= E. Table 4 =================
    rt = res["rate_trends"]
    add("E", "E1 表4 Panel A 六行逐格（率、变化、对数线性、Poisson、敏感性）",
        "| 2000 年伤害率与井下伤害、工时 | 12.289，5 426 例，88 305 822 小时 |" in text
        and "| 2024 年伤害率与井下伤害、工时 | 4.444，1 630 例，73 363 095 小时 |" in text
        and "| 2000—2024 年伤害率变化 | −63.8% |" in text
        and "| 对数线性年变化 | −3.96%（−4.45% 至 −3.47%），R²=0.9206，p=3.79e-14 |" in text
        and "| Poisson 工时偏移模型年变化 | −4.354%（−4.457% 至 −4.251%） |" in text
        and "| 敏感性 2000—2019 / 剔除 2020 / 2005—2024 | −4.629% / −3.942% / −3.084% |" in text
        and rt["log_linear_rate_2000_2024"]["annual_change_pct"] == -3.96
        and rt["log_linear_rate_2000_2024"]["ci95_pct"] == [-4.45, -3.467]
        and rt["log_linear_rate_2000_2024"]["r2"] == 0.9206
        and abs(rt["log_linear_rate_2000_2024"]["p"] - 3.79e-14) < 1e-16
        and rt["poisson_offset_hours_2000_2024"]["annual_change_pct"] == -4.354
        and rt["poisson_offset_hours_2000_2024"]["ci95_pct"] == [-4.457, -4.251]
        and rt["log_linear_rate_2000_2019"]["annual_change_pct"] == -4.629
        and rt["log_linear_rate_excl_2020"]["annual_change_pct"] == -3.942
        and rt["log_linear_rate_2005_2024"]["annual_change_pct"] == -3.084
        and rt["rate_2000_2010_2020_2024"]["2000"] == 12.289 and rt["rate_2000_2010_2020_2024"]["2024"] == 4.444
        and rt["injuries_2000_2010_2019_2020_2024"]["2000"] == 5426 and rt["injuries_2000_2010_2019_2020_2024"]["2024"] == 1630
        and rt["rate_change_2000_2024_pct"] == -63.8 and rt["injury_change_2000_2024_pct"] == -70.0,
        "")

    st = res["share_trends_2005_2024_poisson"]
    order = ["LAST OPEN CROSSCUT", "FACE", "INTERSECTION", "VERTICAL SHAFT", "SLOPE/INCLINED SHAFT", "UNDERGROUND SHOP/OFFICE"]
    ok_t4b = True
    for loc in order:
        s = st[loc]
        row = f"| {loc} | {sgn(s['annual_change_pct'])} | {sgn(s['ci95_pct'][0])} 至 {sgn(s['ci95_pct'][1])} | {pf(s['p'])} |"
        if ns(row) not in t:
            ok_t4b = False
    add("E", "E2 表4 Panel B 六行逐格（位置份额 Poisson 年变化与 95% CI、p）",
        ok_t4b and st["LAST OPEN CROSSCUT"]["annual_change_pct"] == -1.525
        and st["INTERSECTION"]["annual_change_pct"] == 1.053
        and st["FACE"]["annual_change_pct"] == 0.53
        and st["VERTICAL SHAFT"]["annual_change_pct"] == 5.26
        and st["SLOPE/INCLINED SHAFT"]["annual_change_pct"] == 1.432
        and st["UNDERGROUND SHOP/OFFICE"]["annual_change_pct"] == 0.292,
        "")

    add("E", "E3 2000—2024 率 12.289→4.444（−63.8%），伤害 5426→1630（−70.0%），工时 −16.9%",
        "每 20 万工时伤害率由 12.289 降至 4.444（−63.8%）" in text
        and "井下伤害由 5 426 例降至 1 630 例（−70.0%）" in text
        and "井下工时由 88 305 822 小时降至 73 363 095 小时（−16.9%）" in text,
        "")

    s_lo = st["LAST OPEN CROSSCUT"]; s_in = st["INTERSECTION"]; s_fa = st["FACE"]
    s_ve = st["VERTICAL SHAFT"]; s_sl = st["SLOPE/INCLINED SHAFT"]; s_sh = st["UNDERGROUND SHOP/OFFICE"]
    exp_share_text = (
        f"最后开放横川份额年降 {abs(s_lo['annual_change_pct']):.3f}%（95% CI {sgn(s_lo['ci95_pct'][0])}% 至 {sgn(s_lo['ci95_pct'][1])}%，p={pf(s_lo['p'])}）"
        f"，交叉点年升 {s_in['annual_change_pct']:.3f}%（95% CI {s_in['ci95_pct'][0]:.3f}% 至 {s_in['ci95_pct'][1]:.3f}%，p={pf(s_in['p'])}）"
        f"，工作面年升 {s_fa['annual_change_pct']:.3f}%（95% CI {s_fa['ci95_pct'][0]:.3f}% 至 {s_fa['ci95_pct'][1]:.3f}%，p={pf(s_fa['p'])}）"
        f"，竖井年升 {s_ve['annual_change_pct']:.3f}%（95% CI {s_ve['ci95_pct'][0]:.3f}% 至 {s_ve['ci95_pct'][1]:.3f}%，p={pf(s_ve['p'])}）"
        f"，斜井年升 {s_sl['annual_change_pct']:.3f}%（95% CI {s_sl['ci95_pct'][0]:.3f}% 至 {s_sl['ci95_pct'][1]:.3f}%，p={pf(s_sl['p'])}）"
        f"，地下车间与办公室年变化 {s_sh['annual_change_pct']:.3f}%（p={pf(s_sh['p'])}）"
    )
    add("E", "E4 2.5 节位置份额趋势文字六项与 JSON 逐项一致",
        exp_share_text in text,
        exp_share_text[:60])

    # ================= F. ground control =================
    gc = res["ground_control_primary"]
    tr = gc["trend_loglin_2005_2024"]
    add("F", "F1 顶板与片帮 7247 例，严重 164，死亡 100",
        gc["n"] == 7247 and gc["severe_01_02"] == 164 and gc["fatal_01"] == 100
        and "顶板垮落与片帮合计 7 247 例，严重 164 例，死亡 100 例" in text,
        "")
    add("F", "F2 位置：工作面 4566（63.01%）、最后开放横川 1607（22.17%）、交叉点 613（8.46%）",
        gc["location"]["FACE"] == 4566 and gc["location_pct"]["FACE"] == 63.01
        and gc["location"]["LAST OPEN CROSSCUT"] == 1607 and gc["location_pct"]["LAST OPEN CROSSCUT"] == 22.17
        and gc["location"]["INTERSECTION"] == 613 and gc["location_pct"]["INTERSECTION"] == 8.46
        and "位置首位为工作面 4 566 例（63.01%），其次为最后开放横川 1 607 例（22.17%）与交叉点 613 例（8.46%）" in text,
        "")
    add("F", "F3 方法：连续采煤机 5186（71.56%）、长壁 770（10.63%）",
        gc["method"]["Continuous Mining"] == 5186 and gc["method_pct"]["Continuous Mining"] == 71.56
        and gc["method"]["Longwall"] == 770 and gc["method_pct"]["Longwall"] == 10.63
        and "方法首位为连续采煤机 5 186 例（71.56%），长壁 770 例（10.63%）" in text,
        "")
    add("F", "F4 2005 670→2024 187；对数线性 −8.323%（−9.609 至 −7.018），R² 0.9026",
        gc["by_year"]["2005"] == 670 and gc["by_year"]["2024"] == 187
        and tr["annual_change_pct"] == -8.323 and tr["ci95_pct"] == [-9.609, -7.018]
        and tr["r2"] == 0.9026
        and "由 2005 年 670 例降至 2024 年 187 例，对数线性年变化 −8.323%（95% CI −9.609% 至 −7.018%，R²=0.9026）" in text,
        "")
    add("F", "F5 事故类别：顶板垮落 5762 例、片帮 1485 例（合计 7247）",
        gc["by_classification"]["FALL OF ROOF OR BACK"] == 5762
        and gc["by_classification"]["FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL"] == 1485
        and 5762 + 1485 == 7247
        and "按事故类别分，顶板垮落 5 762 例，片帮 1 485 例" in text,
        "")
    add("F", "F6 交叉点死亡中瓦斯煤尘爆炸 26 例属小计数；剔除缺失后 2.59%；宽口径 56.72%",
        "瓦斯煤尘爆炸 26 例属小计数" in text and "剔除缺失后交叉点严重占比 2.59% 略高于主分析" in text
        and "宽口径 01 至 04 的敏感性 S8 显示 56.72%" in text
        and res["sensitivity"]["S2_excl_missing_method"]["intersection"]["severe_pct"] == 2.59
        and res["sensitivity"]["S8_broad_severe_01_04"]["broad_severe_pct"] == 56.72,
        "")

    # ================= G. Table 5 & sensitivity text =================
    sens = res["sensitivity"]

    def srow(label, key, desc):
        s = sens[key]
        inter = f"{pct(s['intersection']['share_pct'])}（{pct(s['intersection']['severe_pct'])}）"
        face = f"{pct(s['face']['share_pct'])}（{pct(s['face']['severe_pct'])}）"
        return f"| {label} | {nfmt(s['n'])} | {pct(s['severe_pct'])} | {inter} | {face} | {desc} |"

    g_rows = [
        ("S1 剔除 NOT MARKED", "S1_excl_not_marked", f"{sens['S1_excl_not_marked']['severe_total']} 例严重"),
        ("S2 剔除采矿方法缺失", "S2_excl_missing_method", "缺失 3 332 例剔除"),
        ("S3a 煤矿单层", "S3a_coal_only", f"{sens['S3a_coal_only']['fatal_total']} 例死亡"),
        ("S3b 金属非金属单层", "S3b_metal_only", f"{sens['S3b_metal_only']['fatal_total']} 例死亡"),
        ("S4 剔除 2020 年", "S4_excl_2020", f"{sens['S4_excl_2020']['fatal_total']} 例死亡"),
        ("S6 替代窗口 2004—2024", "S6_alt_window_2004_2024", f"{sens['S6_alt_window_2004_2024']['fatal_total']} 例死亡"),
        ("S7 剔除 OTHER 与 NOT MARKED", "S7_excl_other_not_marked", f"{sens['S7_excl_other_not_marked']['fatal_total']} 例死亡"),
    ]
    for label, key, desc in g_rows:
        row = srow(label, key, desc)
        add("G", f"G 表5行 {label}", ns(row) in t, row)

    s5 = sens["S5_near_face_combined"]
    row5 = f"| S5 近工作面合并 | {nfmt(s5['n'])} | {pct(s5['severe_pct'])} | — | — | 占 {pct(s5['share_pct'])}%，CI {pct(s5['severe_ci95_pct'][0])}—{pct(s5['severe_ci95_pct'][1])} |"
    add("G", "G 表5行 S5 近工作面合并", ns(row5) in t, row5)

    s8 = sens["S8_broad_severe_01_04"]
    by8 = s8["by_location"]
    row8 = (f"| S8 宽口径严重 01—04 | {nfmt(s8['n'])} | {pct(s8['broad_severe_pct'])} | — | — | "
            f"交叉点 {pct(by8['INTERSECTION']['broad_severe_pct'])}，工作面 {pct(by8['FACE']['broad_severe_pct'])}，横川 {pct(by8['LAST OPEN CROSSCUT']['broad_severe_pct'])} |")
    add("G", "G 表5行 S8 宽口径严重 01—04", ns(row8) in t, row8)

    # range statement: S1,S2,S3a,S4,S7 -> intersection 2.58-2.65, face 1.53-1.58; S3b 1.94/1.92
    grp = ["S1_excl_not_marked", "S2_excl_missing_method", "S3a_coal_only", "S4_excl_2020", "S7_excl_other_not_marked"]
    inter_vals = [sens[k]["intersection"]["severe_pct"] for k in grp]
    face_vals = [sens[k]["face"]["severe_pct"] for k in grp]
    rng_ok = (min(inter_vals), max(inter_vals)) == (2.58, 2.65) and (min(face_vals), max(face_vals)) == (1.53, 1.58)
    stmt = "交叉点严重占比保持在 2.58% 至 2.65%，工作面保持在 1.53% 至 1.58%"
    s3b = "金属非金属单层的交叉点 1.94% 与工作面 1.92% 接近"
    add("G", "G 2.6 情景区间改为 5 情景 2.58%—2.65%/1.53%—1.58%，并写金属非金属单层 1.94%/1.92%",
        rng_ok and stmt in text and s3b in text,
        f"inter={min(inter_vals)}-{max(inter_vals)} face={min(face_vals)}-{max(face_vals)}")

    add("G", "G 替代窗口 S6 与非金属单层 S3b 数值陈述",
        sens["S6_alt_window_2004_2024"]["intersection"]["share_pct"] == 11.01
        and sens["S6_alt_window_2004_2024"]["intersection"]["severe_pct"] == 2.56
        and sens["S6_alt_window_2004_2024"]["face"]["share_pct"] == 37.33
        and sens["S6_alt_window_2004_2024"]["face"]["severe_pct"] == 1.56
        and sens["S3b_metal_only"]["intersection"]["severe_pct"] == 1.94
        and sens["S3b_metal_only"]["face"]["severe_pct"] == 1.92
        and "替代窗口 2004—2024 年交叉点 11.01%（严重 2.56%），工作面 37.33%（严重 1.56%）" in text,
        "")

    add("G", "G 2.6 矿种分层与交互数字（2.65/1.53、1.94/1.92、p=0.1590）",
        "煤矿中交叉点严重占比 2.65%（n=5 474）对工作面 1.53%" in text
        and "金属非金属中交叉点 1.94%（n=617）对工作面 1.92%" in text
        and "位置分布差异显著（卡方 3 655.177，df=7，p<0.001，V=0.2573）" in text
        and "交互不显著（似然比卡方 7.95，df=5，p=0.1590，n=55 156）" in text,
        "")

    # ================= H. discussion / conclusion / abstract =================
    zh_start = text.index("## 摘要")
    zh_end = text.index("**关键词：**")
    zh_abs = text[zh_start + len("## 摘要"):zh_end].strip()
    en_start = text.index("## Abstract")
    en_end = text.index("**Keywords:**")
    en_abs = text[en_start + len("## Abstract"):en_end].strip()
    body = text[:text.index("## 参考文献")]
    body_wo_abs = body.replace(zh_abs, " ")
    abs_nums = set(re.findall(r"\d[\d ,\.]*\d|\d", zh_abs))
    missing = []
    for n in sorted(abs_nums, key=len, reverse=True):
        n2 = n.strip(" ,.")
        if n2 and n2 not in body_wo_abs and n2 not in en_abs:
            missing.append(n2)
    add("H", "H1 中文摘要全部数字在正文或英文摘要中复现", not missing, str(missing))

    if version == "v5":
        add("H", "H2 摘要结论限定六类主要位置、非暴露调整风险差异与煤矿软化限定（数值上主要见于煤矿，金属非金属接近零，交互p=0.1590）",
            "【结论】井下伤害计数集中于近工作面，六类主要位置中交叉点严重与死亡占比最高，该错位在数值上主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零（1.94%对1.92%），交互p=0.1590。位置层无工时分母，错位为计数构成与严重占比构成对比，非暴露调整风险差异。" in text,
            "")
        add("H", "H3 英文摘要结论含 among the six main locations、numerically concentrated in coal mines、near zero in metal/non-metal 与 interaction p=0.1590",
            "among the six main locations" in text and "not an exposure-adjusted risk difference" in text
            and "numerically concentrated in coal mines" in text and "near zero in metal/non-metal mines" in text
            and "interaction p=0.1590" in text and "mainly coal-driven" not in text,
            "")
    elif version == "v4":
        add("H", "H2 摘要结论限定六类主要位置、非暴露调整风险差异与煤矿驱动限定",
            "【结论】井下伤害计数集中于近工作面，六类主要位置中交叉点严重与死亡占比最高，该错位主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零差异（1.94%对1.92%）。位置层无工时分母，错位为计数构成与严重占比构成对比，非暴露调整风险差异。" in text,
            "")
        add("H", "H3 英文摘要结论含 among the six main locations、coal-driven 与 near zero in metal/non-metal",
            "among the six main locations" in text and "not an exposure-adjusted risk difference" in text
            and "mainly coal-driven" in text and "near zero in metal/non-metal mines" in text
            and "interaction p=0.1590" in text,
            "")
    elif version == "v3":
        add("H", "H2 摘要结论限定六类主要位置并写明非暴露调整风险差异",
            "【结论】井下伤害计数集中于近工作面，六类主要位置中交叉点严重占比与死亡占比最高。位置层无工时分母，结果为描述性负担指标，错位仅为计数构成与严重占比构成的对比，非暴露调整风险差异。" in text,
            "")
        add("H", "H3 英文摘要结论限定 among the six main locations 并写明非暴露调整风险差异",
            "among the six main locations" in text and "not an exposure-adjusted risk difference" in text,
            "")
    else:
        add("H", "H2 摘要结论限定六类主要位置",
            "【结论】井下伤害计数集中于近工作面，六类主要位置中，交叉点严重占比与死亡占比最高。" in text,
            "")

        add("H", "H3 英文摘要结论限定 among the six main locations",
            "among the six main locations" in text,
            "")

    add("H", "H4 2.1 严重占比最高限定六类主要位置",
        "六类主要位置中位置内严重占比以交叉点最高（157 例，2.58%，95% CI 2.21% 至 3.01%）" in text,
        "")

    add("H", "H5 2.1 降幅最大/最小限定三类主要位置",
        "三类主要位置中，位置计数由 2005 至 2024 年的降幅在最后开放横川最大（−72.8%），交叉点最小（−38.8%）" in text,
        "")

    add("H", "H6 2.5 脱字修正：无「给出售」，有「图 3 Panel a 给出。」",
        "给出售" not in text and "表 4 Panel A 与图 3 Panel a 给出。" in text,
        "")

    add("H", "H7 3.1 四点发现关键数值",
        "四点发现" in text and "1.632 倍（Bonferroni 校正 p=1.39e-06）" in text
        and "V 分别为 0.1407 与 0.1373" in text and "交叉点死亡以瓦斯煤尘爆炸 26 例与动力运输 24 例为主" in text
        and "工作面死亡以顶板垮落 32 例与片帮 26 例为主" in text and "最后开放横川死亡以动力运输 40 例为主" in text
        and "由 12.289 降至 4.444（年变化 −3.96%）" in text
        and "交叉点份额年升 1.053%、最后开放横川年降 1.525%" in text,
        "")

    add("H", "H8 3.4 七项局限关键数字（6.03%、66.4%、2.59%、56.72%、1441）",
        "采矿方法缺失 6.03% 且 66.4% 集中在最后开放横川" in text
        and "宽口径 01 至 04 的敏感性 S8 显示 56.72%" in text
        and "2020 年井下伤害 1 441 例为低点" in text and "七项主要局限" in text,
        "")

    concl_tokens = ["55 221", "22 765", "41.23%", "20 579", "37.27%", "43 344", "78.49%", "6 091",
                    "11.03%", "2.58%", "1.58%", "1.632", "1.39e-06", "1.17%", "7 247", "63.01%",
                    "12.289", "4.444", "−63.8%", "−3.96%", "1.053%", "1.525%"]
    concl = (lines[236] if len(lines) > 236 else "") if version == "v5" else (lines[235] if len(lines) > 235 else "")
    add("H", "H9 结论四条关键数值与正文一致",
        all(x.replace(" ", "") in ns(concl) for x in concl_tokens), concl[:80])

    add("H", "H10 讨论文献数值与创新性评估一致（217 305、241、4 633、119、35 州）",
        ("217 305" in text or "217 305 条记录" in text) and "241 例致命伤害" in text
        and "4 633 例伤害" in text and "119 例 MSHA 煤矿死亡报告" in text
        and "35 州工伤补偿索赔" in text,
        "")

    add("H", "H11 引言与 1.1 样本流叙述（265442/232721/78451）",
        "共有 265 442 条事故记录" in text and "共 232 721 条" in text
        and "井下伤害 78 451 条，占 33.71%" in text and "全期 1 218 条（1.55%）" in text,
        "")

    add("H", "H12 1.1 方法缺失 3332（6.03%）、66.4% 与 17.7% 位置分布叙述",
        "主窗口采矿方法缺失 3 332 条（6.03%），其中 66.4% 在 LAST OPEN CROSSCUT，17.7% 在 FACE" in text,
        "")

    # ================= I. figures =================
    figdir = S3 / "figures"
    f1 = load_csv(figdir / "Figure1_source.csv")
    ok_f1 = len(f1) == 160
    # build location-year lookup from stage2 panel
    pan = {(int(r["year"]), r["location"]): r for r in locyear}
    if ok_f1:
        for r in f1:
            y = int(r["year"]); loc = r["location"]; n = int(r["n"])
            tot = int(r["total_year"])
            if tot != annual[y]["ug_injuries"]:
                ok_f1 = False
            if int(pan[(y, loc)]["n"]) != n:
                ok_f1 = False
            if abs(float(r["share_pct"]) - n / tot * 100) > 0.001:
                ok_f1 = False
        for y in range(2005, 2025):
            rs = [r for r in f1 if int(r["year"]) == y]
            if len(rs) != 8 or sum(int(r["n"]) for r in rs) != annual[y]["ug_injuries"]:
                ok_f1 = False
        ok_f1 = ok_f1 and f1[0]["n"] == "1851" and abs(float(f1[0]["share_pct"]) - 45.124) < 0.001
    add("I", "I1 Figure1_source.csv 160 行＝20 年×8 类，构成复算与年度合计闭合",
        ok_f1, f"rows={len(f1)}")

    f2 = load_csv(figdir / "Figure2_source.csv")
    pa = [r for r in f2 if r["panel"] == "a"]
    pb = [r for r in f2 if r["panel"] == "b"]
    ok_f2 = len(pa) == 8 and len(pb) == 18
    for r in pa:
        pr = byloc[r["location"]]
        if int(r["n"]) != pr["n"] or int(r["severe_01_02"]) != pr["severe_01_02"]:
            ok_f2 = False
        if abs(float(r["severe_pct"]) - pr["severe_pct"]) > 1e-6:
            ok_f2 = False
        if abs(float(r["severe_ci95_low"]) - pr["severe_ci95_low"]) > 1e-6 or abs(float(r["severe_ci95_high"]) - pr["severe_ci95_high"]) > 1e-6:
            ok_f2 = False
    for loc in ["FACE", "LAST OPEN CROSSCUT", "INTERSECTION"]:
        rows = [r for r in pb if r["location"] == loc]
        if sum(int(r["fatal_n"]) for r in rows) != res["fatal_classification_by_location"][loc]["fatal_n"]:
            ok_f2 = False
        named = [r for r in rows if r["classification"] != "OTHER_GROUP"]
        for r in named:
            m = fentry(loc, r["classification"])
            if m is None or int(m["n"]) != int(r["fatal_n"]) or abs(m["pct_of_fatal"] - float(r["fatal_pct"])) > 0.006:
                ok_f2 = False
        other = [r for r in rows if r["classification"] == "OTHER_GROUP"][0]
        exp_other = res["fatal_classification_by_location"][loc]["fatal_n"] - sum(int(r["fatal_n"]) for r in named)
        if int(other["fatal_n"]) != exp_other:
            ok_f2 = False
    add("I", "I2 Figure2_source.csv：Panel a 8 行与表1一致，Panel b 18 行死亡类别合计闭合",
        ok_f2, f"a={len(pa)} b={len(pb)}")

    f3 = load_csv(figdir / "Figure3_source.csv")
    p3a = [r for r in f3 if r["panel"] == "a"]
    p3b = [r for r in f3 if r["panel"] == "b"]
    ok_f3 = len(p3a) == 25 and len(p3b) == 6
    for r in p3a:
        y = int(r["year"])
        a = annual[y]
        if int(r["ug_injuries"]) != a["ug_injuries"] or int(r["ug_hours"]) != a["ug_hours"]:
            ok_f3 = False
        if abs(float(r["rate_per_200k_h"]) - round(a["ug_injuries"] / a["ug_hours"] * 200000, 3)) > 0.0005:
            ok_f3 = False
    for r in p3b:
        s = st[r["location"]]
        if abs(float(r["annual_change_pct"]) - s["annual_change_pct"]) > 1e-6:
            ok_f3 = False
        if abs(float(r["ci95_low_pct"]) - s["ci95_pct"][0]) > 1e-6 or abs(float(r["ci95_high_pct"]) - s["ci95_pct"][1]) > 1e-6:
            ok_f3 = False
    add("I", "I3 Figure3_source.csv：Panel a 25 年率复算，Panel b 6 行份额趋势一致",
        ok_f3, f"a={len(p3a)} b={len(p3b)}")

    ok_hash = True
    for fn, meta in figsrc["figures"].items():
        for kind in ["png", "tif", "source_csv"]:
            m = meta[kind]
            p = figdir / m["name"]
            if not p.exists() or p.stat().st_size != m["bytes"] or sha256(p) != m["sha256"]:
                ok_hash = False
    add("I", "I4 9 个图件文件的字节数与 SHA-256 与 figure_sources.json 一致",
        ok_hash, "")

    vf = load_json(figdir / "verify_figures.json")
    ok_dpi = vf["assertions_passed"] and vf["n_figures"] == 3 and vf["captions_verbatim_from_manuscript"]
    png_dpi = [m["png"]["dpi"][0] for m in figsrc["figures"].values()]
    ok_dpi = ok_dpi and all(abs(x - 600) < 0.01 for x in png_dpi)
    add("I", "I5 三图 600 dpi、PNG/TIFF 同尺寸、verify_figures 通过",
        ok_dpi, str(png_dpi))

    capfile = (figdir / "figure_captions.md").read_text(encoding="utf-8")
    cap_lines = [l for l in capfile.splitlines() if l.startswith("**Figure ")]
    ms_caps = [l for l in lines if l.startswith("**Figure ")]
    add("I", "I6 三条中英文图注与 figure_captions.md 逐字一致",
        len(cap_lines) == 3 and ms_caps == cap_lines, f"{len(cap_lines)} {len(ms_caps)}")

    add("I", "I7 正文引用图 1、图 2、图 3",
        all(x in text for x in ["图 1", "图 2", "图 3"]), "")

    # ================= J. abstract & structure =================
    zh_nonws = len(re.sub(r"\s", "", zh_abs))
    zh_cn = len(re.findall(r"[\u4e00-\u9fff]", zh_abs))
    if version == "v5":
        exp_zh = (421, 231)
        exp_en = 305
    elif version == "v4":
        exp_zh = (415, 227)
        exp_en = 303
    elif version == "v3":
        exp_zh = (407, 231)
        exp_en = 296
    elif version == "v2":
        exp_zh = (509, 270)
        exp_en = 331
    else:
        exp_zh = (501, 263)
        exp_en = 326
    add("J", f"J1 中文摘要四要素与长度（非空白字符 {exp_zh[0]}、汉字 {exp_zh[1]}）",
        all(k in zh_abs for k in ["【目的】", "【方法】", "【结果】", "【结论】"])
        and zh_nonws == exp_zh[0] and zh_cn == exp_zh[1],
        f"{zh_nonws}/{zh_cn}")

    en_plain = re.sub(r"\*\*[^*]+\*\*", " ", en_abs)
    en_words = len(re.findall(r"[A-Za-z][A-Za-z'\-]*|\d[\d,\.\-]*", en_plain))
    add("J", f"J2 英文摘要四段式与词数 {exp_en}",
        all(k in en_abs for k in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusion:**"])
        and en_words == exp_en,
        str(en_words))

    kw_zh = [x.strip(" 。") for x in [l for l in lines if l.startswith("**关键词：**")][0].replace("**关键词：**", "").split("，") if x.strip(" 。")]
    kw_en = [x.strip(" .") for x in [l for l in lines if l.startswith("**Keywords:**")][0].replace("**Keywords:**", "").strip().split(";") if x.strip(" .")]
    add("J", "J3 中英文关键词各 6 个，首词为安全工程 / Safety engineering",
        len(kw_zh) == 6 and len(kw_en) == 6 and kw_zh[0] == "安全工程" and kw_en[0] == "Safety engineering",
        f"{kw_zh}", )

    ref_start = text.index("## 参考文献")
    ref_block = text[ref_start:text.index("## 图注")]
    refs = [int(x) for x in re.findall(r"^\[(\d+)\]", ref_block, flags=re.M)]
    cites = [int(x) for x in re.findall(r"\[(\d+)\]", body)]
    first_order = []
    for c in cites:
        if c not in first_order:
            first_order.append(c)
    add("J", "J4 参考文献 17 条、正文首现顺序 1—17 连续、全部被引",
        len(refs) == 17 and refs == list(range(1, 18))
        and first_order == list(range(1, 18)) and sorted(set(cites)) == list(range(1, 18)),
        f"refs={len(refs)} order={first_order[:5]}")

    add("J", "J5 本刊自引 3 条 [14][15][16]，每条约 2 次，刊名与作者在文献表",
        [cites.count(i) for i in (14, 15, 16)] == [2, 2, 2]
        and ref_block.count("中国安全科学学报") >= 3
        and all(k in ref_block for k in ["付恩三", "焦宇", "张国玮"]),
        str([cites.count(i) for i in (14, 15, 16)]))

    add("J", "J6 声明六项、署名顺序（杨卫华一作、王呈瑄二作兼通讯）、邮箱、中图分类号 X928、文献标志码 A",
        all(k in text for k in ["**伦理声明：**", "**数据与代码可用性：**", "**利益冲突：**", "**基金：**", "**作者贡献：**", "**AI使用披露：**"])
        and "杨卫华，王呈瑄" in text and "**通信作者：** 王呈瑄" in text
        and "16263597@cumt.edu.cn" in text and "**中图分类号：** X928" in text and "**文献标志码：** A" in text,
        "")

    exp_lines = 298 if version == "v5" else 297
    add("J", f"J7 5 张主表、3 条图注、{exp_lines} 行，结构一致",
        len(re.findall(r"^表 (\d+) ", text, flags=re.M)) == 5
        and len(re.findall(r"^\*\*Table (\d+)\*\*", text, flags=re.M)) == 5
        and len(re.findall(r"^\*\*Figure (\d+)\*\*", text, flags=re.M)) == 3
        and len(lines) == exp_lines,
        f"lines={len(lines)}")

    add("J", "J8 稿内无半角分号、无 —— 破折号、无 …… 省略号（写作规范）",
        "；" not in text and "——" not in text and "……" not in text,
        f"semi={text.count('；')} dash={text.count('——')} ell={text.count('……')}")

    # ================= L. v2-specific =================
    if include_v2:
        v1_sha = sha256(V1)
        v2_sha = sha256(V2)
        add("L", "L1 v1 原稿未改（SHA-256 f59e0149…7b8cbd7）",
            v1_sha == "f59e0149c0294a0118ec987f1dc57f9c8060d3ab58ad3ab5557b32cc07b8cbd7",
            v1_sha)
        add("L", "L2 v2 文件 42139 字节、297 行、SHA-256 f6ba34f6…2ba85",
            V2.exists() and V2.stat().st_size == 42139
            and v2_sha == "f6ba34f6dc137f1b32f677aca0b0610743a4e14298bff63f2d1d536d3ff2ba85",
            f"{V2.stat().st_size if V2.exists() else 0} {v2_sha}")
        v1_lines = V1.read_text(encoding="utf-8").splitlines()
        v2_lines = Path(md_path).read_text(encoding="utf-8").splitlines()
        changed = [i + 1 for i, (a, b) in enumerate(zip(v1_lines, v2_lines)) if a != b]
        add("L", "L3 v1→v2 仅改 7 行：L1、L23、L29、L69、L71、L125、L186",
            changed == [1, 23, 29, 69, 71, 125, 186], str(changed))
        new_snips = [
            "六类主要位置中，交叉点严重占比与死亡占比最高",
            "among the six main locations",
            "三者合计 49 435 例（89.52%）",
            "六类主要位置中位置内严重占比以交叉点最高",
            "三类主要位置中，位置计数",
            "表 4 Panel A 与图 3 Panel a 给出。",
            "煤矿单层",
            "金属非金属单层的交叉点 1.94% 与工作面 1.92% 接近",
        ]
        add("L", "L4 v2 八处修订文本全部落地", all(s in text for s in new_snips),
            str([s for s in new_snips if s not in text]))
        old_snips = ["89.53", "给出售", "单矿种", "保持在 2.56% 至 2.65%"]
        add("L", "L5 v2 旧表述全部消失", all(s not in text for s in old_snips),
            str([s for s in old_snips if s in text]))
        t_re = re.compile(r"\d+(?:\.\d+)?")
        c1 = Counter(t_re.findall(V1.read_text(encoding="utf-8").replace(" ", "")))
        c2 = Counter(t_re.findall(text.replace(" ", "")))
        rem = dict(c1 - c2); add_ = dict(c2 - c1)
        add("L", "L6 数字 token 差异仅为预期订正：去 89.53/2.56/1，增 89.52/2.58/1.94/1.92/5/2",
            rem == {"1": 1, "2.56": 1, "89.53": 1}
            and add_ == {"2": 1, "2.58": 1, "5": 1, "1.92": 1, "1.94": 1, "89.52": 1},
            f"rem={rem} add={add_}")
        add("L", "L7 摘要长度记录：中文 509 非空白字符/270 汉字，英文 331 词（供门 B 与排版核对）",
            zh_nonws == 509 and zh_cn == 270 and en_words == 331,
            f"{zh_nonws}/{zh_cn}/{en_words}")

    # ================= M. v3-specific (Gate B v1 revisions) =================
    if include_v3:
        v2_sha = sha256(V2)
        v3_sha = sha256(V3)
        add("M", "M1 v2 原稿未改（42,139 字节，SHA-256 f6ba34f6…ff2ba85）",
            V2.exists() and V2.stat().st_size == 42139
            and v2_sha == "f6ba34f6dc137f1b32f677aca0b0610743a4e14298bff63f2d1d536d3ff2ba85",
            v2_sha)
        add("M", "M2 v3 文件 43,323 字节、297 行、SHA-256 579598cd…0058",
            V3.exists() and V3.stat().st_size == 43323 and v3_sha.startswith("579598cd")
            and v3_sha == "579598cd5650da0f1b7fccbe89cca8df434345369c1e88bed23b1e9bdf300058",
            f"{V3.stat().st_size if V3.exists() else 0} {v3_sha}")
        v2_lines = V2.read_text(encoding="utf-8").splitlines()
        v3_lines = Path(md_path).read_text(encoding="utf-8").splitlines()
        changed = [i + 1 for i, (a, b) in enumerate(zip(v2_lines, v3_lines)) if a != b]
        add("M", "M3 v2→v3 仅改 21 行：1、3、13、23、25、29、31、41、47、55、59、63、93、97、117、127、135、154、232、236、242",
            changed == [1, 3, 13, 23, 25, 29, 31, 41, 47, 55, 59, 63, 93, 97, 117, 127, 135, 154, 232, 236, 242],
            str(changed))
        add("M", "M4 P0-1 题名与核心主张收窄到位置层，采矿方法仅作描述性展开",
            "# 美国地下矿山井下伤害的位置构成与位置内严重占比" in text
            and "Location composition and within-location severe injury share in United States underground mines, 2005—2024" in text
            and "Severity mismatch" not in text and "采矿方法的严重度错位" not in text
            and "采矿方法维度仅作描述性展开，不比较方法间严重度差异，也不主张方法层严重度错位" in text
            and "各方法严重占比与死亡占比仅作描述，未做方法间正式检验" in text
            and "**关键词：** 安全工程，地下矿山，井下伤害，发生位置，严重占比，采矿方法" in text
            and "Severe injury share; Mining method" in text,
            "")
        add("M", "M5 P0-2 摘要压缩：中文 407 非空白字符/231 汉字，英文 296 词",
            zh_nonws == 407 and zh_cn == 231 and en_words == 296
            and all(k in zh_abs for k in ["【目的】", "【方法】", "【结果】", "【结论】"])
            and all(k in en_abs for k in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusion:**"]),
            f"{zh_nonws}/{zh_cn}/{en_words}")
        add("M", "M6 P1-1 全文改称严重占比比（prevalence ratio），无风险比",
            "风险比" not in text and "RR=" not in text
            and "严重占比比" in text and "prevalence ratio" in text
            and "| 位置 | 严重/例 | 严重占比/% | 严重占比比（对工作面） | 2×2 卡方 p | Bonferroni p |" in text,
            f"严重占比比={text.count('严重占比比')}")
        add("M", "M7 P1-2 结论监测句与交叉点死亡机制一致",
            "提示交叉点高能运输与通风瓦斯管理、工作面顶板管理值得持续监测" in text
            and "提示交叉点支护与工作面顶板管理值得持续监测" not in text,
            "")
        add("M", "M8 P1-3 数据与代码可用性写入公开 GitHub 仓库链接",
            "https://github.com/wangchengxuanjunhui/msha-underground-location-severity" in text
            and "随投稿补充材料提供" not in text
            and "**数据与代码可用性：**" in text and "GitHub 仓库" in text,
            "")
        add("M", "M9 P1-4 表 2 注写明小计数与缺失编码伪影、仅作描述",
            "方法列变化受小计数与缺失编码影响" in text
            and "不可与主分析长期趋势同尺度解读" in text,
            "")
        add("M", "M10 P1-5 3.5 节补中国口径映射与字段一致性核查",
            "掘进工作面" in text and "运输巷与井筒" in text
            and "字段一致性核查与编码试填" in text
            and "本文不作数值外推与发生率比较" in text,
            "")
        add("M", "M11 P2-1 摘要、1.3 与结论写明需非暴露调整风险差异",
            "非暴露调整风险差异" in text
            and "不是暴露调整后的风险差异" in text
            and "该对比不是暴露调整后的风险差异" in text,
            "")
        add("M", "M12 P2-2 1.1 引用补充材料表 S1（STROBE 13c）",
            "数据筛选流程见补充材料表 S1。" in text
            and (S3 / "补充材料_表S1_数据筛选流程.md").exists(),
            "")
        add("M", "M13 P2-3/P2-4 S5/S8 动机与小基数提示",
            "敏感性 S5 将工作面与最后开放横川合并为近工作面口径以检验计数集中，S8 采用 01 至 04 宽口径以检验严重定义边界对位置严重占比的影响" in text
            and "竖井与斜井的基数较小，其份额年变化百分比应结合例数谨慎解读" in text,
            "")
        t_re = re.compile(r"\d+(?:\.\d+)?")
        c2 = Counter(t_re.findall(V2.read_text(encoding="utf-8").replace(" ", "")))
        c3 = Counter(t_re.findall(text.replace(" ", "")))
        rem = dict(c2 - c3); add_ = dict(c3 - c2)
        add("M", "M14 v2→v3 数字 token 差异仅来自摘要压缩与方法缺失名称（无结果数值改动）",
            rem == {"2": 3, "2005": 1, "2024": 2, "2000": 1, "95": 1, "36.62": 1, "33.80": 1, "32.99": 1,
                    "26.80": 1, "1.525": 2, "200000": 1, "2.78": 1, "07": 1, "1.98": 1, "35": 1}
            and add_ == {"3": 1, "1": 1, "5": 1, "01": 1, "04": 1},
            f"rem={rem} add={add_}")
        strobe_txt = (S3 / "STROBE清单_中文核对版.md").read_text(encoding="utf-8")
        add("M", "M15 STROBE 清单已对齐 v3 且 13c 闭合为 Reported 31/31",
            "Manuscript_zh_v3_中国安全科学学报.md" in strobe_txt
            and "已报告（Reported） | 31 | 100%" in strobe_txt
            and "| **部分** |" not in strobe_txt,
            "")

    # ================= N. v4-specific (Gate B v3 revisions) =================
    if include_v4:
        v3_sha = sha256(V3)
        v4_sha = sha256(V4)
        add("N", "N1 v3 原稿未改（43,323 字节，SHA-256 579598cd…300058）",
            V3.exists() and V3.stat().st_size == 43323
            and v3_sha == "579598cd5650da0f1b7fccbe89cca8df434345369c1e88bed23b1e9bdf300058",
            v3_sha)
        add("N", "N2 v4 文件 44,874 字节、297 行、SHA-256 12410310…385d3",
            V4.exists() and V4.stat().st_size == 44874 and v4_sha.startswith("12410310")
            and v4_sha == "124103101cc288fb9e582f4b869c7e048adfc199615fc76b44154cce014385d3",
            f"{V4.stat().st_size if V4.exists() else 0} {v4_sha}")
        v3_lines = V3.read_text(encoding="utf-8").splitlines()
        v4_lines = Path(md_path).read_text(encoding="utf-8").splitlines()
        changed = [i + 1 for i, (a, b) in enumerate(zip(v3_lines, v4_lines)) if a != b]
        add("N", "N3 v3→v4 仅改 20 行：1、23、29、35、41、47、89、93、135—141、154、236、242、293、295",
            changed == [1, 23, 29, 35, 41, 47, 89, 93, 135, 136, 137, 138, 139, 140, 141, 154, 236, 242, 293, 295],
            str(changed))
        add("N", "N4 D-P1-1 摘要、结论第 2) 条与英文摘要补煤矿驱动限定与金属非金属接近零差异",
            "该错位主要由煤矿驱动（煤矿交叉点 2.65% 对工作面 1.53%，金属非金属 1.94% 对 1.92%，交互 p=0.1590），在金属非金属中接近零差异" in text
            and "该错位主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零差异（1.94%对1.92%）" in text
            and "this excess was mainly coal-driven (2.65% vs 1.53% at the face) and near zero in metal/non-metal mines (1.94% vs 1.92%; interaction p=0.1590)" in text,
            "")
        add("N", "N5 K-P1-2 引言末段补中国矿山事故统计作业地点与作业方式口径程序性参照句",
            "MSHA 的位置与采矿方法字段口径也可为国内矿山事故统计按作业地点与作业方式分解提供程序性参照，具体映射边界见 3.5 节" in text
            and "本文不作数值外推与发生率比较" in text,
            "")
        pw4 = {x["location"]: x for x in res["severe_tests"]["pairwise_vs_face_5_main"]}
        fisher_ok = (
            f"{pw4['INTERSECTION']['p_fisher_bonferroni_5']:.2e}" == "3.75e-06"
            and round(pw4["LAST OPEN CROSSCUT"]["p_fisher_bonferroni_5"], 4) == 0.1643
            and all(pw4[k]["p_fisher_bonferroni_5"] == 1.0 for k in ["VERTICAL SHAFT", "SLOPE/INCLINED SHAFT", "UNDERGROUND SHOP/OFFICE"])
        )
        add("N", "N6 K-P1-3 表 3 Panel A 新增 Fisher 校正 p 列并取阶段 2 结果全 5 类数值",
            fisher_ok
            and "| 位置 | 严重/例 | 严重占比/% | 严重占比比（95% CI，对工作面） | 2×2 卡方 p | Fisher 校正 p | Bonferroni p |" in text
            and "| INTERSECTION | 157 | 2.58 | 1.632（1.352—1.970） | 2.78e-07 | 3.75e-06 | 1.39e-06 |" in text
            and "| LAST OPEN CROSSCUT | 303 | 1.33 | 0.843（0.721—0.984） | 0.0308 | 0.1643 | 0.1538 |" in text
            and "| VERTICAL SHAFT | 49 | 1.80 | 1.140（0.846—1.535） | 0.389 | 1.000 | 1.000 |" in text
            and "| SLOPE/INCLINED SHAFT | 32 | 1.70 | 1.078（0.752—1.546） | 0.681 | 1.000 | 1.000 |" in text
            and "| UNDERGROUND SHOP/OFFICE | 18 | 1.61 | 1.018（0.636—1.629） | 0.942 | 1.000 | 1.000 |" in text,
            "")
        # D-P2-1 Katz log interval recomputation from stage 2 counts
        face = {r["location"]: r for r in res["primary_location_table"]}["FACE"]
        katz = {}
        for loc, e in pw4.items():
            a = e["severe_01_02"]; n = e["n"]; b = face["severe_01_02"]; n2 = face["n"]
            rr = (a / n) / (b / n2)
            se = math.sqrt(1 / a - 1 / n + 1 / b - 1 / n2)
            lo = math.exp(math.log(rr) - 1.96 * se)
            hi = math.exp(math.log(rr) + 1.96 * se)
            katz[loc] = (round(rr, 3), round(lo, 3), round(hi, 3))
        katz_ok = (katz["INTERSECTION"] == (1.632, 1.352, 1.97)
                   and katz["LAST OPEN CROSSCUT"] == (0.843, 0.721, 0.984)
                   and katz["VERTICAL SHAFT"] == (1.14, 0.846, 1.535)
                   and katz["SLOPE/INCLINED SHAFT"] == (1.078, 0.752, 1.546)
                   and katz["UNDERGROUND SHOP/OFFICE"] == (1.018, 0.636, 1.629))
        add("N", "N7 D-P2-1 严重占比比 Katz 95% CI 由阶段 2 计数复算并写入表 3、2.2 与结论",
            katz_ok
            and "95% CI 1.352 至 1.970" in text and "95% CI 0.721 至 0.984" in text
            and "严重占比比的 95% CI 按 Katz 对数区间计算" in text
            and "表 3 Panel A 列出主比较结果、Fisher 校正 p 与严重占比比的 Katz 95% 置信区间" in text,
            str(katz))
        manifest_path = SRC / "public_repo_msha" / "docs" / "data_manifest.md"
        manifest_ok = manifest_path.exists()
        if manifest_ok:
            mtxt = manifest_path.read_text(encoding="utf-8")
            m_hashes = re.findall(r"([0-9a-f]{40,64})", mtxt)
            exp_hashes = [sha256(S2 / "location_primary_table.csv"), sha256(S2 / "results_stage2.json")]
            manifest_ok = all(h in mtxt for h in exp_hashes) and len(m_hashes) >= 10
        add("N", "N8 D-P2-2 数据与代码可用性补缓存下载日期与仓库 docs/data_manifest.md SHA-256 清单",
            "本地只读缓存下载日期为 2026-12-26" in text
            and "仓库 docs/data_manifest.md 给出数据与结果文件的 SHA-256 清单" in text
            and manifest_ok,
            str(manifest_path))
        add("N", "N9 D-P2-3 2.2 与表 3 注补 Cramér V 效应量解释（大样本 p 值不宜过读）",
            "两个 Cramér V 均较小，大样本下统计显著不等于关联强度大，p 值不宜过度解读" in text
            and "Cramér V 较小，提示大样本下 p 值不宜过度解读" in text,
            "")
        add("N", "N10 D-P2-4 「国年」全部改为「年度」，保留「年度-位置」",
            "国年" not in text and "按年度连接" in text
            and "以年度与年度-位置为分析单元" in text,
            f"国年={text.count('国年')}")
        add("N", "N11 K-P2-1 1.1 写明 STROBE 适用条目 31 项全部报告、核对清单随补充材料提交",
            "按 STROBE 声明的适用条目 31 项已全部报告，核对清单随补充材料提交" in text,
            "")
        cap_new = [l for l in lines if l.startswith("**Figure 1**") or l.startswith("**Figure 2**")]
        add("N", "N12 Q-P2-2 图注与表 1 注统一 working face/FACE、last open crosscut/LAST OPEN CROSSCUT、intersections/INTERSECTION",
            all("(FACE)" in l for l in cap_new) and all("(LAST OPEN CROSSCUT)" in l for l in cap_new)
            and all("(INTERSECTION)" in l for l in cap_new)
            and "英文表头与图注中的 LAST OPEN CROSSCUT、FACE、INTERSECTION 分别对应最后开放横川（last open crosscut）、工作面（working face）与交叉点（intersection）" in text,
            "")
        t_re = re.compile(r"\d+(?:\.\d+)?")
        c3 = Counter(t_re.findall(V3.read_text(encoding="utf-8").replace(" ", "")))
        c4 = Counter(t_re.findall(text.replace(" ", "")))
        rem = dict(c3 - c4); add_ = dict(c4 - c3)
        exp_rem = {"3": 1, "3.96": 1}
        exp_add = {"4": 1, "06": 1, "2.65": 3, "1.53": 3, "1.94": 3, "1.92": 3, "95": 6, "2": 2, "26": 1,
                   "0.1590": 2, "5": 2, "12": 1, "3.5": 1, "2026": 1, "31": 1, "1.352": 3, "1.970": 3,
                   "3.75": 1, "0.721": 2, "0.984": 2, "0.1643": 1, "0.846": 1, "1.535": 1, "1.000": 3,
                   "0.752": 1, "1.546": 1, "0.636": 1, "1.629": 1, "256": 1}
        add("N", "N13 v3→v4 数字 token 差异与预期一致（新增 CI、Fisher p、煤矿分层数与日期，未改任何主结果数值）",
            rem == exp_rem and add_ == exp_add,
            f"rem={rem} add={add_}")
        strobe_txt = (S3 / "STROBE清单_中文核对版.md").read_text(encoding="utf-8")
        add("N", "N14 STROBE 清单已对齐 v4（文件名、字节与 SHA-256 正确，Reported 31/31）",
            "Manuscript_zh_v4_中国安全科学学报.md" in strobe_txt
            and "44,874" in strobe_txt and "12410310" in strobe_txt
            and "已报告（Reported） | 31 | 100%" in strobe_txt
            and "| **部分** |" not in strobe_txt,
            "")
        nt = (S3 / "Numbers_traceability.md").read_text(encoding="utf-8")
        rev4 = (S3 / "Revision_notes_v4.md").read_text(encoding="utf-8") if (S3 / "Revision_notes_v4.md").exists() else ""
        add("N", "N15 Numbers_traceability 与 Revision_notes_v4 已对齐 v4（SHA 12410310）",
            "Manuscript_zh_v4_中国安全科学学报.md" in nt and "12410310" in nt
            and "Manuscript_zh_v4_中国安全科学学报.md" in rev4 and "12410310" in rev4,
            "")

    # ================= O. v5-specific (Gate B v4 revisions) =================
    if include_v5:
        v4_sha = sha256(V4)
        v5_sha = sha256(V5)
        add("O", "O1 v4 原稿未改（44,874 字节，SHA-256 12410310…385d3）",
            V4.exists() and V4.stat().st_size == 44874
            and v4_sha == "124103101cc288fb9e582f4b869c7e048adfc199615fc76b44154cce014385d3",
            v4_sha)
        add("O", "O2 v5 文件 45,765 字节、298 行、SHA-256 b32d3574…619fd1",
            V5.exists() and V5.stat().st_size == 45765 and v5_sha.startswith("b32d3574")
            and v5_sha == "b32d35743aed8fd71b655d745c1e466c9c0be238fe5086364dab4a1ffc619fd1",
            f"{V5.stat().st_size if V5.exists() else 0} {v5_sha}")
        v4_lines = V4.read_text(encoding="utf-8").splitlines()
        v5_lines = Path(md_path).read_text(encoding="utf-8").splitlines()
        face_row_ok = len(v5_lines) == 298 and v5_lines[136] == "| FACE（参照） | 325 | 1.58 | 1.000 | — | — | — |"
        aligned = v5_lines[:136] + v5_lines[137:] if len(v5_lines) == 298 else []
        changed = [i + 1 for i, (x, y) in enumerate(zip(v4_lines, aligned)) if x != y]
        add("O", "O3 v4→v5 改动 9 行（L1、23、29、93、127、154、186、222、236）并插入 L137 FACE 参照行，其余行逐字不变",
            changed == [1, 23, 29, 93, 127, 154, 186, 222, 236] and face_row_ok,
            f"{changed} face={face_row_ok}")
        add("O", "O4 D-P1-1/D-P1-2 煤矿驱动措辞软化为数值描述（中英摘要、2.6、3.3 其五与结论第 2) 条）且中文摘要补交互p=0.1590",
            "主要由煤矿驱动" not in text and "mainly coal-driven" not in text
            and "该错位主要见于煤矿" not in text
            and "该错位在数值上主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零（1.94%对1.92%），交互p=0.1590" in text
            and "this excess was numerically concentrated in coal mines (2.65% vs 1.53% at the face)" in text
            and "提示交叉点的严重度错位在数值上主要见于煤矿层，但交互检验未达显著，矿种差异的效应修饰证据有限" in text
            and "交互检验 p=0.1590 未达显著，合并结果中的交叉点错位在数值上主要见于煤矿层" in text
            and "该错位在数值上主要见于煤矿层（煤矿交叉点 2.65% 对工作面 1.53%，金属非金属 1.94% 对 1.92%）" in text
            and "在金属非金属中接近零差异，交互检验 p=0.1590 未达显著" in text,
            "")
        add("O", "O5 D-P1-3/K-P1-4 2.2 节与表 3 注写明 Katz 95% CI 未作多重比较校正，并解释最后开放横川区间不含 1 与 Bonferroni/Fisher 校正 p 的对应关系",
            "严重占比比的 95% CI 未作多重比较校正，故最后开放横川的区间（0.721 至 0.984）不含 1 而 Bonferroni 校正 p=0.1538 与 Fisher 校正 p=0.1643 均大于 0.05" in text
            and "未作多重比较校正，最后开放横川的区间不含 1 而其 Bonferroni 校正 p=0.1538、Fisher 校正 p=0.1643 均大于 0.05" in text
            and "但 Bonferroni 校正后不显著（p=0.1538，Fisher 校正 p=0.1643）" in text,
            "")
        face = {r["location"]: r for r in res["primary_location_table"]}["FACE"]
        add("O", "O6 D-P2-1 表 3 Panel A 增 FACE 参照行（325 例、1.58%、1.000），数值取自阶段 2",
            face_row_ok and face["severe_01_02"] == 325 and face["severe_pct"] == 1.58
            and "FACE 参照行列其自身计数与占比（严重占比比 1.000）作为比较基线" in text,
            "")
        add("O", "O7 D-P2-2 中文摘要结果句补六类主要位置中限定（六类主要位置中死亡占比1.17%最高）",
            "（校正p=1.39e-06），六类主要位置中死亡占比1.17%最高" in text,
            "")
        add("O", "O8 D-P2-3 2.5 节位置份额趋势补位置层无工时分母与工时或报告变化的替代解释",
            "位置层面没有独立工时分母，位置份额变化也可能反映各位置工时分布或报告习惯的变化，而非仅伤害本身的变化" in text,
            "")
        c4 = Counter(re.findall(r"\d+(?:\.\d+)?", V4.read_text(encoding="utf-8").replace(" ", "")))
        c5 = Counter(re.findall(r"\d+(?:\.\d+)?", text.replace(" ", "")))
        rem = dict(c4 - c5)
        add_ = dict(c5 - c4)
        exp_rem = {"4": 1, "63.8": 1}
        exp_add = {"5": 1, "1.58": 1, "0.1590": 1, "95": 1, "1": 2, "325": 1, "0.05": 2,
                   "0.721": 1, "0.984": 1, "0.1538": 2, "0.1643": 3, "1.000": 2}
        add("O", "O9 v4→v5 数字 token 差异与预期一致（删 1 个 4 与 63.8；增 FACE 参照行与校正说明数值）",
            rem == exp_rem and add_ == exp_add,
            f"rem={rem} add={add_}")
        strobe_txt = (S3 / "STROBE清单_中文核对版.md").read_text(encoding="utf-8")
        nt = (S3 / "Numbers_traceability.md").read_text(encoding="utf-8")
        rev5 = (S3 / "Revision_notes_v5.md").read_text(encoding="utf-8") if (S3 / "Revision_notes_v5.md").exists() else ""
        add("O", "O10 STROBE 清单、Numbers_traceability 与 Revision_notes_v5 已对齐 v5（SHA b32d3574）",
            "Manuscript_zh_v5_中国安全科学学报.md" in strobe_txt and "45,765" in strobe_txt and "b32d3574" in strobe_txt
            and "已报告（Reported） | 31 | 100%" in strobe_txt
            and "Manuscript_zh_v5_中国安全科学学报.md" in nt and "b32d3574" in nt
            and "Manuscript_zh_v5_中国安全科学学报.md" in rev5 and "b32d3574" in rev5,
            "")

    return checks


def summarize(checks, label):
    total = len(checks)
    passed = sum(1 for c in checks if c["status"] == "PASS")
    failed = total - passed
    groups = {}
    for c in checks:
        g = groups.setdefault(c["group"], {"total": 0, "pass": 0, "fail": 0})
        g["total"] += 1
        g["pass" if c["status"] == "PASS" else "fail"] += 1
    return {
        "label": label,
        "total": total,
        "pass": passed,
        "fail": failed,
        "groups": groups,
        "failures": [c for c in checks if c["status"] == "FAIL"],
        "checks": checks,
    }
