# -*- coding: utf-8 -*-
"""Build Manuscript_zh_v3_中国安全科学学报.md from v2 for round-016 candidate 1.

Addresses Gate B adversarial review v1 (acceptance-ruled P0/P1/P2):
  P0-1 narrow the claim to the location layer; mining method is descriptive only
  P0-2 compress the Chinese abstract to ~400 non-whitespace chars and English to ~300 words
  P1-1 rename "风险比"/RR as 严重占比比 (prevalence ratio)
  P1-2 fix the conclusion 4 monitoring sentence
  P1-3 data and code availability now points to the public GitHub repository
  P1-4 add a Table 2 note on small-count and missing-coding artefacts
  P1-5 add a concrete China field-mapping sentence to section 3.5
  P2-1 state in abstract and conclusion that the mismatch is not exposure-adjusted risk
  P2-2 cite the supplementary data screening flow table (STROBE 13c closed)
  P2-3 clarify S5/S8 motivation in methods (sensitivity scope)
  P2-4 add a small-base caution to section 2.5
v2 is left untouched.
"""
import hashlib
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

D3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-MSHA地下位置方法")
V2 = D3 / "Manuscript_zh_v2_中国安全科学学报.md"
V3 = D3 / "Manuscript_zh_v3_中国安全科学学报.md"
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round016_msha_loc")
REPO_URL = "https://github.com/wangchengxuanjunhui/msha-underground-location-severity"

src = io.open(V2, encoding="utf-8").read()
v2_sha = hashlib.sha256(V2.read_bytes()).hexdigest()
assert v2_sha == "f6ba34f6dc137f1b32f677aca0b0610743a4e14298bff63f2d1d536d3ff2ba85", v2_sha

ZH_ABS = (
    "【目的】分析美国地下矿山井下伤害的位置构成与位置内严重占比和死亡占比。"
    "【方法】基于美国矿山安全与健康管理局事故与工时数据，以2005—2024年55 221例井下伤害为主窗口，"
    "用Wilson区间、卡方与Bonferroni校正、对数线性与Poisson模型分析构成、严重占比及趋势。"
    "【结果】最后开放横川（41.23%）与工作面（37.27%）合计占78.49%，交叉点占11.03%但严重占比2.58%"
    "为工作面1.58%的1.632倍（校正p=1.39e-06），死亡占比1.17%最高。2000—2024年每20万工时伤害率由"
    "12.289降至4.444（−63.8%，−3.96%/年），2005—2024年交叉点份额年升1.053%。"
    "【结论】井下伤害计数集中于近工作面，六类主要位置中交叉点严重占比与死亡占比最高。"
    "位置层无工时分母，结果为描述性负担指标，错位仅为计数构成与严重占比构成的对比，非暴露调整风险差异。"
)

EN_ABS = (
    "**Purpose:** To examine the location composition and within-location severe and fatal injury shares "
    "of underground injuries in United States underground mines from 2005 to 2024, and to compare injury "
    "counts with severe shares across locations; mining method is described only. "
    "**Methods:** Mine Safety and Health Administration (MSHA) accident and work-hour records for 2000–2024 "
    "were analysed, with 2005–2024 (55,221 underground injuries) as the primary window. Wilson 95% confidence "
    "intervals (CIs) described composition and within-location severe and fatal shares. Location differences "
    "were tested with chi-square tests and Cramér's V; face-referenced 2×2 tests used Bonferroni correction; "
    "log-linear and Poisson models with a work-hour offset estimated injury-rate (2000–2024) and location-share "
    "(2005–2024) trends; eight sensitivity analyses were performed. "
    "**Results:** The last open crosscut (22,765; 41.23%) and working face (20,579; 37.27%) accounted for "
    "78.49% of underground injuries, whereas intersections accounted for 11.03% (6,091) but had a severe "
    "share of 2.58%, 1.632 times the face share of 1.58% (Bonferroni-corrected p=1.39e-06), and the highest "
    "fatal share among the six main locations (1.17%). Among 71 fatal intersection injuries, ignition or "
    "explosion of gas or dust (26; 36.62%) and powered haulage (24; 33.80%) led; roof or back falls "
    "(32; 32.99%) and rib or face falls (26; 26.80%) led among 97 fatal face injuries. Injuries per 200 000 "
    "work-hours declined from 12.289 in 2000 to 4.444 in 2024 (−63.8%; annual change −3.96%, 95% CI −4.45% "
    "to −3.47%), and the intersection share rose 1.053% per year during 2005–2024 (p=5.98e-06). "
    "**Conclusion:** Underground injuries were concentrated near the working face, whereas intersections "
    "ranked third in count but had the highest severe and fatal shares among the six main locations. This "
    "comparison of count composition and severe-share composition is not an exposure-adjusted risk difference "
    "and, without location-level work-hour denominators, reflects descriptive burden."
)

repls = [
    ("> 中文投稿稿 v2（《中国安全科学学报》格式源稿）",
     "> 中文投稿稿 v3（《中国安全科学学报》格式源稿）"),
    ("# 美国地下矿山伤害位置与采矿方法的严重度错位",
     "# 美国地下矿山井下伤害的位置构成与位置内严重占比"),
    ("**英文题名：** Severity mismatch across injury locations and mining methods in United States underground mines, 2005—2024",
     "**英文题名：** Location composition and within-location severe injury share in United States underground mines, 2005—2024"),
    ("【目的】分析2005—2024年美国地下矿山井下伤害的位置与采矿方法构成及位置内严重占比和死亡占比。【方法】基于美国矿山安全与健康管理局2000—2024年事故与工时数据，以2005—2024年55 221例井下伤害为主窗口，用Wilson 95%置信区间、卡方与Bonferroni校正、对数线性与Poisson模型分析位置构成、严重占比、伤害率及份额趋势，并做8项敏感性分析。【结果】最后开放横川（41.23%）与工作面（37.27%）合计占78.49%，交叉点仅11.03%但严重占比2.58%为工作面1.58%的1.632倍（校正p=1.39e-06），死亡占比1.17%最高。交叉点死亡以瓦斯煤尘爆炸（36.62%）与动力运输（33.80%）居前，工作面以顶板垮落（32.99%）与片帮（26.80%）居前。2000—2024年每20万工时伤害率由12.289降至4.444（−63.8%，年变化−3.96%），2005—2024年交叉点份额年升1.053%、最后开放横川年降1.525%。【结论】井下伤害计数集中于近工作面，六类主要位置中，交叉点严重占比与死亡占比最高。位置层无工时分母，结果为描述性负担指标。",
     ZH_ABS),
    ("**关键词：** 安全工程，地下矿山，井下伤害，发生位置，采矿方法，严重度错位",
     "**关键词：** 安全工程，地下矿山，井下伤害，发生位置，严重占比，采矿方法"),
    ("**Purpose:** To examine underground injury location and mining method composition and within-location severe and fatal shares in United States underground mines from 2005 to 2024, and to identify mismatches between injury counts and severity. **Methods:** Data came from Mine Safety and Health Administration (MSHA) accident and work-hour records for 2000–2024, with 2005–2024 (55,221 underground injuries) as the primary window. Location composition and within-location severe and fatal shares were calculated with Wilson 95% confidence intervals (CIs). Associations of location with accident classification and mining method were tested with chi-square tests and Cramér's V, and each location was compared with the working face using 2×2 tests with Bonferroni correction. Log-linear and Poisson models with a work-hour offset estimated trends in injuries per 200 000 underground work-hours (2000–2024), Poisson models estimated location-share trends (2005–2024), and eight sensitivity analyses were performed. **Results:** The last open crosscut (22,765; 41.23%) and the working face (20,579; 37.27%) accounted for 78.49% of underground injuries, whereas intersections accounted for 11.03% (6,091) but had a severe injury share of 2.58%, 1.632 times the face share of 1.58% (2×2 chi-square p=2.78e-07, Bonferroni-corrected p=1.39e-06), and the highest fatal share (1.17%). Among 71 fatal intersection injuries, ignition or explosion of gas or dust (26; 36.62%) and powered haulage (24; 33.80%) led, whereas roof or back falls (32; 32.99%) and rib or face falls (26; 26.80%) led among 97 fatal face injuries. Injuries per 200 000 work-hours declined from 12.289 in 2000 to 4.444 in 2024 (−63.8%, annual change −3.96%, 95% CI −4.45% to −3.47%), and the intersection share increased by 1.053% per year (p=5.98e-06) while the last open crosscut share declined by 1.525% per year (p=1.98e-35) from 2005 to 2024. **Conclusion:** Underground injuries were concentrated near the working face, whereas intersections ranked third in count but showed the highest severe and fatal shares among the six main locations. Without a location-specific work-hour denominator, these results are descriptive burden indicators.",
     EN_ABS),
    ("**Keywords:** Safety engineering; Underground mine; Underground injury; Injury location; Mining method; Severity mismatch",
     "**Keywords:** Safety engineering; Underground mine; Underground injury; Injury location; Severe injury share; Mining method"),
    ("本文使用 MSHA 公开数据，以国年与国年-位置为分析单元，按 STROBE 声明报告[17]。研究为公开行政统计数据的描述性生态分析，不估计个体风险，不作因果推断。",
     "本文使用 MSHA 公开数据，以国年与国年-位置为分析单元，按 STROBE 声明报告[17]。研究为公开行政统计数据的描述性生态分析，不估计个体风险，不作因果推断。采矿方法维度仅作描述性展开，不比较方法间严重度差异，也不主张方法层严重度错位。"),
    ("金属非金属 7 917 条（14.34%）。",
     "金属非金属 7 917 条（14.34%）。数据筛选流程见补充材料表 S1。"),
    ("并与 FACE 做 2×2 卡方检验、Fisher 精确检验与风险比，",
     "并与 FACE 做 2×2 卡方检验、Fisher 精确检验与严重占比比（prevalence ratio），"),
    ("报告年变化百分比、95% 置信区间与 p 值。",
     "报告年变化百分比、95% 置信区间与 p 值。敏感性 S5 将工作面与最后开放横川合并为近工作面口径以检验计数集中，S8 采用 01 至 04 宽口径以检验严重定义边界对位置严重占比的影响。采矿方法仅描述各方法的构成、严重占比与死亡构成，不作方法间正式比较。"),
    ("严重占比与死亡占比是位置内伤害严重度的描述性构成，不是位置特异发生率，不能解释为暴露风险或因果效应。",
     "严重占比与死亡占比是位置内伤害严重度的描述性构成，不是位置特异发生率，不能解释为暴露风险或因果效应。本文所指严重度错位为计数构成与位置内严重占比构成的对比，不是暴露调整后的风险差异。"),
    ("最后开放横川低于工作面（RR=0.843，未校正 p=0.0308），但 Bonferroni 校正后不显著（p=0.1538）。其余三类位置的 RR 为 1.018 至 1.140，未校正 p 均大于 0.3。",
     "最后开放横川低于工作面（严重占比比 0.843，未校正 p=0.0308），但 Bonferroni 校正后不显著（p=0.1538）。其余三类位置的严重占比比为 1.018 至 1.140，未校正 p 均大于 0.3。"),
    ("交叉点为物料搬运 2 003 例、动力运输 946 例、人员滑倒 930 例、手动工具 689 例与顶板垮落 482 例。",
     "交叉点为物料搬运 2 003 例、动力运输 946 例、人员滑倒 930 例、手动工具 689 例与顶板垮落 482 例。各方法严重占比与死亡占比仅作描述，未做方法间正式检验。"),
    ("2005→2024 变化为该年例数变化百分比。",
     "2005→2024 变化为该年例数变化百分比。方法列变化受小计数与缺失编码影响，NO VALUE FOUND、Caving、Hand 与 Shortwall 等类别的百分比变化仅作描述，不可与主分析长期趋势同尺度解读。"),
    ("地下车间与办公室年变化 0.292%（p=0.592）。",
     "地下车间与办公室年变化 0.292%（p=0.592）。竖井与斜井的基数较小，其份额年变化百分比应结合例数谨慎解读。"),
    ("| 位置 | 严重/例 | 严重占比/% | 风险比（对工作面） | 2×2 卡方 p | Bonferroni p |",
     "| 位置 | 严重/例 | 严重占比/% | 严重占比比（对工作面） | 2×2 卡方 p | Bonferroni p |"),
    ("注：Panel A 为各位置与工作面（FACE）严重占比的 2×2 卡方检验与风险比，",
     "注：Panel A 为各位置与工作面（FACE）严重占比的 2×2 卡方检验与严重占比比，"),
    ("中国矿山安全研究已有按事故类型、行业与严重程度分解的方法基础[14-16]，若要开展类似的位置剖面分析，前提是先完成统计分类映射与字段一致性核查。",
     "中国矿山安全研究已有按事故类型、行业与严重程度分解的方法基础[14-16]。若要开展类似的位置剖面分析，需先把 MSHA 的位置与采矿方法字段映射到中国矿山事故统计的作业地点与作业方式口径（如工作面、掘进工作面、交叉点、运输巷与井筒等），先在同类矿井做字段一致性核查与编码试填，确认分类边界、统计单元与严重程度口径可对应后再作描述性比较。本文不作数值外推与发生率比较。"),
    ("1) 2005—2024 年美国地下矿山井下伤害 55 221 例，最后开放横川 22 765 例（41.23%）与工作面 20 579 例（37.27%）合计 43 344 例（78.49%），井下伤害计数集中于近工作面区域。2) 交叉点 6 091 例（11.03%）严重占比 2.58% 为工作面 1.58% 的 1.632 倍（Bonferroni 校正 p=1.39e-06），死亡占比 1.17% 为八类最高，位置计数与严重度错位。3) 位置与事故类别及采矿方法显著关联（V 为 0.1407 与 0.1373），交叉点死亡以瓦斯煤尘爆炸 26 例（36.62%）与动力运输 24 例（33.80%）为主，工作面死亡以顶板垮落 32 例（32.99%）与片帮 26 例（26.80%）为主，顶板片帮伤害 7 247 例中 63.01% 在工作面。4) 2000—2024 年每 20 万工时井下伤害率由 12.289 降至 4.444（−63.8%，年变化 −3.96%），2005—2024 年交叉点份额年升 1.053% 而最后开放横川年降 1.525%。位置层无工时分母，结果为描述性负担指标，提示交叉点支护与工作面顶板管理值得持续监测。",
     "1) 2005—2024 年美国地下矿山井下伤害 55 221 例，最后开放横川 22 765 例（41.23%）与工作面 20 579 例（37.27%）合计 43 344 例（78.49%），井下伤害计数集中于近工作面区域。2) 交叉点 6 091 例（11.03%）严重占比 2.58% 为工作面 1.58% 的 1.632 倍（Bonferroni 校正 p=1.39e-06），死亡占比 1.17% 为六类主要位置最高，位置计数构成与严重占比构成不一致，该对比不是暴露调整后的风险差异。3) 位置与事故类别及采矿方法显著关联（V 为 0.1407 与 0.1373），交叉点死亡以瓦斯煤尘爆炸 26 例（36.62%）与动力运输 24 例（33.80%）为主，工作面死亡以顶板垮落 32 例（32.99%）与片帮 26 例（26.80%）为主，顶板片帮伤害 7 247 例中 63.01% 在工作面，采矿方法仅作描述性展开。4) 2000—2024 年每 20 万工时井下伤害率由 12.289 降至 4.444（−63.8%，年变化 −3.96%），2005—2024 年交叉点份额年升 1.053% 而最后开放横川年降 1.525%。位置层无工时分母，结果为描述性负担指标，提示交叉点高能运输与通风瓦斯管理、工作面顶板管理值得持续监测。"),
    ("**数据与代码可用性：** 原始数据可从 MSHA 公开数据平台（Accidents 与 MinesProdYearly）获取，本文使用的派生数据表、分析脚本与结果文件随投稿补充材料提供。",
     "**数据与代码可用性：** 原始数据可从 MSHA 公开数据平台（Accidents 与 MinesProdYearly）获取，本文使用的派生数据表、分析脚本、分析计划、结果文件与图件已公开于 GitHub 仓库 https://github.com/wangchengxuanjunhui/msha-underground-location-severity 。".replace(" 。", "。")),
]

out = src
for old, new in repls:
    n = out.count(old)
    assert n == 1, (n, old[:80])
    out = out.replace(old, new)

v2_lines = src.splitlines()
v3_lines = out.splitlines()
assert len(v2_lines) == len(v3_lines) == 297, (len(v2_lines), len(v3_lines))
changed_lines = [i + 1 for i, (a, b) in enumerate(zip(v2_lines, v3_lines)) if a != b]

tok_re = re.compile(r"\d+(?:\.\d+)?")
v2_toks = Counter(tok_re.findall(src.replace(" ", "")))
v3_toks = Counter(tok_re.findall(out.replace(" ", "")))
removed = dict(v2_toks - v3_toks)
added = dict(v3_toks - v2_toks)

io.open(V3, "w", encoding="utf-8", newline="\n").write(out)
v3_bytes = V3.read_bytes()
v3_sha = hashlib.sha256(v3_bytes).hexdigest()

zh_start = out.index("## 摘要")
zh_end = out.index("**关键词：**")
zh_abs = out[zh_start + len("## 摘要"):zh_end].strip()
en_start = out.index("## Abstract")
en_end = out.index("**Keywords:**")
en_abs = out[en_start + len("## Abstract"):en_end].strip()
en_plain = re.sub(r"\*\*[^*]+\*\*", " ", en_abs)
en_words = len(re.findall(r"[A-Za-z][A-Za-z'\-]*|\d[\d,\.\-]*", en_plain))

summary = {
    "v2_sha256": v2_sha,
    "v3_path": str(V3),
    "v3_bytes": len(v3_bytes),
    "v3_sha256": v3_sha,
    "v3_lines": len(v3_lines),
    "changed_lines": changed_lines,
    "numeric_tokens_removed": removed,
    "numeric_tokens_added": added,
    "abstract_zh_chars_nonws": len(re.sub(r"\s", "", zh_abs)),
    "abstract_zh_chinese_chars": len(re.findall(r"[\u4e00-\u9fff]", zh_abs)),
    "abstract_en_words": en_words,
    "repo_url": REPO_URL,
}
(SRC / "build_manuscript_zh_v3_check.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1))
