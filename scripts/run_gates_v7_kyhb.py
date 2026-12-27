# -*- coding: utf-8 -*-
"""run_gates_v7_kyhb.py — 对 Manuscript_zh_v7_矿业安全与环保.md 运行
writing_check / gate_text / writing-gate，并对阶段 3 目录复跑 paper_quality_gate。"""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-MSHA地下位置方法"
SRC = BASE / "论文流水线" / "_src" / "round016_msha_loc" / "alt_journal_kyhb"
PY = sys.executable

WC = str(BASE / "_ops" / "scripts" / "writing_check.py")
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
PQ = str(BASE / "_ops" / "scripts" / "paper_quality_gate.py")

DOC = D3 / "Manuscript_zh_v7_矿业安全与环保.md"


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, cwd=str(BASE))
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        txt = out.decode("utf-8")
    except UnicodeDecodeError:
        txt = out.decode("gbk", errors="replace")
    return p.returncode, txt


rc, txt = run([PY, WC, str(DOC)])
(SRC / "writing_check_v7_kyhb.txt").write_text(txt, encoding="utf-8", newline="\n")
print("== v7 writing_check exit %s ==" % rc)
print(txt.strip()[-400:])

rc, txt = run([PY, GT, str(DOC)])
(SRC / "gate_text_v7_kyhb.txt").write_text(txt, encoding="utf-8", newline="\n")
print("== v7 gate_text exit %s ==" % rc)
print(txt.strip()[-700:])

rc, txt = run([PY, WG, str(DOC)])
(SRC / "_writing_gate_v7_kyhb.txt").write_text(txt, encoding="utf-8", newline="\n")
print("== v7 writing-gate exit %s ==" % rc)
for ln in txt.splitlines():
    if any(k in ln for k in ["AI 率", "防御性", "判定", "process_residue", "WARN", "PASS", "FAIL", "阻断", "警告"]):
        print(" ", ln)

rc, txt = run([PY, PQ, str(D3)])
(SRC / "_paper_quality_gate_v7_kyhb.txt").write_text(txt, encoding="utf-8", newline="\n")
print("== paper_quality_gate exit %s ==" % rc)
print(txt.strip()[-1200:])
