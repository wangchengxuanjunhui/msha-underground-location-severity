# 门 C 机械检查记录 · 矿业安全与环保投稿稿 v7

> 日期：2026-12-27 ｜ 检查对象：`Manuscript_zh_v7_矿业安全与环保_投稿排版.docx`（472,389 字节，SHA-256 `7a7d98690872c57a93d87dd73f67243fbe411324e5d7e89fbb161afca4c6698c`）与源稿 `Manuscript_zh_v7_矿业安全与环保.md`（34,780 字节，SHA-256 `3687efb207ff321970299c04c92b93d49e02d6293f4a847e7aeea8609ad80682`）。
> 命令：`python ~/.dsh/skills/submission-gate/scripts/gate_text.py <文件>`，两份输出存 `_src/round016_msha_loc/alt_journal_kyhb/gate_text_v7_docx_gateC.txt` 与 `gate_text_v7_md_gateC.txt`。

## 检查结果

- 两份退出码均为 0，结论“可交付（WARN 需人工判）（FAIL 0 / WARN 0）”，排版 DOCX 提取 17,791 字，源稿提取 21,510 字。
- T1 整段正文入表：未命中。T2 有 bibitem 无 cite 与悬空引用：未命中。T3 摘要数字正文缺失：未命中。T5 图件缺失：未命中。T6 未完成标记：未命中。
- 需要人眼核对的口径清单列 1 条：位置间严重占比整体差异有统计学意义（8×2 卡方 109.613，df=7，p=1.10e-20，Cramér V=0.0446），剔除 OTHER 与 NOT MARKED 后仍有差异（6×2 卡方 48.228，df=5，p=3.19e-09，V=0.0296），与工作面比较交叉点严重占比为工作面的 1.632 倍（95% CI 1.352 至 1.970，Bonferroni 校正 p=1.39e-06）。该条与源稿 2.2 节、表 2 及 `数字对账_v7_矿业安全与环保.md` 逐项一致，正文同句已写明两个 Cramér V 均较小且大样本下统计显著不等于关联强度大，属正常口径声明，无冲突，无需修改。

## 附随核验

- 排版内容一致性脚本 `verify_zh_kyhb_layout_v7.py` 69 项全部通过、0 失败，DOCX 与源稿的正文段落、6 个表对象逐格、20 条参考文献、3 条图注一致，3 张嵌入图哈希与灰阶源图一致，PDF 7 页无越界，PDF 文本层包含 DOCX 全部数字 token。
- `paper_quality_gate.py` 对阶段 3 目录复跑 PASS，总分 100/100（创新性 40/40、学术性 30/30、论文质量 30/30），日志存 `_src/round016_msha_loc/alt_journal_kyhb/`。
- 门 A 逐页目检 7 页已完成，记录 `门A_逐页目检记录_矿业安全与环保_v7.md`。
- 版式文件未改源稿文字与数字，v7 源稿与 v7 排版件哈希和 `排版核验_矿业安全与环保_v7.md` 一致，尚未投稿。
