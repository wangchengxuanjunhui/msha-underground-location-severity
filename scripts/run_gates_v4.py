# -*- coding: utf-8 -*-
"""Run writing_check / gate_text / writing-gate on round-016 candidate 1 v4 stage-3 docs."""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-MSHA地下位置方法"
SRC = BASE / "论文流水线" / "_src" / "round016_msha_loc"
PY = sys.executable
WC = str(BASE / "_ops" / "scripts" / "writing_check.py")
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
PQ = str(BASE / "_ops" / "scripts" / "paper_quality_gate.py")


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        return p.returncode, out.decode("utf-8")
    except UnicodeDecodeError:
        return p.returncode, out.decode("gbk", errors="replace")


targets = [
    ("manuscript_v4_msha", D3 / "Manuscript_zh_v4_中国安全科学学报.md"),
    ("numbers_msha", D3 / "Numbers_traceability.md"),
    ("strobe_msha", D3 / "STROBE清单_中文核对版.md"),
    ("supplement_s1_msha", D3 / "补充材料_表S1_数据筛选流程.md"),
]
rev = D3 / "Revision_notes_v4.md"
if rev.exists():
    targets.append(("revision_notes_v4_msha", rev))

for tag, fp in targets:
    rc, txt = run([PY, WC, str(fp)])
    (SRC / f"writing_check_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    print(tag, "writing_check exit", rc, "|", txt.strip().replace("\n", " | "))
    rc, txt = run([PY, GT, str(fp)])
    (SRC / f"gate_text_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    print(tag, "gate_text exit", rc, "|", txt.strip().splitlines()[-1] if txt.strip() else "")
    rc, txt = run([PY, WG, str(fp)])
    (SRC / f"_writing_gate_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    lines = [ln for ln in txt.splitlines() if any(k in ln for k in ["AI 率", "防御性", "判定", "PASS", "FAIL", "结论"])]
    print(tag, "writing-gate exit", rc, "|", " || ".join(lines[-5:]))

rc, txt = run([PY, PQ, str(D3)])
(SRC / "_paper_quality_gate_v4_msha.txt").write_text(txt, encoding="utf-8", newline="\n")
print("paper_quality_gate exit", rc)
print(txt)
