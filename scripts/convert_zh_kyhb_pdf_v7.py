# -*- coding: utf-8 -*-
import os, json, sys
import win32com.client as win32
sys.stdout.reconfigure(encoding="utf-8")

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-MSHA地下位置方法"
src = os.path.join(ROOT, "Manuscript_zh_v7_矿业安全与环保_投稿排版.docx")
dst = os.path.join(ROOT, "Manuscript_zh_v7_矿业安全与环保_投稿排版.pdf")
out = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round016_msha_loc\alt_journal_kyhb\zh_kyhb_pdf_pages_v7.json"

res = {}
word = win32.DispatchEx("Word.Application")
word.Visible = False
word.DisplayAlerts = 0
try:
    wd = word.Documents.Open(src, ReadOnly=True)
    wd.ExportAsFixedFormat(dst, 17)
    res["pages"] = wd.ComputeStatistics(2)      # wdStatisticPages
    res["words"] = wd.ComputeStatistics(0)      # wdStatisticWords
    res["chars"] = wd.ComputeStatistics(3)      # wdStatisticCharacters
    res["chars_with_spaces"] = wd.ComputeStatistics(5)
    res["paragraphs"] = wd.ComputeStatistics(4)
    res["page_setup_ok"] = True
    wd.Close(False)
finally:
    word.Quit()

with open(out, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=2)

print("pdf:", dst)
print("bytes:", os.path.getsize(dst))
print(json.dumps(res, ensure_ascii=False))
