# -*- coding: utf-8 -*-
"""round-016 candidate 1 (MSHA underground injury location and mining method)
Stage 3 Chinese manuscript v1 — Figure 1 to Figure 3.

Reads ONLY stage-2 derived files (no network, no recomputation of the source):
  阶段2-MSHA地下位置方法/results_stage2.json
  阶段2-MSHA地下位置方法/location_year_panel_2005_2024.csv
  阶段2-MSHA地下位置方法/location_primary_table.csv
  阶段2-MSHA地下位置方法/msah_ug_injuries_2000_2024.csv (fatal classification composition)

Writes 论文流水线/阶段3-MSHA地下位置方法/figures/:
  Figure1.png / .tif / Figure1_source.csv
  Figure2.png / .tif / Figure2_source.csv
  Figure3.png / .tif / Figure3_source.csv
  figure_captions.md / figure_sources.json / verify_figures.json
"""
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-MSHA地下位置方法"
S3 = BASE / "阶段3-MSHA地下位置方法"
OUT = S3 / "figures"
OUT.mkdir(exist_ok=True, parents=True)
RES = S2 / "results_stage2.json"
PANEL_CSV = S2 / "location_year_panel_2005_2024.csv"
PRIMARY_CSV = S2 / "location_primary_table.csv"
INJURIES_CSV = S2 / "msah_ug_injuries_2000_2024.csv"
MANUSCRIPT = S3 / "Manuscript_zh_v1_中国安全科学学报.md"

with open(RES, encoding="utf-8") as fh:
    R = json.load(fh)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def fmt_sp(n):
    return f"{n:,}".replace(",", " ")


# ------------------------------------------------------------------ labels
LOC_ORDER = ["LAST OPEN CROSSCUT", "FACE", "INTERSECTION", "VERTICAL SHAFT",
             "SLOPE/INCLINED SHAFT", "UNDERGROUND SHOP/OFFICE", "OTHER", "NOT MARKED"]
LOC_CN = {
    "LAST OPEN CROSSCUT": "最后开放横川",
    "FACE": "工作面",
    "INTERSECTION": "交叉点",
    "VERTICAL SHAFT": "立井",
    "SLOPE/INCLINED SHAFT": "斜井",
    "UNDERGROUND SHOP/OFFICE": "井下车间/办公室",
    "OTHER": "其他",
    "NOT MARKED": "未标注",
}
LOC_COLOR = {
    "LAST OPEN CROSSCUT": "#4E79A7",
    "FACE": "#F28E2B",
    "INTERSECTION": "#E15759",
    "VERTICAL SHAFT": "#76B7B2",
    "SLOPE/INCLINED SHAFT": "#59A14F",
    "UNDERGROUND SHOP/OFFICE": "#B07AA1",
    "OTHER": "#BAB0AC",
    "NOT MARKED": "#EDC948",
}
CLS_ORDER = ["FALL OF ROOF OR BACK", "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL",
             "MACHINERY", "POWERED HAULAGE", "IGNITION OR EXPLOSION OF GAS OR DUST",
             "OTHER_GROUP"]
CLS_CN = {
    "FALL OF ROOF OR BACK": "顶板垮落",
    "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL": "片帮",
    "MACHINERY": "机械",
    "POWERED HAULAGE": "动力运输",
    "IGNITION OR EXPLOSION OF GAS OR DUST": "瓦斯煤尘爆炸",
    "OTHER_GROUP": "其他",
}
CLS_COLOR = {
    "FALL OF ROOF OR BACK": "#4E79A7",
    "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL": "#76B7B2",
    "MACHINERY": "#59A14F",
    "POWERED HAULAGE": "#F28E2B",
    "IGNITION OR EXPLOSION OF GAS OR DUST": "#E15759",
    "OTHER_GROUP": "#BAB0AC",
}
CLS_TEXT = {
    "FALL OF ROOF OR BACK": "white",
    "FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL": "black",
    "MACHINERY": "white",
    "POWERED HAULAGE": "black",
    "IGNITION OR EXPLOSION OF GAS OR DUST": "white",
    "OTHER_GROUP": "black",
}

plt.rcParams.update({
    "font.family": "SimSun",
    "axes.unicode_minus": False,
    "font.size": 7.2,
    "axes.titlesize": 8.0,
    "axes.labelsize": 7.2,
    "xtick.labelsize": 6.8,
    "ytick.labelsize": 6.8,
    "legend.fontsize": 6.2,
    "figure.dpi": 150,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "mathtext.default": "regular",
})


def save(fig, stem):
    p_png = OUT / (stem + ".png")
    p_tif = OUT / (stem + ".tif")
    fig.savefig(p_png, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    fig.savefig(p_tif, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02,
                pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    return p_png, p_tif


def write_csv(name, header, rows):
    p = OUT / name
    with open(p, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    return p


# ------------------------------------------------------------------ data checks
panel_rows = read_csv(PANEL_CSV)
primary = {r["location"]: r for r in read_csv(PRIMARY_CSV)}
assert len(panel_rows) == 20 * 8, len(panel_rows)
panel = defaultdict(dict)
for r in panel_rows:
    panel[int(r["year"])][r["location"]] = {
        "n": int(r["n"]), "severe": int(r["severe_01_02"]), "fatal": int(r["fatal_01"]),
    }
years = list(range(2005, 2025))
assert sorted(panel) == years

annual = {int(r["year"]): r for r in R["annual_series_2000_2024"]}
for y in years:
    tot = sum(panel[y][loc]["n"] for loc in LOC_ORDER)
    assert set(panel[y]) == set(LOC_ORDER), (y, panel[y].keys())
    assert tot == annual[y]["ug_injuries"], (y, tot, annual[y]["ug_injuries"])

tot_n = sum(panel[y][loc]["n"] for y in years for loc in LOC_ORDER)
tot_sev = sum(panel[y][loc]["severe"] for y in years for loc in LOC_ORDER)
tot_fat = sum(panel[y][loc]["fatal"] for y in years for loc in LOC_ORDER)
assert (tot_n, tot_sev, tot_fat) == (55221, 893, 313), (tot_n, tot_sev, tot_fat)

for loc in LOC_ORDER:
    n = sum(panel[y][loc]["n"] for y in years)
    sev = sum(panel[y][loc]["severe"] for y in years)
    fat = sum(panel[y][loc]["fatal"] for y in years)
    t = primary[loc]
    assert n == int(t["n"]) and sev == int(t["severe_01_02"]) and fat == int(t["fatal_01"]), loc
    assert round(n / tot_n * 100, 2) == float(t["share_pct"]), (loc, n / tot_n * 100, t["share_pct"])
    assert round(sev / n * 100, 2) == float(t["severe_pct"]), (loc, sev / n * 100, t["severe_pct"])

# fatal classification composition for the three primary locations (from derived CSV)
inj_rows = read_csv(INJURIES_CSV)
fatal_cls = defaultdict(Counter)
for r in inj_rows:
    if 2005 <= int(r["CAL_YR"]) <= 2024 and r["fatal_01"] == "1":
        fatal_cls[r["UG_LOCATION"]][r["CLASSIFICATION"]] += 1

FATAL_LOCS = ["FACE", "LAST OPEN CROSSCUT", "INTERSECTION"]
fatal_comp = {}
for loc in FATAL_LOCS:
    c = fatal_cls[loc]
    total_loc = sum(c.values())
    assert total_loc == int(primary[loc]["fatal_01"]), (loc, total_loc, primary[loc]["fatal_01"])
    assert total_loc == R["fatal_classification_by_location"][loc]["fatal_n"], loc
    named = {k: c.get(k, 0) for k in CLS_ORDER[:5]}
    other = total_loc - sum(named.values())
    comp = dict(named)
    comp["OTHER_GROUP"] = other
    fatal_comp[loc] = {"total": total_loc, "counts": comp}

# cross-check the named counts against results_stage2.json top entries
for loc in FATAL_LOCS:
    for item in R["fatal_classification_by_location"][loc]["top"]:
        cls = item["classification"]
        if cls in CLS_ORDER[:5]:
            cnt = fatal_comp[loc]["counts"][cls]
            assert cnt == item["n"], (loc, cls, cnt, item["n"])
            pct = round(cnt / fatal_comp[loc]["total"] * 100, 2)
            assert pct == float(item["pct_of_fatal"]), (loc, cls, pct, item["pct_of_fatal"])

share_trends = R["share_trends_2005_2024_poisson"]
assert set(share_trends) == set(LOC_ORDER[:6]), share_trends.keys()
for loc, v in share_trends.items():
    assert isinstance(v["annual_change_pct"], float) and len(v["ci95_pct"]) == 2

# ------------------------------------------------------------------ Figure 1
def figure1():
    years_arr = np.array(years)
    share = np.zeros((len(years), len(LOC_ORDER)))
    counts = {loc: np.array([panel[y][loc]["n"] for y in years]) for loc in LOC_ORDER}
    for i, y in enumerate(years):
        total = sum(panel[y][loc]["n"] for loc in LOC_ORDER)
        for j, loc in enumerate(LOC_ORDER):
            share[i, j] = counts[loc][i] / total * 100

    fig = plt.figure(figsize=(7.0, 4.7))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.12, 1.0], hspace=0.42,
                          left=0.085, right=0.985, top=0.92, bottom=0.17)
    axA = fig.add_subplot(gs[0])
    axB = fig.add_subplot(gs[1])

    # (a) 100% stacked composition
    bottom = np.zeros(len(years))
    for j, loc in enumerate(LOC_ORDER):
        axA.bar(years_arr, share[:, j], bottom=bottom, width=0.86,
                color=LOC_COLOR[loc], edgecolor="white", linewidth=0.22,
                label=LOC_CN[loc])
        bottom += share[:, j]
    assert np.allclose(bottom, 100.0, atol=1e-9)
    axA.set_ylim(0, 100)
    axA.set_yticks([0, 20, 40, 60, 80, 100])
    axA.set_ylabel("位置构成 / %")
    axA.set_xlim(2004.3, 2024.7)
    axA.set_xticks([2005, 2008, 2011, 2014, 2017, 2020, 2024])
    axA.tick_params(labelbottom=False)
    axA.set_title("(a) 2005—2024年井下伤害的位置构成", loc="left", pad=4)
    axA.spines[["top", "right"]].set_visible(False)

    # (b) annual counts of the three main locations
    main3 = ["LAST OPEN CROSSCUT", "FACE", "INTERSECTION"]
    markers = {"LAST OPEN CROSSCUT": "s", "FACE": "o", "INTERSECTION": "^"}
    for loc in main3:
        axB.plot(years_arr, counts[loc], color=LOC_COLOR[loc], marker=markers[loc],
                 markersize=3.0, linewidth=1.15, label=LOC_CN[loc], zorder=3)
    axB.set_xlim(2004.4, 2026.4)
    axB.set_ylim(0, 2100)
    axB.set_xticks([2005, 2008, 2011, 2014, 2017, 2020, 2024])
    axB.set_xlabel("年份")
    axB.set_ylabel("年度伤害例数 / 例")
    axB.set_title("(b) 工作面、最后开放横川与交叉点的年度例数", loc="left", pad=4)
    axB.grid(axis="y", color="#dddddd", linewidth=0.45, zorder=0)
    axB.spines[["top", "right"]].set_visible(False)

    # start and end annotations (counts from data)
    for loc, off in zip(main3, [((4, 4), (4, -10)), ((4, -10), (4, 4)), ((4, 4), (4, -10))]):
        c = counts[loc]
        axB.annotate(fmt_sp(int(c[0])), xy=(2005, c[0]), xytext=off[0],
                     textcoords="offset points", fontsize=5.7, color=LOC_COLOR[loc],
                     ha="left", va="center", zorder=5)
        axB.annotate(fmt_sp(int(c[-1])), xy=(2024, c[-1]), xytext=off[1],
                     textcoords="offset points", fontsize=5.7, color=LOC_COLOR[loc],
                     ha="left", va="center", zorder=5)

    handles, labels = axA.get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=8, frameon=False,
               fontsize=6.2, bbox_to_anchor=(0.5, 0.005), handlelength=1.1,
               columnspacing=0.85, handletextpad=0.35, labelspacing=0.65)
    p_png, p_tif = save(fig, "Figure1")

    header = ["year", "location", "location_cn", "n", "share_pct", "total_year",
              "panel_b_series"]
    rows = []
    for i, y in enumerate(years):
        total = sum(panel[y][loc]["n"] for loc in LOC_ORDER)
        for j, loc in enumerate(LOC_ORDER):
            rows.append([y, loc, LOC_CN[loc], counts[loc][i],
                         round(share[i, j], 3), total,
                         "yes" if loc in main3 else "no"])
    csv_p = write_csv("Figure1_source.csv", header, rows)
    return p_png, p_tif, csv_p


# ------------------------------------------------------------------ Figure 2
def figure2():
    fig = plt.figure(figsize=(7.4, 4.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.12, 1.0], wspace=0.42,
                          left=0.155, right=0.985, top=0.90, bottom=0.30)
    axA = fig.add_subplot(gs[0])
    axB = fig.add_subplot(gs[1])

    # (a) within-location severe share with Wilson 95% CI (log x)
    order_a = LOC_ORDER[:]  # Table 1 order: count descending
    ys = np.arange(len(order_a))
    for i, loc in enumerate(order_a):
        t = primary[loc]
        pct = float(t["severe_pct"])
        lo = float(t["severe_ci95_low"])
        hi = float(t["severe_ci95_high"])
        if loc == "INTERSECTION":
            col = "#E15759"
        elif loc in ("OTHER", "NOT MARKED"):
            col = "#8c8c8c"
        else:
            col = "#4E79A7"
        axA.errorbar(pct, i, xerr=[[pct - lo], [hi - pct]], fmt="none",
                     ecolor=col, elinewidth=0.85, capsize=2.1, capthick=0.85, zorder=2)
        axA.plot(pct, i, marker="o", markersize=4.4, color=col, zorder=3)
        axA.annotate(f"{pct:.2f}", xy=(hi, i), xytext=(3, 0),
                     textcoords="offset points", fontsize=5.8, color=col,
                     ha="left", va="center")
    axA.set_xscale("log")
    axA.set_xlim(1.03, 75)
    axA.set_xticks([1, 1.5, 2, 3, 5, 10, 20, 50])
    axA.set_xticklabels(["1", "1.5", "2", "3", "5", "10", "20", "50"])
    axA.xaxis.set_minor_locator(plt.NullLocator())
    axA.set_ylim(len(order_a) - 0.4, -0.75)
    axA.set_yticks(ys)
    axA.set_yticklabels([f"{LOC_CN[l]}\n(n={fmt_sp(int(primary[l]['n']))})" for l in order_a],
                        linespacing=1.0)
    axA.set_xlabel("位置内严重占比 / %（对数刻度）")
    axA.set_title("(a) 位置内严重占比与 Wilson 95% CI", loc="left", pad=14)
    axA.grid(axis="x", color="#e3e3e3", linewidth=0.45, zorder=0)
    axA.spines[["top", "right"]].set_visible(False)
    overall = float(primary["TOTAL"]["severe_pct"])
    axA.axvline(overall, color="#666666", linestyle=(0, (3, 2)), linewidth=0.7, zorder=1)
    axA.text(1.72, -0.62, f"总体 {overall:.2f}%", fontsize=5.6,
             color="#666666", ha="left", va="bottom")

    # (b) fatal classification composition (100% stacked horizontal)
    order_b = ["FACE", "LAST OPEN CROSSCUT", "INTERSECTION"]
    ys_b = np.arange(len(order_b))
    for i, loc in enumerate(order_b):
        total = fatal_comp[loc]["total"]
        left = 0.0
        for cls in CLS_ORDER:
            cnt = fatal_comp[loc]["counts"][cls]
            pct = cnt / total * 100
            axB.barh(i, pct, left=left, height=0.60, color=CLS_COLOR[cls],
                     edgecolor="white", linewidth=0.5, zorder=2)
            if pct >= 7.0:
                axB.text(left + pct / 2, i, f"{pct:.1f}", ha="center", va="center",
                         fontsize=5.6, color=CLS_TEXT[cls], zorder=4)
            left += pct
        assert abs(left - 100.0) < 1e-9, (loc, left)
    axB.set_yticks(ys_b)
    axB.set_yticklabels([f"{LOC_CN[l]}\n(n={fatal_comp[l]['total']})" for l in order_b],
                        linespacing=1.0)
    axB.set_ylim(len(order_b) - 0.45, -0.55)
    axB.set_xlim(0, 100)
    axB.set_xticks([0, 20, 40, 60, 80, 100])
    axB.set_xlabel("死亡事故类别构成 / %")
    axB.set_title("(b) 三类位置死亡事故类别构成", loc="left", pad=14)
    axB.grid(axis="x", color="#e3e3e3", linewidth=0.45, zorder=0)
    axB.spines[["top", "right"]].set_visible(False)
    handles = [Patch(facecolor=CLS_COLOR[c], edgecolor="none", label=CLS_CN[c]) for c in CLS_ORDER]
    axB.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.28),
               ncol=3, frameon=False, fontsize=6.2, handlelength=1.2,
               columnspacing=0.9, labelspacing=0.6)
    p_png, p_tif = save(fig, "Figure2")

    header = ["panel", "location", "location_cn", "n", "severe_01_02", "severe_pct",
              "severe_ci95_low", "severe_ci95_high", "classification", "classification_cn",
              "fatal_n", "fatal_pct"]
    rows = []
    for loc in order_a:
        t = primary[loc]
        rows.append(["a", loc, LOC_CN[loc], t["n"], t["severe_01_02"], t["severe_pct"],
                     t["severe_ci95_low"], t["severe_ci95_high"], "", "", "", ""])
    for loc in order_b:
        total = fatal_comp[loc]["total"]
        for cls in CLS_ORDER:
            cnt = fatal_comp[loc]["counts"][cls]
            rows.append(["b", loc, LOC_CN[loc], "", "", "", "", "", cls, CLS_CN[cls],
                         cnt, round(cnt / total * 100, 2)])
    csv_p = write_csv("Figure2_source.csv", header, rows)
    return p_png, p_tif, csv_p


# ------------------------------------------------------------------ Figure 3
def figure3():
    fig = plt.figure(figsize=(7.2, 3.25))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.28, 1.0], wspace=0.44,
                          left=0.085, right=0.985, top=0.88, bottom=0.20)
    axA = fig.add_subplot(gs[0])
    axB = fig.add_subplot(gs[1])

    # (a) rate per 200 000 underground work-hours, 2000-2024
    ys_rate = [int(r["year"]) for r in R["annual_series_2000_2024"]]
    rates = [float(r["rate_per_200k_h"]) for r in R["annual_series_2000_2024"]]
    inj = [int(r["ug_injuries"]) for r in R["annual_series_2000_2024"]]
    hrs = [int(r["ug_hours"]) for r in R["annual_series_2000_2024"]]
    assert ys_rate == list(range(2000, 2025))
    assert rates[0] == 12.289 and rates[-1] == 4.444
    assert rates[20] == 4.484 and ys_rate[20] == 2020

    axA.plot(ys_rate, rates, color="#4E79A7", linewidth=1.25, marker="o",
             markersize=2.7, zorder=3)
    axA.scatter([2020], [4.484], s=34, facecolors="none", edgecolors="#E15759",
                linewidths=1.2, zorder=5)
    axA.set_xlim(1999.4, 2026.0)
    axA.set_ylim(3.6, 13.8)
    axA.set_xticks([2000, 2004, 2008, 2012, 2016, 2020, 2024])
    axA.set_xlabel("年份")
    axA.set_ylabel("每 20 万工时井下伤害例数 / 例")
    axA.set_title("(a) 每 20 万工时井下伤害率（2000—2024）", loc="left", pad=4)
    axA.grid(axis="y", color="#e3e3e3", linewidth=0.45, zorder=0)
    axA.spines[["top", "right"]].set_visible(False)

    axA.annotate("12.289", xy=(2000, 12.289), xytext=(4, 0), textcoords="offset points",
                 fontsize=5.8, color="#222222", ha="left", va="center")
    axA.annotate("4.444", xy=(2024, 4.444), xytext=(4, 0), textcoords="offset points",
                 fontsize=5.8, color="#222222", ha="left", va="center")
    axA.annotate("2020年 4.484", xy=(2020, 4.484), xytext=(2018.9, 5.95),
                 fontsize=5.8, color="#E15759", ha="left", va="bottom",
                 arrowprops=dict(arrowstyle="-", color="#E15759", lw=0.7,
                                 shrinkA=1.0, shrinkB=2.0))
    axA.text(0.985, 0.965,
             "对数线性年变化 -3.96%\n(95% CI -4.45% 至 -3.47%, R²=0.921)",
             transform=axA.transAxes, ha="right", va="top", fontsize=5.8, color="#333333",
             linespacing=1.35)

    # (b) Poisson annual change in location share, 2005-2024
    order_b = sorted(LOC_ORDER[:6], key=lambda l: share_trends[l]["annual_change_pct"],
                     reverse=True)
    ys_b = np.arange(len(order_b))
    for i, loc in enumerate(order_b):
        v = share_trends[loc]
        est = float(v["annual_change_pct"])
        lo, hi = [float(x) for x in v["ci95_pct"]]
        col = LOC_COLOR[loc]
        axB.errorbar(est, i, xerr=[[est - lo], [hi - est]], fmt="o", color=col,
                     ecolor=col, elinewidth=0.85, capsize=2.1, capthick=0.85,
                     markersize=3.6, zorder=3)
        axB.annotate(f"{est:.3f}", xy=(hi, i), xytext=(3, 0), textcoords="offset points",
                     fontsize=5.7, color=col, ha="left", va="center")
    axB.axvline(0, color="#666666", linestyle=(0, (3, 2)), linewidth=0.7, zorder=1)
    axB.set_yticks(ys_b)
    axB.set_yticklabels([LOC_CN[l] for l in order_b])
    axB.set_ylim(len(order_b) - 0.4, -0.65)
    axB.set_xlim(-2.4, 8.2)
    axB.set_xticks([-2, 0, 2, 4, 6])
    axB.set_xlabel("位置份额年变化 / %")
    axB.set_title("(b) 位置份额年变化（2005—2024）", loc="left", pad=4)
    axB.grid(axis="x", color="#e3e3e3", linewidth=0.45, zorder=0)
    axB.spines[["top", "right"]].set_visible(False)
    p_png, p_tif = save(fig, "Figure3")

    header = ["panel", "year", "location", "location_cn", "ug_injuries", "ug_hours",
              "rate_per_200k_h", "annual_change_pct", "ci95_low_pct", "ci95_high_pct", "p"]
    rows = []
    for y, n, h, rt in zip(ys_rate, inj, hrs, rates):
        rows.append(["a", y, "", "", n, h, rt, "", "", "", ""])
    for loc in order_b:
        v = share_trends[loc]
        rows.append(["b", "", loc, LOC_CN[loc], "", "", "",
                     v["annual_change_pct"], v["ci95_pct"][0], v["ci95_pct"][1], v["p"]])
    csv_p = write_csv("Figure3_source.csv", header, rows)
    return p_png, p_tif, csv_p


if __name__ == "__main__":
    r1 = figure1()
    r2 = figure2()
    r3 = figure3()

    # captions: verbatim from the manuscript "## 图注" section
    ms_text = MANUSCRIPT.read_text(encoding="utf-8")
    assert "## 图注" in ms_text, "manuscript missing '## 图注'"
    cap_block = ms_text.split("## 图注", 1)[1].strip()
    for tag in ("**Figure 1**", "**Figure 2**", "**Figure 3**"):
        assert tag in cap_block, tag
    caps = ("# 图注（与 Manuscript_zh_v1_中国安全科学学报.md 图注节逐字一致）\n\n"
            + cap_block + "\n")
    (OUT / "figure_captions.md").write_text(caps, encoding="utf-8")

    from PIL import Image
    checks = []
    meta = {
        "generated_from": str(RES),
        "inputs": {
            "results_stage2.json": sha256(RES),
            "location_year_panel_2005_2024.csv": sha256(PANEL_CSV),
            "location_primary_table.csv": sha256(PRIMARY_CSV),
            "msah_ug_injuries_2000_2024.csv": sha256(INJURIES_CSV),
        },
        "figures": {},
    }
    for stem, csv_path in (("Figure1", r1[2]), ("Figure2", r2[2]), ("Figure3", r3[2])):
        png = OUT / (stem + ".png")
        tif = OUT / (stem + ".tif")
        assert png.exists() and tif.exists() and csv_path.exists()
        im_png = Image.open(png)
        im_tif = Image.open(tif)
        dpi_png = [float(x) for x in im_png.info.get("dpi", (0, 0))]
        dpi_tif = [float(x) for x in im_tif.info.get("dpi", (0, 0))]
        assert abs(dpi_tif[0] - 600) < 1 and abs(dpi_tif[1] - 600) < 1, (stem, dpi_tif)
        assert im_png.size == im_tif.size, stem
        checks.append({"file": png.name, "size": list(im_png.size), "dpi": dpi_png})
        checks.append({"file": tif.name, "size": list(im_tif.size), "dpi": dpi_tif,
                       "compression": im_tif.info.get("compression")})
        meta["figures"][stem] = {
            "png": {"name": png.name, "bytes": png.stat().st_size, "sha256": sha256(png),
                    "size_px": list(im_png.size), "dpi": dpi_png},
            "tif": {"name": tif.name, "bytes": tif.stat().st_size, "sha256": sha256(tif),
                    "size_px": list(im_tif.size), "dpi": dpi_tif,
                    "compression": im_tif.info.get("compression")},
            "source_csv": {"name": csv_path.name, "bytes": csv_path.stat().st_size,
                           "sha256": sha256(csv_path)},
        }

    meta["key_values"] = {
        "primary_underground_2005_2024": tot_n,
        "primary_severe_01_02": tot_sev,
        "primary_fatal_01": tot_fat,
        "location_share_pct": {
            "LAST OPEN CROSSCUT": float(primary["LAST OPEN CROSSCUT"]["share_pct"]),
            "FACE": float(primary["FACE"]["share_pct"]),
            "INTERSECTION": float(primary["INTERSECTION"]["share_pct"]),
            "near_face_combined": 78.49,
        },
        "severe_pct": {
            "INTERSECTION": float(primary["INTERSECTION"]["severe_pct"]),
            "FACE": float(primary["FACE"]["severe_pct"]),
            "ratio_intersection_vs_face": 1.632,
        },
        "fatal_pct": {
            "INTERSECTION": float(primary["INTERSECTION"]["fatal_pct"]),
            "FACE": float(primary["FACE"]["fatal_pct"]),
            "LAST OPEN CROSSCUT": float(primary["LAST OPEN CROSSCUT"]["fatal_pct"]),
        },
        "fatal_classification_counts": {loc: fatal_comp[loc]["counts"] for loc in FATAL_LOCS},
        "fatal_classification_total": {loc: fatal_comp[loc]["total"] for loc in FATAL_LOCS},
        "rate_2000": float(R["annual_series_2000_2024"][0]["rate_per_200k_h"]),
        "rate_2020": 4.484,
        "rate_2024": 4.444,
        "rate_change_2000_2024_pct": -63.8,
        "rate_loglinear_annual_change_pct": -3.96,
        "share_trends": {loc: share_trends[loc] for loc in LOC_ORDER[:6]},
        "counts_2005_2024": {
            "LAST OPEN CROSSCUT": [int(panel[2005]["LAST OPEN CROSSCUT"]["n"]),
                                   int(panel[2024]["LAST OPEN CROSSCUT"]["n"])],
            "FACE": [int(panel[2005]["FACE"]["n"]), int(panel[2024]["FACE"]["n"])],
            "INTERSECTION": [int(panel[2005]["INTERSECTION"]["n"]),
                             int(panel[2024]["INTERSECTION"]["n"])],
        },
    }
    (OUT / "figure_sources.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    verify = {"checks": checks, "n_figures": 3, "assertions_passed": True,
              "captions_verbatim_from_manuscript": True}
    (OUT / "verify_figures.json").write_text(
        json.dumps(verify, ensure_ascii=False, indent=2), encoding="utf-8")
    print("OK: figures written to", OUT)
    for c in checks:
        print(c)
    for f in ("Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv",
              "figure_captions.md", "figure_sources.json"):
        p = OUT / f
        print(f, p.stat().st_size)
