# 门 B 对抗自审记录（round-016 候选 1 · 美国地下矿山井下伤害位置构成与位置内严重占比 · 中文投稿稿 v4 复评）

- 日期：2026-12-26
- 审稿对象：`Manuscript_zh_v4_中国安全科学学报.md`（297 行，44,874 字节，26,945 字符，23,558 非空白字符，SHA-256 124103101cc288fb9e582f4b869c7e048adfc199615fc76b44154cce014385d3），《中国安全科学学报》中文投稿稿 v4。v4 相对 v3 落实门 B v3 复评裁决的三项新增 P1（D-P1-1、K-P1-2、K-P1-3）与六项 P2（D-P2-1 至 D-P2-4、K-P2-1、Q-P2-2），改动 20 行，行号不变，本记录为候选第三次门 B 审稿（v4 复评）。
- 依据：`00_运行手册.md` 第六节、`质量标准.md` 第七节与第八节。复评须至少 2 家厂商含 1 家与原审不同厂商确认无新增 P0，本记录四家厂商独立作答，其中 Qwen3.6-27B 为初评三家（DeepSeek、智谱 GLM、Kimi）之外的新增厂商，四家均参与 v3 复评。
- 审稿轮次：中文投稿稿 v4 复评，四家厂商独立作答。

## 一、审稿厂商与调用记录

1. 对抗角色 deepseek-v4-pro（DeepSeek API，https://api.deepseek.com/chat/completions）：prompt 20,868 tokens，completion 10,865 tokens（reasoning 9,148），max_tokens 20,000，temperature 0.2，elapsed 176.1 秒，finish stop。提示词 `gateB_zh_v4_prompt_deepseek.txt`（68,076 字节，SHA-256 b304da2b2a0d7bce98e0423dd6e343bce4e7c3974be7a909184a02a9bd86ab68），原始回复 `gateB_zh_v4_deepseek_raw.json`（7,808 字节，SHA-256 95431c517ac4621a2d64b12ed16863b1d782969a90d059fc2269b231ab43fe2e，6,304 字符），文本转存 `gateB_zh_v4_deepseek_text.txt`（7,095 字节，SHA-256 b2d30b0674e690060633dca0dae3a6443c1a8b11b6d5f0080aec11ae7e9a7308）。Verdict = Minor revision (before submission)。
2. 复核角色 Qwen3.6-27B（SiliconFlow，Qwen/Qwen3.6-27B，新增厂商）：prompt 24,229 tokens，completion 5,408 tokens（reasoning 4,059），max_tokens 8,000，temperature 0.2，elapsed 142.2 秒，finish stop。提示词 `gateB_zh_v4_prompt_qwen.txt`（68,018 字节，SHA-256 08b120ae59769fad8740bef74c3239ec83b5fa16371240bb4762e2853d76ecba），原始回复 `gateB_zh_v4_qwen36_raw.json`（5,725 字节，SHA-256 4aef2d46fd18855a5262d3b3bddf00bb4997c3987148c02710c69095306e1702，4,357 字符），文本转存 `gateB_zh_v4_qwen36_text.txt`（5,054 字节，SHA-256 a89bca3da3f7ecb5685b206ae311fcdce7f53246ee46b6e6dcca5d5b1508a644）。Verdict = Accept (pending typesetting and administrative submission steps)。
3. 独立第三家 glm-4-flash（智谱 API，https://open.bigmodel.cn/api/paas/v4/chat/completions）：prompt 20,966 tokens，completion 837 tokens，max_tokens 8,000，temperature 0.2，elapsed 19.5 秒，finish stop。提示词 `gateB_zh_v4_prompt_zhipu.txt`（67,699 字节，SHA-256 4e0b3ba9f73c660a25770f91191d0747b194e1dd2d61f10194e3d500e414710a），原始回复 `gateB_zh_v4_zhipu_raw.json`（4,379 字节，SHA-256 5f3fdddf11337c8678e13fc1014112bb1e8d69835a459b70d63be4b717ea0fea，3,891 字符），文本转存 `gateB_zh_v4_zhipu_text.txt`（3,924 字节，SHA-256 d668434acfcc5c904c470af65fdb4a5789a13b2f5bbb929f74361fb1756a99b8）。Verdict = Accept。
4. 额外独立复核 Kimi-K2.6（SiliconFlow，Pro/moonshotai/Kimi-K2.6）：prompt 20,727 tokens，completion 14,602 tokens（reasoning 12,830），max_tokens 12,000，temperature 0.2，elapsed 478.3 秒，finish stop。提示词 `gateB_zh_v4_prompt_kimi.txt`（67,865 字节，SHA-256 8463ea0082e662a4aaa5daceb9f3336a74705395de838c97f267f74aab821f25），原始回复 `gateB_zh_v4_kimi_raw.json`（8,045 字节，SHA-256 cd9ace27b27c63fe31cd56726309b0ae067d8cb95beab32d8daaa9100d2fed47，6,505 字符），文本转存 `gateB_zh_v4_kimi_text.txt`（7,345 字节，SHA-256 31e707a9318b6c98785adc75d55074d32882517a3dd32b8f545a51668c6c5820）。Verdict = Minor revision (before submission)。
- 四家提示词均含中文 v4 全文、研究摘要、v4 修订说明、期刊规范与四问及 v3 复评核验要求，角色分工不同（对抗、复核、独立第三家、额外独立复核），互不引用。四家均一次调用成功，无截断与重试。
- 构建脚本 `_src/round016_msha_loc/build_gateB_zh_v4_prompt.py`，调用脚本 `_src/round016_msha_loc/run_gateB_zh_v4_all.py` 与 `run_gateB_zh_v1_vendor.py`，运行日志 `_src/round016_msha_loc/gateB_zh_v4_{deepseek,qwen36,zhipu,kimi}_run.log`，元数据脚本 `_meta_gateB_v4.py`。

## 二、四问回答摘要

1. 贡献一句话
- DeepSeek：对美国地下矿山 2005—2024 年井下伤害位置构成与位置内严重及死亡占比的描述性生态分析，含 2005 年前编码断点审计、煤矿与金属非金属分层与趋势模型，结论由表 1 至表 5 与 8 项敏感性支持。
- Qwen3.6-27B：用经核验的 MSHA 记录计数、Wilson 与 Katz 区间及预先规定的编码断点窗口限定，给出系统且对敏感性稳健的位置特异负担生态映射，未过度主张。
- glm-4-flash：对位置构成、严重占比、编码断点与位置-方法-事故类别联合剖面的详细生态分析，相对原始 MSHA 计数表有实质增量。
- Kimi：55 221 例的计数、Wilson 区间、Katz 占比比区间、矿种分层与 8 项敏感性的证据链一致支持近工作面计数集中与交叉点严重与死亡占比最高的核心主张。

2. 相对最笨合理基准的增量
- DeepSeek：明显强于原始计数表，增加 Wilson 区间、8×2 与 6×2 检验、以工作面为参照的 Bonferroni 与 Fisher 比较、Katz 95% 区间、Poisson 偏移趋势模型、编码断点依据与 8 项预设敏感性，主比较是恰当的描述性比较，局限为缺位置层工时分母。
- Qwen3.6-27B：显著强于原始计数表，引入位置内严重占比、以工作面为参照的严重占比比与 Bonferroni 与 Fisher 校正、矿种分层与 8 项确定性敏感性，且反复明示不当作暴露调整风险。
- glm-4-flash：显著强于原始 MSHA 计数表，含卡方、Cramér V、Poisson 回归等完整分析。
- Kimi：远强于原始位置表，加入位置内严重与死亡占比、Katz 区间、多重校正、矿种分层与交互似然比检验、工时为偏移的长期趋势与预设敏感性。

3. 结论是否超出证据
- DeepSeek：多数结论受局限约束，未写因果、政策优先、首次或瞒报主张，唯一近过度主张是「主要由煤矿驱动」与「mainly coal-driven」，因形式交互检验 p=0.1590 不显著，驱动措辞暗示未获统计支持的效应修饰。
- Qwen3.6-27B：未超出证据，全文坚持描述性负担指标与非暴露调整风险差异，并用交互 p=0.1590 约束煤矿驱动表述，建议在结论加注交互检验未达显著。
- glm-4-flash：未超出证据，研究明确为描述性，不作因果或政策主张。
- Kimi：未超出证据，因果语言缺席，煤矿驱动限定与非显著交互 p=0.1590 及金属非金属接近零差异并列，建议软化驱动措辞。

4. 目标刊是否接收
- DeepSeek：可送审，主题对口职业危害识别与安全统计，范围不限制地域，三篇本刊自引与中国口径段提供联系，审稿人会要求 7 至 8 页排版合规、第一作者身份核验与矿山驱动措辞软化。
- Qwen3.6-27B：范围对口，主要要求双栏排版后确认 7 至 8 页限制，方法学上可能需要一句美国行政数据对中国安全实践相关性的说明，3.5 节已覆盖。
- glm-4-flash：可能送审并接受范围，质量符合期刊期望。
- Kimi：范围对口，但 7 至 8 页硬上限是实质接受风险，双栏后五表三图与密集正文几乎必然超过 8 页，必要时将表 5 移补充材料并压缩讨论，另需加强中国读者相关性论证。

## 三、v3 复评问题复核（P0 清零与 P1/P2 落实）

- P0 清零：4/4 明示无成立 P0（DeepSeek 明示 No P0 remains 与 P0: None，Qwen3.6-27B 明示 No P0 remains 与 P0: None，Kimi 明示 No P0 remains 与 P0: None，glm-4-flash 明示 P0: None identified），含与原审三家不同厂商 Qwen3.6-27B，满足至少 2 家含 1 家与原审不同厂商确认 P0 清零。
- D-P1-1 煤矿驱动限定：4/4 FIXED。四家均引中文摘要「该错位主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零差异（1.94%对1.92%）」、英文摘要「interaction p=0.1590」与结论第 2) 条同款限定。
- K-P1-2 引言中国口径参照句：4/4 FIXED。四家均引 L41「MSHA 的位置与采矿方法字段口径也可为国内矿山事故统计按作业地点与作业方式分解提供程序性参照，具体映射边界见 3.5 节」。
- K-P1-3 表 3 Panel A Fisher 校正 p 列：4/4 FIXED。交叉点 3.75e-06、最后开放横川 0.1643、其余三类 1.000，表 3 注写明为 5 次 Bonferroni 校正的 Fisher 精确检验 p。
- D-P2-1 Katz 95% CI：4/4 FIXED。五类占比比区间写入表 3 Panel A、2.2 节与结论第 2) 条，表 3 注写明按 Katz 对数区间计算。
- D-P2-2 下载日期与哈希清单：4/4 FIXED。L242 写明本地只读缓存下载日期 2026-12-26、MSHA 可能回溯修订与仓库 docs/data_manifest.md 的 SHA-256 清单。
- D-P2-3 Cramér V 效应量解释：4/4 FIXED。2.2 节与表 3 注均写两个 V 较小与大样本 p 值不宜过度解读。
- D-P2-4 年度措辞：4/4 FIXED。L35 与 L41 改「按年度连接」与「以年度与年度-位置为分析单元」，全文无「国年」残留。
- K-P2-1 STROBE 31/31：4/4 FIXED。L47 写明按 STROBE 声明的适用条目 31 项已全部报告，核对清单随补充材料提交。
- Q-P2-2 中英术语一致性：4/4 FIXED。表 1 注 L89 给中英名称映射，图 1 与图 2 图注 L293、L295 补 FACE、LAST OPEN CROSSCUT 与 INTERSECTION 原始编码。
- v1 修复无回归：4/4 确认题名与位置层主张未变、采矿方法仍仅描述、中文摘要约 400 字与英文 303 词、全文无「风险比」与 RR=、结论第 4) 条监测句、公开仓库链接、表 2 小计数注、3.5 节中国映射段均保持，3 条本刊自引 [14] 至 [16] 与 17 条参考文献首现顺序一致。
- 数字算术核对：Qwen3.6-27B 逐项核对计数、Wilson 与 Katz 区间、卡方自由度、Bonferroni 与 Fisher 校正 p、对数线性与 Poisson 趋势、敏感性算术，判全部一致。DeepSeek 与 Kimi 未发现数字矛盾。glm-4-flash 判数字自洽。

## 四、新增问题与逐条裁决

### 采信转 v5 的新增 P1

1. D-P1-1（DeepSeek P1，Qwen3.6-27B P2-1 与 Kimi P2 同向）：结论第 2) 条「该错位主要由煤矿驱动」与英文摘要「mainly coal-driven」措辞强于不显著交互检验（p=0.1590）支持，建议改为「在数值上主要见于煤矿层，交互检验未达显著」一类的描述性表述。核对：2.6 节已写交互不显著（似然比卡方 7.95，df=5，p=0.1590）与「提示交叉点的严重度错位主要由煤矿驱动」，表 3 Panel B 给煤矿交叉点 2.65% 对工作面 1.53%、金属非金属 1.94% 对 1.92%。裁决：采信转 v5，中文摘要结论、英文摘要结论、结论第 2) 条与 2.6 节统一软化为数值描述的表述，不再用「驱动 / driven」承担效应修饰含义。
2. D-P1-2（DeepSeek P1，与第 1 条合并）：中英摘要对交互限定不对称。核对：英文摘要已写 interaction p=0.1590，中文摘要只写「该错位主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零差异（1.94%对1.92%）」，未给交互 p。裁决：采信转 v5，中文摘要结论补「交互 p=0.1590」或改用「数值上主要见于煤矿」的软化表述，与第 1 条同一处改动。
3. D-P1-3 与 K-P1-4（DeepSeek P1 与 Kimi P1 第 2 条同向）：表 3 Panel A 最后开放横川严重占比比 0.843 的 Katz 95% CI 0.721 至 0.984 不含 1，但 Bonferroni p=0.1538 与 Fisher 校正 p=0.1643 大于 0.05，读者可能误读为矛盾，表注与 2.2 节应写明该 95% CI 未作多重比较校正。核对：表 3 注已写明 CI 按 Katz 对数区间计算与 Bonferroni 限定在 5 次主比较，未说明 CI 是否校正。裁决：采信转 v5，表 3 注补「严重占比比的 95% CI 未作多重比较校正」，2.2 节同句说明。

### 转入排版验收与投稿流程备注

4. K-P1-3（Kimi P1 第 1 条 7 至 8 页硬上限与必要时的表 5 移补充材料）与 D-P1-4（DeepSeek P1 排版合规与第一作者身份证明）：与初评 P1-6 和 v3 复评 D-P1-3、Q-P1-1、K-P1-1 合并转入下一阶段双栏排版验收与投稿流程备注。裁决：不写入稿件，排版后逐页核对 7 至 8 页，如超页按 Kimi 建议将表 5 移补充材料并压缩讨论，第一作者学术身份证明按 2026-12-26 用户令在投稿时向编辑说明。

### 不采信

5. Z-P1-1 与 Z-P1-2（glm-4-flash P1）：要求更详细说明数据局限与偏倚（尤其位置层无工时分母）并加强文献比较与政策含义。核对：3.3 节已有七项局限，3.4 节已按位置给出死亡事故类别构成与能量类型机制讨论，3.5 节已写中国口径映射与程序性定位，v3 复评已对同向意见裁决不采信。裁决：不采信为新增 P1，不重复加段。glm-4-flash P2 泛化项（摘要优化与图注描述更细）不采信，图注已在 v4 同步中英编码。

### 采信为 v5 P2 可选项

6. D-P2-1 表 3 Panel A 增 FACE 参照行（325 例，1.58%，比值 1.000），使表格自含参照基准。
7. D-P2-2 中文摘要结果句「死亡占比1.17%最高」前补「六类主要位置中」，避免与 OTHER 和 NOT MARKED 比较。核对：结论第 2) 条已有「六类主要位置中」，摘要结果句未带。
8. D-P2-3 位置份额趋势补一句位置层无工时分母，份额变化可能反映位置工时或报告变化而非仅伤害变化。
9. D-P2-4 与 Q-P2-3：2026 年文献 [3] Kahraman 2026 与 [16] 张国玮等 2026 出版状态与 DOI 复核。核对：3 条本刊自引已在 `本刊自引检索与核验_中国安全科学学报.md` 经 CNKI 与 doi.org 核验，Kahraman 2026 在阶段 2 文献核验中登记，v5 在投稿包保留核验记录与日期。
10. Kimi P2 摘要压缩省略 Fisher 校正 p 与 Cramér V 提示：接受为摘要压缩取舍，不强制修改，v5 在修订说明记录该取舍理由。

## 五、分歧与裁决

- Verdict 分歧：DeepSeek 与 Kimi 判 Minor revision (before submission)，Qwen3.6-27B 判 Accept (pending typesetting and administrative submission steps)，glm-4-flash 判 Accept。四家一致确认无成立 P0 与全部 v3 复评条目落实，分歧在新增 P1 的采信范围与排版页数是否列 P1。
- 裁决：无成立 P0，v4 复评通过。采信煤矿驱动措辞软化与中文摘要补交互 p、Katz 95% CI 未作多重校正说明两项 P1 转入 v5，排版页数与投稿行政材料转排版验收与流程备注，Z-P1-1 与 Z-P1-2 不采信，其余为 v5 可选 P2。
- 摘要口径：中文摘要 415 非空白字符 227 汉字、英文摘要 303 词，四家均确认约 400 字与约 300 词符合要求。

## 六、结论与后续

- 四家 4/4 确认无成立 P0，含与原审三家不同厂商 Qwen3.6-27B 参与，满足「至少 2 家含 1 家与原审不同厂商确认 P0 清零」。
- 下一步：出 `Manuscript_zh_v5_中国安全科学学报.md` 落实煤矿驱动措辞软化、中文摘要补交互 p、Katz 95% CI 未作多重校正说明与 P2 可选项，更新 check_numbers、STROBE、Numbers_traceability 与公开仓库，复跑 writing_check、gate_text、writing-gate 与 paper_quality_gate，随后按《中国安全科学学报》双栏 7 至 8 页排版，做门 A 逐页目检与门 C 机械检查，再按 PENDING 办理作者信息页、版权协议签署与投稿。
