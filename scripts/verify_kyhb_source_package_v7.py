# -*- coding: utf-8 -*-
"""Independent verification of the v7 figure + table source-file attachment package."""
import csv
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

from openpyxl import load_workbook
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-MSHA地下位置方法"
HERE = Path(__file__).resolve().parent

MS_MD = D3 / "Manuscript_zh_v7_矿业安全与环保.md"
MS_SHA = "3687efb207ff321970299c04c92b93d49e02d6293f4a847e7aeea8609ad80682"
GRAY_META = HERE / "kyhb_gray_figures_v7.json"
BUILD_META = HERE / "source_package_v7_build.json"
ZIP_PATH = D3 / "王呈瑄_图表源文件.zip"
STAGE = HERE / "source_package_v7" / "王呈瑄_图表源文件"
OUT_JSON = HERE / "verify_kyhb_source_package_v7.json"

checks = []


def ck(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL", name, detail)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    return sha_bytes(Path(p).read_bytes())


def independent_parse_tables(text):
    """Second, independent parser: split into 表N blocks by captions then grep pipe rows."""
    lines = text.split("\n")
    cap_idx = []
    for i, l in enumerate(lines):
        s = l.strip()
        if re.match(r"^表\s*\d+\s+", s) and not s.startswith("**"):
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and lines[j].strip().startswith("**Table"):
                cap_idx.append((i, int(re.match(r"^表\s*(\d+)", s).group(1))))
    out = {}
    for k, (start, num) in enumerate(cap_idx):
        end = cap_idx[k + 1][0] if k + 1 < len(cap_idx) else next(
            i for i, l in enumerate(lines) if l.strip() == "## 图注")
        note = ""
        blocks = {}
        cur = ""
        for l in lines[start:end]:
            s = l.strip()
            if s.startswith("注："):
                note = s
                continue
            if s.startswith("Panel "):
                cur = "A" if "Panel A" in s else ("B" if "Panel B" in s else "")
                blocks.setdefault(cur, [])
                continue
            if s.startswith("|"):
                cells = [c.strip() for c in s.strip("|").split("|")]
                if all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells):
                    continue
                blocks.setdefault(cur, []).append(cells)
        cap_cn = lines[start].strip()
        j = start + 1
        while not lines[j].strip():
            j += 1
        cap_en = lines[j].strip().replace("**", "").strip()
        out[num] = {"cap_cn": cap_cn, "cap_en": cap_en, "note": note, "blocks": blocks}
    return out


# 1 manuscript unchanged
ms_sha = sha_file(MS_MD)
ck("source_manuscript_sha_unchanged", ms_sha == MS_SHA, ms_sha)
text = MS_MD.read_text(encoding="utf-8")
tables = independent_parse_tables(text)

# expected layout
exp_blocks = []
for num in (1, 2, 3, 4):
    for pk in sorted(tables[num]["blocks"].keys()):
        exp_blocks.append((num, pk, tables[num]["blocks"][pk]))
ck("expected_table_blocks_6", len(exp_blocks) == 6, len(exp_blocks))
ck("expected_rows_cols",
   [(len(r), len(r[0])) for _, _, r in exp_blocks] == [(10, 8), (7, 7), (7, 5), (7, 2), (7, 4), (10, 6)],
   [(len(r), len(r[0])) for _, _, r in exp_blocks])

# 2 xlsx verification
xlsx_path = STAGE / "表" / "表1至表4_源数据.xlsx"
ck("xlsx_exists", xlsx_path.exists())
wb = load_workbook(xlsx_path, read_only=True, data_only=True)
exp_sheets = ["说明", "表1", "表2_PanelA", "表2_PanelB", "表3_PanelA", "表3_PanelB", "表4"]
ck("xlsx_sheet_names", wb.sheetnames == exp_sheets, wb.sheetnames)
xlsx_cells = 0
for num, pk, rows in exp_blocks:
    sheet = f"表{num}" + (f"_Panel{pk}" if pk else "")
    ws = wb[sheet]
    got = [["" if v is None else str(v) for v in r] for r in ws.iter_rows(values_only=True)]
    ck(f"xlsx_{sheet}_rows_cols", len(got) == len(rows) and all(len(g) == len(rows[0]) for g in got),
       (len(got), len(got[0]) if got else 0))
    mismatch = []
    for ri, (er, gr) in enumerate(zip(rows, got), start=1):
        if er != gr:
            mismatch.append((ri, er, gr))
    ck(f"xlsx_{sheet}_all_cells_exact", not mismatch, mismatch[:2])
    xlsx_cells += sum(len(r) for r in rows)
ws = wb["说明"]
note_vals = [str(r[0]) + "=" + str(r[1]) for r in ws.iter_rows(min_row=2, values_only=True) if r[0]]
ck("xlsx_notes_captions",
   all(f"表{n}题名={tables[n]['cap_cn']}" in note_vals for n in (1, 2, 3, 4))
   and all(f"表{n}英文题名={tables[n]['cap_en']}" in note_vals for n in (1, 2, 3, 4))
   and all(f"表{n}表注={tables[n]['note']}" in note_vals for n in (1, 2, 3, 4)))
wb.close()
ck("xlsx_total_cells_266", xlsx_cells == 266, xlsx_cells)

# 3 CSV verification
csv_names = {(1, ""): "表1_井下伤害位置构成与严重度", (2, "A"): "表2_PanelA_与工作面比较",
             (2, "B"): "表2_PanelB_全局检验与矿种分层", (3, "A"): "表3_PanelA_每20万工时伤害率趋势",
             (3, "B"): "表3_PanelB_位置份额Poisson趋势", (4, ""): "表4_敏感性分析S1至S8"}
for num, pk, rows in exp_blocks:
    stem = csv_names[(num, pk)]
    p = STAGE / "表" / f"{stem}.csv"
    with open(p, "r", encoding="utf-8-sig", newline="") as fh:
        got = list(csv.reader(fh))
    ck(f"csv_{stem}_exact", got == rows, (len(got), len(rows)))
    raw = p.read_bytes()
    ck(f"csv_{stem}_has_bom", raw.startswith(b"\xef\xbb\xbf"))

# 4 figure verification
gray_meta = {f["figure"]: f for f in json.loads(GRAY_META.read_text(encoding="utf-8"))["figures"]}
build_meta = json.loads(BUILD_META.read_text(encoding="utf-8"))
fig_caps = {}
for l in text.split("\n"):
    m = re.match(r"^\*\*Figure\s*(\d+)\*\*", l.strip())
    if m:
        fig_caps[int(m.group(1))] = l.strip().replace("**", "")
for i in (1, 2, 3):
    d = STAGE / f"图{i}"
    png = d / f"Figure{i}.png"
    tif = d / f"Figure{i}.tif"
    ck(f"fig{i}_png_tif_exist", png.exists() and tif.exists())
    ck(f"fig{i}_png_sha_matches_gray", sha_file(png) == gray_meta[i]["gray_png_sha256"])
    ck(f"fig{i}_tif_sha_matches_gray", sha_file(tif) == gray_meta[i]["gray_tif_sha256"])
    with Image.open(png) as im:
        pi = (im.mode, im.size, tuple(round(float(x), 1) for x in im.info.get("dpi", (0, 0))))
    with Image.open(tif) as im:
        ti = (im.mode, im.size, tuple(round(float(x), 1) for x in im.info.get("dpi", (0, 0))))
    ck(f"fig{i}_mode_L", pi[0] == "L" and ti[0] == "L", (pi[0], ti[0]))
    ck(f"fig{i}_dpi_600", pi[2] == (600.0, 600.0) and ti[2] == (600.0, 600.0), (pi[2], ti[2]))
    ck(f"fig{i}_same_size", pi[1] == ti[1] == tuple(gray_meta[i]["gray_png_size"]), (pi[1], ti[1]))
    src_csv = d / f"Figure{i}_source.csv"
    orig_csv = D3 / "figures" / f"Figure{i}_source.csv"
    ck(f"fig{i}_source_csv_matches_orig", src_csv.exists() and sha_file(src_csv) == sha_file(orig_csv))
    cap_file = d / f"图{i}_图注.txt"
    cap_txt = cap_file.read_text(encoding="utf-8").strip()
    ck(f"fig{i}_caption_matches_manuscript", cap_txt == fig_caps[i], cap_txt[:40])

# 5 README checks
readme = (STAGE / "README_图表源文件清单.txt").read_text(encoding="utf-8")
ck("readme_has_source_sha", MS_SHA in readme)
ck("readme_lists_6_csv_and_xlsx", readme.count(".csv：") == 6 and "表1至表4_源数据.xlsx" in readme)
ck("readme_lists_3_figures", all(f"图{i}/Figure{i}.png" in readme and f"图{i}/Figure{i}.tif" in readme for i in (1, 2, 3)))
ck("readme_no_contact_leak", "16263597" not in readme and "15905" + "213607" not in readme and "@" not in readme)
ck("readme_no_semicolon_or_emdash", "；" not in readme and "——" not in readme)

# 6 zip verification
ck("zip_name_first_author", ZIP_PATH.name == "王呈瑄_图表源文件.zip")
with zipfile.ZipFile(ZIP_PATH, "r") as zf:
    bad = zf.testzip()
    ck("zip_integrity_testzip_none", bad is None, bad)
    names = zf.namelist()
    ck("zip_member_count_20", len(names) == 20, len(names))
    ck("zip_all_under_author_folder", all(n.startswith("王呈瑄_图表源文件/") for n in names))
    ck("zip_no_traversal", all(".." not in n and not n.startswith("/") for n in names))
    staged = sorted([p for p in STAGE.rglob("*") if p.is_file()])
    ck("zip_all_staged_files_present", sorted(names) == sorted(("王呈瑄_图表源文件/" + p.relative_to(STAGE).as_posix()) for p in staged))
    byte_mismatch = []
    for p in staged:
        arc = "王呈瑄_图表源文件/" + p.relative_to(STAGE).as_posix()
        if zf.read(arc) != p.read_bytes():
            byte_mismatch.append(arc)
    ck("zip_member_bytes_match_staged", not byte_mismatch, byte_mismatch)
zip_sha = sha_file(ZIP_PATH)
ck("zip_sha_matches_build_meta", zip_sha == build_meta["zip_sha256"], zip_sha)
ck("zip_has_20_members_meta", len(build_meta["zip_members"]) == 20)

# 7 unchanged upstream artifacts
ck("layout_docx_unchanged", sha_file(D3 / "Manuscript_zh_v7_矿业安全与环保_投稿排版.docx").startswith("7a7d9869"))
ck("layout_pdf_unchanged", sha_file(D3 / "Manuscript_zh_v7_矿业安全与环保_投稿排版.pdf").startswith("061c4f52"))

fails = [c for c in checks if not c["ok"]]
res = {
    "manuscript_sha256": ms_sha,
    "zip_path": str(ZIP_PATH),
    "zip_bytes": ZIP_PATH.stat().st_size,
    "zip_sha256": zip_sha,
    "zip_members": len(names),
    "xlsx_sha256": sha_file(xlsx_path),
    "readme_sha256": sha_file(STAGE / "README_图表源文件清单.txt"),
    "total_checks": len(checks),
    "passed": len(checks) - len(fails),
    "failed": len(fails),
    "checks": checks,
}
OUT_JSON.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
print(f"CHECKS total={len(checks)} passed={len(checks)-len(fails)} failed={len(fails)}")
print("ZIP", ZIP_PATH.name, res["zip_bytes"], "sha256", zip_sha)
print("XLSX", res["xlsx_sha256"])
print("README", res["readme_sha256"])
sys.exit(1 if fails else 0)
