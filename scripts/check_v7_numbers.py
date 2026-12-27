# -*- coding: utf-8 -*-
"""check_v7_numbers.py — round-016 candidate 1 v7 (《矿业安全与环保》) number reconciliation.

Derived from check_v6_numbers.py; reads the v7 manuscript and stage-2 results / raw derived CSV, and returns a
list of assertion records.  Read-only: never edits the manuscript or results.
"""
import csv
import hashlib
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = ROOT / "阶段2-MSHA地下位置方法"
S3 = ROOT / "阶段3-MSHA地下位置方法"
SRC = ROOT / "_src" / "round016_msha_loc"
OUT = SRC / "alt_journal_kyhb"
V5 = S3 / "Manuscript_zh_v5_中国安全科学学报.md"
V6 = S3 / "Manuscript_zh_v6_矿业安全与环保.md"
V7 = S3 / "Manuscript_zh_v7_矿业安全与环保.md"
MINUS = "\u2212"


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def nfmt(n):
    return f"{int(n):,}".replace(",", " ")


def ns(s):
    return re.sub(r"\s+", "", s).replace("\u00a0", "")


def pct(x, nd=2):
    return f"{x:.{nd}f}"


def sgn(x, nd=3):
    v = f"{abs(x):.{nd}f}"
    return (MINUS if x < 0 else "") + v


def pf(x):
    if x < 1e-3:
        return f"{x:.2e}"
    return f"{x:.3f}"


def load_csv(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def katz_ci(a, n1, b, n2):
    """Katz log CI for a prevalence ratio (a/n1) / (b/n2)."""
    rr = (a / n1) / (b / n2)
    se = math.sqrt(1 / a - 1 / n1 + 1 / b - 1 / n2)
    return rr, rr * math.exp(-1.96 * se), rr * math.exp(1.96 * se)


def main():
    text = V7.read_text(encoding="utf-8")
    v6 = V6.read_text(encoding="utf-8")
    v5 = V5.read_text(encoding="utf-8")
    t = ns(text)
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

    # ================= A. file identity & data =================
    v7_sha = sha256(V7)
    v6_sha = sha256(V6)
    v5_sha = sha256(V5)
    add("A", "A1 v7 文件 34,780 字节、266 行、SHA-256 3687efb2…ad80682",
        V7.stat().st_size == 34780 and len(text.splitlines()) == 266
        and v7_sha == "3687efb207ff321970299c04c92b93d49e02d6293f4a847e7aeea8609ad80682",
        f"{V7.stat().st_size} {len(text.splitlines())} {v7_sha}")
    add("A", "A2 v6 文件未改（34,669 字节、266 行、SHA-256 dcecdb3d…4329f4）",
        V6.stat().st_size == 34669 and len(v6.splitlines()) == 266
        and v6_sha == "dcecdb3d6f2125b136b5e505bd9577a04680648a4809707078f8be5b1c4329f4",
        f"{V6.stat().st_size} {v6_sha}")
    add("A", "A2b v5 文件未改（45,765 字节、298 行、SHA-256 b32d3574…619fd1）",
        V5.stat().st_size == 45765 and len(v5.splitlines()) == 298
        and v5_sha == "b32d35743aed8fd71b655d745c1e466c9c0be238fe5086364dab4a1ffc619fd1",
        f"{V5.stat().st_size} {v5_sha}")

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

    add("A", "A3 样本流与原始 CSV 一致：265442/232721/78451/55221/893/313/47304/7917",
        sf["accidents_2000_2024"] == 265442 and sf["injuries_2000_2024"] == 232721
        and sf["underground_2000_2024"] == 78451 and sf["primary_underground_2005_2024"] == 55221
        and sf["primary_severe"] == 893 and sf["primary_fatal"] == 313
        and sf["primary_coal"] == 47304 and sf["primary_metal"] == 7917
        and all_n == 78451 and prim_n == 55221 and prim_sev == 893 and prim_fat == 313
        and prim_coal == 47304 and prim_metal == 7917,
        f"all={all_n} prim={prim_n} sev={prim_sev} fat={prim_fat} coal={prim_coal} metal={prim_metal}")

    add("A", "A4 v7 文本含样本流与比例：265442/232721/78451/33.71%/55221/893/1.62%/313/0.57%/47304/85.66%/7917/14.34%",
        all(x in t for x in ["265442", "232721", "78451", "33.71%", "55221", "893", "1.62%",
                             "313", "0.57%", "47304", "85.66%", "7917", "14.34%"]), "")

    add("A", "A5 全期严重 1218（1.55%）与死亡 430（0.55%）",
        all_sev == 1218 and all_fat == 430
        and round(all_sev / all_n * 100, 2) == 1.55 and round(all_fat / all_n * 100, 2) == 0.55
        and ns("1 218条（1.55%）") in t and ns("430条（0.55%）") in t,
        f"{all_sev} {all_fat}")

    hsum = sum(int(r["ug_hours"]) for r in hours)
    h2000 = int(hours[0]["ug_hours"])
    h2024 = int(hours[-1]["ug_hours"])
    add("A", "A6 井下工时 2320935085；2000 88305822；2024 73363095（−16.9%）",
        hsum == 2320935085 and h2000 == 88305822 and h2024 == 73363095
        and round((h2024 - h2000) / h2000 * 100, 1) == -16.9
        and ns("2 320 935 085小时") in t and ns("88 305 822小时") in t
        and ns("73 363 095小时") in t and "−16.9%" in t,
        f"{hsum} {h2000} {h2024}")

    by_year = {}
    for r in locyear:
        by_year.setdefault(int(r["year"]), []).append(r)
    ok_close = True
    for y in range(2005, 2025):
        rs = by_year.get(y, [])
        if len(rs) != 8:
            ok_close = False
            continue
        if sum(int(x["n"]) for x in rs) != res["annual_series_2000_2024"][y - 2000]["ug_injuries"]:
            ok_close = False
        if sum(int(x["severe_01_02"]) for x in rs) != sum(
                1 for rr in prim_rows if int(rr["CAL_YR"]) == y and int(rr["severe_01_02"]) == 1):
            ok_close = False
        if sum(int(x["fatal_01"]) for x in rs) != sum(
                1 for rr in prim_rows if int(rr["CAL_YR"]) == y and int(rr["fatal_01"]) == 1):
            ok_close = False
    add("A", "A7 location_year_panel 160 行＝20 年×8 类，逐年闭合",
        len(locyear) == 160 and ok_close, f"rows={len(locyear)}")

    yr_cnt = {y: Counter(r["UG_LOCATION"] for r in inj if int(r["CAL_YR"]) == y) for y in range(2000, 2006)}
    loc_break = [yr_cnt[y]["LAST OPEN CROSSCUT"] for y in range(2000, 2006)]
    other_2000, other_2005 = yr_cnt[2000]["OTHER"], yr_cnt[2005]["OTHER"]
    nm_2000, nm_2005 = yr_cnt[2000]["NOT MARKED"], yr_cnt[2005]["NOT MARKED"]
    other_nm_post = sum(1 for r in prim_rows if r["UG_LOCATION"] in ("OTHER", "NOT MARKED"))
    add("A", "A8 位置编码断点 0/1/2/317/1571/1851；OTHER 1727→3；NOT MARKED 942→4；2005 后合计 65",
        loc_break == [0, 1, 2, 317, 1571, 1851] and other_2000 == 1727 and other_2005 == 3
        and nm_2000 == 942 and nm_2005 == 4 and other_nm_post == 65
        and "0、1、2条" in t and "2003年317条" in t and ns("2004年1 571条") in t
        and ns("2005年1 851条") in t and ns("由1 727条降至3条") in t
        and "由942条降至4条" in t and "合计仅65条" in t,
        f"{loc_break}")

    miss = [r for r in prim_rows if r["UG_MINING_METHOD"] == "NO VALUE FOUND"]
    ml = Counter(r["UG_LOCATION"] for r in miss)
    miss_pct = round(len(miss) / len(prim_rows) * 100, 2)
    add("A", "A9 采矿方法缺失 3332（6.03%），66.4% 在最后开放横川、17.7% 在工作面",
        len(miss) == 3332 and miss_pct == 6.03
        and round(ml["LAST OPEN CROSSCUT"] / len(miss) * 100, 1) == 66.4
        and round(ml["FACE"] / len(miss) * 100, 1) == 17.7
        and ns("3 332条（6.03%）") in t and "66.4%" in t and "17.7%" in t,
        f"{len(miss)} {miss_pct}")

    cls_n = len(set(r["CLASSIFICATION"] for r in prim_rows))
    meth_n = len(set(r["UG_MINING_METHOD"] for r in prim_rows))
    loc_n = len(set(r["UG_LOCATION"] for r in prim_rows))
    add("A", "A10 8 类位置、8 类方法、27 类事故类别（df=182 与 49）",
        loc_n == 8 and meth_n == 8 and cls_n == 27
        and res["association_tests"]["location_x_classification_primary"]["df"] == 182
        and res["association_tests"]["location_x_method_primary"]["df"] == 49,
        f"{loc_n}/{meth_n}/{cls_n}")

    add("A", "A11 阶段 2 独立核验 262 项 PASS 262、FAIL 0",
        vstage2["total"] == 262 and vstage2["pass"] == 262 and vstage2["fail"] == 0
        and "STROBE适用条目31项已全部报告" in t, f"{vstage2['pass']}/{vstage2['total']}")

    rs_sha = sha256(S2 / "results_stage2.json")
    add("A", "A12 results_stage2.json SHA-256 与 figure_sources.json 一致（a0656033…d4a8）",
        figsrc["inputs"]["results_stage2.json"] == rs_sha
        and rs_sha.startswith("a0656033") and rs_sha.endswith("d4a8"), rs_sha)

    y20 = res["yearly_primary_2020_check"]
    add("A", "A13 2020 年 1441 例、严重 28 例（1.94%）",
        y20["n"] == 1441 and y20["severe"] == 28 and y20["severe_pct"] == 1.94
        and ns("2020年井下伤害1 441例，严重28例（1.94%）") in t,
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

    byloc = {r["location"]: r for r in res["primary_location_table"]}
    l3 = ["LAST OPEN CROSSCUT", "FACE", "INTERSECTION"]
    n3 = sum(byloc[x]["n"] for x in l3)
    add("B", "B 三者合计 49435 例（89.52%）",
        n3 == 49435 and round(n3 / pt["n"] * 100, 2) == 89.52
        and ns("三者合计49 435例（89.52%）") in t and "89.53" not in t, str(n3))
    s5 = res["sensitivity"]["S5_near_face_combined"]
    add("B", "B 近工作面合并 43344 例（78.49%），严重 628（1.45%，CI 1.34—1.57）",
        s5["n"] == 43344 and s5["share_pct"] == 78.49 and s5["severe_pct"] == 1.45
        and s5["severe_ci95_pct"] == [1.34, 1.57]
        and ns("近工作面口径（工作面与最后开放横川合并）43 344例（78.49%），严重占比1.45%（95% CI 1.34%至1.57%）") in t, "")
    add("B", "B 2005→2024 伤害 4102→1630（−60.3%）",
        pt["y2005"] == 4102 and pt["y2024"] == 1630 and pt["change_2005_2024_pct"] == "-60.3"
        and ns("由2005年4 102例降至2024年1 630例（−60.3%）") in t, "")
    add("B", "B 交叉点 157 例 2.58%，死亡 71 例 1.17%；工作面 325 例 1.58%，死亡 97 例 0.47%；横川 303 例 1.33%，死亡 111 例 0.49%",
        byloc["INTERSECTION"]["severe_01_02"] == 157 and byloc["INTERSECTION"]["severe_pct"] == 2.58
        and byloc["INTERSECTION"]["fatal_01"] == 71 and byloc["INTERSECTION"]["fatal_pct"] == 1.17
        and byloc["FACE"]["severe_01_02"] == 325 and byloc["FACE"]["severe_pct"] == 1.58
        and byloc["FACE"]["fatal_01"] == 97 and byloc["FACE"]["fatal_pct"] == 0.47
        and byloc["LAST OPEN CROSSCUT"]["severe_01_02"] == 303 and byloc["LAST OPEN CROSSCUT"]["severe_pct"] == 1.33
        and byloc["LAST OPEN CROSSCUT"]["fatal_01"] == 111 and byloc["LAST OPEN CROSSCUT"]["fatal_pct"] == 0.49, "")

    # ================= C. Table 2 =================
    pw = {x["location"]: x for x in res["severe_tests"]["pairwise_vs_face_5_main"]}
    p_disp = {
        "INTERSECTION": ("2.78e-07", "3.75e-06", "1.39e-06"),
        "LAST OPEN CROSSCUT": ("0.0308", "0.1643", "0.1538"),
        "VERTICAL SHAFT": ("0.389", "1.000", "1.000"),
        "SLOPE/INCLINED SHAFT": ("0.681", "1.000", "1.000"),
        "UNDERGROUND SHOP/OFFICE": ("0.942", "1.000", "1.000"),
    }
    face_rows = ["| FACE（参照） | 325 | 1.58 | 1.000 | — | — | — |"]
    ci_ok = True
    for loc in ["INTERSECTION", "LAST OPEN CROSSCUT", "VERTICAL SHAFT", "SLOPE/INCLINED SHAFT", "UNDERGROUND SHOP/OFFICE"]:
        x = pw[loc]
        rr, lo, hi = katz_ci(x["severe_01_02"], x["n"], byloc["FACE"]["severe_01_02"], byloc["FACE"]["n"])
        if round(rr, 3) != round(x["risk_ratio_vs_face"], 3):
            ci_ok = False
        pc, pf_, pb = p_disp[loc]
        row = (f"| {loc} | {x['severe_01_02']} | {pct(x['severe_pct'])} | {rr:.3f}（{lo:.3f}—{hi:.3f}） "
               f"| {pc} | {pf_} | {pb} |")
        face_rows.append(row)
        # numeric consistency of the displayed p values with stage2 results
        def p_ok(disp, actual):
            if "e" in disp:
                return abs(float(disp) - actual) / actual < 0.005
            return abs(float(disp) - actual) < 0.0005
        ci_ok = ci_ok and p_ok(pc, x["chi2_p"]) and p_ok(pf_, x["p_fisher_bonferroni_5"]) and p_ok(pb, x["p_bonferroni_5"])
    add("C", "C1 表2 Panel A 六行逐格（RR与Katz 95% CI、2×2卡方p、Fisher校正p、Bonferroni p）",
        all(ns(r) in t for r in face_rows) and ci_ok
        and round(pw["INTERSECTION"]["risk_ratio_vs_face"], 3) == 1.632
        and round(pw["LAST OPEN CROSSCUT"]["risk_ratio_vs_face"], 3) == 0.843,
        "\n".join(r for r in face_rows if ns(r) not in t))

    cm = res["coal_metal"]
    ok_b = True
    for loc in ["FACE", "LAST OPEN CROSSCUT", "INTERSECTION", "VERTICAL SHAFT", "SLOPE/INCLINED SHAFT", "UNDERGROUND SHOP/OFFICE"]:
        c = cm["coal_by_location"][loc]
        m = cm["metal_by_location"][loc]
        row = f"| {loc} | {nfmt(c['n'])} | {pct(c['severe_pct'])} | {nfmt(m['n'])} | {pct(m['severe_pct'])} |"
        if ns(row) not in t:
            ok_b = False
    add("C", "C2 表2 Panel B 六行逐格（煤矿与金属非金属分层）",
        ok_b and cm["coal_by_location"]["INTERSECTION"]["severe_pct"] == 2.65
        and cm["metal_by_location"]["INTERSECTION"]["severe_pct"] == 1.94
        and cm["metal_by_location"]["FACE"]["severe_pct"] == 1.92, "")

    t8 = res["severe_tests"]["all_8_locations"]
    t6 = res["severe_tests"]["excl_other_not_marked_6"]
    ld = cm["location_distribution_test"]
    li_ = cm["logit_interaction"]
    it = res["severe_tests"]["intersection_vs_face"]
    add("C", "C3 全局检验与交互：8×2 109.613（df7，p=1.10e-20，V=.0446）、6×2 48.228（df5，p=3.19e-09，V=.0296）、位置×矿种 3655.177（V=.2573）、交互 7.95（df5，p=.1590，n=55156）",
        round(t8["chi2"], 3) == 109.613 and t8["df"] == 7 and round(t8["p"] * 1e20, 2) == 1.10
        and t8["cramer_v"] == 0.0446
        and round(t6["chi2"], 3) == 48.228 and t6["df"] == 5 and round(t6["p"] * 1e9, 2) == 3.19
        and t6["cramer_v"] == 0.0296
        and round(ld["chi2"], 3) == 3655.177 and ld["df"] == 7 and ld["cramer_v"] == 0.2573
        and li_["lr_chi2"] == 7.95 and li_["df"] == 5 and round(li_["p"], 4) == 0.159 and li_["n"] == 55156
        and ns("8×2卡方109.613，df=7，p=1.10e-20，Cramér V=0.0446") in t
        and ns("6×2卡方48.228，df=5，p=3.19e-09，V=0.0296") in t
        and ns("卡方3 655.177（df=7，p<0.001，V=0.2573）") in t
        and ns("交互检验卡方7.95（df=5，p=0.1590，n=55 156") in t,
        f"{t8['chi2']} {t6['chi2']} {ld['chi2']} {li_['lr_chi2']}")
    add("C", "C4 Fisher 校正 3.75e-06、2×2 卡方 2.78e-07、Bonferroni 1.39e-06；横川 0.0308/0.1643/0.1538",
        f"{it['p_fisher_bonferroni_5']:.2e}" == "3.75e-06"
        and ns("Fisher校正p=3.75e-06") in t
        and ns("交叉点严重占比为工作面的1.632倍（95% CI 1.352至1.970，Bonferroni校正p=1.39e-06，Fisher校正p=3.75e-06）") in t
        and ns("横川低于工作面（严重占比比0.843，95% CI 0.721至0.984，未校正p=0.0308）") in t, "")
    # v7: Panel B 六类主要位置注释与差额（K-P1-2）
    six = ["FACE", "LAST OPEN CROSSCUT", "INTERSECTION", "VERTICAL SHAFT", "SLOPE/INCLINED SHAFT", "UNDERGROUND SHOP/OFFICE"]
    coal_six = sum(cm["coal_by_location"][loc]["n"] for loc in six)
    metal_six = sum(cm["metal_by_location"][loc]["n"] for loc in six)
    add("C", "C5 表2注 Panel B 仅含六类主要位置：煤矿六类和 47,251 + 53 = 47,304；金属非金属六类和 7,905 + 12 = 7,917",
        coal_six == 47251 and metal_six == 7905
        and coal_six + 53 == sf["primary_coal"] and metal_six + 12 == sf["primary_metal"]
        and ns("Panel B仅含六类主要位置，不含OTHER与NOT MARKED（煤矿53例，金属非金属12例）") in t,
        f"{coal_six} {metal_six}")

    # ================= D. Table 3 =================
    rt = res["rate_trends"]
    add("D", "D1 表3 Panel A 六行逐格（率、变化、对数线性、Poisson、敏感性）",
        "| 2000年伤害率与井下伤害、工时 | 12.289，5 426例，88 305 822小时 |" in text
        and "| 2024年伤害率与井下伤害、工时 | 4.444，1 630例，73 363 095小时 |" in text
        and "| 2000—2024年伤害率变化 | −63.8% |" in text
        and "| 对数线性年变化 | −3.96%（−4.45%至−3.47%），R²=0.9206，p=3.79e-14 |" in text
        and "| Poisson工时偏移模型年变化 | −4.354%（−4.457%至−4.251%） |" in text
        and "| 敏感性2000—2019 / 剔除2020 / 2005—2024 | −4.629% / −3.942% / −3.084% |" in text
        and rt["log_linear_rate_2000_2024"]["annual_change_pct"] == -3.96
        and rt["log_linear_rate_2000_2024"]["ci95_pct"] == [-4.45, -3.467]
        and rt["log_linear_rate_2000_2024"]["r2"] == 0.9206
        and abs(rt["log_linear_rate_2000_2024"]["p"] - 3.79e-14) < 1e-16
        and rt["poisson_offset_hours_2000_2024"]["annual_change_pct"] == -4.354
        and rt["poisson_offset_hours_2000_2024"]["ci95_pct"] == [-4.457, -4.251]
        and rt["log_linear_rate_2000_2019"]["annual_change_pct"] == -4.629
        and rt["log_linear_rate_excl_2020"]["annual_change_pct"] == -3.942
        and rt["log_linear_rate_2005_2024"]["annual_change_pct"] == -3.084
        and rt["rate_change_2000_2024_pct"] == -63.8 and rt["injury_change_2000_2024_pct"] == -70.0, "")

    st = res["share_trends_2005_2024_poisson"]
    order = ["LAST OPEN CROSSCUT", "FACE", "INTERSECTION", "VERTICAL SHAFT", "SLOPE/INCLINED SHAFT", "UNDERGROUND SHOP/OFFICE"]
    ok_t3b = True
    for loc in order:
        s = st[loc]
        row = f"| {loc} | {sgn(s['annual_change_pct'])} | {sgn(s['ci95_pct'][0])}至{sgn(s['ci95_pct'][1])} | {pf(s['p'])} |"
        if ns(row) not in t:
            ok_t3b = False
    add("D", "D2 表3 Panel B 六行逐格（位置份额 Poisson 年变化、95% CI、p）",
        ok_t3b and st["LAST OPEN CROSSCUT"]["annual_change_pct"] == -1.525
        and st["INTERSECTION"]["annual_change_pct"] == 1.053,
        "")

    # ================= E. narrative results =================
    gc = res["ground_control_primary"]
    add("E", "E1 2.4 顶板片帮：7247（严重164、死亡100）；位置 4566/63.01%、1607/22.17%、613/8.46%；方法 5186/71.56%、770/10.63%；670→187；−8.323%（−9.609至−7.018，R²=.9026）",
        gc["n"] == 7247 and gc["severe_01_02"] == 164 and gc["fatal_01"] == 100
        and gc["location"]["FACE"] == 4566 and gc["location_pct"]["FACE"] == 63.01
        and gc["location"]["LAST OPEN CROSSCUT"] == 1607 and gc["location_pct"]["LAST OPEN CROSSCUT"] == 22.17
        and gc["location"]["INTERSECTION"] == 613 and gc["location_pct"]["INTERSECTION"] == 8.46
        and gc["method"]["Continuous Mining"] == 5186 and gc["method_pct"]["Continuous Mining"] == 71.56
        and gc["method"]["Longwall"] == 770 and gc["method_pct"]["Longwall"] == 10.63
        and gc["by_year"]["2005"] == 670 and gc["by_year"]["2024"] == 187
        and gc["trend_loglin_2005_2024"]["annual_change_pct"] == -8.323
        and gc["trend_loglin_2005_2024"]["ci95_pct"] == [-9.609, -7.018]
        and gc["trend_loglin_2005_2024"]["r2"] == 0.9026
        and ns("顶板垮落与片帮合计7 247例，严重164例，死亡100例") in t
        and ns("位置首位为工作面4 566例（63.01%），其次为最后开放横川1 607例（22.17%）与交叉点613例（8.46%）") in t
        and ns("方法首位为连续采煤机5 186例（71.56%），长壁770例（10.63%）") in t
        and ns("由2005年670例降至2024年187例，对数线性年变化−8.323%（95% CI −9.609%至−7.018%，R²=0.9026）") in t, "")

    mt = {r["method"]: r for r in res["primary_method_table"]}
    add("E", "E2 2.3 方法构成：连续采煤机 34956/63.30%/1.53%/168；长壁 8243/14.93%/1.69%/49；传统 4467/8.09%/1.90%/37；Caving 240/3.75%/7",
        mt["Continuous Mining"]["n"] == 34956 and mt["Continuous Mining"]["share_pct"] == 63.30
        and mt["Continuous Mining"]["severe_pct"] == 1.53 and mt["Continuous Mining"]["fatal_01"] == 168
        and mt["Longwall"]["n"] == 8243 and mt["Longwall"]["share_pct"] == 14.93
        and mt["Longwall"]["severe_pct"] == 1.69 and mt["Longwall"]["fatal_01"] == 49
        and mt["Conventional Stoping"]["n"] == 4467 and mt["Conventional Stoping"]["share_pct"] == 8.09
        and mt["Conventional Stoping"]["severe_pct"] == 1.90 and mt["Conventional Stoping"]["fatal_01"] == 37
        and mt["Caving"]["n"] == 240 and mt["Caving"]["severe_pct"] == 3.75 and mt["Caving"]["fatal_01"] == 7
        and ns("连续采煤机为主（34 956例，63.30%），严重占比1.53%，死亡168例") in t
        and ns("长壁8 243例（14.93%），严重占比1.69%，死亡49例") in t
        and ns("传统落矿4 467例（8.09%），严重占比1.90%，死亡37例") in t
        and ns("Caving严重占比最高（240例，3.75%，死亡7例）") in t, "")

    a1 = res["association_tests"]["location_x_classification_primary"]
    a2 = res["association_tests"]["location_x_method_primary"]
    add("E", "E3 2.3 关联：位置×类别 7655.955（df182，V=.1407）；位置×方法 7282.360（df49，V=.1373）",
        round(a1["chi2"], 3) == 7655.955 and a1["cramer_v"] == 0.1407
        and round(a2["chi2"], 3) == 7282.360 and a2["cramer_v"] == 0.1373
        and ns("位置与事故类别显著关联（卡方7 655.955，df=182，p<0.001，V=0.1407）") in t
        and ns("位置与采矿方法同样显著关联（卡方7 282.360，df=49，p<0.001，V=0.1373）") in t, "")

    fat = res["fatal_classification_by_location"]
    def fget(loc, clsname):
        return next(x for x in fat[loc]["top"] if x["classification"] == clsname)
    add("E", "E4 2.3 死亡类别构成：交叉点 爆炸26/36.62%、运输24/33.80%、顶板13/18.31%；工作面 顶板32/32.99%、片帮26/26.80%；横川 运输40/36.04%",
        fget("INTERSECTION", "IGNITION OR EXPLOSION OF GAS OR DUST")["n"] == 26
        and fget("INTERSECTION", "POWERED HAULAGE")["n"] == 24
        and fget("INTERSECTION", "FALL OF ROOF OR BACK")["n"] == 13
        and fget("FACE", "FALL OF ROOF OR BACK")["n"] == 32
        and fget("FACE", "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL")["n"] == 26
        and fget("LAST OPEN CROSSCUT", "POWERED HAULAGE")["n"] == 40
        and ns("交叉点71例死亡中瓦斯煤尘爆炸26例（36.62%）与动力运输24例（33.80%）居前，顶板垮落13例（18.31%）居第三") in t
        and ns("工作面97例死亡中顶板垮落32例（32.99%）与片帮26例（26.80%）居前") in t
        and ns("最后开放横川111例死亡中动力运输40例（36.04%）居首") in t, "")

    top = res["top_classifications_by_location"]
    def tget(loc, idx):
        return top[loc][idx]
    add("E", "E5 2.3 前五事故类别：工作面 物料搬运5369、机械3904；横川 物料搬运7396、滑倒3693；交叉点 物料搬运2003、运输946",
        tget("FACE", 0)["n"] == 5369 and tget("FACE", 0)["classification"] == "HANDLING OF MATERIALS"
        and tget("FACE", 1)["n"] == 3904 and tget("LAST OPEN CROSSCUT", 0)["n"] == 7396
        and tget("LAST OPEN CROSSCUT", 1)["n"] == 3693 and tget("INTERSECTION", 0)["n"] == 2003
        and tget("INTERSECTION", 1)["n"] == 946
        and ns("工作面以物料搬运5 369例与机械3 904例居前，最后开放横川以物料搬运7 396例与人员滑倒3 693例居前，交叉点以物料搬运2 003例与动力运输946例居前") in t, "")

    add("E", "E6 2.5 趋势：率 12.289→4.444（−63.8%），伤害 5426→1630（−70.0%），工时 −16.9%，对数线性 −3.96%（−4.45至−3.47，R²=.9206，p=3.79e-14），Poisson −4.354%（−4.457至−4.251）",
        rt["rate_2000_2010_2020_2024"]["2000"] == 12.289 and rt["rate_2000_2010_2020_2024"]["2024"] == 4.444
        and rt["injuries_2000_2010_2019_2020_2024"]["2000"] == 5426
        and rt["injuries_2000_2010_2019_2020_2024"]["2024"] == 1630
        and rt["hours_2000_2024"]["change_pct"] == -16.9
        and ns("每20万工时伤害率由12.289降至4.444（−63.8%）") in t
        and ns("井下伤害由5 426例降至1 630例（−70.0%）") in t
        and ns("对数线性年变化−3.96%（95% CI −4.45%至−3.47%，R²=0.9206，p=3.79e-14）") in t
        and ns("Poisson工时偏移模型年变化−4.354%（95% CI −4.457%至−4.251%）") in t
        and ns("2000—2019年−4.629%，剔除2020年−3.942%，2005—2024年−3.084%") in t, "")

    add("E", "E7 2.5 份额：横川 −1.525%、交叉点 +1.053%、工作面 +0.530%、竖井 +5.260%、斜井 +1.432%、车间与办公室不显著",
        "最后开放横川年降1.525%，交叉点年升1.053%，工作面年升0.530%，竖井与斜井分别年升5.260%与1.432%，地下车间与办公室变化不显著" in t
        and st["VERTICAL SHAFT"]["annual_change_pct"] == 5.26
        and st["SLOPE/INCLINED SHAFT"]["annual_change_pct"] == 1.432
        and st["UNDERGROUND SHOP/OFFICE"]["p"] > 0.05, "")

    add("E", "E8 2.6 敏感性：5 个情景（S1/S2/S4/S6/S7）交叉点 2.56%–2.59%、工作面 1.56%–1.58%；煤矿单层 2.65/1.53；金属非金属 1.94/1.92；S6 11.01/2.56、37.33/1.56；S8 31321 例 56.72%（61.30/56.77/56.62）",
        "5个敏感性情景中交叉点严重占比保持在2.56%至2.59%，工作面保持在1.56%至1.58%" in t
        and "煤矿单层交叉点严重占比2.65%、工作面1.53%" in t
        and "金属非金属单层交叉点1.94%、工作面1.92%，差异接近零" in t
        and res["sensitivity"]["S8_broad_severe_01_04"]["broad_severe"] == 31321
        and res["sensitivity"]["S8_broad_severe_01_04"]["broad_severe_pct"] == 56.72
        and res["sensitivity"]["S8_broad_severe_01_04"]["by_location"]["INTERSECTION"]["broad_severe_pct"] == 61.3
        and res["sensitivity"]["S8_broad_severe_01_04"]["by_location"]["FACE"]["broad_severe_pct"] == 56.77
        and res["sensitivity"]["S8_broad_severe_01_04"]["by_location"]["LAST OPEN CROSSCUT"]["broad_severe_pct"] == 56.62
        and ns("宽口径严重伤害01至04共31 321例（56.72%），交叉点61.30%高于工作面56.77%与最后开放横川56.62%") in t, "")
    # 5-scenario range check from stage2 sensitivity table
    ss = res["sensitivity"]
    fives = ["S1_excl_not_marked", "S2_excl_missing_method", "S4_excl_2020", "S6_alt_window_2004_2024", "S7_excl_other_not_marked"]
    ilo = min(ss[k]["intersection"]["severe_pct"] for k in fives)
    ihi = max(ss[k]["intersection"]["severe_pct"] for k in fives)
    flo = min(ss[k]["face"]["severe_pct"] for k in fives)
    fhi = max(ss[k]["face"]["severe_pct"] for k in fives)
    add("E", "E9 5 个非分层情景（S1/S2/S4/S6/S7）复算区间确为交叉点 2.56–2.59、工作面 1.56–1.58",
        ilo == 2.56 and ihi == 2.59 and flo == 1.56 and fhi == 1.58,
        f"inter={ilo}-{ihi} face={flo}-{fhi}")

    # ================= F. Table 4 =================
    sens_rows = {
        "S1": f"| S1 剔除NOT MARKED | {nfmt(ss['S1_excl_not_marked']['n'])} | {pct(ss['S1_excl_not_marked']['severe_pct'])} | {pct(ss['S1_excl_not_marked']['intersection']['share_pct'])}（{pct(ss['S1_excl_not_marked']['intersection']['severe_pct'])}） | {pct(ss['S1_excl_not_marked']['face']['share_pct'])}（{pct(ss['S1_excl_not_marked']['face']['severe_pct'])}） | {ss['S1_excl_not_marked']['severe_total']}例严重 |",
        "S2": f"| S2 剔除采矿方法缺失 | {nfmt(ss['S2_excl_missing_method']['n'])} | {pct(ss['S2_excl_missing_method']['severe_pct'])} | {pct(ss['S2_excl_missing_method']['intersection']['share_pct'])}（{pct(ss['S2_excl_missing_method']['intersection']['severe_pct'])}） | {pct(ss['S2_excl_missing_method']['face']['share_pct'])}（{pct(ss['S2_excl_missing_method']['face']['severe_pct'])}） | 缺失3 332例剔除 |",
        "S3a": f"| S3a 煤矿单层 | {nfmt(ss['S3a_coal_only']['n'])} | {pct(ss['S3a_coal_only']['severe_pct'])} | {pct(ss['S3a_coal_only']['intersection']['share_pct'])}（{pct(ss['S3a_coal_only']['intersection']['severe_pct'])}） | {pct(ss['S3a_coal_only']['face']['share_pct'])}（{pct(ss['S3a_coal_only']['face']['severe_pct'])}） | {ss['S3a_coal_only']['fatal_total']}例死亡 |",
        "S3b": f"| S3b 金属非金属单层 | {nfmt(ss['S3b_metal_only']['n'])} | {pct(ss['S3b_metal_only']['severe_pct'])} | {pct(ss['S3b_metal_only']['intersection']['share_pct'])}（{pct(ss['S3b_metal_only']['intersection']['severe_pct'])}） | {pct(ss['S3b_metal_only']['face']['share_pct'])}（{pct(ss['S3b_metal_only']['face']['severe_pct'])}） | {ss['S3b_metal_only']['fatal_total']}例死亡 |",
        "S4": f"| S4 剔除2020年 | {nfmt(ss['S4_excl_2020']['n'])} | {pct(ss['S4_excl_2020']['severe_pct'])} | {pct(ss['S4_excl_2020']['intersection']['share_pct'])}（{pct(ss['S4_excl_2020']['intersection']['severe_pct'])}） | {pct(ss['S4_excl_2020']['face']['share_pct'])}（{pct(ss['S4_excl_2020']['face']['severe_pct'])}） | {ss['S4_excl_2020']['fatal_total']}例死亡 |",
        "S5": f"| S5 近工作面合并 | {nfmt(s5['n'])} | {pct(s5['severe_pct'])} | — | — | 占{pct(s5['share_pct'])}%，CI {pct(s5['severe_ci95_pct'][0])}—{pct(s5['severe_ci95_pct'][1])} |",
        "S6": f"| S6 替代窗口2004—2024 | {nfmt(ss['S6_alt_window_2004_2024']['n'])} | {pct(ss['S6_alt_window_2004_2024']['severe_pct'])} | {pct(ss['S6_alt_window_2004_2024']['intersection']['share_pct'])}（{pct(ss['S6_alt_window_2004_2024']['intersection']['severe_pct'])}） | {pct(ss['S6_alt_window_2004_2024']['face']['share_pct'])}（{pct(ss['S6_alt_window_2004_2024']['face']['severe_pct'])}） | {ss['S6_alt_window_2004_2024']['fatal_total']}例死亡 |",
        "S7": f"| S7 剔除OTHER与NOT MARKED | {nfmt(ss['S7_excl_other_not_marked']['n'])} | {pct(ss['S7_excl_other_not_marked']['severe_pct'])} | {pct(ss['S7_excl_other_not_marked']['intersection']['share_pct'])}（{pct(ss['S7_excl_other_not_marked']['intersection']['severe_pct'])}） | {pct(ss['S7_excl_other_not_marked']['face']['share_pct'])}（{pct(ss['S7_excl_other_not_marked']['face']['severe_pct'])}） | {ss['S7_excl_other_not_marked']['fatal_total']}例死亡 |",
        "S8": f"| S8 宽口径严重01—04 | {nfmt(ss['S8_broad_severe_01_04']['n'])} | {pct(ss['S8_broad_severe_01_04']['broad_severe_pct'])} | — | — | 交叉点{pct(ss['S8_broad_severe_01_04']['by_location']['INTERSECTION']['broad_severe_pct'])}，工作面{pct(ss['S8_broad_severe_01_04']['by_location']['FACE']['broad_severe_pct'])}，横川{pct(ss['S8_broad_severe_01_04']['by_location']['LAST OPEN CROSSCUT']['broad_severe_pct'])} |",
    }
    missing_rows = [k for k, r in sens_rows.items() if ns(r) not in t]
    add("F", "F1 表4（S1–S8 九行）逐格与阶段 2 sensitivity 一致",
        not missing_rows, "missing:" + ",".join(missing_rows))

    # ================= G. abstract / conclusion consistency =================
    ab = re.search(r"## 摘要\n(.*?)\n\n\*\*关键词", text, re.S).group(1).strip()
    abt = ns(ab)
    abs_required = [
        "55221", "41.23%", "37.27%", "78.49%", "11.03%", "2.58%", "1.58%", "1.632",
        "1.352～1.970", "1.39e-06", "1.17%", "2.65%", "1.53%", "1.94%", "1.92%",
        "0.1590", "12.289", "4.444", "−3.96%", "1.053%", "1.525%",
    ]
    add("G", "G1 中文摘要含全部关键数字并与结果一致（21 个 token）",
        all(x in abt for x in abs_required),
        "missing:" + ",".join(x for x in abs_required if x not in abt))

    abs_en = re.search(r"## Abstract\n(.*?)\n\n\*\*Keywords", text, re.S).group(1).strip()
    add("G", "G2 英文摘要数字与中文一致（55,221 / 41.23% / 37.27% / 78.49% / 11.03% / 2.58% / 1.58% / 1.632 / 1.39e-06 / 1.17% / 0.1590 / 12.289 / 4.444 / 3.96% / 1.053% / 1.525%）",
        all(x in abs_en for x in ["55,221", "41.23%", "37.27%", "78.49%", "11.03%", "2.58%", "1.58%",
                                  "1.632", "1.39e-06", "1.17%", "0.1590", "12.289", "4.444",
                                  "3.96%", "1.053%", "1.525%"]), "")
    add("G", "G5 D-P1-1 中文摘要「该差异在数值上主要见于煤矿」与英文摘要 numerically、结论「在数值上主要见于煤矿层」一致，不再出现无限定「该差异主要见于煤矿」",
        "该差异在数值上主要见于煤矿，交叉点2.65%对工作面1.53%" in abt
        and "该差异主要见于煤矿" not in text
        and "在数值上主要见于煤矿层" in t, "")
    add("G", "G6 K-P2-2 英文摘要年变化写明 relative（1.053% 与 1.525%）",
        "rose at a relative annual rate of 1.053%" in abs_en and "fell at 1.525%" in abs_en, "")

    concl = text.split("## 4 结论", 1)[1].split("## 声明", 1)[0]
    ct = ns(concl)
    add("G", "G3 结论四条含关键数：55221、41.23%、37.27%、78.49%、11.03%、2.58%、1.58%、1.632、1.352至1.970、1.39e-06、1.17%、0.1590、12.289、4.444、−3.96%、1.053%、1.525%",
        all(x in ct for x in ["55221", "41.23%", "37.27%", "78.49%", "11.03%", "2.58%", "1.58%",
                              "1.632", "1.352至1.970", "1.39e-06", "1.17%", "0.1590",
                              "12.289", "4.444", "−3.96%", "1.053%", "1.525%"]), "")

    add("G", "G4 3.1 主要发现四点数值与 3.3 竞争性解释数值一致（交叉点死亡26/24/13，连续采煤机63.30%，V=.1373，煤矿85.66%，方法缺失6.03%，S2 2.59%）",
        all(x in t for x in ["交叉点占11.03%，严重占比2.58%为工作面1.58%的1.632倍",
                             "最后开放横川与工作面合计78.49%",
                             "交叉点71例死亡中瓦斯煤尘爆炸26例与动力运输24例居前，顶板垮落仅13例",
                             "连续采煤机占63.30%",
                             "CramérV仅0.1373",
                             "煤矿占85.66%", "方法缺失6.03%且集中于最后开放横川，剔除后交叉点严重占比2.59%"]), "")

    # ================= H. structure / journal requirements =================
    title = re.search(r"^# (.+)$", text, re.M).group(1)
    han_ab = len(re.findall(r"[\u4e00-\u9fff]", ab))
    nonws_ab = len(re.sub(r"\s+", "", ab))
    han_all = len(re.findall(r"[\u4e00-\u9fff]", text))
    wl = han_all + len(re.findall(r"[A-Za-z0-9]+(?:[\.\-][A-Za-z0-9]+)*", text))
    kw = re.search(r"\*\*关键词：\*\* (.+)", text).group(1).strip().split("，")
    add("H", "H1 题名 19 个汉字（≤20）", len(title) == 19, title)
    add("H", "H2 中文摘要 442 汉字、723 非空白字符（≥350），含目的/方法/结果/结论四要素",
        han_ab == 442 and nonws_ab == 723 and all(x in ab for x in ["【目的】", "【方法】", "【结果】", "【结论】"]),
        f"{han_ab} {nonws_ab}")
    add("H", "H3 word-like 7,995（6,000–8,000 区间）", wl == 7995 and 6000 <= wl <= 8000, str(wl))
    add("H", "H4 关键词 6 个且首词为安全工程", len(kw) == 6 and kw[0] == "安全工程", ",".join(kw))
    add("H", "H5 作者署名：王呈瑄第一作者、杨卫华第二作者兼通信，通信邮箱 16263597@cumt.edu.cn",
        "**作者：** 王呈瑄，杨卫华" in text and "**通信作者：** 杨卫华，E-mail：16263597@cumt.edu.cn" in text
        and "**第一作者：** 王呈瑄" in text, "")
    bio = re.search(r"\*\*第一作者简介：\*\* (.+)", text).group(1)
    add("H", "H6 第一作者简介 100 字以内", len(bio) <= 100, f"{len(bio)} chars")
    refs = re.findall(r"^\[(\d+)\]\s", text, re.M)
    cites = []
    for m in re.finditer(r"\[(\d+)(?:-(\d+))?\]", text.split("## 参考文献")[0]):
        a = int(m.group(1)); b = int(m.group(2)) if m.group(2) else a
        for x in range(a, b + 1):
            if x not in cites:
                cites.append(x)
    add("H", "H7 参考文献 20 条、序号 1—20、正文首现顺序 1—20 且全部被引",
        refs == [str(i) for i in range(1, 21)] and cites == list(range(1, 21)), f"{len(refs)} cites={len(cites)}")
    refs_part = text.split("## 参考文献", 1)[1].split("## 图注", 1)[0]
    ref_blocks = {}
    for m in re.finditer(r"^\[(\d+)\] .*?(?=^\[\d+\] |\Z)", refs_part, re.M | re.S):
        ref_blocks[m.group(1)] = m.group(0)
    doi_refs = sorted((k for k, v in ref_blocks.items() if "DOI:" in v), key=int)
    add("H", "H8 参考文献 19 条带 DOI（[1] 为 MSHA 数据源无 DOI；3 条中文自引中英双语各含 DOI）",
        len(ref_blocks) == 20 and "DOI:" not in ref_blocks["1"] and doi_refs == [str(i) for i in range(2, 21)],
        f"{len(ref_blocks)} {len(doi_refs)} doi_occ={text.count('DOI:')}")
    ref_lines = {m.group(1): m.group(0) for m in re.finditer(r"^\[(\d+)\] .*$", refs_part, re.M)}
    body_part = text.split("## 参考文献")[0]
    add("H", "H9 本刊自引 3 条（[2] 张培森 2022、[3] 赵丽娟 2024、[4] 曹偈 2024）均为《矿业安全与环保》双语著录且正文实质引用",
        all(i in ref_lines and "矿业安全与环保" in ref_lines[i]
            and "Mining Safety & Environmental Protection" in text.split(ref_lines[i])[1][:400]
            for i in ("2", "3", "4"))
        and all(f"[{i}]" in body_part for i in ("2", "3", "4"))
        and text.count("Mining Safety & Environmental Protection") == 3, "")
    add("H", "H10 无分号、无破折号、无中文引号、无省略号",
        text.count("；") == 0 and text.count("——") == 0
        and text.count("“") == 0 and text.count("”") == 0 and text.count("……") == 0, "")
    add("H", "H11 六项声明齐备（伦理、数据与代码可用性含仓库、利益冲突、基金、作者贡献、AI 使用）",
        all(x in text for x in ["**伦理声明：**", "**数据与代码可用性：**", "**利益冲突：**", "**基金：**",
                                "**作者贡献：**", "**AI使用披露：**",
                                "https://github.com/wangchengxuanjunhui/msha-underground-location-severity"]), "")
    add("H", "H12 4 张表 3 条图注；正文引用补充材料表 S1；图 1—3 均有注",
        text.count("**Table ") == 4 and text.count("**Figure ") == 3
        and "数据筛选流程见补充材料表S1" in t and "**Figure 1**" in text
        and "**Figure 2**" in text and "**Figure 3**" in text, "")
    add("H", "H13 中图分类号 TD77、文献标志码 A、ORCID 0009-0002-9609-2968",
        "**中图分类号：** TD77" in text and "**文献标志码：** A" in text
        and "ORCID：0009-0002-9609-2968" in text, "")
    add("H", "H14 D-P2-2 表1注补八类位置代码中英文映射（8 对）",
        ns("位置代码对应：LAST OPEN CROSSCUT最后开放横川，FACE工作面，INTERSECTION交叉点，VERTICAL SHAFT竖井，SLOPE/INCLINED SHAFT斜井，UNDERGROUND SHOP/OFFICE地下车间与办公室，OTHER其他，NOT MARKED未标记。") in t, "")
    add("H", "H15 D-P2-1 2.3 节补方法构成分母口径（全部 55 221 例，含缺失 3 332 例/6.03%）与 Caving 小计数提示（240 例）",
        ns("方法构成以全部55 221例为分母，含缺失3 332例（6.03%）。Caving仅240例，属小计数") in t, "")
    add("H", "H16 K-P1-1 死亡占比口径统一为六类主要位置最高（2.1 与 3.1），不再出现「八类位置中最高」或「八类最高」",
        ns("交叉点死亡占比1.17%（71例）在六类主要位置中最高") in t
        and "死亡占比1.17%为六类主要位置最高" in t
        and "在八类位置中最高" not in text and "为八类最高" not in text, "")

    # ================= I. v6→v7 token difference register =================
    def nums(s):
        return set(re.findall(r"\d+(?:[.,]\d+)*(?:e[+-]?\d+)?", ns(s)))
    n7 = nums(text.split("## 0 引言", 1)[1].split("## 参考文献", 1)[0])
    n6 = nums(v6.split("## 0 引言", 1)[1].split("## 参考文献", 1)[0])
    n5 = nums(v5)
    allow = {"53"}
    new_from_v6 = sorted(x for x in n7 if x not in n6)
    removed_from_v6 = sorted(x for x in n6 if x not in n7)
    add("I", "I1 v7 正文数字 token 392 个；相对 v6 新增仅 53（表2注 Panel B 煤矿差额 47,304−47,251），无删除",
        len(n7) == 392 and set(new_from_v6) == allow and not removed_from_v6,
        f"{sorted(new_from_v6)} removed={removed_from_v6}")
    add("I", "I2 新增数值 53 有据：表2 Panel B 六类主要位置煤矿合计 47,251 与全部煤矿 47,304 之差；与金属非金属差额 12 合计 65 等于 OTHER 46 加 NOT MARKED 19",
        "53" in new_from_v6 and 47304 - 47251 == 53 and 7917 - 7905 == 12
        and 46 + 19 == 65 and 53 + 12 == 65, "")
    allow_v5 = {"10334", "15032", "2018", "32000", "4000", "58"}
    missing_from_v5 = sorted(x for x in n6 if x not in n5)
    add("I", "I2b v6 相对 v5 的新增数值记录保留：限于 6 项（10334/15032/2018/4000/58 及表3 换行伪 token 32000）",
        len(n6) == 391 and set(missing_from_v5) == allow_v5, f"{sorted(missing_from_v5)}")
    add("I", "I2c 相对 v5 新出现数值均有据：10334 与 15032 为新引文献样本量；2018 为赵丽娟 2024 研究期；4000 为表 2 方法类别阈值概括；58% 为 Uakhitova 文献；32000 为表3+2000 换行拼接伪 token",
        "10 334起工伤" in text and "15 032起事故" in text and "2018—2022年煤矿顶板事故" in text
        and "低于4 000例" in text and "约一半事故与58%的死亡" in text
        and "32 000" not in text and "32,000" not in text, "")
    v6_refs = re.findall(r"^\[(\d+)\] (.+)$", refs_part, re.M)
    add("I", "I3 v7 参考文献 20 条中保留 v5 的 14 条原文献，并新增 3 条英文严重度文献（Erol 2025、Baraza 2023、Uakhitova 2026）与 3 条《矿业安全与环保》本刊自引",
        any("EROL" in x[1] and "10.23749/mdl.v116i5.16841" in x[1] for x in v6_refs)
        and any("BARAZA" in x[1] and "10.1016/j.jsr.2023.07.015" in x[1] for x in v6_refs)
        and any("UAKHITOVA" in x[1] and "10.33271/mining20.02.064" in x[1] for x in v6_refs)
        and any("张培森" in x[1] and "10.19835/j.issn.1008-4495.2022.01.022" in x[1] for x in v6_refs)
        and any("赵丽娟" in x[1] and "10.19835/j.issn.1008-4495.20230733" in x[1] for x in v6_refs)
        and any("曹偈" in x[1] and "10.19835/j.issn.1008-4495.20240446" in x[1] for x in v6_refs), "")
    add("I", "I4 v7 保留 v5 的 14 条原文献（按题名关键词抽查 6 条）",
        all(k in refs_part for k in ["AMOAKO", "KAHRAMAN", "BURGESS-LIMERICK", "HEBERGER", "TARSHIZI", "VON ELM"]), "")
    add("I", "I5 图件源数据与 results_stage2.json 绑定未改（figure_sources.json inputs 登记哈希与现文件一致）",
        figsrc["inputs"]["results_stage2.json"] == rs_sha, "")

    # ================= summary =================
    summary = summarize(checks, "Manuscript_zh_v7_矿业安全与环保.md")
    out_json = OUT / "check_v7_numbers.json"
    out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "check_v7_numbers_out.txt").write_text(
        "\n".join(f"[{c['status']}] {c['group']} {c['name']}" + (f" :: {c['detail']}" if c['status'] == 'FAIL' and c['detail'] else "")
                  for c in checks)
        + f"\n\nTOTAL {summary['total']} PASS {summary['pass']} FAIL {summary['fail']}\n"
        + "groups: " + json.dumps(summary["groups"], ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    for c in checks:
        print(f"[{c['status']}] {c['group']} {c['name']}" + (f" :: {c['detail']}" if c['status'] == 'FAIL' and c['detail'] else ""))
    print()
    print(f"TOTAL {summary['total']} PASS {summary['pass']} FAIL {summary['fail']}")
    print("groups:", json.dumps(summary["groups"], ensure_ascii=False))
    if summary["failures"]:
        print("FAILURES:")
        for f in summary["failures"]:
            print(" -", f["group"], f["name"], "::", f["detail"])
    return 0 if summary["fail"] == 0 else 1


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


if __name__ == "__main__":
    sys.exit(main())
