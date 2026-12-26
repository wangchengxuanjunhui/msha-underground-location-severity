# 修订说明 · round-016 候选 1 阶段 3 稿件 v4（门 B v3 复评裁决落实）

## 一、版本与生成

- 原稿：`Manuscript_zh_v3_中国安全科学学报.md`（43,323 字节，297 行，SHA-256 579598cd5650da0f1b7fccbe89cca8df434345369c1e88bed23b1e9bdf300058），未改。
- 新稿：`Manuscript_zh_v4_中国安全科学学报.md`（44,874 字节，297 行，SHA-256 124103101cc288fb9e582f4b869c7e048adfc199615fc76b44154cce014385d3），由 `_src/round016_msha_loc/build_manuscript_zh_v4.py` 从 v3 生成。
- 改动 20 行：L1、L23、L29、L35、L41、L47、L89、L93、L135—141、L154、L236、L242、L293、L295，行号与 v3 相同。
- 依据：`对抗自审_zh_v3.md` 四家厂商门 B 复评裁决，三项新增 P1（D-P1-1、K-P1-2、K-P1-3）转 v4，六项 P2 可选项（D-P2-1 至 D-P2-4、K-P2-1、Q-P2-2）采纳，另两项转流程备注，排版页数转排版验收。

## 二、P1 落实

- **D-P1-1 交叉点错位的煤矿驱动限定**：中文摘要结论 L23 改为「六类主要位置中交叉点严重与死亡占比最高，该错位主要见于煤矿（交叉点2.65%对工作面1.53%），金属非金属接近零差异（1.94%对1.92%）」，英文摘要结论 L29 改为「this excess was mainly coal-driven (2.65% vs 1.53% at the face) and near zero in metal/non-metal mines (1.94% vs 1.92%; interaction p=0.1590)」，结论第 2) 条 L236 补写「该错位主要由煤矿驱动（煤矿交叉点 2.65% 对工作面 1.53%，金属非金属 1.94% 对 1.92%，交互 p=0.1590），在金属非金属中接近零差异」，与 2.6 节 L186 的矿种分层与交互检验一致。为容纳新增限定，摘要压缩方法与结果表述，中文摘要 415 非空白字符 227 汉字，英文摘要 303 词。
- **K-P1-2 引言末段中国口径参照句**：L41 补写「MSHA 的位置与采矿方法字段口径也可为国内矿山事故统计按作业地点与作业方式分解提供程序性参照，具体映射边界见 3.5 节」，与 3.5 节口径映射段呼应，不写数值外推与发生率比较。
- **K-P1-3 表 3 Panel A 增列 Fisher 校正 p**：表 3 Panel A 新增「Fisher 校正 p」列，五类数值取自阶段 2 `results_stage2.json` 的 `pairwise_vs_face_5_main` 的 `p_fisher_bonferroni_5`，交叉点 3.75e-06，最后开放横川 0.1643，竖井、斜井与地下车间与办公室均为 1.000。表头与 5 行数据由 6 列扩为 7 列，表 3 注 L154 写明 Fisher 校正 p 为 5 次 Bonferroni 校正的 Fisher 精确检验 p，Bonferroni p 为 5 次 Bonferroni 校正的 2×2 卡方 p。

## 三、P2 落实

- **D-P2-1 严重占比比 Katz 95% CI**：按 Katz 对数区间由阶段 2 计数复算五类比较的严重占比比 95% CI，交叉点 1.632（1.352—1.970），最后开放横川 0.843（0.721—0.984），竖井 1.140（0.846—1.535），斜井 1.078（0.752—1.546），地下车间与办公室 1.018（0.636—1.629），写入表 3 Panel A 的严重占比比列、2.2 节 L93 文字（交叉点与最后开放横川）与结论第 2) 条（交叉点），表 3 注写明按 Katz 对数区间计算。
- **D-P2-2 数据版本与哈希**：L242 数据与代码可用性补写本地只读缓存下载日期 2026-12-26 与 MSHA 可能回溯修订的提示，并指向仓库 `docs/data_manifest.md` 的 SHA-256 清单。仓库新增 `docs/data_manifest.md`，逐文件登记 manuscript、data、results、figures 与 scripts 的字节数与 SHA-256。README 同步改为 v4 并补充该清单与结果表述。
- **D-P2-3 Cramér V 效应量解释**：2.2 节 L93 补写「两个 Cramér V 均较小，大样本下统计显著不等于关联强度大，p 值不宜过度解读」，表 3 注 L154 补写「Cramér V 较小，提示大样本下 p 值不宜过度解读」。
- **D-P2-4 「国年」措辞**：L35「按国年连接」改为「按年度连接」，L41「以国年与国年-位置为分析单元」改为「以年度与年度-位置为分析单元」，全文无「国年」残留。
- **K-P2-1 STROBE 31/31 正文写明**：1.1 节 L47 末尾补写「按 STROBE 声明的适用条目 31 项已全部报告，核对清单随补充材料提交」，与 `STROBE清单_中文核对版.md` 的 Reported 31/31 对齐。
- **Q-P2-2 中英术语一致性**：图 1 与图 2 图注 L293、L295 在 working face、last open crosscut、intersections 后分别标注 MSHA 原始编码 FACE、LAST OPEN CROSSCUT、INTERSECTION。表 1 注 L89 补写英文表头与图注中的 LAST OPEN CROSSCUT、FACE、INTERSECTION 分别对应最后开放横川（last open crosscut）、工作面（working face）与交叉点（intersection）。`figures/figure_captions.md` 同步。

## 四、流程备注与不采信

- D-P1-2 第一作者学术身份证明属投稿流程材料，按 2026-12-26 用户令在投稿时向编辑说明，不写入稿件正文。
- D-P1-3、Q-P1-1 与 K-P1-1 的排版页数要求与初评 P1-6 合并，转入《中国安全科学学报》双栏 7 至 8 页排版验收。
- 未采信项延续 `对抗自审_zh_v3.md` 记录，不重复改动正文。

## 五、未改动范围

- 未改 v1、v2 与 v3 原稿、阶段 1 与阶段 2 任何文件、图件与源数据（仅图注文件同步）、创新性评估、目标刊推荐、本刊自引核验、其他候选稿件、在投稿件、投稿台账与投稿锁，未投稿，未推飞书。
- 阶段 2 全部主结果数值未改，v3 至 v4 的数字 token 差异仅来自新增的 95% CI、Fisher 校正 p、煤矿分层数值、交互 p、下载日期与 STROBE 条目数，以及摘要压缩中删除的 −3.96%/年。

## 六、核验与门禁

- 数字对账：`check_numbers_v04.py` 105 项断言 PASS 105、FAIL 0（A 11、B 12、C 14、D 4、E 4、F 6、G 12、H 12、I 7、J 8、N 15），输出 `_src/round016_msha_loc/check_numbers_v04.json`。
- 稿件 v4：writing_check 通过（23,558 字，引号 1 对，破折号 0，分号 0，省略号 0，AI 腔无），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 49.7 low，防御性 2 非阻断，AI 腔 0）。
- 配套文档：`Numbers_traceability.md`、`STROBE清单_中文核对版.md` 与 `补充材料_表S1_数据筛选流程.md` 的 writing_check、gate_text 与 writing-gate 均通过，paper_quality_gate 复跑 PASS 100/100（创新性 40、学术性 30、论文质量 30）。
- 下一步：由至少 2 家厂商对 v4 复评确认无新增 P0，随后按《中国安全科学学报》双栏 7 至 8 页排版，做门 A 逐页目检与门 C 机械检查，再按 PENDING 办理作者信息页、版权协议签署与投稿。
