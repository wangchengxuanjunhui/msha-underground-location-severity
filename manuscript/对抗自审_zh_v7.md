# 门 B 对抗自审记录（round-016 候选 1 · 美国地下矿山井下伤害位置构成与位置内严重占比 · 中文投稿稿 v7 复评）

- 日期：2026-12-27
- 审稿对象：`Manuscript_zh_v7_矿业安全与环保.md`（266 行，34,780 字节，21,776 字符，19,409 非空白字符，SHA-256 3687efb207ff321970299c04c92b93d49e02d6293f4a847e7aeea8609ad80682），《矿业安全与环保》中文投稿稿 v7，复评期间稿件未改。
- 依据：`00_运行手册.md` 第六节、`质量标准.md` 第七节与第八节（门 B 改后稿件复评至少 2 家不同厂商且含 1 家新厂商，确认 P0 清零并逐条裁决分歧）。
- 审稿轮次：中文投稿稿 v7 复评，四家不同厂商独立作答，包括 3 家原审厂商与 1 家未参与 v6 初评的新厂商。

## 一、审稿厂商与调用记录

1. 对抗角色 deepseek-v4-pro（DeepSeek API，https://api.deepseek.com/chat/completions，原审厂商）：prompt 17,085 tokens，completion 9,427 tokens（reasoning 7,744），max_tokens 20,000，temperature 0.2，elapsed 82.0 秒，finish stop。提示词 `gateB_zh_v7_prompt_deepseek.txt`（56,977 字节，SHA-256 8158becfd7bc53d29e0bcda1edec59771486ba2c44cb42087e27e93d392ef1b8），原始回复 `gateB_zh_v7_deepseek_raw.json`（7,391 字节，SHA-256 81ac9c12d409461a8cf2e631a6dc2037c454ef616a7734048a36da2e4e68309a，6,088 字符），文本转存 `gateB_zh_v7_deepseek_text.txt`（6,681 字节，SHA-256 2144e9cd14b7688ccf5b18f72e8a4cfb94f5f2d226c470cf5652befbbc979947）。Verdict = Minor revision (before submission)。
2. 复核角色 Qwen3.6-27B（SiliconFlow，Qwen/Qwen3.6-27B，原审厂商）：prompt 20,067 tokens，completion 4,460 tokens（reasoning 3,291），max_tokens 8,000，temperature 0.2，elapsed 107.4 秒，finish stop。提示词 `gateB_zh_v7_prompt_qwen.txt`（57,184 字节，SHA-256 c9bdaf052a916e15ed25be2af0ef061d7fc1664e8378ea62afc0f69b28aad78d），原始回复 `gateB_zh_v7_qwen36_raw.json`（5,486 字节，SHA-256 defc895acb3ea0951df62552dfea35eb65258d069595e38d39fdf02504966ecd，4,469 字符），文本转存 `gateB_zh_v7_qwen36_text.txt`（4,821 字节，SHA-256 485570723d11a2c7a9fbbf16fa806221f132914bf5e1c016918de9d773896ac4）。Verdict = Accept (for submission after typesetting and source-file packaging)。
3. 独立第三家 glm-4-flash（智谱 API，https://open.bigmodel.cn/api/paas/v4/chat/completions，原审厂商）：prompt 17,476 tokens，completion 939 tokens，max_tokens 8,000，temperature 0.2，elapsed 11.1 秒，finish stop。提示词 `gateB_zh_v7_prompt_zhipu.txt`（56,738 字节，SHA-256 f3a88c1b6a51319ef9ef45f5790eb6e5366b2ab1bffd2be02ca7aca7cf21ef83），原始回复 `gateB_zh_v7_zhipu_raw.json`（5,225 字节，SHA-256 e9ec2cff0e3791dddc5a2477ab81d1ef069e7a1bbe4a0c163e631a5c8717ef6d，4,673 字符），文本转存 `gateB_zh_v7_zhipu_text.txt`（4,775 字节，SHA-256 3dcf1f494e0e51b0d5315e1d547153f067ad1daea69fc540129bbb5c6d1d4252）。Verdict = Accept。
4. 新厂商独立复核 ByteDance-Seed/Seed-OSS-36B-Instruct（SiliconFlow，字节跳动，未参与 v6 初评）：prompt 20,292 tokens，completion 2,640 tokens（reasoning 1,226），max_tokens 14,000，temperature 0.2，elapsed 65.0 秒，finish stop。提示词 `gateB_zh_v7_prompt_seed.txt`（57,046 字节，SHA-256 bd105c1335af9a58b04dc2982bd1efaab1839c414ca4427fef0b00078dee09fc），原始回复 `gateB_zh_v7_seed_raw.json`（6,098 字节，SHA-256 6c8b7d4ac75646b09418c7d0ccf03cf7fd53953c0055a9d6f5c52095522431c4，5,108 字符），文本转存 `gateB_zh_v7_seed_text.txt`（5,358 字节，SHA-256 e4ebbdb10d1fd029d255f074cb410c0f5e7e07caa57660900c122fd80899610b）。Verdict = Accept (minor revisions for clarity)。
- 四家提示词均含中文 v7 全文、研究摘要、v7 元数据与 v6 至 v7 修订说明、门禁证据、四问与核查清单，角色分工不同（对抗、复核、独立第三家、新厂商独立复核），互不引用。四家均一次调用成功，无截断与重试。
- 构建脚本 `_src/round016_msha_loc/alt_journal_kyhb/build_gateB_zh_v7_prompt.py`，调用脚本 `_src/round016_msha_loc/alt_journal_kyhb/run_gateB_zh_v7_all.py` 与 `_src/round016_msha_loc/run_gateB_zh_v1_vendor.py`，运行日志 `_src/round016_msha_loc/alt_journal_kyhb/gateB_zh_v7_{deepseek,qwen36,zhipu,seed}_run.log`。

## 二、四问回答摘要

1. 贡献一句话
- DeepSeek：稿件给出跨 2005—2024 年、识别编码断点的位置分层描述，表明交叉点计数第三而严重占比 2.58% 与死亡占比 1.17% 在六类主要位置中最高，表 1 至表 4 与 2.1 至 2.6 节支持这一描述性主张。
- Qwen3.6-27B：基于 MSHA 行政数据的长期描述性生态分析给出位置构成与位置内严重及死亡占比，量化交叉点相对工作面的计数与严重度错位，由一致算术与 8 项预设敏感性支持。
- glm-4-flash：对地下矿山井下伤害位置构成与严重占比做了细致分析，题名清楚，方法合理，结论受证据支持。
- Seed-OSS-36B-Instruct：2005—2024 年井下伤害位置分层描述显示伤害计数集中于近工作面（78.49%），交叉点严重占比 2.58% 与死亡占比 1.17% 最高，有 MSHA 数据、多重比较校正与 8 项敏感性支持。

2. 相对最笨合理基准的增量
- DeepSeek：明显强于原始计数表或时间序列，增加 2000—2004 编码断点识别与窗口依据、Wilson 区间、以工作面为参照的 Bonferroni 与 Fisher 校正比较、矿种分层与交互检验、Poisson 率与份额趋势、8 项预设敏感性与位置层无工时分母的明确说明，主比较恰当。
- Qwen3.6-27B：显著超过原始计数表，加入 Wilson 区间、Bonferroni 与 Fisher 校正严重占比、Poisson 份额趋势、分层 logistic 交互，并限定为描述性比较。
- glm-4-flash：远强于原始 MSHA 计数表，含位置间比较、采矿方法与事故类型分层、率与趋势模型及多项敏感性分析。
- Seed-OSS-36B-Instruct：超过原始计数表之处在于识别编码断点、定义有效窗口、多重比较校正、矿种分层交互、位置与事故类别及采矿方法关联、率与趋势模型与预设敏感性，工作面对照恰当。

3. 结论是否超出证据
- DeepSeek：未发现实质过度表述，稿件反复写明位置比较为描述性而非暴露调整风险差异，煤矿差异写作「在数值上主要见于煤矿」并标注交互 p=0.1590 未达显著，趋势为相对份额趋势。
- Qwen3.6-27B：结论审慎，「该差异在数值上主要见于煤矿」与「交互检验p=0.1590未达显著」恰当地限定了矿种分层结果，无因果、政策强制或首次主张。
- glm-4-flash：未超出证据，明确为描述性结果，不作因果或政策建议。
- Seed-OSS-36B-Instruct：结论基本基于证据，计数与严重度错位、交叉点严重占比最高与煤矿数值集中均有描述性限定和交互不显著的说明，无因果过度表述，管理含义仅为监测提示。

4. 目标刊是否接收
- DeepSeek：该刊栏目含安全管理与事故分析并有事故统计先例，作为描述性负担证据可送审，审稿人会要求核对字数口径与随投稿包提交补充材料及图表源文件。
- Qwen3.6-27B：范围与事故分析及安全监测栏目对口，题名、摘要、关键词、20 条双语文献、4 表 3 图等格式要求均满足，审稿人会要求图表源文件与标准排版，并可能要求说明美国数据对中国矿山安全的方法学借鉴相关性（3.4 节已写）。
- glm-4-flash：适合本刊，范围与质量符合要求，审稿人会要求充分说明局限与含义。
- Seed-OSS-36B-Instruct：与事故统计、安全管理与采矿方法范围一致并满足格式要求，审稿人可能要求说明近工作面定义、位置代码中文映射、Caving 小计数理由与 relative annual rate 术语。

## 三、v7 修订项核验与回归核查

- P0 清零：4/4 明示无成立 P0（DeepSeek 写 No P0 remains 与 P0: None，Qwen3.6-27B 写 No P0 remains，glm-4-flash 写 P0: None，Seed-OSS-36B-Instruct 写 No P0 remains）。
- D-P1-1（中文摘要补「在数值上」限定）：4/4 FIXED，中文摘要现为「该差异在数值上主要见于煤矿」，与英文摘要 numerically concentrated 及结论第 2) 条一致。
- K-P1-1（2.1 节与 3.1 节死亡占比口径统一为六类主要位置最高）：4/4 FIXED，无残留「八类位置中最高」。
- K-P1-2（表 2 注补 Panel B 为六类主要位置并说明差额）：4/4 FIXED，注明煤矿 53 例与金属非金属 12 例，47,304 减 47,251 等于 53，7,917 减 7,905 等于 12，53 加 12 等于 65 等于 OTHER 46 加 NOT MARKED 19。
- D-P2-1（2.3 节分母口径与 Caving 小计数提示）：4/4 FIXED，写明分母为全部 55,221 例，含缺失 3,332 例即 6.03%，Caving 240 例属小计数。
- D-P2-2（表 1 注八类位置中英文映射）：4/4 FIXED。
- K-P2-2（英文摘要 relative annual rate）：4/4 FIXED，写明 1.053% 与 1.525% 为 relative annual rate。
- 回归核查：4/4 未见数字、表格、图件、参考文献、署名或声明回归。DeepSeek 复算位置合计 55,221 等于 22,765 加 20,579 加 6,091 加 2,722 加 1,879 加 1,120 加 46 加 19，43,344 等于 22,765 加 20,579，6 类剔除后合计 55,156，严重 893 与死亡 313 逐行相加一致，157/6,091 等于 2.58%，325/20,579 等于 1.58%，严重占比比 1.632，死亡占比 71/6,091 等于 1.17%、97/20,579 等于 0.47%、111/22,765 等于 0.49%，死亡事故类别百分比 26/71 等于 36.62%、24/71 等于 33.80%、13/71 等于 18.31%、32/97 等于 32.99%、26/97 等于 26.80%、40/111 等于 36.04%，率由 12.289 降至 4.444 等于 63.8%，伤害由 5,426 降至 1,630 等于 70.0%，工时 16.9%，作者顺序、通信邮箱、第一作者简介、442 汉字摘要、19 汉字题名、20 条文献首现顺序与 STROBE 31/31 句均保留。Qwen3.6-27B 复核摘要、正文与表 1 至表 4 所有互查数字与 Wilson 与 Katz 区间、卡方自由度、Bonferroni 与 Fisher 校正、Poisson 与对数线性趋势、敏感性计数均一致、零不符，442 汉字中文摘要与英文摘要严格一一对应。glm-4-flash 与 Seed-OSS-36B-Instruct 确认全部数字、文献 1 至 20、3 条本刊自引、作者顺序与 7,995 word-like 保留。

## 四、新增问题与逐条裁决

### 无成立 P0

4/4 明示无成立 P0，v6 三项采信 P1 与三项可选 P2 在 v7 均判 FIXED。

### 新增 P1 与处理

1. D-P1-1（DeepSeek P1，字数口径需核对）：稿件 word-like 7,995 在 6,000 至 8,000 字内，但非空白字符为 19,409，若编辑部按字符数计会超限，建议办理投稿时确认。核对：该刊须知写「全文 6,000 至 8,000 字」，本地 word-like 口径为汉字加英文数字词元（v7 为 5,518 汉字加 2,477 词元等于 7,995），对应 Word 字数口径而非字符数（不计空格）。裁决：不属稿件正文缺陷，转排版与投稿流程，在排版后的 DOCX 上用 Word 字数复核并在办理投稿时核对投稿系统字数栏口径，必要时在投稿信说明。
2. D-P1-2（DeepSeek P1，随投稿包材料未随正文）：STROBE 31/31、补充材料表 S1、数据与代码清单 SHA-256 与图表源文件 CSV 及 TIF 未出现在正文内联文本中，审稿人无法仅凭正文核对。核对：上述材料已在阶段 3 目录与公开仓库，按该刊须知在投稿时作为附件上传。裁决：转排版与投稿流程，在投稿包附补充材料表 S1、STROBE v7 清单、数据与代码清单与图表源文件附件包（以第一作者命名），不写入正文。
3. Z-P1-1 与 Z-P1-2（glm-4-flash P1）：要求更详细说明局限（尤其位置层无工时分母、采矿方法与组织因素影响）并更充分讨论管理含义与政策含义。核对：3.3 节已列五条竞争性解释与多项局限，含无位置层工时分母、能量类型、采矿方法与作业组织、报告口径与编码变化、矿种构成与宽口径未调整混杂，3.4 节已限定为监测提示、不构成干预效果或因果结论、不作政策绩效推断。裁决：不采信为新增 P1，不重复加段，与 v6 及此前复评对同向意见的裁决一致。

### 采信为可选 P2（不因 P2 改稿）

4. DeepSeek P2 三项：中文摘要「六类主要位置最高」可加「不含小计数 OTHER 与 NOT MARKED」限定，煤炭措辞可再软化，图 2 至图 3 与表 3 注可写明份额趋势为相对份额趋势。核对：六类主要位置口径已在 1.2 与 2.2 节及表 2 注写明，正文 2.1 与 2.2 节已写相对份额趋势与 Poisson 份额模型，2.5 节写明份额年变化为相对变化。裁决：列为可选，v7 不改。
5. Qwen3.6-27B P2 三项：图注补数据来源（如 MSHA Open Government Data, 2000—2024），3.4 节可提中国矿山事故统计体系位置分类差异，英文摘要可写明 Poisson 份额模型。核对：正文已列 Data availability 与公开仓库，图注已有中文题名与年度说明。裁决：列为可选，图注数据来源可在排版时视版面加一行，v7 不改。
6. Seed-OSS-36B-Instruct P2 四项：近工作面需在方法或表 1 注定义，表 2 注可明确 Bonferroni 只校正 p 值，英文摘要 relative annual rate 可改 increased by 1.053% annually，Caving 小计数需说明理由。核对：2.1 节已写「近工作面口径（工作面与最后开放横川合并）43 344例（78.49%）」，表 4 的 S5 行同名。表 2 注已写「Panel A的严重占比比95% CI按Katz对数区间计算，未作多重比较校正」，表 2 Panel A 设「Bonferroni校正p」列。英文摘要 relative 表述为 v6 裁决所采信，与中文「年升 1.053%」及表 3 Panel B 的 Poisson 份额年变化一致。2.3 节写明 Caving 240 例属小计数、方法只作描述且不作方法间正式比较。裁决：列为可选，v7 不改。
7. glm-4-flash P2 两项：更细化的趋势分析与他国启示。数据无位置层工时分母也无法分解为超出已有 8 项敏感性之外的趋势因子，其他国外推已在 3.4 节明确写美国数据不能外推到中国。裁决：不采信，不作为 P2 必改。

## 五、分歧与裁决

- Verdict 分歧：DeepSeek 判 Minor revision (before submission)，Qwen3.6-27B 判 Accept (for submission after typesetting and source-file packaging)，Seed-OSS-36B-Instruct 判 Accept (minor revisions for clarity)，glm-4-flash 判 Accept。四家一致确认无成立 P0，v7 六项修订全部 FIXED，且无数字回归。
- 裁决：无成立 P0，v7 复评通过。P0 清零由 4/4 确认，其中含 1 家新厂商（字节跳动 Seed-OSS-36B-Instruct），满足质量标准第八节改后稿件复评至少 2 家含 1 家新厂商的要求。DeepSeek 两项 P1 均属字数口径与投稿包附件流程，转排版与投稿流程处理并写明理由，不属正文 P1 未改。glm-4-flash 两项泛化 P1 不采信，与 v6 同向裁决一致。其余 P2 全部为可选，不作为投稿时必须改项。
- 口径：题名 19 汉字，中文摘要 442 汉字即非空白 723 字符，word-like 7,995，关键词 6 个，20 条文献含 3 条本刊自引 [2] 至 [4]，4 表 3 图，作者王呈瑄第一作者、杨卫华第二作者兼通信作者，通信邮箱 16263597@cumt.edu.cn，第一作者简介 100 字以内。

## 六、结论与后续

- 四家 4/4 确认无成立 P0，覆盖 DeepSeek、Qwen3.6-27B、glm-4-flash、Seed-OSS-36B-Instruct 四家不同厂商，其中 1 家新厂商为本稿首次参与门 B 审稿，满足门 B 复评要求。
- 后续：按《矿业安全与环保》须知排版（正文 5 号字、16 磅固定行距、双栏 6 至 8 页、三线表、图表源文件附件包），做门 A 逐页目检与门 C 机械检查，复核在投锁后办理投稿。投稿包附补充材料表 S1、STROBE v7 清单、数据与代码清单与三张 600 dpi 图件源文件，并在排版后 DOCX 上用 Word 字数复核。
