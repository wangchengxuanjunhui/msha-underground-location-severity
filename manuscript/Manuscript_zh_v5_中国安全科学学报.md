> 中文投稿稿 v5（《中国安全科学学报》格式源稿）

# 美国地下矿山井下伤害的位置构成与位置内严重占比

**作者：** 杨卫华，王呈瑄

**单位：** 中国矿业大学 安全工程学院，江苏 徐州 221116

**通信作者：** 王呈瑄，E-mail：16263597@cumt.edu.cn，ORCID：0009-0002-9609-2968

**第一作者：** 杨卫华，E-mail：weihua.yang@cumt.edu.cn，ORCID：0000-0002-2849-2786

**英文题名：** Location composition and within-location severe injury share in United States underground mines, 2005—2024

**英文作者：** Weihua YANG, Chengxuan WANG

**英文单位：** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**中图分类号：** X928　　**文献标志码：** A

## 摘要

【目的】分析美国地下矿山伤害的位置构成与位置内严重及死亡占比。【方法】基于美国矿山安全与健康管理局数据，主窗口2005—2024年55 221例井下伤害，用Wilson区间、卡方、Bonferroni校正、对数线性与Poisson模型分析。【结果】最后开放横川41.23%与工作面37.27%共78.49%，交叉点占11.03%但严重占比2.58%为工作面1.58%的1.632倍（校正p=1.39e-06），六类主要位置中死亡占比1.17%最高。2000—2024年每20万工时伤害率由12.289降至4.444，2005—2024年交叉点份额年升1.053%。【结论】井下伤害计数集中于近工作面，六类主要位置中交叉点严重与死亡占比最高，该错位在数值上主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零（1.94%对1.92%），交互p=0.1590。位置层无工时分母，错位为计数构成与严重占比构成对比，非暴露调整风险差异。

**关键词：** 安全工程，地下矿山，井下伤害，发生位置，严重占比，采矿方法

## Abstract

**Purpose:** To examine location composition and within-location severe and fatal injury shares of underground injuries in United States underground mines, 2005–2024, and to compare injury counts with severe shares; mining method is described only. **Methods:** Mine Safety and Health Administration (MSHA) accident and work-hour records for 2000–2024 were analysed, with 2005–2024 (55,221 underground injuries) as the primary window. Wilson 95% confidence intervals (CIs) described composition and severe/fatal shares. Location differences used chi-square tests and Cramér's V; face-referenced 2×2 tests used Bonferroni correction; log-linear and Poisson models with a work-hour offset estimated injury-rate (2000–2024) and location-share (2005–2024) trends; eight sensitivity analyses were performed. **Results:** The last open crosscut (22,765; 41.23%) and working face (20,579; 37.27%) accounted for 78.49% of underground injuries, whereas intersections accounted for 11.03% (6,091) but had a severe share of 2.58%, 1.632 times the face share of 1.58% (Bonferroni-corrected p=1.39e-06), and the highest fatal share among the six main locations (1.17%). Among 71 fatal intersection injuries, ignition or explosion of gas or dust (26; 36.62%) and powered haulage (24; 33.80%) led; roof or back falls (32; 32.99%) and rib or face falls (26; 26.80%) led among 97 fatal face injuries. Injuries per 200 000 work-hours fell from 12.289 (2000) to 4.444 (2024) (−63.8%; annual change −3.96%, 95% CI −4.45% to −3.47%), and the intersection share rose 1.053%/year in 2005–2024 (p=5.98e-06). **Conclusion:** Underground injuries were concentrated near the working face, whereas intersections ranked third in count but had the highest severe and fatal shares among the six main locations; this excess was numerically concentrated in coal mines (2.65% vs 1.53% at the face) and near zero in metal/non-metal mines (1.94% vs 1.92%; interaction p=0.1590). The comparison is not an exposure-adjusted risk difference and, without location-level work-hour denominators, reflects descriptive burden.

**Keywords:** Safety engineering; Underground mine; Underground injury; Injury location; Severe injury share; Mining method

## 0 引言

美国矿山安全与健康管理局（Mine Safety and Health Administration，MSHA）依据 30 CFR Part 50 收集全国煤矿与金属非金属矿山的事故、伤害、工时与产量报告，其公开数据中的 Accidents 文件在 2000—2024 年共有 265 442 条事故记录[1]。该文件同时记录伤害程度（DEGREE_INJURY_CD）、井下作业位置（UG_LOCATION_CD）与采矿方法（UG_MINING_METHOD），并可与 MinesProdYearly 的井下工时字段按年度连接。井下作业空间狭小，顶板与两帮失稳、动力运输与瓦斯煤尘爆炸等能量源并存，伤害发生在不同位置时所对应的能量类型与防护条件并不相同。位置、采矿方法与事故类别的联合剖面因此是识别工程防控重点的基础测量，但在已发表的 MSHA 研究中很少被系统展开。

国外对 MSHA 数据的分析大致沿三条线索。第一类是 MSHA 全库与单州风险因素研究。Amoako 等[2]用 logistic 回归识别 MSHA 事故与伤害的风险因素，处理一般关联而未按位置分层。Kahraman[3]用 2000—2023 年 217 305 条记录审计各字段的可用时间并构建伤情严重度预测模型，发现报告时可用的结构化字段对严重度的预测能力有限。Quintero[4]分析 2008—2021 年美国露天矿 241 例致命伤害的根因，对象为露天矿。Buessing 与 Boden[5]比较 1999—2013 年肯塔基地下煤矿承包经营与经营者伤害率。Kniesner 与 Leeth[6]评估 MSHA 执法对地下煤矿安全的作用。第二类是井下装备、工日与事故类别研究。Burgess-Limerick[7]分析澳大利亚新南威尔士州井下煤矿 3 年 4 633 例伤害，设备相关占 46%。Bennett 与 Passmore[8]分析 1975—1981 年美国地下烟煤的损失工日。Nowrouzi-Kia 等[9]对全球采矿失时伤害做系统综述。Heberger 与 Wurzelbacher[10]分析 2012—2019 年 35 州工伤补偿索赔的采矿伤害。Tarshizi 等[11]对 119 例 MSHA 煤矿死亡报告做文本挖掘。第三类是顶板与工程研究。Sinha 与 Chugh[12]验证临界应变技术评价煤矿交叉点稳定性的能力，Fattahi 等[13]用计算算法预测顶板垮落率。国内研究提供了方法参照：付恩三等[14]对「十三五」期间煤矿事故的类型、伤亡与时空特征做数理统计，报告顶板事故取代瓦斯事故成为主要事故类型。焦宇等[15]基于 2010—2022 年 278 起较大及以上生产安全事故，从时间、空间、行业与类型四个维度刻画特征并用分位数回归识别严重程度异质性。张国玮等[16]以 2016—2023 年 115 份顶板事故报告为样本，用共现矩阵与 Sobol 法识别顶板事故的高敏感致灾因素。

既有文献留下三处空白。第一，已发表研究多按全库、单州或单一事故类别分析，未按 UG_LOCATION_CD 的 8 类位置报告长期构成与位置内严重占比和死亡占比，也没有直接比较交叉点与工作面的严重度差异。第二，MSHA 位置字段在 2000—2004 年存在明显编码变化，LAST OPEN CROSSCUT 在 2000—2002 年合计仅 3 条，2003 年增至 317 条，2004 年增至 1 571 条，同期 OTHER 与 NOT MARKED 大幅下降，既有研究未对这一断点作核查并据此限定分析窗口。第三，位置层面没有工时分母，位置构成比与位置内严重占比只能作为描述性负担指标，需要明确其与位置特异率的边界。本文据此回答三个问题：2005—2024 年美国地下矿山井下伤害发生在哪些位置，各位置构成与位置内严重伤害及死亡占比如何。位置与采矿方法、事故类别如何联合分布，交叉点的严重占比是否高于工作面，顶板与片帮伤害集中在哪些位置与方法。2000—2024 年井下每 20 万工时伤害率如何变化，2005—2024 年位置份额是否存在系统性变化。

本文使用 MSHA 公开数据，以年度与年度-位置为分析单元，按 STROBE 声明报告[17]。研究为公开行政统计数据的描述性生态分析，不估计个体风险，不作因果推断。MSHA 的位置与采矿方法字段口径也可为国内矿山事故统计按作业地点与作业方式分解提供程序性参照，具体映射边界见 3.5 节。采矿方法维度仅作描述性展开，不比较方法间严重度差异，也不主张方法层严重度错位。

## 1 数据与方法

### 1.1 数据来源与口径

主数据来自 MSHA Open Government Data 的 Accidents 与 MinesProdYearly 两个年度数据集，分析窗口为 2000—2024 年，2025 年与 2026 年记录不完整且存在报告迟滞，不纳入[1]。Accidents 2000—2024 年共 265 442 条记录，伤害口径为 DEGREE_INJURY_CD 取 01 至 07 与 10，共 232 721 条。其中 SUBUNIT 为 UNDERGROUND 的井下伤害 78 451 条，占 33.71%。严重伤害定义为 01 死亡与 02 永久全残或部分失能，全期 1 218 条（1.55%），其中 01 死亡 430 条（0.55%）。主窗口为 2005—2024 年，共 55 221 条井下伤害，其中严重伤害 893 条（1.62%），死亡 313 条（0.57%），煤矿 47 304 条（85.66%），金属非金属 7 917 条（14.34%）。数据筛选流程见补充材料表 S1。按 STROBE 声明的适用条目 31 项已全部报告，核对清单随补充材料提交。

UG_LOCATION_CD 在 2000—2024 年实际出现 8 类：LAST OPEN CROSSCUT、FACE、INTERSECTION、VERTICAL SHAFT、SLOPE/INCLINED SHAFT、UNDERGROUND SHOP/OFFICE、OTHER 与 NOT MARKED，每年 8 类行和等于当年井下伤害总数，无空值与非法编码。2000—2004 年该字段存在编码断点：LAST OPEN CROSSCUT 在 2000、2001、2002 年分别为 0、1、2 条，2003 年 317 条，2004 年 1 571 条，2005 年 1 851 条，同期 OTHER 由 1 727 条降至 3 条，NOT MARKED 由 942 条降至 4 条，2005 年后 OTHER 与 NOT MARKED 合计仅 65 条。据此把位置构成、关联分析与分层分析的主窗口限定为 2005—2024 年，2000—2024 年全期只用于率趋势与替代窗口敏感性。

UG_MINING_METHOD 共 8 类，含 NO VALUE FOUND。主窗口采矿方法缺失 3 332 条（6.03%），其中 66.4% 在 LAST OPEN CROSSCUT，17.7% 在 FACE，方法构成与位置交叉分析另做剔除缺失的敏感性。工时分母取自 MinesProdYearly 的 SUBUNIT_CD 01 井下 ANNUAL_HRS，2000—2024 年合计 2 320 935 085 小时，2000 年 88 305 822 小时，2024 年 73 363 095 小时（−16.9%）。位置层面没有工时分母，本文不计算位置特异率。

### 1.2 指标与统计方法

主指标为位置构成百分比（分母为主窗口全部井下伤害）、位置内严重占比（分母为该位置伤害数，分子为 01 与 02）与位置内死亡占比（分子为 01），均报告 Wilson 95% 置信区间。位置间严重占比的差异用 8×2 列联表卡方检验与 Cramér V 度量，剔除 OTHER 与 NOT MARKED 后做 6×2 检验，并与 FACE 做 2×2 卡方检验、Fisher 精确检验与严重占比比（prevalence ratio），主比较对 5 类位置各作 Bonferroni 校正，另在敏感性中给含 OTHER 与 NOT MARKED 的 7 次比较。

关联检验覆盖位置与事故类别的全列联表，以及位置与采矿方法的 8×8 列联表，报告卡方、自由度与 Cramér V。矿种分层比较煤矿与金属非金属的位置分布，分矿种计算位置内严重占比，并以严重伤害对位置与矿种交互的 logistic 模型做似然比检验（主 6 类位置，n=55 156）。顶板垮落与片帮合计定义 FALL OF ROOF OR BACK 与 FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL 两类，按位置、方法与年度汇总并作 2005—2024 年对数线性趋势。

井下伤害率按年度井下伤害数除以年度井下工时乘 200 000 计算。趋势用对数线性回归估计年变化百分比，并用 Poisson 回归以年度井下工时的对数为偏移项复核。敏感性包括 2000—2019 年、剔除 2020 年与 2005—2024 年三个子窗口。位置份额趋势用 2005—2024 年各位置年度计数对年份的 Poisson 回归，以当年井下伤害总数的对数为偏移项，报告年变化百分比、95% 置信区间与 p 值。敏感性 S5 将工作面与最后开放横川合并为近工作面口径以检验计数集中，S8 采用 01 至 04 宽口径以检验严重定义边界对位置严重占比的影响。采矿方法仅描述各方法的构成、严重占比与死亡构成，不作方法间正式比较。

### 1.3 报告规范与定位

本文是公开行政统计数据的描述性生态分析，按 STROBE 声明报告[17]。严重占比与死亡占比是位置内伤害严重度的描述性构成，不是位置特异发生率，不能解释为暴露风险或因果效应。本文所指严重度错位为计数构成与位置内严重占比构成的对比，不是暴露调整后的风险差异。位置字段来自 MSHA 事故报告，记录的是伤害发生所在一侧，爆炸或车辆事故可能波及多个地点。研究结果不外推到中国或推算个体风险。全部分析在 Python 3.14 中完成，分析计划在分析前锁定，8 项敏感性 S1 至 S8 已预先规定。

## 2 结果

### 2.1 主窗口位置构成与严重度

2005—2024 年主窗口共 55 221 例井下伤害，严重 893 例（1.62%，95% CI 1.52% 至 1.73%），死亡 313 例（0.57%，95% CI 0.51% 至 0.63%）。井下伤害由 2005 年 4 102 例降至 2024 年 1 630 例（−60.3%）。表 1 与图 1 给出 8 类位置的构成与严重度。最后开放横川 22 765 例（41.23%）与工作面 20 579 例（37.27%）居前两位，交叉点 6 091 例（11.03%）排第三，三者合计 49 435 例（89.52%）。工作面与最后开放横川合并为近工作面口径后 43 344 例（78.49%），近工作面严重占比 1.45%（95% CI 1.34% 至 1.57%）。

六类主要位置中位置内严重占比以交叉点最高（157 例，2.58%，95% CI 2.21% 至 3.01%），工作面 1.58%（325 例），最后开放横川 1.33%（303 例）。交叉点死亡占比 1.17%（71 例）在八类位置中最高，工作面 0.47%（97 例），最后开放横川 0.49%（111 例）。OTHER（46 例）与 NOT MARKED（19 例）的严重占比分别为 13.04% 与 15.79%，但计数很小且无死亡。三类主要位置中，位置计数由 2005 至 2024 年的降幅在最后开放横川最大（−72.8%），交叉点最小（−38.8%）。

表 1 2005—2024 年美国地下矿山井下伤害的位置构成与严重度

**Table 1** Composition and severity of underground injuries by location in United States underground mines, 2005—2024

| 位置 | 例数 | 构成/%（95% CI） | 严重/例 | 严重占比/%（95% CI） | 死亡/例 | 死亡占比/%（95% CI） | 煤矿占比/% |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST OPEN CROSSCUT | 22 765 | 41.23（40.82—41.64） | 303 | 1.33（1.19—1.49） | 111 | 0.49（0.41—0.59） | 87.90 |
| FACE | 20 579 | 37.27（36.86—37.67） | 325 | 1.58（1.42—1.76） | 97 | 0.47（0.39—0.57） | 88.39 |
| INTERSECTION | 6 091 | 11.03（10.77—11.29） | 157 | 2.58（2.21—3.01） | 71 | 1.17（0.93—1.47） | 89.87 |
| VERTICAL SHAFT | 2 722 | 4.93（4.75—5.11） | 49 | 1.80（1.36—2.37） | 20 | 0.73（0.48—1.13） | 64.03 |
| SLOPE/INCLINED SHAFT | 1 879 | 3.40（3.25—3.56） | 32 | 1.70（1.21—2.39） | 11 | 0.59（0.33—1.05） | 75.52 |
| UNDERGROUND SHOP/OFFICE | 1 120 | 2.03（1.91—2.15） | 18 | 1.61（1.02—2.53） | 3 | 0.27（0.09—0.78） | 37.05 |
| OTHER | 46 | 0.08（0.06—0.11） | 6 | 13.04（6.12—25.67） | 0 | 0.00（0.00—7.71） | 80.43 |
| NOT MARKED | 19 | 0.03（0.02—0.05） | 3 | 15.79（5.52—37.57） | 0 | 0.00（0.00—16.82） | 84.21 |
| 合计 | 55 221 | 100.00 | 893 | 1.62（1.52—1.73） | 313 | 0.57（0.51—0.63） | 85.66 |

注：主窗口 2005—2024 年，共 55 221 条井下伤害。严重伤害为 DEGREE_INJURY_CD 01（死亡）与 02（永久全残或部分失能）。构成、严重占比与死亡占比的 95% CI 为 Wilson 区间。煤矿占比为该位置煤矿井下伤害占该位置全部井下伤害的百分比。英文表头与图注中的 LAST OPEN CROSSCUT、FACE、INTERSECTION 分别对应最后开放横川（last open crosscut）、工作面（working face）与交叉点（intersection）。

### 2.2 位置严重度比较与多重校正

位置间严重占比整体差异有统计学意义（8×2 卡方 109.613，df=7，p=1.10e-20，Cramér V=0.0446），剔除 OTHER 与 NOT MARKED 后仍有差异（6×2 卡方 48.228，df=5，p=3.19e-09，V=0.0296）。两个 Cramér V 均较小，大样本下统计显著不等于关联强度大，p 值不宜过度解读。与工作面比较，交叉点严重占比为工作面的 1.632 倍（95% CI 1.352 至 1.970，2×2 卡方 p=2.78e-07，5 次 Bonferroni 校正 p=1.39e-06，Fisher 校正 p=3.75e-06）。最后开放横川低于工作面（严重占比比 0.843，95% CI 0.721 至 0.984，未校正 p=0.0308），但 Bonferroni 校正后不显著（p=0.1538，Fisher 校正 p=0.1643）。其余三类位置的严重占比比为 1.018 至 1.140，未校正 p 均大于 0.3。表 3 Panel A 列出主比较结果、Fisher 校正 p 与严重占比比的 Katz 95% 置信区间。严重占比比的 95% CI 未作多重比较校正，故最后开放横川的区间（0.721 至 0.984）不含 1 而 Bonferroni 校正 p=0.1538 与 Fisher 校正 p=0.1643 均大于 0.05，两者分别对应未校正与多重校正后的推断，不构成矛盾。

### 2.3 采矿方法、事故类别与死亡构成

采矿方法以连续采煤机为主（34 956 例，63.30%），长壁 8 243 例（14.93%），传统落矿 4 467 例（8.09%），其余类别与缺失合计不足 15%（表 2）。连续采煤机严重占比 1.53%，长壁 1.69%，崩落 3.75%（240 例，7 例死亡）。位置与事故类别显著关联（卡方 7 655.955，df=182，p<0.001，V=0.1407），位置与采矿方法同样显著关联（卡方 7 282.360，df=49，p<0.001，V=0.1373）。各位置前五事故类别中，工作面为物料搬运 5 369 例、机械 3 904 例、顶板垮落 3 693 例、人员滑倒 2 196 例与手动工具 1 575 例，最后开放横川为物料搬运 7 396 例、人员滑倒 3 693 例、手动工具 2 720 例、动力运输 2 670 例与机械 1 253 例，交叉点为物料搬运 2 003 例、动力运输 946 例、人员滑倒 930 例、手动工具 689 例与顶板垮落 482 例。各方法严重占比与死亡占比仅作描述，未做方法间正式检验。

死亡构成与位置强相关（图 2）。交叉点 71 例死亡中瓦斯煤尘爆炸 26 例（36.62%）与动力运输 24 例（33.80%）居前，顶板垮落 13 例（18.31%）居第三。工作面 97 例死亡中顶板垮落 32 例（32.99%）与片帮 26 例（26.80%）居前，机械 19 例（19.59%）与动力运输 11 例（11.34%）随后。最后开放横川 111 例死亡中动力运输 40 例（36.04%）居首，瓦斯煤尘爆炸 17 例（15.32%）与机械 15 例（13.51%）随后。

表 2 2005—2024 年美国地下矿山井下伤害的采矿方法构成与严重度

**Table 2** Composition and severity of underground injuries by mining method, 2005—2024

| 采矿方法 | 例数 | 构成/%（95% CI） | 严重/例 | 严重占比/%（95% CI） | 死亡/例（占比/%） | 2005→2024 变化/% |
|---|---:|---:|---:|---:|---:|---:|
| Continuous Mining | 34 956 | 63.30（62.90—63.70） | 534 | 1.53（1.40—1.66） | 168（0.48） | −62.9 |
| Longwall | 8 243 | 14.93（14.63—15.23） | 139 | 1.69（1.43—1.99） | 49（0.59） | −17.9 |
| Conventional Stoping | 4 467 | 8.09（7.86—8.32） | 85 | 1.90（1.54—2.35） | 37（0.83） | −29.7 |
| Other | 3 728 | 6.75（6.54—6.96） | 69 | 1.85（1.47—2.34） | 28（0.75） | −37.6 |
| NO VALUE FOUND | 3 332 | 6.03（5.84—6.24） | 55 | 1.65（1.27—2.14） | 23（0.69） | −99.3 |
| Caving | 240 | 0.43（0.38—0.49） | 9 | 3.75（1.99—6.97） | 7（2.92） | −80.0 |
| Hand | 218 | 0.39（0.35—0.45） | 2 | 0.92（0.25—3.28） | 1（0.46） | −64.7 |
| Shortwall | 37 | 0.07（0.05—0.09） | 0 | 0.00（0.00—9.41） | 0（0.00） | 100.0 |
| 合计 | 55 221 | 100.00 | 893 | 1.62（1.52—1.73） | 313（0.57） | −60.3 |

注：主窗口 2005—2024 年，共 55 221 条井下伤害。NO VALUE FOUND 为采矿方法缺失。构成、严重占比的 95% CI 为 Wilson 区间。2005→2024 变化为该年例数变化百分比。方法列变化受小计数与缺失编码影响，NO VALUE FOUND、Caving、Hand 与 Shortwall 等类别的百分比变化仅作描述，不可与主分析长期趋势同尺度解读。

### 2.4 顶板与片帮伤害

2005—2024 年顶板垮落与片帮合计 7 247 例，严重 164 例，死亡 100 例。位置首位为工作面 4 566 例（63.01%），其次为最后开放横川 1 607 例（22.17%）与交叉点 613 例（8.46%）。方法首位为连续采煤机 5 186 例（71.56%），长壁 770 例（10.63%）。两类合计由 2005 年 670 例降至 2024 年 187 例，对数线性年变化 −8.323%（95% CI −9.609% 至 −7.018%，R²=0.9026）。按事故类别分，顶板垮落 5 762 例，片帮 1 485 例。

### 2.5 每 20 万工时伤害率与位置份额趋势

2000—2024 年井下伤害由 5 426 例降至 1 630 例（−70.0%），井下工时由 88 305 822 小时降至 73 363 095 小时（−16.9%），每 20 万工时伤害率由 12.289 降至 4.444（−63.8%）。对数线性年变化 −3.96%（95% CI −4.45% 至 −3.47%，R²=0.9206，p=3.79e-14），Poisson 工时偏移模型年变化 −4.354%（95% CI −4.457% 至 −4.251%）。敏感性：2000—2019 年 −4.629%，剔除 2020 年 −3.942%，2005—2024 年 −3.084%。2020 年井下伤害 1 441 例，严重 28 例（1.94%）。表 4 Panel A 与图 3 Panel a 给出。

2005—2024 年位置份额 Poisson 趋势（表 4 Panel B 与图 3 Panel b）显示，最后开放横川份额年降 1.525%（95% CI −1.763% 至 −1.286%，p=1.98e-35），交叉点年升 1.053%（95% CI 0.596% 至 1.512%，p=5.98e-06），工作面年升 0.530%（95% CI 0.281% 至 0.780%，p=2.96e-05），竖井年升 5.260%（95% CI 4.570% 至 5.956%，p=1.32e-52），斜井年升 1.432%（95% CI 0.610% 至 2.260%，p=6.10e-04），地下车间与办公室年变化 0.292%（p=0.592）。竖井与斜井的基数较小，其份额年变化百分比应结合例数谨慎解读。位置层面没有独立工时分母，位置份额变化也可能反映各位置工时分布或报告习惯的变化，而非仅伤害本身的变化。

表 3 位置严重占比的两两比较、全局检验与矿种分层

**Table 3** Pairwise comparisons, global tests and mine-type stratification of severe injury share by location

Panel A 与工作面比较（主 5 类位置，5 次 Bonferroni 校正）

| 位置 | 严重/例 | 严重占比/% | 严重占比比（95% CI，对工作面） | 2×2 卡方 p | Fisher 校正 p | Bonferroni p |
|---|---:|---:|---:|---:|---:|---:|
| FACE（参照） | 325 | 1.58 | 1.000 | — | — | — |
| INTERSECTION | 157 | 2.58 | 1.632（1.352—1.970） | 2.78e-07 | 3.75e-06 | 1.39e-06 |
| LAST OPEN CROSSCUT | 303 | 1.33 | 0.843（0.721—0.984） | 0.0308 | 0.1643 | 0.1538 |
| VERTICAL SHAFT | 49 | 1.80 | 1.140（0.846—1.535） | 0.389 | 1.000 | 1.000 |
| SLOPE/INCLINED SHAFT | 32 | 1.70 | 1.078（0.752—1.546） | 0.681 | 1.000 | 1.000 |
| UNDERGROUND SHOP/OFFICE | 18 | 1.61 | 1.018（0.636—1.629） | 0.942 | 1.000 | 1.000 |

Panel B 全局检验与煤矿、金属非金属分层

| 位置 | 煤矿/例 | 煤矿严重/% | 金属非金属/例 | 金属非金属严重/% |
|---|---:|---:|---:|---:|
| FACE | 18 189 | 1.53 | 2 390 | 1.92 |
| LAST OPEN CROSSCUT | 20 011 | 1.31 | 2 754 | 1.45 |
| INTERSECTION | 5 474 | 2.65 | 617 | 1.94 |
| VERTICAL SHAFT | 1 743 | 1.32 | 979 | 2.66 |
| SLOPE/INCLINED SHAFT | 1 419 | 1.55 | 460 | 2.17 |
| UNDERGROUND SHOP/OFFICE | 415 | 0.96 | 705 | 1.99 |

注：Panel A 为各位置与工作面（FACE）严重占比的 2×2 卡方检验与严重占比比，FACE 参照行列其自身计数与占比（严重占比比 1.000）作为比较基线，Bonferroni 校正限定在 5 次主比较，含 OTHER 与 NOT MARKED 的 7 次比较为敏感性。严重占比比的 95% CI 按 Katz 对数区间计算，未作多重比较校正，最后开放横川的区间不含 1 而其 Bonferroni 校正 p=0.1538、Fisher 校正 p=0.1643 均大于 0.05。Fisher 校正 p 为 5 次 Bonferroni 校正的 Fisher 精确检验 p，Bonferroni p 为 5 次 Bonferroni 校正的 2×2 卡方 p。Cramér V 较小，提示大样本下 p 值不宜过度解读。Panel B 全局 8×2 卡方 109.613（df=7，p=1.10e-20，Cramér V=0.0446），剔除 OTHER 与 NOT MARKED 后 6×2 卡方 48.228（df=5，p=3.19e-09，V=0.0296）。位置与矿种分布卡方 3 655.177（df=7，p<0.001，V=0.2573）。位置与矿种对严重伤害的 logistic 交互似然比检验卡方 7.95（df=5，p=0.1590，n=55 156，主 6 类位置）。OTHER 与 NOT MARKED 严重占比分别为 13.04% 与 15.79%，因计数小未纳入交互检验。

表 4 2000—2024 年每 20 万工时井下伤害率趋势与 2005—2024 年位置份额趋势

**Table 4** Trends in injuries per 200 000 underground work-hours (2000—2024) and in location shares (2005—2024)

Panel A 每 20 万工时井下伤害率

| 指标 | 取值或年变化（95% CI） |
|---|---|
| 2000 年伤害率与井下伤害、工时 | 12.289，5 426 例，88 305 822 小时 |
| 2024 年伤害率与井下伤害、工时 | 4.444，1 630 例，73 363 095 小时 |
| 2000—2024 年伤害率变化 | −63.8% |
| 对数线性年变化 | −3.96%（−4.45% 至 −3.47%），R²=0.9206，p=3.79e-14 |
| Poisson 工时偏移模型年变化 | −4.354%（−4.457% 至 −4.251%） |
| 敏感性 2000—2019 / 剔除 2020 / 2005—2024 | −4.629% / −3.942% / −3.084% |

Panel B 2005—2024 年位置份额 Poisson 趋势（以当年井下伤害总数为偏移）

| 位置 | 年变化/% | 95% CI/% | p |
|---|---:|---|---:|
| LAST OPEN CROSSCUT | −1.525 | −1.763 至 −1.286 | 1.98e-35 |
| FACE | 0.530 | 0.281 至 0.780 | 2.96e-05 |
| INTERSECTION | 1.053 | 0.596 至 1.512 | 5.98e-06 |
| VERTICAL SHAFT | 5.260 | 4.570 至 5.956 | 1.32e-52 |
| SLOPE/INCLINED SHAFT | 1.432 | 0.610 至 2.260 | 6.10e-04 |
| UNDERGROUND SHOP/OFFICE | 0.292 | −0.772 至 1.367 | 0.592 |

注：Panel A 伤害率为年度井下伤害数除以年度井下工时乘 200 000。2020 年井下伤害 1 441 例，严重 28 例（1.94%），2010 年与 2019 年伤害率分别为 6.167 与 4.839。Panel B 为 2005—2024 年各位置年度计数对年份的 Poisson 回归，对数偏移为当年井下伤害总数，年变化百分比与 95% CI 由回归系数换算。竖井与斜井基数小，年变化百分比较大，解释时应结合例数。

### 2.6 矿种分层与敏感性

煤矿 47 304 例，金属非金属 7 917 例，位置分布差异显著（卡方 3 655.177，df=7，p<0.001，V=0.2573）。煤矿中交叉点严重占比 2.65%（n=5 474）对工作面 1.53%，金属非金属中交叉点 1.94%（n=617）对工作面 1.92%。位置与矿种对严重伤害的交互不显著（似然比卡方 7.95，df=5，p=0.1590，n=55 156），提示交叉点的严重度错位在数值上主要见于煤矿层，但交互检验未达显著，矿种差异的效应修饰证据有限。表 5 与表 3 Panel B 给出 8 项敏感性 S1 至 S8。在剔除 NOT MARKED、剔除方法缺失、煤矿单层、剔除 2020 年、剔除 OTHER 与 NOT MARKED 这 5 个情景中，交叉点严重占比保持在 2.58% 至 2.65%，工作面保持在 1.53% 至 1.58%，方向与幅度稳定。金属非金属单层的交叉点 1.94% 与工作面 1.92% 接近。替代窗口 2004—2024 年交叉点 11.01%（严重 2.56%），工作面 37.33%（严重 1.56%）。宽口径严重伤害（01 至 04）31 321 例（56.72%），交叉点 61.30% 高于工作面 56.77% 与最后开放横川 56.62%。

表 5 敏感性分析 S1 至 S8

**Table 5** Sensitivity analyses S1 to S8

| 情景 | 例数 | 严重占比/% | 交叉点构成/%（严重/%） | 工作面构成/%（严重/%） | 说明 |
|---|---:|---:|---:|---:|---|
| S1 剔除 NOT MARKED | 55 202 | 1.61 | 11.03（2.58） | 37.28（1.58） | 890 例严重 |
| S2 剔除采矿方法缺失 | 51 889 | 1.61 | 11.38（2.59） | 38.52（1.58） | 缺失 3 332 例剔除 |
| S3a 煤矿单层 | 47 304 | 1.57 | 11.57（2.65） | 38.45（1.53） | 245 例死亡 |
| S3b 金属非金属单层 | 7 917 | 1.88 | 7.79（1.94） | 30.19（1.92） | 68 例死亡 |
| S4 剔除 2020 年 | 53 780 | 1.61 | 10.99（2.59） | 37.31（1.56） | 306 例死亡 |
| S5 近工作面合并 | 43 344 | 1.45 | — | — | 占 78.49%，CI 1.34—1.57 |
| S6 替代窗口 2004—2024 | 59 212 | 1.59 | 11.01（2.56） | 37.33（1.56） | 329 例死亡 |
| S7 剔除 OTHER 与 NOT MARKED | 55 156 | 1.60 | 11.04（2.58） | 37.31（1.58） | 313 例死亡 |
| S8 宽口径严重 01—04 | 55 221 | 56.72 | — | — | 交叉点 61.30，工作面 56.77，横川 56.62 |

注：S5 为工作面与最后开放横川合并口径，仅报合并例数、构成与严重占比。S8 为宽口径严重伤害（01 至 04）占全部井下伤害的百分比，分位置给交叉点、工作面与最后开放横川的宽口径严重占比。其余情景的严重占比为 01 与 02 口径。

## 3 讨论

### 3.1 主要发现

本文把 MSHA 的井下位置、采矿方法与事故类别字段联合用于 2005—2024 年 55 221 例井下伤害，得到四点发现。第一，井下伤害计数集中于近工作面区域，最后开放横川 41.23% 与工作面 37.27% 合计 78.49%。第二，交叉点计数仅占 11.03%，但严重占比 2.58% 为工作面 1.58% 的 1.632 倍（Bonferroni 校正 p=1.39e-06），死亡占比 1.17% 为八类最高，位置计数与严重度出现错位。第三，位置与事故类别和采矿方法的关联显著（V 分别为 0.1407 与 0.1373），交叉点死亡以瓦斯煤尘爆炸 26 例与动力运输 24 例为主，工作面死亡以顶板垮落 32 例与片帮 26 例为主，最后开放横川死亡以动力运输 40 例为主。第四，2000—2024 年每 20 万工时井下伤害率由 12.289 降至 4.444（年变化 −3.96%），2005—2024 年交叉点份额年升 1.053%、最后开放横川年降 1.525%。本文同时识别 2003—2004 年位置编码断点，将构成分析窗口由 2000—2024 年收敛为 2005—2024 年。

### 3.2 与已有研究的联系

MSHA 全库研究多为风险因素与预测模型。Amoako 等[2]用 logistic 回归识别事故与伤害风险因素，Kahraman[3]用 2000—2023 年 217 305 条记录发现报告时可用的结构化字段对严重度的预测能力有限，二者均未按 UG_LOCATION_CD 分层。Kahraman 对字段可用时间的三步审计提示，MSHA 不同字段的填报与可用时间并不一致，本文识别的位置编码断点与之呼应，说明在作长期趋势与构成分析前须先核查字段的历史一致性。Quintero[4]的露天矿死亡根因、Buessing 与 Boden[5]的肯塔基承包经营比较以及 Kniesner 与 Leeth[6]的执法评估都集中在特定矿种、州或制度维度，不与本文的全国井下位置剖面重叠。

井下装备与事故类别研究中，Burgess-Limerick[7]在澳大利亚新南威尔士州发现井下煤矿伤害中设备相关占 46%，Tarshizi 等[11]对 119 例 MSHA 煤矿死亡报告做文本挖掘，Nowrouzi-Kia 等[9]与 Heberger 与 Wurzelbacher[10]分别从系统综述与工伤补偿索赔角度报告采矿失时伤害负担，Bennett 与 Passmore[8]则分析 1975—1981 年美国地下烟煤的损失工日。这些研究提供了伤害负担与事故类别的背景，但缺少位置字段的长期构成与位置内严重占比。本文的位置剖面把伤害计数分布与后果严重程度分布分开报告，补充了上述研究未覆盖的维度。顶板与工程研究方面，Sinha 与 Chugh[12]关注煤矿交叉点稳定性，Fattahi 等[13]用计算算法预测顶板垮落率，二者从岩层力学与预测模型角度出发，与本文发现的顶板片帮伤害 63.01% 集中在工作面、22.17% 在最后开放横川形成互补。

国内研究提供了对照。付恩三等[14]报告「十三五」期间中国煤矿顶板事故取代瓦斯事故成为主要事故类型，与本文美国井下顶板片帮伤害集中在工作面的结果在方向上有相似性，但两国事故统计的类别、报告口径与数据来源不同，不能直接比较发生率。焦宇等[15]从时间、空间、行业与类型四个维度刻画较大及以上事故特征并用分位数回归识别严重程度异质性，张国玮等[16]用共现矩阵与 Sobol 法识别顶板事故的高敏感致灾因素，分别从事故统计与致因敏感性角度支持按位置与维度分解事故负担的思路。本文的增量不在致因解释，而在位置构成、位置内严重占比与死亡占比的系统测量。

### 3.3 竞争性解释与可检验含义

上述结果有五条竞争性解释。其一，暴露时间与作业人员构型。若交叉点伤害计数占比低而严重占比高是因为作业暴露较少而单次事件后果更重，则位置构成应与暴露份额成比例。本数据位置层面没有工时分母，无法直接检验，可检验含义是若未来能按交叉点和工作面记录停留时间或工时，交叉点伤害例数占比 11.03% 应接近其暴露份额，否则提示单次事件严重度差异。其二，空间几何与能量类型。若交叉点跨度大、应力集中导致失稳后果更重，交叉点严重伤害与死亡应偏向顶板垮落与片帮，但交叉点 71 例死亡中瓦斯煤尘爆炸 26 例与动力运输 24 例居前，顶板垮落仅 13 例（18.31%）。这提示交叉点的严重度错位更可能来自高能车辆运输与瓦斯煤尘爆炸的后果，而非仅由支护失稳驱动，与 Sinha 与 Chugh[12]对交叉点支护应力的关注形成互补。其三，采矿方法与作业组织。连续采煤机占 63.30%，位置与采矿方法关联卡方 7 282.360 且 V=0.1373，与这一方向相容，但数据未按班次、工种与任务类型分层，不能把方法差异定为已证实机制。其四，报告口径与编码变化。2003—2004 年位置编码断点已据以收敛主窗口，若 2005—2024 年报告习惯或严重度编码仍有变化，份额趋势会被高估或低估，剔除 2020 年、替代窗口与剔除方法缺失后方向一致，但不能排除结构变化。其五，矿种构成。煤矿占主窗口 85.66%，分层显示金属非金属交叉点 1.94% 对工作面 1.92% 的差异接近为零，交互检验 p=0.1590 未达显著，合并结果中的交叉点错位在数值上主要见于煤矿层，外推应限定在以煤矿为主的井下矿山。

### 3.4 局限与边界

本文有七项主要局限。第一，数据为行政报告汇总，研究为描述性生态分析，严重占比与死亡占比不能推断个体风险或因果效应。第二，位置层面无工时分母，位置构成比、位置内严重占比与死亡占比不能当作位置特异率。第三，采矿方法缺失 6.03% 且 66.4% 集中在最后开放横川，剔除缺失后交叉点严重占比 2.59% 略高于主分析，主结果方向不变。第四，交叉点死亡中瓦斯煤尘爆炸 26 例属小计数，且爆炸可能涉及多个作业地点，位置字段只记录伤害发生所在一侧，解释须限定为记录位置。第五，严重伤害定义为 01 死亡与 02 永久失能，03 至 07 与 10 归为非严重，宽口径 01 至 04 的敏感性 S8 显示 56.72% 为较宽负担口径，未调整年龄、工龄、任务类型与报告习惯等混杂。第六，2020 年井下伤害 1 441 例为低点，率趋势已做剔除 2020 年与分段敏感性，不把率下降全部归因于工程干预。第七，数据可能被 MSHA 回溯修订，稳健性依赖 2026 年本地缓存版本，2025 年与 2026 年因记录不完整与报告迟滞未纳入。

政策与管理含义需要审慎表述。位置构成与位置内严重占比应同时报告，只用计数排序会把交叉点排在第三而漏掉其严重占比与死亡占比最高的特征。顶板片帮伤害 63.01% 集中在工作面，提示工作面顶板管理是持续的工程方向，交叉点死亡以瓦斯煤尘爆炸与动力运输为主，提示交叉点的高能运输与通风瓦斯管理值得单独监测。这些只是描述性负担指标的监测提示，不构成干预效果评价或因果结论。公开行政统计的发布方宜同时标注字段编码断点与数据版本，使用者在作长期比较前应先完成字段一致性核查与断点登记。

### 3.5 中国适用性

美国 MSHA 数据与中国矿山事故统计在报告制度、分类与指标口径上不同，本文份额不能外推到中国。可迁移的是三项程序性做法：按位置与采矿方法记录事故地点与方法字段，区分近工作面与交叉点，同时报告位置构成与位置内严重占比。中国矿山安全研究已有按事故类型、行业与严重程度分解的方法基础[14-16]。若要开展类似的位置剖面分析，需先把 MSHA 的位置与采矿方法字段映射到中国矿山事故统计的作业地点与作业方式口径（如工作面、掘进工作面、交叉点、运输巷与井筒等），先在同类矿井做字段一致性核查与编码试填，确认分类边界、统计单元与严重程度口径可对应后再作描述性比较。本文不作数值外推与发生率比较。

## 4 结论

1) 2005—2024 年美国地下矿山井下伤害 55 221 例，最后开放横川 22 765 例（41.23%）与工作面 20 579 例（37.27%）合计 43 344 例（78.49%），井下伤害计数集中于近工作面区域。2) 交叉点 6 091 例（11.03%）严重占比 2.58% 为工作面 1.58% 的 1.632 倍（95% CI 1.352 至 1.970，Bonferroni 校正 p=1.39e-06），死亡占比 1.17% 为六类主要位置最高，位置计数构成与严重占比构成不一致，该对比不是暴露调整后的风险差异。该错位在数值上主要见于煤矿层（煤矿交叉点 2.65% 对工作面 1.53%，金属非金属 1.94% 对 1.92%），在金属非金属中接近零差异，交互检验 p=0.1590 未达显著。3) 位置与事故类别及采矿方法显著关联（V 为 0.1407 与 0.1373），交叉点死亡以瓦斯煤尘爆炸 26 例（36.62%）与动力运输 24 例（33.80%）为主，工作面死亡以顶板垮落 32 例（32.99%）与片帮 26 例（26.80%）为主，顶板片帮伤害 7 247 例中 63.01% 在工作面，采矿方法仅作描述性展开。4) 2000—2024 年每 20 万工时井下伤害率由 12.289 降至 4.444（−63.8%，年变化 −3.96%），2005—2024 年交叉点份额年升 1.053% 而最后开放横川年降 1.525%。位置层无工时分母，结果为描述性负担指标，提示交叉点高能运输与通风瓦斯管理、工作面顶板管理值得持续监测。

## 声明

**伦理声明：** 本文使用美国矿山安全与健康管理局公开汇总统计与事故记录数据，不涉及个人可识别信息，无需伦理审批。

**数据与代码可用性：** 原始数据可从 MSHA 公开数据平台（Accidents 与 MinesProdYearly）获取，本地只读缓存下载日期为 2026-12-26，MSHA 可能对历史记录回溯修订。本文使用的派生数据表、分析脚本、分析计划、结果文件与图件已公开于 GitHub 仓库 https://github.com/wangchengxuanjunhui/msha-underground-location-severity，仓库 docs/data_manifest.md 给出数据与结果文件的 SHA-256 清单。

**利益冲突：** 作者声明无利益冲突。

**基金：** 无基金资助。

**作者贡献：** 杨卫华负责研究设计、方法指导与论文修改，王呈瑄负责数据分析、初稿撰写与图表制作。

**AI使用披露：** 写作过程中使用生成式人工智能辅助语言组织与格式核对，全部数据、分析、引文与结论由作者核验并负责。

## 参考文献

[1] MINE SAFETY AND HEALTH ADMINISTRATION. Mine accidents, injuries, illnesses, employment and production statistics, 2000–2024[DB/OL]. [2026-12-26]. https://www.msha.gov/data-and-reports.

[2] AMOAKO R, BUABA J, BRICKEY A. Identifying risk factors from MSHA accidents and injury data using logistic regression[J]. Mining, Metallurgy & Exploration, 2021, 38(1): 509-527. DOI:10.1007/s42461-020-00347-x.

[3] KAHRAMAN A. What can be known when a mining injury is reported? Temporal availability and severity prediction in 24 years of MSHA records[J]. Applied Sciences, 2026, 16(23): 11851. DOI:10.3390/app162311851.

[4] QUINTERO M F. Analysis of the root causes of fatal injuries in the United States surface mines between 2008 and 2021[D]. Morgantown: West Virginia University, 2023. DOI:10.33915/etd.11674.

[5] BUESSING M, BODEN L I. The impact of contract operations on safety in underground coal mines[J]. Journal of Occupational and Environmental Medicine, 2016, 58(9): 952-956. DOI:10.1097/JOM.0000000000000835.

[6] KNIESNER T J, LEETH J D. Data mining mining data: MSHA enforcement efforts, underground coal mine safety, and new health policy implications[R]. SSRN, 2011. DOI:10.2139/ssrn.1809888.

[7] BURGESS-LIMERICK R. Injuries associated with underground coal mining equipment in Australia[J]. The Ergonomics Open Journal, 2011, 4(1): 62-73. DOI:10.2174/1875934301104010062.

[8] BENNETT J D, PASSMORE D L. Days lost from work due to injuries in U.S. underground bituminous coal mines, 1975–1981[J]. Journal of Occupational Accidents, 1984, 5(4): 265-278. DOI:10.1016/0376-6349(84)90005-1.

[9] NOWROUZI-KIA B, GOHAR B, CASOLE J, et al. A systematic review of lost-time injuries in the global mining industry[J]. Work, 2018, 60(1): 49-61. DOI:10.3233/wor-182715.

[10] HEBERGER J R, WURZELBACHER S J. Mining injuries 2012–2019[J]. Journal of Occupational and Environmental Medicine, 2024, 66(5): e160-e175. DOI:10.1097/jom.0000000000003067.

[11] TARSHIZI E, BUCHE M W, INTI B, et al. Text mining analysis of U.S. Department of Labor's MSHA fatal accident reports for coal mining[J]. Mining Engineering, 2018, 70(4): 43-48. DOI:10.19150/me.8195.

[12] SINHA S, CHUGH Y P. Validation of critical strain technique for assessing stability of coal mine intersections and its potential for development of roof control plans[J]. Journal of Rock Mechanics and Geotechnical Engineering, 2018, 10(2): 380-389. DOI:10.1016/j.jrmge.2017.10.003.

[13] FATTAHI H, GHAEDI H, ARMAGHANI D J. Optimizing underground coal mine safety: leveraging advanced computational algorithms for roof fall rate prediction and risk mitigation[J]. Mining, Metallurgy & Exploration, 2024, 41(6): 2849-2867. DOI:10.1007/s42461-024-01101-3.

[14] 付恩三, 白润才, 刘光伟, 等. “十三五”期间我国煤矿事故特征及演变趋势分析[J]. 中国安全科学学报, 2022, 32(12): 88-94. DOI:10.16265/j.cnki.issn1003-3033.2022.12.0076.
FU Ensan, BAI Runcai, LIU Guangwei, et al. Analysis on characteristics and evolution trend of coal mine accidents in our country during "13th five-year" plan period[J]. China Safety Science Journal, 2022, 32(12): 88-94. DOI:10.16265/j.cnki.issn1003-3033.2022.12.0076.

[15] 焦宇, 马玉蕾, 李显, 等. 我国较大及以上生产安全事故特征及严重程度分析[J]. 中国安全科学学报, 2024, 34(2): 94-102. DOI:10.16265/j.cnki.issn1003-3033.2024.02.0946.
JIAO Yu, MA Yulei, LI Xian, et al. Analysis on characteristics and severity of major work safety accidents in China[J]. China Safety Science Journal, 2024, 34(2): 94-102. DOI:10.16265/j.cnki.issn1003-3033.2024.02.0946.

[16] 张国玮, 贾冬旭, 崔露郁, 等. 基于共现矩阵-Sobol法的顶板事故致灾因素敏感性分析[J]. 中国安全科学学报, 2026, 36(10): 174-183. DOI:10.16265/j.cnki.issn1003-3033.2026.10.0955.
ZHANG Guowei, JIA Dongxu, CUI Luyu, et al. Sensitivity analysis of roof hazard factors based on co-occurrence matrix and Sobol method[J]. China Safety Science Journal, 2026, 36(10): 174-183. DOI:10.16265/j.cnki.issn1003-3033.2026.10.0955.

[17] VON ELM E, ALTMAN D G, EGGER M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies[J]. Journal of Clinical Epidemiology, 2008, 61(4): 344-349. DOI:10.1016/j.jclinepi.2007.11.008.

## 图注

**Figure 1** 2005—2024 年美国地下矿山井下伤害位置构成与年度例数。Panel a shows the annual composition of underground injuries by the eight MSHA location categories from 2005 to 2024, and Panel b shows the annual counts of the working face (FACE), the last open crosscut (LAST OPEN CROSSCUT) and intersections (INTERSECTION).

**Figure 2** 三类主要位置的严重占比与死亡事故类别构成。Panel a shows within-location severe injury shares with Wilson 95% confidence intervals for the eight locations, and Panel b shows the classification composition of fatal injuries at the working face (FACE), the last open crosscut (LAST OPEN CROSSCUT) and intersections (INTERSECTION).

**Figure 3** 2000—2024 年每 20 万工时井下伤害率与 2005—2024 年位置份额年变化。Panel a shows injuries per 200 000 underground work-hours from 2000 to 2024 with the 2020 value marked, and Panel b shows Poisson annual change in location share from 2005 to 2024 with 95% confidence intervals.
