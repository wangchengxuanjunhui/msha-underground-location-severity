# 门 B 对抗自审记录（round-016 候选 1 · 美国地下矿山井下伤害位置构成与位置内严重占比 · 中文投稿稿 v6 初评）

- 日期：2026-12-27
- 审稿对象：`Manuscript_zh_v6_矿业安全与环保.md`（266 行，34,669 字节，21,763 字符，19,370 非空白字符，SHA-256 dcecdb3d6f2125b136b5e505bd9577a04680648a4809707078f8be5b1c4329f4），《矿业安全与环保》中文投稿稿 v6。本记录为候选改投《矿业安全与环保》后的首轮门 B 审稿（v6 初评），审稿时稿件未改。
- 依据：`00_运行手册.md` 第六节、`质量标准.md` 第七节与第八节（门 B 不少于 3 家不同厂商独立作答，指定对抗角色与复核角色，分歧逐条裁决，改后稿件复评至少 2 家含 1 家新厂商确认 P0 清零）。
- 审稿轮次：中文投稿稿 v6 初评，四家厂商独立作答。

## 一、审稿厂商与调用记录

1. 对抗角色 deepseek-v4-pro（DeepSeek API，https://api.deepseek.com/chat/completions）：prompt 16,620 tokens，completion 8,210 tokens（reasoning 6,879），max_tokens 20,000，temperature 0.2，elapsed 66.9 秒，finish stop。提示词 `gateB_zh_v6_prompt_deepseek.txt`（55,734 字节，SHA-256 5f5d568fe8a4031c0721875f611e787e41d35a70ef3212f9adb2fabf99901dca），原始回复 `gateB_zh_v6_deepseek_raw.json`（6,170 字节，SHA-256 9a2e7a7d2862591641baaaef7672089a8a474ad4fa35747be2e7a046838a3223，4,692 字符），文本转存 `gateB_zh_v6_deepseek_text.txt`（5,463 字节，SHA-256 925fa2aae9794a341bffbfc84f830b5f7e78127f06bf105201b00f2a3dce8098）。Verdict = Minor revision (before submission)。
2. 复核角色 Qwen3.6-27B（SiliconFlow，Qwen/Qwen3.6-27B）：prompt 19,531 tokens，completion 4,125 tokens（reasoning 2,980），max_tokens 8,000，temperature 0.2，elapsed 100.4 秒，finish stop。提示词 `gateB_zh_v6_prompt_qwen.txt`（55,863 字节，SHA-256 51a830a7b6f28abdc3df5d0646e6ca052407f3d1587573c91f488d52e4113813），原始回复 `gateB_zh_v6_qwen36_raw.json`（5,334 字节，SHA-256 887943730c62f0e81f3649d93fe60b78712294fa1176271c43b8a048e99d1b2a，4,258 字符），文本转存 `gateB_zh_v6_qwen36_text.txt`（4,668 字节，SHA-256 79169ee786725d66f87f69ce6c220c8b8f4bed20f39db5681f34f2b2a5994d39）。Verdict = Accept (pending standard typesetting and source-file attachment per journal submission protocol)。
3. 独立第三家 glm-4-flash（智谱 API，https://open.bigmodel.cn/api/paas/v4/chat/completions）：prompt 17,030 tokens，completion 906 tokens，max_tokens 8,000，temperature 0.2，elapsed 11.4 秒，finish stop。提示词 `gateB_zh_v6_prompt_zhipu.txt`（55,524 字节，SHA-256 795648c3949ac1b7f965e3bb956aadeafddb7c5cd4a95fa73aa9a5034ec67bfc），原始回复 `gateB_zh_v6_zhipu_raw.json`（5,167 字节，SHA-256 d48f12d22ddbb239ac0850a18e5080a57a228115c65934cc0c00c24abc818759，4,687 字符），文本转存 `gateB_zh_v6_zhipu_text.txt`（4,717 字节，SHA-256 759c0e88d1f84f96ec8589a03b37273e55e9e325cfb5ff001a25c94da8e84aa3）。Verdict = Accept。
4. 额外独立复核 Kimi-K2.6（SiliconFlow，Pro/moonshotai/Kimi-K2.6）：prompt 16,471 tokens，completion 10,197 tokens（reasoning 8,938），max_tokens 12,000，temperature 0.2，elapsed 372.3 秒，finish stop。提示词 `gateB_zh_v6_prompt_kimi.txt`（55,527 字节，SHA-256 8551da592346dee698823f0a166979003b94660d59d5507a8c08da57ccfbc47d），原始回复 `gateB_zh_v6_kimi_raw.json`（5,974 字节，SHA-256 7d9e555f031fd76a0f1d466fe65f76408986b6bddd43616ca3c1e87dba7466cc，4,765 字符），文本转存 `gateB_zh_v6_kimi_text.txt`（5,285 字节，SHA-256 f90f3dd360558c728689ecedb769be4aa9b68e1ac43b63e2580b63387eb19535）。Verdict = Minor revision。
- 四家提示词均含中文 v6 全文、研究摘要、v6 元数据与来源说明、v4 与 v5 修复回顾、期刊要求、四问与核查清单，角色分工不同（对抗、复核、独立第三家、额外独立复核），互不引用。四家均一次调用成功，无截断与重试。
- 构建脚本 `_src/round016_msha_loc/alt_journal_kyhb/build_gateB_zh_v6_prompt.py`，调用脚本 `_src/round016_msha_loc/alt_journal_kyhb/run_gateB_zh_v6_all.py` 与 `_src/round016_msha_loc/run_gateB_zh_v1_vendor.py`，运行日志 `_src/round016_msha_loc/alt_journal_kyhb/gateB_zh_v6_{deepseek,qwen36,zhipu,kimi}_run.log`。

## 二、四问回答摘要

1. 贡献一句话
- DeepSeek：描述性显示美国地下矿山井下伤害计数集中在近工作面而交叉点在六类主要位置中严重与死亡占比最高，由表 1 至表 4 与算术核对支持（55,221 例，严重 893 例，死亡 313 例，交叉点 157/6,091＝2.58%，工作面 325/20,579＝1.58%），计数与严重占比错位属描述性而非因果。
- Qwen3.6-27B：用 2005—2024 年 MSHA 数据给出位置构成与位置内严重与死亡占比的严谨描述性生态映射，量化交叉点的计数与严重度错位，由一致算术与方法警示支持。
- glm-4-flash：对位置构成与严重占比的详细分析，相对原始 MSHA 事故表有实质增量，方法清楚，结论受证据支持。
- Kimi：55,221 例的计数、比例与检验支持核心主张，即计数集中于近工作面而交叉点严重与死亡占比最高，表 1 至表 4 内部一致。

2. 相对最笨合理基准的增量
- DeepSeek：明显强于原始计数表或时间序列，增加 2003—2004 编码断点审计、Wilson 区间、8×2 与 6×2 全局检验、以工作面为参照的 Bonferroni 与 Fisher 比较、logistic 交互检验、率 Poisson 偏移模型、份额 Poisson 趋势与八项预设敏感性，主比较恰当，但效应量小（6×2 Cramér V＝0.0296，8×2 V＝0.0446），稿件基本已如实说明。
- Qwen3.6-27B：显著强于原始计数表，加入 Wilson 区间、Katz 占比比与 Bonferroni 与 Fisher 校正、份额 Poisson 趋势与八项预设敏感性，以工作面为参照并明确区分描述性负担与暴露调整风险，算术与敏感性一致。
- glm-4-flash：远强于原始 MSHA 计数表，含位置间比较、采矿方法与事故类别分析、趋势与关联检验以及两两比较与 logistic 交互检验。
- Kimi：远强于原始位置表，加入 Katz 区间占比比、Bonferroni 与 Fisher 校正 p、矿种分层与 logistic 交互、对数线性与 Poisson 趋势、八项预设敏感性，工作面参照比较恰当并如实说明无位置层工时分母。

3. 结论是否超出证据
- DeepSeek：未写因果、政策绩效、首次或瞒报主张，结论写明非暴露调整与不能外推到中国，唯一偏强措辞是中文摘要「该差异主要见于煤矿」较英文 numerically concentrated 与结论「在数值上主要见于煤矿层」少限定，在不显著交互 p=0.1590 下属轻度过度表述。
- Qwen3.6-27B：未超出证据，位置层无工时分母、不作因果与不跨国外推等边界均已明确。
- glm-4-flash：未超出证据，明确为描述性负担比较，不作暴露调整风险差异解释。
- Kimi：未超出证据，因果语言缺席，煤矿关联软化为数值描述并给交互 p=0.1590，管理含义限于监测提示，不作政策强制或因果效应解释。

4. 目标刊是否接收
- DeepSeek：可送审，属《矿业安全与环保》安全管理与事故分析栏目范围，因该刊已有事故统计先例 [2] 至 [4]，审稿人会要求更清楚的中国矿山安全监测相关性、完整的图表源文件与补充材料包（含表 S1）以及少量措辞与分母说明。
- Qwen3.6-27B：很可能送审，范围与矿山安全监测对口，格式规则遵守严格，审稿人会要求图表源文件附件、标准排版，并可能要求简短说明美国交叉点通风与运输做法与中国差异，稿件已限定不作跨国数值外推。
- glm-4-flash：适合本刊，范围覆盖矿山安全与事故分析，质量高，方法清楚，审稿人会要求充分的数据分析与清楚的结果解释。
- Kimi：格式达标（题名 19 汉字、摘要 438 汉字、约 7,970 字、20 条双语文献、4 表 3 图，源文件待附），范围属事故统计栏目，但审稿人可能要求说明美国数据对中国实践的方法学借鉴相关性、统一六类与八类位置死亡占比表述、确认补充材料表 S1 随投。

## 三、v4/v5 修复保留与压缩回归核查

- P0 清零：4/4 明示无成立 P0（DeepSeek 明示 No P0 remains 与 P0: None，Qwen3.6-27B 明示 No P0 remains，Kimi 明示 No P0 remains 与 P0: None，glm-4-flash 明示 P0: No P0 remains）。
- 煤矿驱动措辞软化与交互 p=0.1590：英文摘要与结论 4/4 FIXED，中文摘要 4/4 确认有交互 p=0.1590 但缺「在数值上」限定（DeepSeek 记 D-P1-1）。
- 表 2 注 Katz 95% CI 未作多重比较校正与 2.2 节 Bonferroni 与 Fisher 说明：4/4 FIXED。
- 表 2 Panel A FACE 参照行：4/4 FIXED（FACE（参照），325，1.58%，1.000）。
- 中文摘要「六类主要位置最高」：4/4 FIXED。
- STROBE 31/31：4/4 FIXED（1.1 节「STROBE适用条目31项已全部报告」）。
- 3 条本刊自引 [2] 至 [4]：4/4 FIXED（双语著录并在引言引用）。
- 参考文献 1 至 20 首现顺序且全部被引：4/4 FIXED。
- 作者顺序、通信作者与第一作者简介：4/4 FIXED（王呈瑄一作，杨卫华二作兼通讯，16263597@cumt.edu.cn）。
- 压缩回归：四家均未见数字或结论回归。Qwen3.6-27B 判 FIXED 并复算 Katz CI（1.632 对应 exp(ln 1.632±1.96×SE) 精确一致）、Bonferroni（5×2.78e-07＝1.39e-06）、Fisher 校正（5×7.50e-07＝3.75e-06）、Wilson 区间、卡方自由度、Poisson 偏移与 S1 至 S8 均与表 1 至表 4 和正文一致。Kimi 判无实质回归，2.3 节以文字替代方法表并保留「方法仅作描述，不作方法间正式比较」，表 4 保留 S3a 与 S3b 拆分，位置层无工时分母与不作因果推断的限定保留在 1.1、1.3、摘要与结论。DeepSeek 判可见文本无数字回归，方法表删去后由 1.2 与 2.3 节充分概括，同时指出 1.1 引用补充材料表 S1 未随文（转投稿流程）。glm-4-flash 判压缩未丢失必要信息或限定（其原文标注 NOT KEPT，按文义为未丢失任何必要信息，按无回归记录）。

## 四、新增问题与逐条裁决

### 采信转 v7 的新增 P1

1. D-P1-1（DeepSeek P1）：中文摘要「该差异主要见于煤矿」未保留 v5「在数值上」限定，与英文摘要 numerically concentrated 及结论第 2) 条「该错位在数值上主要见于煤矿层，交互检验p=0.1590未达显著」不对称，且交互检验 p=0.1590 未达显著。核对：v6 中文摘要 L25 写「该差异主要见于煤矿，交叉点2.65%对工作面1.53%，金属非金属1.94%对1.92%，交互p=0.1590」，结论 L199 写「该错位在数值上主要见于煤矿层，交互检验p=0.1590未达显著」，英文摘要 L31 写 numerically concentrated。裁决：采信转 v7，中文摘要改为「该差异在数值上主要见于煤矿」，保留交互 p=0.1590，与结论和英文摘要一致，不改变任何数字。
2. K-P1-1（Kimi P1，DeepSeek P2-3 同向）：2.1 节 L63 写「交叉点死亡占比1.17%（71例）在八类位置中最高」，与摘要及结论的「六类主要位置最高」表述不一致。核对：OTHER 与 NOT MARKED 死亡占比均为 0.00%，排序结果不变，但口径表述应一致。裁决：采信转 v7，2.1 节改为「在六类主要位置中最高」，不改数字。
3. K-P1-2（Kimi P1）：表 2 Panel B 煤矿列合计 47,251、金属非金属列合计 7,905，各比 47,304 与 7,917 少 53 与 12，为 OTHER 与 NOT MARKED 两行，Panel B 未标注为六类主要位置亦无表注说明差额。核对：18,189+20,011+5,474+1,743+1,419+415＝47,251，2,390+2,754+617+979+460+705＝7,905，差 53 与 12 合计 65 与 OTHER 46 加 NOT MARKED 19 一致。裁决：采信转 v7，表 2 注补 Panel B 为六类主要位置统计，不含 OTHER 与 NOT MARKED（煤矿 53 例，金属非金属 12 例）。

### 转入排版验收与投稿流程备注

4. D-P1-2（DeepSeek P1）：1.1 节引用「补充材料表S1」但 v6 正文未含表 S1。核对：`补充材料_表S1_数据筛选流程_v6.md` 已存在阶段 3 目录，须随投稿包转 DOCX 并作为补充材料附件上传。裁决：不写入稿件，转排版与投稿流程，在投稿包附补充材料表 S1，与期刊要求打包上传图表源文件附件一并办理。
5. Q-P1-1（Qwen3.6-27B P1，pending standard typesetting and source-file attachment）与 DeepSeek 建议第 2 项（Table S1 与完整图表源文件包）：转排版与投稿流程，按《矿业安全与环保》须知重排 5 号字 16 磅行距、三线表、双栏 6 至 8 页并做门 A 逐页目检与门 C，再打包图表源文件附件（以第一作者命名）。

### 不采信

6. Z-P1-1 与 Z-P1-2（glm-4-flash P1）：要求更详细说明局限与偏倚（尤其位置层无工时分母）并加强文献比较与政策含义。核对：3.3 节列五条竞争性解释并写多项局限（含无位置工时分母、能量类型、采矿方法与作业组织、报告口径与编码变化、矿种构成、宽口径未调整混杂），3.2 节逐条与已有文献对照，3.4 节限定为监测提示与不构成因果。按 v3 与 v4 复评对同向意见的既定裁决。裁决：不采信为新增 P1，不重复加段。glm-4-flash P2（增加按采矿方法的伤害率比较与政策讨论）不采信，数据无方法层工时分母，无法计算方法特异率，政策讨论超出证据，3.4 节已限定监测提示。
7. Q-P2-1（Qwen3.6-27B P2）：建议在 3.4 节加一句 MSHA 的 UG_LOCATION_CD 与中国标准（GB/T 21671 或 AQ/T 1083）字段对齐的说明。核对：该两项标准编号与内容未核验，写入有编造风险，3.4 节已写「类似分析需先把MSHA字段映射到中国矿山事故统计口径，先做字段一致性核查与编码试填，再作描述性比较」。裁决：不采信，不新增标准编号引用。

### 采信为 v7 P2 可选项

8. D-P2-1（DeepSeek P2）：2.3 节采矿方法构成以全部 55,221 例为分母（含方法缺失 3,332 例，6.03%），建议写明分母口径，并对 Caving 240 例（3.75%）小计数加提示。核对：34,956/55,221＝63.30%，与表 1 分母一致。裁决：采信为 v7 可选，2.3 节补一句分母含方法缺失与 Caving 小计数提示。
9. D-P2-2（DeepSeek P2）：表 1 或图注补 MSHA 位置代码的中英文映射。核对：v4 曾在表 1 注给中英映射，v6 压缩后表 1 只有英文代码，正文与图注有中英文说明。裁决：采信为 v7 可选，表 1 注补八类位置中文名映射，不改数字。
10. K-P2-2（Kimi P2）：英文摘要「rose 1.053% per year」可能被读作百分点，建议加 relative。核对：中文摘要与表 3 Panel B 为年变化百分比，Poisson 份额模型系数为相对变化。裁决：采信为 v7 可选，英文摘要加 relative。
11. K-P2-1（Kimi P2，补充材料表 S1 可见性）与 D-P1-2 同向，已在第 4 条转投稿流程，不属稿件文本改动。

## 五、分歧与裁决

- Verdict 分歧：DeepSeek 与 Kimi 判 Minor revision (before submission)，Qwen3.6-27B 判 Accept (pending standard typesetting and source-file attachment per journal submission protocol)，glm-4-flash 判 Accept。四家一致确认无成立 P0 且 v4 与 v5 修复保留、压缩未造成数字回归。分歧仅在新增 P1 的采信范围与排版及附件是否列为 P1。
- 裁决：无成立 P0，v6 初评通过。采信三项新增 P1 转 v7：中文摘要补「在数值上」限定（D-P1-1），2.1 节死亡占比表述统一为六类主要位置中最高（K-P1-1），表 2 注补 Panel B 为六类主要位置并说明 OTHER 与 NOT MARKED 的 53 例与 12 例差额（K-P1-2）。排版、门 A、门 C、补充材料表 S1 与图表源文件包转排版验收与投稿流程备注。不采信 glm-4-flash 两项泛化 P1 与 Qwen3.6-27B 一条未核标准编号的 P2。其余采信为 v7 可选 P2（2.3 节分母说明与 Caving 小计数提示、表 1 注中英文位置映射、英文摘要 relative）。
- 口径：中文摘要 438 汉字，题名 19 汉字，word-like 7,970，4 表 3 图，20 条文献含 3 条本刊自引，四家均确认符合期刊字数、题名与文献门槛（Qwen3.6-27B 与 Kimi 特别核对）。

## 六、结论与后续

- 四家 4/4 确认无成立 P0，覆盖 DeepSeek、Qwen3.6-27B、glm-4-flash、Kimi-K2.6 四家不同厂商，满足门 B 至少 3 家不同厂商独立作答与指定对抗与复核角色的要求。
- 下一步：出 `Manuscript_zh_v7_矿业安全与环保.md` 落实 D-P1-1、K-P1-1、K-P1-2 三项采信 P1 与三项可选 P2，同步更新 check_v6_numbers.py、STROBE 清单与数字对账记录（三次改动不改行数则行号不变），复跑 writing_check、gate_text、writing-gate 与 paper_quality_gate，然后请至少 2 家不同厂商（含至少 1 家新厂商）复评确认 P0 清零，随后按《矿业安全与环保》须知重排、门 A 逐页目检、门 C 与图表源文件包，复核在投锁后办理投稿。
