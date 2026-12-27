# -*- coding: utf-8 -*-
"""核验《矿业安全与环保》v7 投稿排版 DOCX/PDF 与源稿一致、版式要素、
三线表、黑白灰阶图、Word 字数与 PDF 页面完整性。"""
import re, sys, json, hashlib, zipfile, importlib.util, io
from pathlib import Path
from docx import Document
from PIL import Image
import pymupdf as fitz

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = BASE / "论文流水线" / "阶段3-MSHA地下位置方法"
ALT = BASE / "论文流水线" / "_src" / "round016_msha_loc" / "alt_journal_kyhb"
SRC_MD = ROOT / "Manuscript_zh_v7_矿业安全与环保.md"
DOCX = ROOT / "Manuscript_zh_v7_矿业安全与环保_投稿排版.docx"
PDF = ROOT / "Manuscript_zh_v7_矿业安全与环保_投稿排版.pdf"
GRAY_DIR = ROOT / "figures" / "kyhb_gray"
OUT_JSON = ALT / "verify_zh_kyhb_layout_v7.json"
WORDS_JSON = ALT / "zh_kyhb_pdf_pages_v7.json"
EXPECTED_MD_SHA = "3687efb207ff321970299c04c92b93d49e02d6293f4a847e7aeea8609ad80682"

spec = importlib.util.spec_from_file_location("builder", ALT / "build_zh_kyhb_docx_v7.py")
builder = importlib.util.module_from_spec(spec); spec.loader.exec_module(builder)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s.replace("**", ""))


checks = []
def chk(name, cond, detail=""):
    checks.append({"name": name, "pass": bool(cond), "detail": str(detail)[:300]})


text = SRC_MD.read_text(encoding="utf-8")
meta, body, tables, refs, figs = builder.parse_manuscript(text)
chk("source_md_sha256_unchanged", sha256(SRC_MD) == EXPECTED_MD_SHA, sha256(SRC_MD))
chk("source_parse_4_tables", len(tables) == 4, len(tables))
chk("source_parse_20_refs", len(refs) == 20, len(refs))
chk("source_parse_3_figures", len(figs) == 3, len(figs))
chk("source_title_19_han", len(re.findall(r"[\u4e00-\u9fff]", meta["title"])) == 19, meta["title"])
chk("source_zh_abstract_442_han", len(re.findall(r"[\u4e00-\u9fff]", meta["zh_abstract"])) == 442,
    len(re.findall(r"[\u4e00-\u9fff]", meta["zh_abstract"])))
chk("source_keywords_6", len(meta["zh_keywords"].split("，")) == 6, meta["zh_keywords"])
chk("source_first_bio_present", len(meta.get("first_bio", "")) > 0 and len(meta["first_bio"]) <= 100,
    len(meta.get("first_bio", "")))

d = Document(DOCX)
paras = [p.text for p in d.paragraphs]
paras_nonempty = [p for p in paras if p.strip()]
all_paras_norm = "\n".join(norm(p) for p in paras)
cell_texts = []
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            cell_texts.append(c.text)
cells_norm = "\n".join(norm(x) for x in cell_texts)
all_doc_norm = all_paras_norm + "\n" + cells_norm

cols = [s._sectPr.xpath("./w:cols/@w:num") for s in d.sections]
chk("docx_sections_10", len(d.sections) == 10, len(d.sections))
chk("docx_columns_alternating_1_2", [c[0] if c else "1" for c in cols] == ["1","2","1","2","1","2","1","2","1","2"],
    [c[0] if c else "1" for c in cols])
chk("docx_tables_6_objects", len(d.tables) == 6, len(d.tables))
chk("docx_table_rows", [len(t.rows) for t in d.tables] == [10, 7, 7, 7, 7, 10],
    [len(t.rows) for t in d.tables])
chk("docx_table_cols", [len(t.columns) for t in d.tables] == [8, 7, 5, 2, 4, 6],
    [len(t.columns) for t in d.tables])
chk("docx_figures_embedded_3", len(d.inline_shapes) == 3, len(d.inline_shapes))
chk("docx_title_present", norm(meta["title"]) in all_paras_norm)
chk("docx_en_title_present", norm(meta["en_title"]) in all_paras_norm)
chk("docx_authors_present", norm("王呈瑄，杨卫华") in all_paras_norm)
chk("docx_aff_present", norm("中国矿业大学 安全工程学院，江苏 徐州 221116") in all_paras_norm)
chk("docx_zh_abstract_present", norm(meta["zh_abstract"]) in all_paras_norm)
chk("docx_en_abstract_present", norm(meta["en_abstract"]) in all_paras_norm)
chk("docx_zh_keywords_present", norm(meta["zh_keywords"]) in all_paras_norm)
chk("docx_en_keywords_present", norm(meta["en_keywords"]) in all_paras_norm)
chk("docx_cls_present", norm("中图分类号：TD77") in all_paras_norm and norm("文献标志码：A") in all_paras_norm)
chk("docx_first_bio_present", norm(meta["first_bio"]) in all_paras_norm)

body_missing = []
for kind, val in body:
    if kind == "table":
        continue
    if kind == "refs_heading":
        continue
    if norm(val) not in all_paras_norm:
        body_missing.append(str(val)[:80])
chk("all_body_items_present", len(body_missing) == 0, f"missing {len(body_missing)}: {body_missing[:3]}")

cell_mismatch = []
ti = 0
for tb in tables:
    for blk in tb["blocks"]:
        table = d.tables[ti]
        for ri, row in enumerate(blk["rows"]):
            for ci, v in enumerate(row):
                if norm(table.cell(ri, ci).text) != norm(v):
                    cell_mismatch.append((tb["num"], ti, ri, ci, v, table.cell(ri, ci).text))
        ti += 1
chk("all_table_cells_exact", len(cell_mismatch) == 0, f"mismatch {len(cell_mismatch)}: {cell_mismatch[:2]}")
for tb in tables:
    chk(f"table{tb['num']}_cap_cn", norm(tb["cap_cn"]) in all_paras_norm)
    chk(f"table{tb['num']}_cap_en", norm(tb["cap_en"]) in all_paras_norm)
    chk(f"table{tb['num']}_note", norm(tb["note"]) in all_paras_norm, tb["note"][:40])
    for bi, blk in enumerate(tb["blocks"]):
        if blk["label"]:
            chk(f"table{tb['num']}_panel{bi}_label", norm(blk["label"]) in all_paras_norm, blk["label"])
for i, cap in enumerate(figs, 1):
    chk(f"figure{i}_caption", norm(cap) in all_paras_norm)
ref_missing = [r[:60] for r in refs if norm(r) not in all_paras_norm]
chk("all_refs_present", len(ref_missing) == 0, f"missing {len(ref_missing)}: {ref_missing[:2]}")
chk("no_markdown_bold_residue", "**" not in "\n".join(paras), [p for p in paras if "**" in p][:3])
chk("no_table_pipe_residue", "|" not in "\n".join(paras))
chk("no_source_version_header_residue", "中文投稿稿" not in "\n".join(paras))

# DOCX typography: every body paragraph from the source is 10.5 pt / 16 pt fixed;
# tables and captions are 7.5 pt (6 hao).
body_para_ok = 0
body_para_bad = []
p_by_norm = {norm(p.text): p for p in d.paragraphs if p.text.strip()}
body_p_count = 0
for kind, val in body:
    if kind != "p":
        continue
    body_p_count += 1
    p = p_by_norm.get(norm(val))
    if p is None:
        body_para_bad.append(("missing", str(val)[:25]))
        continue
    sizes = {round(r.font.size.pt, 1) for r in p.runs if r.text.strip() and r.font.size}
    ls = p.paragraph_format.line_spacing
    if sizes == {10.5} and ls is not None and abs(float(ls.pt) - 16.0) < 0.01:
        body_para_ok += 1
    else:
        body_para_bad.append((str(val)[:25], sorted(sizes), ls))
chk("docx_all_body_paragraphs_10_5pt_16pt", body_para_ok == body_p_count and len(body_para_bad) == 0,
    f"ok={body_para_ok}/{body_p_count}, bad={body_para_bad[:2]}")
table_sizes = set()
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    if r.text.strip() and r.font.size:
                        table_sizes.add(round(r.font.size.pt, 1))
chk("docx_table_text_7_5pt", table_sizes == {7.5}, sorted(table_sizes))
cap_sizes = []
for p in d.paragraphs:
    txt = p.text.strip()
    if txt.startswith("表") or txt.startswith("Table ") or txt.startswith("Figure "):
        s = {round(r.font.size.pt, 1) for r in p.runs if r.text.strip() and r.font.size}
        if s:
            cap_sizes.append((txt[:12], sorted(s)))
chk("docx_table_figure_captions_7_5pt", len(cap_sizes) >= 11 and all(s == [7.5] for _, s in cap_sizes),
    cap_sizes[:4])

with zipfile.ZipFile(DOCX) as z:
    media = sorted([n for n in z.namelist() if n.startswith("word/media/")],
                   key=lambda n: int(re.search(r"(\d+)", Path(n).stem).group(1)) if re.search(r"(\d+)", Path(n).stem) else 0)
    chk("embedded_media_3", len(media) == 3, media)
    media_hashes = [hashlib.sha256(z.read(n)).hexdigest() for n in media]
    gray_modes = []
    for n in media:
        im = Image.open(io.BytesIO(z.read(n)))
        gray_modes.append(im.mode)
gray_hashes = [sha256(GRAY_DIR / f"Figure{i}.png") for i in (1, 2, 3)]
chk("embedded_media_match_gray_figures", media_hashes == gray_hashes, media_hashes)
chk("embedded_media_are_grayscale_L", gray_modes == ["L", "L", "L"], gray_modes)

doc = fitz.open(PDF)
chk("pdf_pages_within_6_8", 6 <= len(doc) <= 8, len(doc))
chk("pdf_a4", all(abs(pg.rect.width - 595.3) < 1.5 and abs(pg.rect.height - 841.9) < 1.5 for pg in doc))
foot_ok = True
overflow = []
for i, pg in enumerate(doc, 1):
    txt = pg.get_text()
    if f"第 {i} 页" not in txt.replace("\n", " "):
        foot_ok = False
    for b in pg.get_text("blocks"):
        x0, y0, x1, y1, s = b[:5]
        if not s.strip():
            continue
        if y0 > 795:
            continue
        if x0 < 38 or x1 > 557 or y0 < 38 or y1 > 805:
            overflow.append((i, round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1), s.strip()[:30]))
    for img in pg.get_image_info():
        x0, y0, x1, y1 = img["bbox"]
        if x0 < 38 or x1 > 557 or y0 < 38 or y1 > 805:
            overflow.append((i, "IMG", round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)))
chk("pdf_page_numbers_1_to_n", foot_ok)
chk("pdf_no_content_overflow", len(overflow) == 0, overflow[:3])

num_re = re.compile(r"\d+(?:\.\d+)?(?:e-?\d+)?")
docx_nums = num_re.findall(all_paras_norm + "\n" + cells_norm)
pdf_norm = norm(" ".join(pg.get_text() for pg in doc))
missing_nums = sorted(set(n for n in docx_nums if n not in pdf_norm))
chk("pdf_has_all_docx_numeric_tokens", len(missing_nums) == 0, f"missing {missing_nums[:10]}")
p1 = norm(doc[0].get_text())
chk("pdf_p1_header", norm(meta["title"]) in p1 and norm(meta["en_title"]) in p1 and norm(meta["zh_abstract"]) in p1)
pdf_all = norm(" ".join(pg.get_text() for pg in doc))
chk("pdf_tables_1_to_4", all((f"表{n}" in pdf_all or f"表 {n}" in pdf_all) for n in range(1, 5)))
chk("pdf_figures_1_to_3", all((f"Figure{i}" in pdf_all) for i in range(1, 4)))
chk("pdf_panels_ab", pdf_all.count("PanelA") >= 2 and pdf_all.count("PanelB") >= 2, (pdf_all.count("PanelA"), pdf_all.count("PanelB")))
chk("pdf_3_images", sum(len(pg.get_images()) for pg in doc) == 3, sum(len(pg.get_images()) for pg in doc))
img_widths = []
for pg in doc:
    for img in pg.get_image_info():
        img_widths.append(round((img["bbox"][2] - img["bbox"][0]) / 72 * 2.54, 2))
chk("pdf_figure_widths_reasonable", len(img_widths) == 3 and min(img_widths) >= 13.0, img_widths)

# caption and table on same page
cap_pages = {}
for n in range(1, 5):
    hits = []
    for i, pg in enumerate(doc, 1):
        lines = [ln.strip() for ln in pg.get_text().splitlines()]
        if any(re.match(rf"^表\s*{n}\s+", ln) for ln in lines):
            hits.append(i)
    cap_pages[n] = hits
chk("table_captions_found", all(len(cap_pages[n]) >= 1 for n in range(1, 5)), cap_pages)
# key table body tokens on same page as caption
same_page = {}
for n, key in [(1, "55 221"), (2, "Bonferroni"), (3, "Poisson"), (4, "S8")]:
    same_page[n] = any(key in doc[p-1].get_text() for p in cap_pages[n] if p >= 1) if cap_pages[n] else False
chk("table_caption_and_body_same_page", all(same_page.values()), same_page)

word_stats = json.loads(WORDS_JSON.read_text(encoding="utf-8")) if WORDS_JSON.exists() else {}
chk("word_page_count_matches_pdf", int(word_stats.get("pages", -1)) == len(doc), (word_stats.get("pages"), len(doc)))

observations = []
if word_stats.get("words", 0) > 8000:
    observations.append(f"Word 字数统计 {word_stats.get('words')} 超过须知提示的 8000 字（word-like 口径 7,995），按'不宜超过'记录为观察项，投稿时在字数栏如实填写并关注编辑部口径")
if word_stats.get("words", 0) < 6000:
    observations.append(f"Word 字数统计 {word_stats.get('words')} 低于 6000 字")

docx_bytes = DOCX.stat().st_size; pdf_bytes = PDF.stat().st_size
result = {
    "checks_total": len(checks),
    "passed": sum(1 for c in checks if c["pass"]),
    "failed": sum(1 for c in checks if not c["pass"]),
    "docx_bytes": docx_bytes, "docx_sha256": sha256(DOCX),
    "pdf_bytes": pdf_bytes, "pdf_sha256": sha256(PDF), "pdf_pages": len(doc),
    "word_stats": word_stats,
    "figure_widths_cm": img_widths,
    "table_caption_pages": cap_pages,
    "observations": observations,
    "failed_checks": [c for c in checks if not c["pass"]],
    "checks": checks,
}
OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: v for k, v in result.items() if k != "checks"}, ensure_ascii=False, indent=2))
if result["failed"]:
    sys.exit(2)
