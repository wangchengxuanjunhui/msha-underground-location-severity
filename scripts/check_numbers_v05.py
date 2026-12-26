# -*- coding: utf-8 -*-
"""check_numbers_v05.py — round-016 candidate 1 manuscript v5 number reconciliation."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_numbers_lib import SRC, V5, run_checks, summarize

checks = run_checks(V5, version="v5", include_v5=True)
summary = summarize(checks, "Manuscript_zh_v5_中国安全科学学报.md")
out = SRC / "check_numbers_v05.json"
out.write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
(SRC / "check_numbers_v05_out.txt").write_text(
    "\n".join(f"[{c['status']}] {c['group']} {c['name']}" + (f" :: {c['detail']}" if c['status'] == 'FAIL' and c['detail'] else "")
              for c in checks)
    + f"\n\nTOTAL {summary['total']} PASS {summary['pass']} FAIL {summary['fail']}\n"
    + "groups: " + json.dumps(summary["groups"], ensure_ascii=False) + "\n",
    encoding="utf-8",
)

for c in checks:
    print(f"[{c['status']}] {c['group']} {c['name']}" + (f" :: {c['detail']}" if c['status'] == 'FAIL' and c['detail'] else ""))
print()
print(f"TOTAL {summary['total']} PASS {summary['pass']} FAIL {summary['fail']}")
print("groups:", json.dumps(summary["groups"], ensure_ascii=False))
if summary["failures"]:
    print("FAILURES:")
    for f in summary["failures"]:
        print(" -", f["group"], f["name"], "::", f["detail"])
