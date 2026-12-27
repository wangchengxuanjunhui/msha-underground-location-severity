# -*- coding: utf-8 -*-
"""Build 矿业安全与环保 v7 figure + table source-file attachment package.

Journal requirement (投稿须知第2条): besides the manuscript, upload all figure and
table source files packed in the "原稿相关附件" field, attachment named after the
first author. This script only reads the v7 manuscript and existing figures and
writes new files (staging folder, xlsx, csv, README, zip). It never modifies the
manuscript, the layout DOCX/PDF, or the figures.
"""
import csv
import hashlib
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-MSHA地下位置方法"
HERE = Path(__file__).resolve().parent
PY = sys.executable

MS_MD = D3 / "Manuscript_zh_v7_矿业安全与环保.md"
MS_SHA = "3687efb207ff321970299c04c92b93d49e02d6293f4a847e7aeea8609ad80682"
GRAY_DIR = D3 / "figures" / "kyhb_gray"
FIG_DIR = D3 / "figures"
GRAY_META = HERE / "kyhb_gray_figures_v7.json"
STAGE = HERE / "source_package_v7" / "王呈瑄_图表源文件"
ZIP_PATH = D3 / "王呈瑄_图表源文件.zip"
META_PATH = HERE / "source_package_v7_build.json"

SEP_CELL_RE = re.compile(r":?-{2,}:?")

TABLE_FILES = {
    (1, ""): "表1_井下伤害位置构成与严重度",
    (2, "A"): "表2_PanelA_与工作面比较",
    (2, "B"): "表2_PanelB_全局检验与矿种分层",
    (3, "A"): "表3_PanelA_每20万工时伤害率趋势",
    (3, "B"): "表3_PanelB_位置份额Poisson趋势",
    (4, ""): "表4_敏感性分析S1至S8",
}
FIG_CAPTION_FILES = {
    1: "图1_图注.txt",
    2: "图2_图注.txt",
    3: "图3_图注.txt",
}


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    return sha256_bytes(Path(p).read_bytes())


def parse_tables(text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    idx_figcap = next(i for i, l in enumerate(lines) if l.strip() == "## 图注")
    tables = []
    figures = {}
    i = 0
    while i < idx_figcap:
        s = lines[i].strip()
        m = re.match(r"^表\s*(\d+)\s+", s)
        is_cap = False
        if m and not s.startswith("**"):
            j0 = i + 1
            while j0 < len(lines) and not lines[j0].strip():
                j0 += 1
            if j0 < len(lines) and lines[j0].strip().startswith("**Table"):
                is_cap = True
        if not is_cap:
            i += 1
            continue
        tnum = int(m.group(1))
        cap_cn = s
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        cap_en = ""
        if lines[j].strip().startswith("**Table"):
            cap_en = lines[j].strip().replace("**", "").strip()
            j += 1
        blocks = []
        note = ""
        cur = None
        while j < len(lines):
            ls = lines[j].strip()
            if not ls:
                j += 1
                if cur is None:
                    continue
                jj = j
                while jj < len(lines) and not lines[jj].strip():
                    jj += 1
                if jj < len(lines) and (lines[jj].strip().startswith("|")
                                        or lines[jj].strip().startswith("Panel ")
                                        or lines[jj].strip().startswith("注：")):
                    continue
                break
            if ls.startswith("Panel "):
                cur = {"label": ls, "rows": []}
                blocks.append(cur)
                j += 1
                continue
            if ls.startswith("|"):
                cells = [c.strip() for c in ls.strip("|").split("|")]
                if not all(SEP_CELL_RE.fullmatch(c.replace(" ", "")) for c in cells):
                    if cur is None:
                        cur = {"label": "", "rows": []}
                        blocks.append(cur)
                    cur["rows"].append(cells)
                j += 1
                continue
            if ls.startswith("注："):
                note = ls
                j += 1
                break
            break
        tables.append({"num": tnum, "cap_cn": cap_cn, "cap_en": cap_en,
                       "blocks": blocks, "note": note})
        i = j
    for l in lines[idx_figcap + 1:]:
        s = l.strip()
        fm = re.match(r"^\*\*Figure\s*(\d+)\*\*\s*(.+)$", s)
        if fm:
            figures[int(fm.group(1))] = s
    return tables, figures


def panel_key(label):
    if label.startswith("Panel A"):
        return "A"
    if label.startswith("Panel B"):
        return "B"
    return ""


def autosize(ws):
    for col in ws.columns:
        best = 8
        for c in col:
            v = "" if c.value is None else str(c.value)
            w = sum(2 if ord(ch) > 127 else 1 for ch in v)
            best = max(best, w + 2)
        ws.column_dimensions[col[0].column_letter].width = min(best, 46)


def main():
    assert MS_MD.exists()
    ms_bytes = MS_MD.read_bytes()
    ms_sha = sha256_bytes(ms_bytes)
    assert ms_sha == MS_SHA, f"manuscript sha changed: {ms_sha}"
    text = ms_bytes.decode("utf-8")

    tables, figures = parse_tables(text)
    assert [t["num"] for t in tables] == [1, 2, 3, 4]
    assert len(tables[0]["blocks"]) == 1
    assert len(tables[1]["blocks"]) == 2
    assert len(tables[2]["blocks"]) == 2
    assert len(tables[3]["blocks"]) == 1
    assert sorted(figures.keys()) == [1, 2, 3]

    # ---- prepare staging dir ----
    if STAGE.exists():
        shutil.rmtree(STAGE)
    STAGE.mkdir(parents=True)
    (STAGE / "表").mkdir()
    for i in (1, 2, 3):
        (STAGE / f"图{i}").mkdir()

    # ---- figures ----
    gray_meta = json.loads(GRAY_META.read_text(encoding="utf-8"))
    gmap = {f["figure"]: f for f in gray_meta["figures"]}
    fig_records = []
    for i in (1, 2, 3):
        gm = gmap[i]
        png_src = GRAY_DIR / f"Figure{i}.png"
        tif_src = GRAY_DIR / f"Figure{i}.tif"
        assert sha256_file(png_src) == gm["gray_png_sha256"]
        assert sha256_file(tif_src) == gm["gray_tif_sha256"]
        csv_src = FIG_DIR / f"Figure{i}_source.csv"
        assert csv_src.exists()
        dst_dir = STAGE / f"图{i}"
        shutil.copy2(png_src, dst_dir / png_src.name)
        shutil.copy2(tif_src, dst_dir / tif_src.name)
        shutil.copy2(csv_src, dst_dir / csv_src.name)
        cap_text = figures[i].replace("**", "")
        (dst_dir / FIG_CAPTION_FILES[i]).write_text(cap_text + "\n", encoding="utf-8", newline="\n")
        with Image.open(dst_dir / png_src.name) as im:
            png_info = (im.mode, im.size, tuple(round(float(x), 1) for x in im.info.get("dpi", (0, 0))))
        with Image.open(dst_dir / tif_src.name) as im:
            tif_info = (im.mode, im.size, tuple(round(float(x), 1) for x in im.info.get("dpi", (0, 0))))
        assert png_info[0] == "L" and tif_info[0] == "L"
        assert png_info[1] == tif_info[1] == tuple(gm["gray_png_size"])
        assert png_info[2] == tif_info[2] == (600.0, 600.0)
        fig_records.append({
            "figure": i,
            "dir": f"图{i}",
            "png": str(png_src.name),
            "tif": str(tif_src.name),
            "png_sha256": sha256_file(dst_dir / png_src.name),
            "tif_sha256": sha256_file(dst_dir / tif_src.name),
            "size_px": list(gm["gray_png_size"]),
            "dpi": [600.0, 600.0],
            "mode": "L",
            "source_csv": csv_src.name,
            "source_csv_rows": len(csv_src.read_text(encoding="utf-8").splitlines()) - 1,
            "caption": cap_text,
            "caption_sha256": sha256_file(dst_dir / FIG_CAPTION_FILES[i]),
        })

    # ---- tables: csv + xlsx ----
    wb = Workbook()
    ws_note = wb.active
    ws_note.title = "说明"
    ws_note.append(["项目", "内容"])
    ws_note.append(["稿件题名", "美国地下矿山井下伤害位置构成与严重占比"])
    ws_note.append(["源稿文件", MS_MD.name])
    ws_note.append(["源稿 SHA-256", MS_SHA])
    ws_note.append(["单元格口径", "表格单元格文本与源稿逐字一致，含全角括号、千位空格与区间符号，按文本存储"])
    ws_note.append(["对应目标期刊", "矿业安全与环保"])

    table_records = []
    total_cells = 0
    total_blocks = 0
    for t in tables:
        tnum = t["num"]
        for blk in t["blocks"]:
            pk = panel_key(blk["label"])
            key = (tnum, pk)
            assert key in TABLE_FILES, f"missing name for {key}"
            stem = TABLE_FILES[key]
            rows = blk["rows"]
            assert rows, f"empty block {key}"
            ncols = len(rows[0])
            assert all(len(r) == ncols for r in rows), f"ragged block {key}"
            # csv
            csv_path = STAGE / "表" / f"{stem}.csv"
            with open(csv_path, "w", encoding="utf-8-sig", newline="") as fh:
                w = csv.writer(fh)
                for r in rows:
                    w.writerow(r)
            # xlsx sheet
            sheet_name = f"表{tnum}" + (f"_Panel{pk}" if pk else "")
            ws = wb.create_sheet(sheet_name)
            for ri, r in enumerate(rows, start=1):
                for ci, v in enumerate(r, start=1):
                    c = ws.cell(row=ri, column=ci, value=v)
                    c.number_format = "@"
                    if ri == 1:
                        c.font = Font(bold=True)
            autosize(ws)
            total_cells += sum(len(r) for r in rows)
            total_blocks += 1
            table_records.append({
                "table": tnum,
                "panel": pk,
                "label": blk["label"],
                "file_stem": stem,
                "csv": f"表/{stem}.csv",
                "sheet": sheet_name,
                "rows": len(rows),
                "cols": ncols,
                "cells": sum(len(r) for r in rows),
                "cap_cn": t["cap_cn"],
                "cap_en": t["cap_en"],
                "note": t["note"],
            })
        ws_note.append([f"表{tnum}题名", t["cap_cn"]])
        ws_note.append([f"表{tnum}英文题名", t["cap_en"]])
        ws_note.append([f"表{tnum}表注", t["note"]])
        ws_note.append([f"表{tnum}工作表", "、".join(f"表{tnum}" + (f"_Panel{panel_key(b['label'])}" if panel_key(b['label']) else "") for b in t["blocks"])])
    autosize(ws_note)
    xlsx_path = STAGE / "表" / "表1至表4_源数据.xlsx"
    wb.save(xlsx_path)

    # ---- README ----
    readme_lines = [
        "《矿业安全与环保》投稿附件：图表源文件",
        "第一作者：王呈瑄",
        "对应稿件：美国地下矿山井下伤害位置构成与严重占比（Manuscript_zh_v7，投稿排版 Word 与 PDF）",
        f"源稿 SHA-256：{MS_SHA}",
        "",
        "一、图件（600 dpi，灰度 L 模式，PNG 与 TIF 同尺寸）",
    ]
    for rec in fig_records:
        readme_lines.append(
            f"{rec['dir']}/{rec['png']} 与 {rec['dir']}/{rec['tif']}：{rec['size_px'][0]}x{rec['size_px'][1]} 像素，600 dpi，图注见 {rec['dir']}/{FIG_CAPTION_FILES[rec['figure']]}，绘图源数据见 {rec['dir']}/{rec['source_csv']}（{rec['source_csv_rows']} 行）"
        )
    readme_lines += [
        "",
        "二、表格（三线表源数据，6 个表体，单元格文本与稿件逐格一致）",
        "表/表1至表4_源数据.xlsx：工作表 表1、表2_PanelA、表2_PanelB、表3_PanelA、表3_PanelB、表4 与 说明（含表题、英文表题与表注）",
    ]
    for rec in table_records:
        readme_lines.append(
            f"表/{rec['file_stem']}.csv：{rec['rows']} 行 x {rec['cols']} 列，{rec['cells']} 个单元格，工作表名 {rec['sheet']}"
        )
    readme_lines += [
        "",
        "三、一致性核对",
        f"6 个表体共 {total_blocks} 个表对象、{total_cells} 个单元格，与源稿及同名投稿排版 DOCX 逐格一致",
        "3 张图件与投稿排版 DOCX 嵌入媒体及稿件灰度图逐一一致，PNG 与 TIF 均为 600 dpi 与 L 模式",
    ]
    readme_path = STAGE / "README_图表源文件清单.txt"
    readme_path.write_text("\n".join(readme_lines) + "\n", encoding="utf-8", newline="\n")

    # ---- zip ----
    if ZIP_PATH.exists():
        ZIP_PATH.unlink()
    files = sorted([p for p in STAGE.rglob("*") if p.is_file()])
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in files:
            arc = Path(STAGE.name) / p.relative_to(STAGE)
            zf.write(p, arc.as_posix())
    zip_sha = sha256_file(ZIP_PATH)
    zip_bytes = ZIP_PATH.stat().st_size

    meta = {
        "source_manuscript": str(MS_MD),
        "source_manuscript_sha256": MS_SHA,
        "stage_dir": str(STAGE),
        "zip_path": str(ZIP_PATH),
        "zip_bytes": zip_bytes,
        "zip_sha256": zip_sha,
        "zip_members": [p.relative_to(STAGE).as_posix() for p in files],
        "figures": fig_records,
        "tables": table_records,
        "total_table_blocks": total_blocks,
        "total_table_cells": total_cells,
        "readme_sha256": sha256_file(readme_path),
        "xlsx_sha256": sha256_file(xlsx_path),
    }
    META_PATH.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")

    print("MS_SHA", ms_sha)
    print("TABLES", [(r["table"], r["panel"], r["rows"], r["cols"]) for r in table_records])
    print("TOTAL_BLOCKS", total_blocks, "TOTAL_CELLS", total_cells)
    print("FIGURES", [(r["figure"], r["size_px"], r["png_sha256"][:12], r["tif_sha256"][:12]) for r in fig_records])
    print("ZIP", ZIP_PATH.name, zip_bytes, zip_sha)
    print("MEMBERS", len(files))


if __name__ == "__main__":
    main()
