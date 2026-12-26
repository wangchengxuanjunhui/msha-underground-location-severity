# -*- coding: utf-8 -*-
"""Build Manuscript_zh_v5_中国安全科学学报.md from v4 for round-016 candidate 1.

Addresses Gate B adversarial review v4 (acceptance-ruled P1 items and P2 options):
  D-P1-1 & D-P1-2: soften coal-driven wording to descriptive "numerically concentrated in coal
      mines" in Chinese abstract conclusion, English abstract conclusion, conclusion item 2 and
      section 2.6; add interaction p=0.1590 to the Chinese abstract conclusion.
  D-P1-3 & K-P1-4: state in section 2.2 and Table 3 note that the Katz 95% CIs are not
      multiple-comparison corrected, and explain that the last open crosscut CI (0.721-0.984)
      excludes 1 while Bonferroni p=0.1538 and Fisher-corrected p=0.1643 exceed 0.05.
  D-P2-1: add the FACE reference row (325 severe, 1.58%, ratio 1.000) to Table 3 Panel A.
  D-P2-2: add "six main locations" qualifier ahead of the 1.17% fatal share in the Chinese
      abstract results sentence.
  D-P2-3: add a sentence in section 2.5 that location shares have no location-level work-hour
      denominator and that share change may reflect work-hour or reporting change.
v4 is left untouched.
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
V4 = D3 / "Manuscript_zh_v4_中国安全科学学报.md"
V5 = D3 / "Manuscript_zh_v5_中国安全科学学报.md"
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round016_msha_loc")
REPO_URL = "https://github.com/wangchengxuanjunhui/msha-underground-location-severity"

src = io.open(V4, encoding="utf-8").read()
v4_sha = hashlib.sha256(V4.read_bytes()).hexdigest()
assert v4_sha == "124103101cc288fb9e582f4b869c7e048adfc199615fc76b44154cce014385d3", v4_sha

ZH_ABS = (
    "【目的】分析美国地下矿山伤害的位置构成与位置内严重及死亡占比。"
    "【方法】基于美国矿山安全与健康管理局数据，主窗口2005—2024年55 221例井下伤害，"
    "用Wilson区间、卡方、Bonferroni校正、对数线性与Poisson模型分析。"
    "【结果】最后开放横川41.23%与工作面37.27%共78.49%，交叉点占11.03%但严重占比2.58%为工作面1.58%的1.632倍"
    "（校正p=1.39e-06），六类主要位置中死亡占比1.17%最高。2000—2024年每20万工时伤害率由12.289降至4.444，"
    "2005—2024年交叉点份额年升1.053%。"
    "【结论】井下伤害计数集中于近工作面，六类主要位置中交叉点严重与死亡占比最高，"
    "该错位在数值上主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零（1.94%对1.92%），"
    "交互p=0.1590。位置层无工时分母，错位为计数构成与严重占比构成对比，非暴露调整风险差异。"
)

EN_ABS = (
    "**Purpose:** To examine location composition and within-location severe and fatal injury shares of "
    "underground injuries in United States underground mines, 2005–2024, and to compare injury counts with "
    "severe shares; mining method is described only. "
    "**Methods:** Mine Safety and Health Administration (MSHA) accident and work-hour records for 2000–2024 "
    "were analysed, with 2005–2024 (55,221 underground injuries) as the primary window. Wilson 95% confidence "
    "intervals (CIs) described composition and severe/fatal shares. Location differences used chi-square "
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
    "excess was numerically concentrated in coal mines (2.65% vs 1.53% at the face) and near zero in "
    "metal/non-metal mines (1.94% vs 1.92%; interaction p=0.1590). The comparison is not an exposure-adjusted "
    "risk difference and, without location-level work-hour denominators, reflects descriptive burden."
)

old_zh = [l for l in src.splitlines() if l.startswith("【目的】")]
assert len(old_zh) == 1
old_en = [l for l in src.splitlines() if l.startswith("**Purpose:**")]
assert len(old_en) == 1

repls = [
    # header
    ("> 中文投稿稿 v4（《中国安全科学学报》格式源稿）",
     "> 中文投稿稿 v5（《中国安全科学学报》格式源稿）"),
    # abstracts
    (old_zh[0], ZH_ABS),
    (old_en[0], EN_ABS),
    # 2.2: Fisher p added to the LOC sentence and CI multiple-comparison caveat appended
    ("最后开放横川低于工作面（严重占比比 0.843，95% CI 0.721 至 0.984，未校正 p=0.0308），但 Bonferroni 校正后不显著（p=0.1538）。",
     "最后开放横川低于工作面（严重占比比 0.843，95% CI 0.721 至 0.984，未校正 p=0.0308），但 Bonferroni 校正后不显著（p=0.1538，Fisher 校正 p=0.1643）。"),
    ("表 3 Panel A 列出主比较结果、Fisher 校正 p 与严重占比比的 Katz 95% 置信区间。",
     "表 3 Panel A 列出主比较结果、Fisher 校正 p 与严重占比比的 Katz 95% 置信区间。严重占比比的 95% CI 未作多重比较校正，故最后开放横川的区间（0.721 至 0.984）不含 1 而 Bonferroni 校正 p=0.1538 与 Fisher 校正 p=0.1643 均大于 0.05，两者分别对应未校正与多重校正后的推断，不构成矛盾。"),
    # 2.5: location-level work-hour denominator caveat
    ("竖井与斜井的基数较小，其份额年变化百分比应结合例数谨慎解读。",
     "竖井与斜井的基数较小，其份额年变化百分比应结合例数谨慎解读。位置层面没有独立工时分母，位置份额变化也可能反映各位置工时分布或报告习惯的变化，而非仅伤害本身的变化。"),
    # Table 3 Panel A: add FACE reference row
    ("| 位置 | 严重/例 | 严重占比/% | 严重占比比（95% CI，对工作面） | 2×2 卡方 p | Fisher 校正 p | Bonferroni p |\n|---|---:|---:|---:|---:|---:|---:|\n| INTERSECTION | 157 | 2.58 | 1.632（1.352—1.970） | 2.78e-07 | 3.75e-06 | 1.39e-06 |",
     "| 位置 | 严重/例 | 严重占比/% | 严重占比比（95% CI，对工作面） | 2×2 卡方 p | Fisher 校正 p | Bonferroni p |\n|---|---:|---:|---:|---:|---:|---:|\n| FACE（参照） | 325 | 1.58 | 1.000 | — | — | — |\n| INTERSECTION | 157 | 2.58 | 1.632（1.352—1.970） | 2.78e-07 | 3.75e-06 | 1.39e-06 |"),
    # Table 3 note: FACE reference row, uncorrected CI caveat
    ("注：Panel A 为各位置与工作面（FACE）严重占比的 2×2 卡方检验与严重占比比，Bonferroni 校正限定在 5 次主比较，含 OTHER 与 NOT MARKED 的 7 次比较为敏感性。严重占比比的 95% CI 按 Katz 对数区间计算，Fisher 校正 p 为 5 次 Bonferroni 校正的 Fisher 精确检验 p，Bonferroni p 为 5 次 Bonferroni 校正的 2×2 卡方 p。Cramér V 较小，提示大样本下 p 值不宜过度解读。",
     "注：Panel A 为各位置与工作面（FACE）严重占比的 2×2 卡方检验与严重占比比，FACE 参照行列其自身计数与占比（严重占比比 1.000）作为比较基线，Bonferroni 校正限定在 5 次主比较，含 OTHER 与 NOT MARKED 的 7 次比较为敏感性。严重占比比的 95% CI 按 Katz 对数区间计算，未作多重比较校正，最后开放横川的区间不含 1 而其 Bonferroni 校正 p=0.1538、Fisher 校正 p=0.1643 均大于 0.05。Fisher 校正 p 为 5 次 Bonferroni 校正的 Fisher 精确检验 p，Bonferroni p 为 5 次 Bonferroni 校正的 2×2 卡方 p。Cramér V 较小，提示大样本下 p 值不宜过度解读。"),
    # 2.6: soften coal-driven wording
    ("位置与矿种对严重伤害的交互不显著（似然比卡方 7.95，df=5，p=0.1590，n=55 156），提示交叉点的严重度错位主要由煤矿驱动。",
     "位置与矿种对严重伤害的交互不显著（似然比卡方 7.95，df=5，p=0.1590，n=55 156），提示交叉点的严重度错位在数值上主要见于煤矿层，但交互检验未达显著，矿种差异的效应修饰证据有限。"),
    # 3.3 explanation 5: soften coal-driven wording
    ("其五，矿种构成。煤矿占主窗口 85.66%，分层显示金属非金属交叉点 1.94% 对工作面 1.92% 的差异接近为零，交互检验 p=0.1590，说明合并结果中的交叉点错位主要由煤矿驱动，外推应限定在以煤矿为主的井下矿山。",
     "其五，矿种构成。煤矿占主窗口 85.66%，分层显示金属非金属交叉点 1.94% 对工作面 1.92% 的差异接近为零，交互检验 p=0.1590 未达显著，合并结果中的交叉点错位在数值上主要见于煤矿层，外推应限定在以煤矿为主的井下矿山。"),
    # conclusion item 2: soften coal-driven wording
    ("该错位主要由煤矿驱动（煤矿交叉点 2.65% 对工作面 1.53%，金属非金属 1.94% 对 1.92%，交互 p=0.1590），在金属非金属中接近零差异。",
     "该错位在数值上主要见于煤矿层（煤矿交叉点 2.65% 对工作面 1.53%，金属非金属 1.94% 对 1.92%），在金属非金属中接近零差异，交互检验 p=0.1590 未达显著。"),
]

out = src
for old, new in repls:
    n = out.count(old)
    assert n == 1, (n, old[:80])
    out = out.replace(old, new)

v4_lines = src.splitlines()
v5_lines = out.splitlines()
assert len(v4_lines) == 297 and len(v5_lines) == 298, (len(v4_lines), len(v5_lines))
changed_lines = [i + 1 for i, (a, b) in enumerate(zip(v4_lines, v5_lines)) if a != b]

tok_re = re.compile(r"\d+(?:\.\d+)?")
c4 = Counter(tok_re.findall(src.replace(" ", "")))
c5 = Counter(tok_re.findall(out.replace(" ", "")))
removed = dict(c4 - c5)
added = dict(c5 - c4)

io.open(V5, "w", encoding="utf-8", newline="\n").write(out)
v5_bytes = V5.read_bytes()
v5_sha = hashlib.sha256(v5_bytes).hexdigest()

zh_start = out.index("## 摘要")
zh_end = out.index("**关键词：**")
zh_abs = out[zh_start + len("## 摘要"):zh_end].strip()
en_start = out.index("## Abstract")
en_end = out.index("**Keywords:**")
en_abs = out[en_start + len("## Abstract"):en_end].strip()
en_plain = re.sub(r"\*\*[^*]+\*\*", " ", en_abs)
en_words = len(re.findall(r"[A-Za-z][A-Za-z'\-]*|\d[\d,\.\-]*", en_plain))

summary = {
    "v4_sha256": v4_sha,
    "v5_path": str(V5),
    "v5_bytes": len(v5_bytes),
    "v5_sha256": v5_sha,
    "v5_lines": len(v5_lines),
    "changed_lines": changed_lines,
    "numeric_tokens_removed": removed,
    "numeric_tokens_added": added,
    "abstract_zh_chars_nonws": len(re.sub(r"\s", "", zh_abs)),
    "abstract_zh_chinese_chars": len(re.findall(r"[\u4e00-\u9fff]", zh_abs)),
    "abstract_en_words": en_words,
    "repo_url": REPO_URL,
}
(SRC / "build_manuscript_zh_v5_check.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1))
