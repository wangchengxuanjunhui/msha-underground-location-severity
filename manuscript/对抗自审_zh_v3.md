# 门 B 对抗自审记录（round-016 候选 1 · 美国地下矿山井下伤害位置构成与位置内严重占比 · 中文投稿稿 v3 复评）

- 日期：2026-12-26
- 审稿对象：`Manuscript_zh_v3_中国安全科学学报.md`（297 行，43,323 字节，26,025 字符，22,743 非空白字符，SHA-256 579598cd5650da0f1b7fccbe89cca8df434345369c1e88bed23b1e9bdf300058），《中国安全科学学报》中文投稿稿 v3。v3 相对 v2 落实门 B 初评两项 P0、六项 P1 与四项 P2（改动 21 行，行号不变），本记录为候选第二次门 B 审稿（v3 复评）。
- 依据：`00_运行手册.md` 第六节、`质量标准.md` 第七节与第八节。复评须至少 2 家厂商含 1 家与原审不同厂商确认 P0 清零，本记录四家厂商独立作答，其中 Qwen3.6-27B 为初评三家（DeepSeek、智谱 GLM、Kimi）之外的新增厂商。
- 审稿轮次：中文投稿稿 v3 复评，四家厂商独立作答。

## 一、审稿厂商与调用记录

1. 对抗角色 deepseek-v4-pro（DeepSeek API，https://api.deepseek.com/chat/completions）：prompt 19,483 tokens，completion 9,034 tokens（reasoning 7,273），max_tokens 20,000，temperature 0.2，elapsed 159.5 秒，finish stop。首次以 max_tokens 12,000 调用于 P2-4 复核段被截断（finish length，原始回复 `gateB_zh_v3_deepseek_raw_finish_length_12000.json`，4,031 字节，SHA-256 d87b9aaf…903e4ad，日志 `gateB_zh_v3_deepseek_run_truncated_12000.log`），以 max_tokens 20,000 重跑一次成功，未无限重试。提示词 `gateB_zh_v3_prompt_deepseek.txt`（64,318 字节，SHA-256 589b38441a7f6c2ce86f14f9f18c85ad6b222912bac774008d6f79745633f883），原始回复 `gateB_zh_v3_deepseek_raw.json`（7,721 字节，SHA-256 8cfadf9c218da27d4c71a39f404401730bd2d55668ae2c600188de20b118ccf5，6,534 字符），文本转存 `gateB_zh_v3_deepseek_text.txt`（6,999 字节，SHA-256 a3ab375871a1bc07da36b66c40d4d3fd87440de7d3941d090508cea10e5dc70a）。Verdict = Minor revision (before submission)。
2. 复核角色 Qwen3.6-27B（SiliconFlow，Qwen/Qwen3.6-27B，新增厂商）：prompt 22,638 tokens，completion 4,792 tokens（reasoning 3,735），max_tokens 8,000，temperature 0.2，elapsed 129.2 秒，finish stop。提示词 `gateB_zh_v3_prompt_qwen.txt`（64,238 字节，SHA-256 b59e5ed7bbc842872b185b6e7c20718b1808ecb1fffcd51155cd0c87a4eb5dbf），原始回复 `gateB_zh_v3_qwen36_raw.json`（5,054 字节，SHA-256 b7c389d937e2e898ea9ba5c6a2588a6ca7cb76bea2326d64c2975eba054b77cf，3,895 字符），文本转存 `gateB_zh_v3_qwen36_text.txt`（4,383 字节，SHA-256 0d2effc7ab34cdd5dab6ab230b025d5ea298297687f7b40bc37802f7870aa033）。Verdict = Accept (pending typesetting compliance)。
3. 独立第三家 glm-4-flash（智谱 API，https://open.bigmodel.cn/api/paas/v4/chat/completions）：prompt 19,544 tokens，completion 884 tokens，max_tokens 8,000，temperature 0.2，elapsed 18.1 秒，finish stop。提示词 `gateB_zh_v3_prompt_zhipu.txt`（63,933 字节，SHA-256 3af69dbca303874d9665054ea4fbd559cda79acb937b63870b16cc3d662f273a），原始回复 `gateB_zh_v3_zhipu_raw.json`（4,620 字节，SHA-256 edd666b30947198bd0a0411da4776ce089fe9945a1749e90e9057ddb1f8fc3c0，4,129 字符），文本转存 `gateB_zh_v3_zhipu_text.txt`（4,162 字节，SHA-256 e48ec3061b89be5edbc34393cd03048b27410c8fd528aa70a31622feb40c84b6）。Verdict = Accept。
4. 额外独立复核 Kimi-K2.6（SiliconFlow，Pro/moonshotai/Kimi-K2.6）：prompt 19,348 tokens，completion 14,178 tokens（reasoning 12,595），max_tokens 10,000，temperature 0.2，elapsed 502.9 秒，finish stop。提示词 `gateB_zh_v3_prompt_kimi.txt`（64,147 字节，SHA-256 e0e98db09b522cdc86a86a4f3e3dd7988abcee3f44924b92a634dfea08f4934e），原始回复 `gateB_zh_v3_kimi_raw.json`（7,722 字节，SHA-256 d3f01639f17e865303ceee75910b5f84e4dfa4a9c083cafca7ec073b08accc23，6,278 字符），文本转存 `gateB_zh_v3_kimi_text.txt`（6,987 字节，SHA-256 e1f2f47f14a99b4efdd8a2a69011e969660548f82655e26efbf772d4299b0c97）。Verdict = Minor revision (before submission)。
- 四家提示词均含中文 v3 全文、研究摘要、v3 修订说明、期刊规范与四问及初评核验要求，角色分工不同（对抗、复核、独立第三家、额外独立复核），互不引用。
- 构建脚本 `_src/round016_msha_loc/build_gateB_zh_v3_prompt.py`，调用脚本 `_src/round016_msha_loc/run_gateB_zh_v3_all.py` 与 `run_gateB_zh_v1_vendor.py`，运行日志 `_src/round016_msha_loc/gateB_zh_v3_{deepseek,qwen36,zhipu,kimi}_run.log`，元数据脚本 `_meta_gateB_v3.py`。

## 二、四问回答摘要

1. 贡献一句话
- DeepSeek：给出美国地下矿山井下伤害位置构成与位置内严重占比、死亡占比的描述性生态测量，识别 2003—2004 年 UG_LOCATION_CD 编码断点，并显示交叉点例数排第三而严重与死亡负担最高，表 1、表 3 与表 5 支持该主张。
- Qwen3.6-27B：用经核验的 MSHA 数据系统量化位置构成与位置内严重及死亡占比，表 1 至表 5 与 8 项预设敏感性直接支持描述性负担映射，未过度主张。
- glm-4-flash：对美国地下矿山位置构成与位置内严重占比做了详细分析，较原始 MSHA 事故表有实质增量。
- Kimi：给出长窗口位置构成、位置内严重占比与死亡机制构成的生态剖面，证据由计数、Wilson 区间、卡方检验与敏感性分析支持。

2. 相对最笨合理基准的增量
- DeepSeek：明显强于原始计数与严重占比表，增加编码断点识别并把主窗口收敛到 2005—2024 年，另有 Wilson 区间、与工作面比较的 Bonferroni 校正严重占比比、矿种分层与交互检验、工时率趋势、Poisson 位置份额趋势与 8 项预设敏感性，主比较恰当且明示不当作暴露调整风险。
- Qwen3.6-27B：显著强于原始计数表，包含 Wilson 区间、Bonferroni 校正严重占比比、Poisson 份额趋势与 2000—2004 年编码断点处理。
- glm-4-flash：显著强于原始 MSHA 计数表，含卡方、Cramér V、Wilson 区间与 Poisson 回归。
- Kimi：明显强于原始表，增加正式比较与不确定性量化，使百分比成为可检验、可复现的证据。

3. 结论是否超出证据
- DeepSeek：未超出因果、政策优先或首次主张，错位定义为计数构成与严重占比构成对比，监测句克制。DeepSeek 唯一指出的遗漏是摘要与结论未写交叉点升高主要由煤矿驱动。
- Qwen3.6-27B：未发现过度主张，全文坚持描述性负担指标与非暴露调整风险差异表述。
- glm-4-flash：未超出证据。
- Kimi：未超出证据，因果语言缺席，监测建议措辞谨慎。

4. 目标刊是否接收
- DeepSeek：可送审，审稿人会要求双栏 7 至 8 页合规、第一作者非本科在读证明、加强美国数据对中国读者的相关性框架与摘要和结论补矿种限定。
- Qwen3.6-27B：范围对口，审稿人会要求排版后确认 7 至 8 页限制、核验公开仓库可访问性、可补中英文位置术语对照。
- glm-4-flash：可能送审，审稿人可能要求进一步说明中国可迁移性与描述性分析的局限。
- Kimi：范围允许国际研究，3 条本刊自引与 3.5 节提供衔接，审稿人会要求引言更直接写明美国数据对中国矿山安全研究的价值、压缩表格以满足 7 至 8 页限制。

## 三、初评问题复核（P0 清零与 P1/P2 落实情况）

- P0 清零：DeepSeek 明示 No P0 remains，Qwen3.6-27B 明示 P0: None，glm-4-flash 明示 No P0 remains，Kimi 明示 No P0。4/4 确认无成立 P0，含与原审三家不同厂商 Qwen3.6-27B，满足至少 2 家含 1 家与原审不同厂商确认 P0 清零。
- P0-1 题名与主张收窄到位置层：4/4 FIXED。四家均引用中文题名改为位置构成与位置内严重占比与 L41「采矿方法维度仅作描述性展开，不比较方法间严重度差异，也不主张方法层严重度错位」等原文。
- P0-2 摘要压缩：4/4 FIXED。中文摘要 407 非空白字符 231 汉字，英文摘要 296 词，四要素完整。
- P1-1 严重占比比：4/4 FIXED。全文无「风险比」与「RR=」，表 3 Panel A 表头为「严重占比比（对工作面）」。
- P1-2 结论监测句：4/4 FIXED。结论第 4) 条为「提示交叉点高能运输与通风瓦斯管理、工作面顶板管理值得持续监测」，与 3.4 节机制一致。
- P1-3 公开仓库：4/4 FIXED。L242 写明 GitHub 链接。
- P1-4 表 2 注：4/4 FIXED。表 2 注写明方法列变化受小计数与缺失编码影响，仅作描述。
- P1-5 中国可迁移性：4/4 FIXED。3.5 节补 MSHA 字段到中国矿山事故统计作业地点与作业方式口径映射段并写明不作数值外推与发生率比较。
- P1-6 排版页数：3/4 PENDING 转入排版验收，glm-4-flash 记已转入排版阶段，实质一致，无厂商认为文本内有页数缺陷。
- P2-1 非暴露调整说明：4/4 FIXED，摘要结论、1.3 与结论第 2) 条均有。
- P2-2 STROBE 13c：4/4 FIXED，补充材料表 S1 在 1.1 引用，STROBE 已声明。DeepSeek 记 PARTIAL 只因正文未见 31/31 字样，属清单文件信息，非稿件缺陷。
- P2-3 S5 与 S8 动机：4/4 FIXED，1.2 写明近工作面合并与 01 至 04 宽口径动机。
- P2-4 小基数提示：4/4 FIXED，2.5 节与表 4 注写明竖井与斜井基数较小。
- 本刊自引与参考文献：4/4 确认 [14] 至 [16] 3 条本刊自引保留，17 条参考文献按正文首现顺序 1 至 17 排列，满足 10 条以上要求。
- 数字核验：DeepSeek 逐项算术核对未发现实质矛盾（表 1 与表 2 行和 55 221、严重 893、死亡 313、煤矿 47 304 加金属非金属 7 917、157/6 091 等于 2.58%、325/20 579 等于 1.58%、比值 1.632、111/22 765 等于 0.49%、97/20 579 等于 0.47%、Bonferroni p 为 5 倍原始 p、率变幅 −63.8%、顶板片帮 7 247 等于 5 762 加 1 485 与 63.01% 等于 4 566/7 247），Kimi 算术核对通过，Qwen3.6-27B 与 glm-4-flash 判数字自洽。

## 四、新增问题与逐条裁决

### 采信转 v4 的新增 P1

1. D-P1-1 交叉点错位的煤矿驱动限定未进摘要与结论（DeepSeek P1）。核对：3.3 与 3.4 节写明合并结果中的交叉点错位主要由煤矿驱动、外推应限定在以煤矿为主的井下矿山，表 3 Panel B 给出煤矿交叉点 2.65% 对工作面 1.53%、金属非金属交叉点 1.94% 对工作面 1.92%（交互似然比卡方 7.95，p=0.1590），但中文摘要结论与结论第 2) 条只写「六类主要位置中交叉点严重占比与死亡占比最高」，未带矿种限定。裁决：采信为 v4 P1，摘要结论与结论第 2) 条补煤矿驱动限定与金属非金属接近零差异，并同步 check_numbers 与英文摘要。
2. K-P1-2 引言缺少中国相关性的明确一句（Kimi P1）。核对：3.5 节已有中国口径映射段，引言末段 L41 只写研究为描述性生态分析。裁决：采信为 v4 P1，引言末段补一句程序性定位，说明位置与作业方式口径对国内矿山事故统计位置分解的参照价值，与 3.5 节呼应，不写数值外推与发生率比较。
3. K-P1-3 表 3 Panel A 未列 Fisher 精确检验 p（Kimi P1）。核对：2.2 节报告交叉点对工作面 Fisher 校正 p=3.75e-06，表 3 Panel A 只有 2×2 卡方 p 与 Bonferroni p 两列，阶段 2 `results_stage2.json` 的 `pairwise_vs_face_5_main` 含 fisher_p 与 p_fisher_bonferroni_5 字段（交叉点 7.50e-07 与 3.75e-06，其余三类校正后均为 1.000，最后开放横川 0.1643）。裁决：采信为 v4 P1，表 3 Panel A 增列 Fisher 校正 p 或表注给全 5 类数值，数字取自阶段 2 结果文件。

### 转为流程备注不作为稿件缺陷

4. D-P1-2 第一作者非本科在读证明（DeepSeek P1，属接受风险而非文本缺陷）。核对：按 2026-12-26 用户令该刊限制本科在读一作时采用杨卫华一作、王呈瑄二作加通讯，已在目标刊推荐与 PENDING 记录。裁决：不写入稿件正文，投稿时按编辑流程说明。
5. D-P1-3、Q-P1-1 与 K-P1-1 排版页数（DeepSeek、Qwen3.6-27B、Kimi P1）。裁决：与初评 P1-6 合并，转入下一阶段双栏 7 至 8 页排版验收。

### 不采信

6. Z-P1-1 与 Z-P1-2（glm-4-flash P1）要求进一步说明描述性分析的局限与政策含义、补位置严重占比差异原因的更详细讨论。核对：3.4 节已有七项局限，3.3 节已按位置给出死亡事故类别构成与能量类型机制讨论。裁决：不采信为新增 P1，已覆盖，不重复加段，无新证据可增。

### 采信为 v4 P2

7. D-P2-1 严重占比比 95% CI（DeepSeek P2）。阶段 2 结果只有 Fisher 与卡方 p 无占比比区间，v4 可选按 Katz 对数区间补算并写入表 3 或表注，须同步 check_numbers。
8. D-P2-2 数据版本或哈希（DeepSeek P2）。v4 在数据与代码可用性补 MSHA 下载日期与仓库内数据文件 SHA-256 清单。
9. D-P2-3 Cramér V 效应量解释（DeepSeek P2）。v4 在 2.2 或表 3 注补一句 V 较小提示大样本 p 值不宜过读。
10. D-P2-4 「国年」措辞（DeepSeek P2）。核对：v3 稿 L41 与 1.1 沿用 round-015 模板写「以国年与国年-位置为分析单元」与「按国年连接」，对美国单国数据易生歧义。裁决：v4 改为「年度」与「年度-位置」。
11. K-P2-1 STROBE 31/31 正文写明（Kimi P2）。v4 可在 1.1 STROBE 句补已按 31 项适用条目全部报告或说明清单随补充材料提交。
12. Q-P2-2 中英术语一致性（Qwen3.6-27B P2）。v4 核对图注与表头 working face 与 FACE、last open crosscut 与最后开放横川 的统一。
13. Q-P2-1 仓库可访问性。已在 v3 同步后经匿名 HTTP 200 与 tree 回读核验，不改稿。

## 五、分歧与裁决

- Verdict 分歧：DeepSeek 与 Kimi 判 Minor revision (before submission)，Qwen3.6-27B 判 Accept (pending typesetting compliance)，glm-4-flash 判 Accept。四家一致确认无成立 P0，一致确认 P0-1、P0-2、P1-1 至 P1-5 与 P2-1 至 P2-4 落实，分歧只在新增 P1 的采信范围与排版页数是否列 P1。
- 裁决：无成立 P0，P0 清零成立。采信 D-P1-1、K-P1-2 与 K-P1-3 三项新增 P1 转入 v4，D-P1-2 记投稿流程备注，排版页数与 P1-6 合并转入排版验收，Z-P1-1 与 Z-P1-2 不采信，其余采信为 v4 可选 P2。
- 摘要口径：四家均确认中文 407 非空白字符 231 汉字与英文 296 词符合约 400 字与约 300 词要求。

## 六、结论与后续

- 四家 4/4 确认无成立 P0，含与原审三家不同厂商 Qwen3.6-27B，满足「至少 2 家含 1 家与原审不同厂商确认 P0 清零」。
- 下一步：出 `Manuscript_zh_v4_中国安全科学学报.md` 落实 D-P1-1、K-P1-2、K-P1-3 与 P2 可选项（含「国年」改「年度」），更新 check_numbers、STROBE、Numbers_traceability 与公开仓库，复跑 writing_check、gate_text、writing-gate 与 paper_quality_gate，再由至少 2 家厂商复评确认无新增 P0，随后按《中国安全科学学报》双栏 7 至 8 页排版，做门 A 逐页目检与门 C 机械检查，再按 PENDING 办理作者信息页、版权协议签署与投稿。
