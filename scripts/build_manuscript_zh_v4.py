# -*- coding: utf-8 -*-
"""Build Manuscript_zh_v4_中国安全科学学报.md from v3 for round-016 candidate 1.

Addresses Gate B adversarial review v3 (acceptance-ruled P1 items and P2 options):
  D-P1-1 coal-driven qualification in Chinese abstract, English abstract and conclusion 2)
  K-P1-2 one procedural-positioning sentence on China field mapping in the last intro paragraph
  K-P1-3 Fisher Bonferroni-corrected p column in Table 3 Panel A (all five comparisons)
  D-P2-1 Katz 95% CI of the severe-share ratio in Table 3 Panel A, section 2.2 and conclusion 2)
  D-P2-2 MSHA cache download date and repo data SHA-256 manifest reference in data availability
  D-P2-3 Cramér V effect-size caution in section 2.2 and Table 3 note
  D-P2-4 "国年" -> "年度" and "国年-位置" -> "年度-位置"
  K-P2-1 STROBE 31 applicable items all reported, stated in section 1.1
  Q-P2-2 MSHA location codes aligned between table headers and figure captions
v3 is left untouched.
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
V3 = D3 / "Manuscript_zh_v3_中国安全科学学报.md"
V4 = D3 / "Manuscript_zh_v4_中国安全科学学报.md"
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round016_msha_loc")
REPO_URL = "https://github.com/wangchengxuanjunhui/msha-underground-location-severity"

src = io.open(V3, encoding="utf-8").read()
v3_sha = hashlib.sha256(V3.read_bytes()).hexdigest()
assert v3_sha == "579598cd5650da0f1b7fccbe89cca8df434345369c1e88bed23b1e9bdf300058", v3_sha

ZH_ABS = (
    "【目的】分析美国地下矿山伤害的位置构成与位置内严重及死亡占比。"
    "【方法】基于美国矿山安全与健康管理局事故与工时数据，主窗口2005—2024年55 221例井下伤害，"
    "用Wilson区间、卡方与Bonferroni校正、对数线性与Poisson模型分析。"
    "【结果】最后开放横川41.23%与工作面37.27%合计78.49%，交叉点占11.03%但严重占比2.58%为工作面1.58%的1.632倍"
    "（校正p=1.39e-06），死亡占比1.17%最高。2000—2024年每20万工时伤害率由12.289降至4.444（−63.8%），"
    "2005—2024年交叉点份额年升1.053%。"
    "【结论】井下伤害计数集中于近工作面，六类主要位置中交叉点严重与死亡占比最高，"
    "该错位主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零差异（1.94%对1.92%）。"
    "位置层无工时分母，错位为计数构成与严重占比构成对比，非暴露调整风险差异。"
)

EN_ABS = (
    "**Purpose:** To examine location composition and within-location severe and fatal injury shares of "
    "underground injuries in United States underground mines, 2005–2024, and to compare injury counts with "
    "severe shares; mining method is described only. "
    "**Methods:** Mine Safety and Health Administration (MSHA) accident and work-hour records for 2000–2024 "
    "were analysed, with 2005–2024 (55,221 underground injuries) as the primary window. Wilson 95% confidence "
    "intervals (CIs) described composition and severe and fatal shares. Location differences used chi-square "
    "tests and Cramér's V; face-referenced 2×2 tests used Bonferroni correction; log-linear and Poisson models "
    "with a work-hour offset estimated injury-rate (2000–2024) and location-share (2005–2024) trends; eight "
    "sensitivity analyses were performed. "
    "**Results:** The last open crosscut (22,765; 41.23%) and working face (20,579; 37.27%) accounted for "
    "78.49% of underground injuries, whereas intersections accounted for 11.03% (6,091) but had a severe "
    "share of 2.58%, 1.632 times the face share of 1.58% (Bonferroni-corrected p=1.39e-06), and the highest "
    "fatal share among the six main locations (1.17%). Among 71 fatal intersection injuries, ignition or "
    "explosion of gas or dust (26; 36.62%) and powered haulage (24; 33.80%) led; roof or back falls "
    "(32; 32.99%) and rib or face falls (26; 26.80%) led among 97 fatal face injuries. Injuries per 200 000 "
    "work-hours fell from 12.289 (2000) to 4.444 (2024) (−63.8%; annual change −3.96%, 95% CI −4.45% to "
    "−3.47%), and the intersection share rose 1.053%/year in 2005–2024 (p=5.98e-06). "
    "**Conclusion:** Underground injuries were concentrated near the working face, whereas intersections "
    "ranked third in count but had the highest severe and fatal shares among the six main locations; this "
    "excess was mainly coal-driven (2.65% vs 1.53% at the face) and near zero in metal/non-metal mines "
    "(1.94% vs 1.92%; interaction p=0.1590). The comparison is not an exposure-adjusted risk difference and, "
    "without location-level work-hour denominators, reflects descriptive burden."
)

old_zh = [l for l in src.splitlines() if l.startswith("【目的】")]
assert len(old_zh) == 1
old_en = [l for l in src.splitlines() if l.startswith("**Purpose:**")]
assert len(old_en) == 1

repls = [
    ("> 中文投稿稿 v3（《中国安全科学学报》格式源稿）",
     "> 中文投稿稿 v4（《中国安全科学学报》格式源稿）"),
    (old_zh[0], ZH_ABS),
    (old_en[0], EN_ABS),
    ("并可与 MinesProdYearly 的井下工时字段按国年连接。",
     "并可与 MinesProdYearly 的井下工时字段按年度连接。"),
    ("本文使用 MSHA 公开数据，以国年与国年-位置为分析单元，按 STROBE 声明报告[17]。研究为公开行政统计数据的描述性生态分析，不估计个体风险，不作因果推断。采矿方法维度仅作描述性展开，不比较方法间严重度差异，也不主张方法层严重度错位。",
     "本文使用 MSHA 公开数据，以年度与年度-位置为分析单元，按 STROBE 声明报告[17]。研究为公开行政统计数据的描述性生态分析，不估计个体风险，不作因果推断。MSHA 的位置与采矿方法字段口径也可为国内矿山事故统计按作业地点与作业方式分解提供程序性参照，具体映射边界见 3.5 节。采矿方法维度仅作描述性展开，不比较方法间严重度差异，也不主张方法层严重度错位。"),
    ("数据筛选流程见补充材料表 S1。",
     "数据筛选流程见补充材料表 S1。按 STROBE 声明的适用条目 31 项已全部报告，核对清单随补充材料提交。"),
    ("煤矿占比为该位置煤矿井下伤害占该位置全部井下伤害的百分比。",
     "煤矿占比为该位置煤矿井下伤害占该位置全部井下伤害的百分比。英文表头与图注中的 LAST OPEN CROSSCUT、FACE、INTERSECTION 分别对应最后开放横川（last open crosscut）、工作面（working face）与交叉点（intersection）。"),
    ("位置间严重占比整体差异有统计学意义（8×2 卡方 109.613，df=7，p=1.10e-20，Cramér V=0.0446），剔除 OTHER 与 NOT MARKED 后仍有差异（6×2 卡方 48.228，df=5，p=3.19e-09，V=0.0296）。与工作面比较，交叉点严重占比为工作面的 1.632 倍（2×2 卡方 p=2.78e-07，5 次 Bonferroni 校正 p=1.39e-06，Fisher 校正 p=3.75e-06）。最后开放横川低于工作面（严重占比比 0.843，未校正 p=0.0308），但 Bonferroni 校正后不显著（p=0.1538）。其余三类位置的严重占比比为 1.018 至 1.140，未校正 p 均大于 0.3。表 3 Panel A 列出主比较结果。",
     "位置间严重占比整体差异有统计学意义（8×2 卡方 109.613，df=7，p=1.10e-20，Cramér V=0.0446），剔除 OTHER 与 NOT MARKED 后仍有差异（6×2 卡方 48.228，df=5，p=3.19e-09，V=0.0296）。两个 Cramér V 均较小，大样本下统计显著不等于关联强度大，p 值不宜过度解读。与工作面比较，交叉点严重占比为工作面的 1.632 倍（95% CI 1.352 至 1.970，2×2 卡方 p=2.78e-07，5 次 Bonferroni 校正 p=1.39e-06，Fisher 校正 p=3.75e-06）。最后开放横川低于工作面（严重占比比 0.843，95% CI 0.721 至 0.984，未校正 p=0.0308），但 Bonferroni 校正后不显著（p=0.1538）。其余三类位置的严重占比比为 1.018 至 1.140，未校正 p 均大于 0.3。表 3 Panel A 列出主比较结果、Fisher 校正 p 与严重占比比的 Katz 95% 置信区间。"),
    ("| 位置 | 严重/例 | 严重占比/% | 严重占比比（对工作面） | 2×2 卡方 p | Bonferroni p |\n|---|---:|---:|---:|---:|---:|",
     "| 位置 | 严重/例 | 严重占比/% | 严重占比比（95% CI，对工作面） | 2×2 卡方 p | Fisher 校正 p | Bonferroni p |\n|---|---:|---:|---:|---:|---:|---:|"),
    ("| INTERSECTION | 157 | 2.58 | 1.632 | 2.78e-07 | 1.39e-06 |",
     "| INTERSECTION | 157 | 2.58 | 1.632（1.352—1.970） | 2.78e-07 | 3.75e-06 | 1.39e-06 |"),
    ("| LAST OPEN CROSSCUT | 303 | 1.33 | 0.843 | 0.0308 | 0.1538 |",
     "| LAST OPEN CROSSCUT | 303 | 1.33 | 0.843（0.721—0.984） | 0.0308 | 0.1643 | 0.1538 |"),
    ("| VERTICAL SHAFT | 49 | 1.80 | 1.140 | 0.389 | 1.000 |",
     "| VERTICAL SHAFT | 49 | 1.80 | 1.140（0.846—1.535） | 0.389 | 1.000 | 1.000 |"),
    ("| SLOPE/INCLINED SHAFT | 32 | 1.70 | 1.078 | 0.681 | 1.000 |",
     "| SLOPE/INCLINED SHAFT | 32 | 1.70 | 1.078（0.752—1.546） | 0.681 | 1.000 | 1.000 |"),
    ("| UNDERGROUND SHOP/OFFICE | 18 | 1.61 | 1.018 | 0.942 | 1.000 |",
     "| UNDERGROUND SHOP/OFFICE | 18 | 1.61 | 1.018（0.636—1.629） | 0.942 | 1.000 | 1.000 |"),
    ("注：Panel A 为各位置与工作面（FACE）严重占比的 2×2 卡方检验与严重占比比，Bonferroni 校正限定在 5 次主比较，含 OTHER 与 NOT MARKED 的 7 次比较为敏感性。",
     "注：Panel A 为各位置与工作面（FACE）严重占比的 2×2 卡方检验与严重占比比，Bonferroni 校正限定在 5 次主比较，含 OTHER 与 NOT MARKED 的 7 次比较为敏感性。严重占比比的 95% CI 按 Katz 对数区间计算，Fisher 校正 p 为 5 次 Bonferroni 校正的 Fisher 精确检验 p，Bonferroni p 为 5 次 Bonferroni 校正的 2×2 卡方 p。Cramér V 较小，提示大样本下 p 值不宜过度解读。"),
    ("2) 交叉点 6 091 例（11.03%）严重占比 2.58% 为工作面 1.58% 的 1.632 倍（Bonferroni 校正 p=1.39e-06），死亡占比 1.17% 为六类主要位置最高，位置计数构成与严重占比构成不一致，该对比不是暴露调整后的风险差异。",
     "2) 交叉点 6 091 例（11.03%）严重占比 2.58% 为工作面 1.58% 的 1.632 倍（95% CI 1.352 至 1.970，Bonferroni 校正 p=1.39e-06），死亡占比 1.17% 为六类主要位置最高，位置计数构成与严重占比构成不一致，该对比不是暴露调整后的风险差异。该错位主要由煤矿驱动（煤矿交叉点 2.65% 对工作面 1.53%，金属非金属 1.94% 对 1.92%，交互 p=0.1590），在金属非金属中接近零差异。"),
    ("**数据与代码可用性：** 原始数据可从 MSHA 公开数据平台（Accidents 与 MinesProdYearly）获取，本文使用的派生数据表、分析脚本、分析计划、结果文件与图件已公开于 GitHub 仓库 https://github.com/wangchengxuanjunhui/msha-underground-location-severity。",
     "**数据与代码可用性：** 原始数据可从 MSHA 公开数据平台（Accidents 与 MinesProdYearly）获取，本地只读缓存下载日期为 2026-12-26，MSHA 可能对历史记录回溯修订。本文使用的派生数据表、分析脚本、分析计划、结果文件与图件已公开于 GitHub 仓库 https://github.com/wangchengxuanjunhui/msha-underground-location-severity，仓库 docs/data_manifest.md 给出数据与结果文件的 SHA-256 清单。"),
    ("and Panel b shows the annual counts of the working face, the last open crosscut and intersections.",
     "and Panel b shows the annual counts of the working face (FACE), the last open crosscut (LAST OPEN CROSSCUT) and intersections (INTERSECTION)."),
    ("Panel b shows the classification composition of fatal injuries at the working face, the last open crosscut and intersections.",
     "Panel b shows the classification composition of fatal injuries at the working face (FACE), the last open crosscut (LAST OPEN CROSSCUT) and intersections (INTERSECTION)."),
]

out = src
for old, new in repls:
    n = out.count(old)
    assert n == 1, (n, old[:100])
    out = out.replace(old, new)

v3_lines = src.splitlines()
v4_lines = out.splitlines()
assert len(v3_lines) == len(v4_lines) == 297, (len(v3_lines), len(v4_lines))
changed_lines = [i + 1 for i, (a, b) in enumerate(zip(v3_lines, v4_lines)) if a != b]

tok_re = re.compile(r"\d+(?:\.\d+)?")
v3_toks = Counter(tok_re.findall(src.replace(" ", "")))
v4_toks = Counter(tok_re.findall(out.replace(" ", "")))
removed = dict(v3_toks - v4_toks)
added = dict(v4_toks - v3_toks)

io.open(V4, "w", encoding="utf-8", newline="\n").write(out)
v4_bytes = V4.read_bytes()
v4_sha = hashlib.sha256(v4_bytes).hexdigest()

zh_start = out.index("## 摘要")
zh_end = out.index("**关键词：**")
zh_abs = out[zh_start + len("## 摘要"):zh_end].strip()
en_start = out.index("## Abstract")
en_end = out.index("**Keywords:**")
en_abs = out[en_start + len("## Abstract"):en_end].strip()
en_plain = re.sub(r"\*\*[^*]+\*\*", " ", en_abs)
en_words = len(re.findall(r"[A-Za-z][A-Za-z'\-]*|\d[\d,\.\-]*", en_plain))

summary = {
    "v3_sha256": v3_sha,
    "v4_path": str(V4),
    "v4_bytes": len(v4_bytes),
    "v4_sha256": v4_sha,
    "v4_lines": len(v4_lines),
    "changed_lines": changed_lines,
    "numeric_tokens_removed": removed,
    "numeric_tokens_added": added,
    "abstract_zh_chars_nonws": len(re.sub(r"\s", "", zh_abs)),
    "abstract_zh_chinese_chars": len(re.findall(r"[\u4e00-\u9fff]", zh_abs)),
    "abstract_en_words": en_words,
    "repo_url": REPO_URL,
}
(SRC / "build_manuscript_zh_v4_check.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1))
