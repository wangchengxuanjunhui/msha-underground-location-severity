# -*- coding: utf-8 -*-
"""2026-12-27 round-016 候选 1（MSHA 地下位置方法）改投《矿业安全与环保》前的在投锁复核。"""
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
LOCK = BASE / "_ops" / "submission-locks.json"
LEDGER = BASE / "投稿台账.md"
OUT = Path(__file__).resolve().parent / "msha_kyhb_lock_check_20261227.json"

lock_data = json.loads(LOCK.read_text(encoding="utf-8"))
locks = lock_data["locks"]
state_kind = Counter((v.get("state"), v.get("kind")) for v in locks.values())

ledger_text = LEDGER.read_text(encoding="utf-8")


def scan_terms(terms):
    hits = []
    for key, v in locks.items():
        hay = " ".join(
            [
                str(v.get("title") or ""),
                str(key),
                " ".join(
                    "%s %s" % (kk, (vv or {}).get("ref") or "")
                    for kk, vv in (v.get("targets") or {}).items()
                ),
            ]
        ).lower()
        for t in terms:
            if t.lower() in hay:
                hits.append(
                    {
                        "term": t,
                        "state": v.get("state"),
                        "kind": v.get("kind"),
                        "title": str(v.get("title") or "")[:120],
                        "targets": v.get("targets"),
                        "locked_at": v.get("locked_at"),
                    }
                )
                break
    return hits


result = {
    "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "locks_file": str(LOCK),
    "locks_updated": lock_data.get("updated"),
    "locks_total": len(locks),
    "state_kind_counts": {"%s|%s" % k: n for k, n in state_kind.items()},
    "kyhb_locked_hits": [
        h for h in scan_terms(["矿业安全与环保", "Kuangye Anquan", "Mining Safety & Environmental Protection"]) if h["state"] == "locked"
    ],
    "zhongguo_zhiye_yixue_hits": [
        h for h in scan_terms(["中国职业医学", "China Occupational Medicine"]) if h["state"] == "locked"
    ],
    "caikuang_anquan_gongcheng_hits": [
        h for h in scan_terms(["采矿与安全工程学报", "Journal of Mining & Safety Engineering"]) if h["state"] == "locked"
    ],
    "a_lane_blocked_journals_locked": {
        "中国安全科学学报": len([h for h in scan_terms(["中国安全科学学报"]) if h["state"] == "locked"]),
        "安全与环境学报": len([h for h in scan_terms(["安全与环境学报"]) if h["state"] == "locked"]),
        "安全与环境工程": len([h for h in scan_terms(["安全与环境工程"]) if h["state"] == "locked"]),
        "中国安全生产科学技术": len([h for h in scan_terms(["中国安全生产科学技术"]) if h["state"] == "locked"]),
        "Industrial Health": len([h for h in scan_terms(["Industrial Health"]) if h["state"] == "locked"]),
        "IAOEH": len([h for h in scan_terms(["International Archives of Occupational and Environmental Health"]) if h["state"] == "locked"]),
    },
    "this_manuscript_title_terms_locked": [
        h for h in scan_terms(["美国地下矿山", "伤害位置", "位置内严重占比", "underground", "location composition"]) if h["state"] == "locked"
    ],
    "ledger_term_counts": {
        "矿业安全与环保": ledger_text.count("矿业安全与环保"),
        "中国职业医学": ledger_text.count("中国职业医学"),
        "采矿与安全工程学报": ledger_text.count("采矿与安全工程学报"),
        "美国地下矿山": ledger_text.count("美国地下矿山"),
    },
}

assert not result["kyhb_locked_hits"], "矿业安全与环保 unexpected lock hits"
assert not result["zhongguo_zhiye_yixue_hits"]
assert not result["caikuang_anquan_gongcheng_hits"]

OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(json.dumps(result, ensure_ascii=False, indent=1))
