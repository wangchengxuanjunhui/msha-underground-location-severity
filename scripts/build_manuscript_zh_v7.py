# -*- coding: utf-8 -*-
"""build_manuscript_zh_v7.py — 从 v6 生成《矿业安全与环保》中文投稿稿 v7。

落实门 B v6 初评裁决（对抗自审_zh_v6.md）：
  P1 三项（采信转 v7）：
    D-P1-1 中文摘要「该差异在数值上主要见于煤矿」
    K-P1-1 2.1 节死亡占比表述统一为六类主要位置中最高（并同口径改 3.1 节）
    K-P1-2 表 2 注补 Panel B 仅含六类主要位置及 OTHER / NOT MARKED 差额 53 与 12
  P2 三项（可选，采信）：
    D-P2-1 2.3 节补方法构成分母口径与 Caving 小计数提示
    D-P2-2 表 1 注补八类位置代码中英文映射
    K-P2-2 英文摘要年变化加 relative 表述
  为守住该刊全文 8,000 字上限，在不删任何数字、结论与限定语的前提下压缩冗余措辞。
只读 v6，写 v7；v6 不改。
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-MSHA地下位置方法")
V6 = S3 / "Manuscript_zh_v6_矿业安全与环保.md"
V7 = S3 / "Manuscript_zh_v7_矿业安全与环保.md"
OUT = Path(__file__).resolve().parent
V6_SHA = "dcecdb3d6f2125b136b5e505bd9577a04680648a4809707078f8be5b1c4329f4"

REPS = [
    # ===== P1 =====
    ("该差异主要见于煤矿，交叉点2.65%对工作面1.53%",
     "该差异在数值上主要见于煤矿，交叉点2.65%对工作面1.53%"),
    ("交叉点死亡占比1.17%（71例）在八类位置中最高",
     "交叉点死亡占比1.17%（71例）在六类主要位置中最高"),
    ("注：Panel A的严重占比比95% CI按Katz对数区间计算，未作多重比较校正。",
     "注：Panel A的严重占比比95% CI按Katz对数区间计算，未作多重比较校正。Panel B仅含六类主要位置，不含OTHER与NOT MARKED（煤矿53例，金属非金属12例）。"),
    # ===== P2 =====
    ("其余类别例数均低于4 000例，Caving严重占比最高（240例，3.75%，死亡7例）。方法仅作描述，不作方法间正式比较。",
     "其余类别均低于4 000例，Caving严重占比最高（240例，3.75%，死亡7例）。方法构成以全部55 221例为分母，含缺失3 332例（6.03%）。Caving仅240例，属小计数，方法只作描述，不作方法间正式比较。"),
    ("煤矿占比为该位置煤矿井下伤害占该位置全部井下伤害的百分比。",
     "煤矿占比为该位置煤矿井下伤害占该位置全部井下伤害的百分比。位置代码对应：LAST OPEN CROSSCUT最后开放横川，FACE工作面，INTERSECTION交叉点，VERTICAL SHAFT竖井，SLOPE/INCLINED SHAFT斜井，UNDERGROUND SHOP/OFFICE地下车间与办公室，OTHER其他，NOT MARKED未标记。"),
    ("**Objective:** To examine location composition and within-location severe and fatal injury shares of underground injuries in United States underground mines from 2005 to 2024.",
     "**Objective:** To examine location composition and within-location severe and fatal injury shares in United States underground mines, 2005–2024."),
    ("**Methods:** Mine Safety and Health Administration accident and work-hour records for 2000–2024 were analysed",
     "**Methods:** Mine Safety and Health Administration accident and work-hour records (2000–2024) were analysed"),
    ("**Results:** The last open crosscut (41.23%) and working face (37.27%) accounted for 78.49% of underground injuries.",
     "**Results:** The last open crosscut (41.23%) and working face (37.27%) accounted for 78.49% of injuries."),
    ("Log-linear and Poisson models with a work-hour offset estimated injury-rate trends for 2000–2024, and Poisson share models estimated location-share trends for 2005–2024. Eight sensitivity analyses were performed.",
     "Log-linear and Poisson models with a work-hour offset estimated injury-rate trends (2000–2024), and Poisson share models location-share trends (2005–2024). Eight sensitivity analyses were performed."),
    ("while the intersection share rose 1.053% per year and the last open crosscut share fell 1.525% per year during 2005–2024.",
     "while the intersection share rose at a relative annual rate of 1.053% and the last open crosscut share fell at 1.525% during 2005–2024."),
    ("**Conclusions:** Underground injuries were concentrated near the working face, whereas intersections ranked third in count but had the highest severe and fatal shares among the six main locations. The location-level comparison is a descriptive burden comparison, not an exposure-adjusted risk difference.",
     "**Conclusions:** Injuries were concentrated near the working face, whereas intersections ranked third in count but had the highest severe and fatal shares among the six main locations. The location-level comparison is descriptive, not an exposure-adjusted risk difference."),
    # ===== 3.1 同口径（K-P1-1 延伸） =====
    ("死亡占比1.17%为八类最高", "死亡占比1.17%为六类主要位置最高"),
    # ===== 压缩冗余措辞（不改数字、不改结论与限定） =====
    ("井下作业空间狭小，顶板与两帮失稳、动力运输与瓦斯煤尘爆炸等能量源并存，伤害发生位置不同，对应能量类型与防护条件也不同。位置、采矿方法与事故类别的联合剖面是识别工程防控重点的基础测量，但在已发表的MSHA研究中很少被系统展开。",
     "井下空间狭小，顶板两帮失稳、动力运输与瓦斯煤尘爆炸等能量源并存，不同位置的伤害对应能量类型与防护条件不同。位置、采矿方法与事故类别的联合剖面是防控重点排序的基础，但在已发表的MSHA研究中很少展开。"),
    ("，其Accidents文件在2000—2024年共有265 442条事故记录[1]",
     "，Accidents文件在2000—2024年共265 442条事故记录[1]"),
    ("Amoako等[5]用logistic回归识别事故与伤害风险因素但未按位置分层",
     "Amoako等[5]用logistic回归识别风险因素但未按位置分层"),
    ("Sinha与Chugh[18]验证临界应变技术评价煤矿交叉点稳定性的能力",
     "Sinha与Chugh[18]验证临界应变技术评价交叉点稳定性的能力"),
    ("第二，MSHA位置字段在2000—2004年存在明显编码变化，LAST OPEN CROSSCUT在2000—2002年合计仅3条，2003年增至317条，2004年增至1 571条，同期OTHER与NOT MARKED大幅下降，既有研究未对这一断点作核查并据此限定分析窗口。",
     "第二，MSHA位置字段在2000—2004年存在编码变化，LAST OPEN CROSSCUT在2000—2002年合计仅3条，2003年增至317条，2004年增至1 571条，同期OTHER与NOT MARKED大幅下降，既有研究未核查该断点并据此限定窗口。"),
    ("也没有直接比较交叉点与工作面的严重度差异", "也未直接比较交叉点与工作面的严重度差异"),
    ("位置构成以主窗口全部井下伤害为分母，位置内严重占比以该位置伤害数为分母、01与02为分子，位置内死亡占比以01为分子，均报告Wilson 95%置信区间。",
     "位置构成以主窗口全部井下伤害为分母，位置内严重占比与死亡占比均以该位置伤害数为分母，分子分别为01与02和01，均报告Wilson 95%置信区间。"),
    ("2000—2024年井下伤害由5 426例降至1 630例（−70.0%），井下工时由88 305 822小时降至73 363 095小时（−16.9%）",
     "2000—2024年井下伤害由5 426例降至1 630例（−70.0%），工时由88 305 822小时降至73 363 095小时（−16.9%）"),
    ("本文基于2005—2024年55 221例井下伤害发现四点。", "本文基于55 221例井下伤害发现四点。"),
    ("死亡占比1.17%为六类主要位置最高，计数构成与严重占比构成错位。",
     "死亡占比1.17%为六类主要位置最高，计数与严重度构成错位。"),
    ("Burgess-Limerick[10]、Nowrouzi-Kia等[12]、Heberger与Wurzelbacher[13]、Tarshizi等[14]及Bennett与Passmore[11]报告装备、失时伤害与死亡类别负担，缺少位置字段的长期构成与位置内严重占比。",
     "Burgess-Limerick[10]、Nowrouzi-Kia等[12]、Heberger与Wurzelbacher[13]、Tarshizi等[14]及Bennett与Passmore[11]报告装备、失时伤害与死亡类别负担，缺少位置字段的长期构成与严重占比。"),
    ("其一，位置暴露时间未知。若交叉点暴露少而单次事件后果重，位置构成应与暴露份额成比例，本数据无位置工时分母，无法直接检验。",
     "其一，位置暴露时间未知。若交叉点暴露少而单次事件后果重，位置构成应与暴露份额成比例，但本数据无位置工时分母，无法检验。"),
    ("且无班次、工种与任务分层，不能把方法差异定为机制。", "且无班次、工种与任务分层，不能定为机制。"),
    ("交叉点死亡中瓦斯煤尘爆炸26例属小计数，且位置字段只记录伤害发生所在一侧。",
     "交叉点死亡中瓦斯煤尘爆炸26例属小计数，位置字段只记录伤害发生所在一侧。"),
    ("只用计数排序会把交叉点排在第三而漏掉其严重与死亡占比最高的特征。",
     "只用计数排序会把交叉点排在第三而漏掉其严重与死亡占比最高。"),
    ("这些只是监测提示，不构成干预效果评价或因果结论。", "这些仅为监测提示，不构成干预效果或因果结论。"),
    ("可迁移的是按位置与采矿方法记录事故地点与方法、区分近工作面与交叉点并同时报告构成与严重占比。",
     "可迁移的是按位置与采矿方法记录事故地点、区分近工作面与交叉点并同时报告构成与严重占比。"),
    ("类似分析需先把MSHA字段映射到中国矿山事故统计口径，先做字段一致性核查与编码试填，再作描述性比较。",
     "类似分析需先把MSHA字段映射到中国矿山事故统计口径，经字段一致性核查与编码试填后再作描述性比较。"),
    ("**Figure 1** 2005—2024年美国地下矿山井下伤害位置构成与年度例数。Panel a shows the annual composition of underground injuries by the eight MSHA location categories from 2005 to 2024, and Panel b shows the annual counts of the working face (FACE), the last open crosscut (LAST OPEN CROSSCUT) and intersections (INTERSECTION).",
     "**Figure 1** 2005—2024年美国地下矿山井下伤害位置构成与年度例数。Panel a shows annual composition by MSHA location category, 2005–2024. Panel b shows annual counts of the working face (FACE), last open crosscut (LAST OPEN CROSSCUT) and intersections (INTERSECTION)."),
    ("**Figure 2** 三类主要位置的严重占比与死亡事故类别构成。Panel a shows within-location severe injury shares with Wilson 95% confidence intervals for the eight locations, and Panel b shows the classification composition of fatal injuries at the working face (FACE), the last open crosscut (LAST OPEN CROSSCUT) and intersections (INTERSECTION).",
     "**Figure 2** 三类主要位置的严重占比与死亡事故类别构成。Panel a shows within-location severe injury shares with Wilson 95% confidence intervals for the eight locations. Panel b shows fatal injury classification at the working face (FACE), last open crosscut (LAST OPEN CROSSCUT) and intersections (INTERSECTION)."),
    ("**Figure 3** 2000—2024年每20万工时井下伤害率与2005—2024年位置份额年变化。Panel a shows injuries per 200 000 underground work-hours from 2000 to 2024 with the 2020 value marked, and Panel b shows Poisson annual change in location share from 2005 to 2024 with 95% confidence intervals.",
     "**Figure 3** 2000—2024年每20万工时井下伤害率与2005—2024年位置份额年变化。Panel a shows injuries per 200 000 underground work-hours, 2000–2024, with the 2020 value marked. Panel b shows Poisson annual change in location share, 2005–2024, with 95% confidence intervals."),
]


def stats(s):
    han = len(re.findall(r"[\u4e00-\u9fff]", s))
    wl = han + len(re.findall(r"[A-Za-z0-9]+(?:[\.\-][A-Za-z0-9]+)*", s))
    nonws = len(re.sub(r"\s+", "", s))
    return {"han": han, "word_like": wl, "nonws": nonws, "chars": len(s), "lines": len(s.splitlines())}


def nums(s):
    return set(re.findall(r"\d+(?:[.,]\d+)*(?:e[+-]?\d+)?", re.sub(r"\s+", "", s)))


def main():
    v6_bytes = V6.read_bytes()
    v6_sha = hashlib.sha256(v6_bytes).hexdigest()
    assert v6_sha == V6_SHA, f"v6 hash changed: {v6_sha}"
    assert v6_bytes.count(b"\r\n") == 266  # CRLF preserved
    v6 = V6.read_text(encoding="utf-8")
    s = v6
    for i, (a, b) in enumerate(REPS):
        n = s.count(a)
        assert n == 1, f"REPS[{i}] count={n}: {a[:60]}"
        s = s.replace(a, b)
    assert "；" not in s and "——" not in s and "“" not in s and "”" not in s and "……" not in s
    out_bytes = s.replace("\n", "\r\n").encode("utf-8")
    V7.write_bytes(out_bytes)
    v7_sha = hashlib.sha256(out_bytes).hexdigest()
    st6, st7 = stats(v6), stats(s)
    n6 = nums(v6.split("## 0 引言", 1)[1].split("## 参考文献", 1)[0])
    n7 = nums(s.split("## 0 引言", 1)[1].split("## 参考文献", 1)[0])
    info = {
        "v6": {"sha256": v6_sha, "bytes": len(v6_bytes), **st6},
        "v7": {"sha256": v7_sha, "bytes": len(out_bytes), **st7},
        "word_like_delta": st7["word_like"] - st6["word_like"],
        "new_tokens_v6_to_v7": sorted(n7 - n6),
        "removed_tokens_v6_to_v7": sorted(n6 - n7),
        "n_tokens_v6": len(n6), "n_tokens_v7": len(n7),
    }
    (OUT / "build_manuscript_zh_v7_stats.json").write_text(
        json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
