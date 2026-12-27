# -*- coding: utf-8 -*-
"""Run the four Gate B v7 re-review vendor calls concurrently:
deepseek-v4-pro adversarial (original), qwen36 verification (original),
zhipu glm-4-flash independent third (original), and ByteDance Seed-OSS-36B-Instruct
new-vendor independent verification (vendor not used in the v6 initial review)."""
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round016_msha_loc")
OUT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round016_msha_loc\alt_journal_kyhb")
CALLER = SRC / "run_gateB_zh_v1_vendor.py"
PY = sys.executable

JOBS = [
    ("deepseek", ["deepseek", "deepseek-v4-pro", "gateB_zh_v7_prompt_deepseek.txt",
                  "gateB_zh_v7_deepseek_raw.json", "20000", "900", "0.2"]),
    ("qwen36", ["siliconflow", "Qwen/Qwen3.6-27B", "gateB_zh_v7_prompt_qwen.txt",
                "gateB_zh_v7_qwen36_raw.json", "8000", "900", "0.2"]),
    ("zhipu", ["zhipu", "glm-4-flash", "gateB_zh_v7_prompt_zhipu.txt",
               "gateB_zh_v7_zhipu_raw.json", "8000", "900", "0.2"]),
    ("seed", ["siliconflow", "ByteDance-Seed/Seed-OSS-36B-Instruct", "gateB_zh_v7_prompt_seed.txt",
              "gateB_zh_v7_seed_raw.json", "14000", "1200", "0.2"]),
]

lock = threading.Lock()
results = {}


def run_one(tag, args):
    t0 = time.time()
    try:
        p = subprocess.run([PY, str(CALLER)] + args, capture_output=True, timeout=1400)
        out = (p.stdout or b"") + (p.stderr or b"")
        try:
            txt = out.decode("utf-8")
        except UnicodeDecodeError:
            txt = out.decode("gbk", errors="replace")
        rc = p.returncode
    except Exception as e:
        txt = "EXC " + repr(e)
        rc = -1
    txt = txt + "\n[elapsed_wall %.1fs rc %s]\n" % (time.time() - t0, rc)
    (OUT / ("gateB_zh_v7_%s_run.log" % tag)).write_text(txt, encoding="utf-8", newline="\n")
    with lock:
        results[tag] = (rc, txt.strip()[:600])
        print("DONE", tag, "rc", rc, "wall %.1fs" % (time.time() - t0), flush=True)
        print(txt.strip()[:600], flush=True)


threads = []
for tag, args in JOBS:
    th = threading.Thread(target=run_one, args=(tag, args), daemon=False)
    th.start()
    threads.append(th)
for th in threads:
    th.join()
print("ALL DONE", {k: v[0] for k, v in results.items()})
