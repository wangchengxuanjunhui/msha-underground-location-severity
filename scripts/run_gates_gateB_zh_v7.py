# -*- coding: utf-8 -*-
"""对 对抗自审_zh_v7.md 运行 writing_check / gate_text / writing-gate，
并对阶段 3 目录复跑 paper_quality_gate，输出写入 _src/round016_msha_loc/alt_journal_kyhb/。"""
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

REC = D3 / "对抗自审_zh_v7.md"


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        txt = out.decode("utf-8")
    except UnicodeDecodeError:
        txt = out.decode("gbk", errors="replace")
    return p.returncode, txt


rc, txt = run([PY, WC, str(REC)])
(SRC / "writing_check_gateB_zh_v7.txt").write_text(txt, encoding="utf-8", newline="\n")
print("== gateB_zh_v7 writing_check exit %s ==" % rc)
print(txt.strip()[-400:])

rc, txt = run([PY, GT, str(REC)])
(SRC / "gate_text_gateB_zh_v7.txt").write_text(txt, encoding="utf-8", newline="\n")
print("== gateB_zh_v7 gate_text exit %s ==" % rc)
print(txt.strip()[-600:])

rc, txt = run([PY, WG, str(REC)])
(SRC / "_writing_gate_gateB_zh_v7.txt").write_text(txt, encoding="utf-8", newline="\n")
print("== gateB_zh_v7 writing-gate exit %s ==" % rc)
for ln in txt.splitlines():
    if any(k in ln for k in ["AI 率", "防御性", "判定", "process_residue", "WARN", "PASS", "FAIL"]):
        print(" ", ln)

rc, txt = run([PY, PQ, str(D3)])
(SRC / "_paper_quality_gate_gateB_zh_v7.txt").write_text(txt, encoding="utf-8", newline="\n")
print("== paper_quality_gate exit %s ==" % rc)
print(txt.strip()[-1200:])
