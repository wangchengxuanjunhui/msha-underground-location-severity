# -*- coding: utf-8 -*-
"""按《矿业安全与环保》投稿须知把 Manuscript_zh_v7_矿业安全与环保.md 排成
双栏投稿 Word：文首中英文题录单栏，正文双栏 5 号字 16 磅固定行距，
4 张表与 3 张图随文以通栏单栏块排在对应位置，图表文字 6 号字，
三线表，黑白灰阶图，参考文献双语著录。
只做版式转换，不改稿件文字、数字、表值或文献。"""
import re, sys, json, hashlib, zipfile
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = BASE / "论文流水线" / "阶段3-MSHA地下位置方法"
SRC_MD = ROOT / "Manuscript_zh_v7_矿业安全与环保.md"
EXPECTED_MD_SHA = "3687efb207ff321970299c04c92b93d49e02d6293f4a847e7aeea8609ad80682"
FIG_DIR = ROOT / "figures"
GRAY_DIR = FIG_DIR / "kyhb_gray"
OUT_DOCX = ROOT / "Manuscript_zh_v7_矿业安全与环保_投稿排版.docx"
OUT_CHECK = BASE / "论文流水线" / "_src" / "round016_msha_loc" / "alt_journal_kyhb" / "build_zh_kyhb_docx_v7_check.json"
GRAY_META = BASE / "论文流水线" / "_src" / "round016_msha_loc" / "alt_journal_kyhb" / "kyhb_gray_figures_v7.json"

FONT_CN = "宋体"
FONT_HEI = "黑体"
FONT_KAI = "楷体"
FONT_EN = "Times New Roman"
BODY = 10.5          # 五号
LINE = 16.0          # 16 磅固定行距
TABLE_FONT = 7.5     # 六号
CAP_FONT = 7.5
TABLE_W = 17.4
PAGE_W = 21.0
PAGE_H = 29.7
MARGIN_LR = 1.5
MARGIN_TB = 1.55
COL_GAP_TWIPS = 300


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def set_run(run, size=BODY, bold=False, cn=FONT_CN, en=FONT_EN, superscript=None, italic=False):
    run.font.name = en
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts"); rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), en); rFonts.set(qn("w:hAnsi"), en); rFonts.set(qn("w:eastAsia"), cn)
    if superscript is not None:
        run.font.superscript = superscript
    return run


def para(doc, text="", size=BODY, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         first_indent=None, before=0, after=0, line=None, keep_next=False,
         left_indent=None, hanging=None, cn=FONT_CN, en=FONT_EN):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    if first_indent is not None:
        pf.first_line_indent = Pt(first_indent)
    if left_indent is not None:
        pf.left_indent = Pt(left_indent)
    if hanging is not None:
        pf.first_line_indent = Pt(-hanging)
    pf.space_before = Pt(before); pf.space_after = Pt(after)
    if line is not None:
        pf.line_spacing = Pt(line)
    if keep_next:
        pf.keep_with_next = True
    if text:
        r = p.add_run(text); set_run(r, size, bold, cn=cn, en=en)
    return p


CITE_RE = re.compile(r"(\[\d+(?:\s*[,\-–—，]\s*\d+)*\])")
BOLD_RE = re.compile(r"(\*\*.+?\*\*)")


def add_runs_with_citations(p, text, size=BODY, bold=False, cn=FONT_CN):
    for seg in CITE_RE.split(text):
        if not seg:
            continue
        r = p.add_run(seg)
        if CITE_RE.fullmatch(seg):
            set_run(r, size, bold, cn=cn, superscript=True)
        else:
            set_run(r, size, bold, cn=cn)


def add_marked_text(p, text, size=BODY, base_bold=False, cn=FONT_CN):
    for seg in BOLD_RE.split(text):
        if not seg:
            continue
        if seg.startswith("**") and seg.endswith("**") and len(seg) >= 4:
            add_runs_with_citations(p, seg[2:-2], size, True, cn=cn)
        else:
            add_runs_with_citations(p, seg, size, base_bold, cn=cn)


def set_columns(section, num, space=COL_GAP_TWIPS):
    sectPr = section._sectPr
    cols = sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols"); sectPr.append(cols)
    cols.set(qn("w:num"), str(num))
    cols.set(qn("w:space"), str(space))
    cols.set(qn("w:equalWidth"), "1")
    return section


def set_margins(section):
    section.page_width = Cm(PAGE_W); section.page_height = Cm(PAGE_H)
    section.left_margin = Cm(MARGIN_LR); section.right_margin = Cm(MARGIN_LR)
    section.top_margin = Cm(MARGIN_TB); section.bottom_margin = Cm(MARGIN_TB)
    section.header_distance = Cm(0.8); section.footer_distance = Cm(0.8)


def add_page_field(paragraph):
    run = paragraph.add_run()
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = "1"
    fld3 = OxmlElement("w:fldChar"); fld3.set(qn("w:fldCharType"), "end")
    run._r.append(fld1); run._r.append(instr); run._r.append(fld2); run._r.append(t); run._r.append(fld3)
    return run


def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.first_child_found_in("w:tcBorders")
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders"); tcPr.append(tcBorders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        if edge in kwargs:
            ed = tcBorders.find(qn("w:" + edge))
            if ed is None:
                ed = OxmlElement("w:" + edge); tcBorders.append(ed)
            data = kwargs[edge]
            for key in ["sz", "val", "color", "space"]:
                if key in data:
                    ed.set(qn("w:" + key), str(data[key]))


def set_table_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + edge)
        if edge in ("top", "bottom"):
            el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "12"); el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
        else:
            el.set(qn("w:val"), "nil")
        borders.append(el)
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    tblPr.append(borders)


def set_table_fixed_width(table, widths_cm):
    table.autofit = False
    tbl = table._tbl
    tblPr = tbl.tblPr
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW"); tblPr.append(tblW)
    tblW.set(qn("w:w"), str(int(sum(widths_cm) * 567)))
    tblW.set(qn("w:type"), "dxa")
    layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed"); tblPr.append(layout)
    grid = tbl.tblGrid
    for i, gc in enumerate(grid.gridCol_lst):
        if i < len(widths_cm):
            gc.set(qn("w:w"), str(int(widths_cm[i] * 567)))
    for row in table.rows:
        trPr = row._tr.get_or_add_trPr()
        cant = OxmlElement("w:cantSplit"); trPr.append(cant)
        for i, cell in enumerate(row.cells):
            if i < len(widths_cm):
                cell.width = Cm(widths_cm[i])


def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); trPr.append(h)


def clear_cell_margins(table):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side in ("top", "left", "bottom", "right"):
        el = OxmlElement("w:" + side)
        el.set(qn("w:w"), "20" if side in ("left", "right") else "0")
        el.set(qn("w:type"), "dxa"); mar.append(el)
    old = tblPr.find(qn("w:tblCellMar"))
    if old is not None:
        tblPr.remove(old)
    tblPr.append(mar)


SEP_CELL_RE = re.compile(r":?-{2,}:?")


def parse_manuscript(text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    meta = {}
    tables = []
    figures = []
    body = []
    refs = []
    for line in lines:
        s = line.strip()
        if s.startswith("## 摘要"):
            break
        for key, prefix in [("title", "# "), ("authors", "**作者：** "), ("aff", "**单位：** "),
                            ("corr", "**通信作者：** "), ("first", "**第一作者：** "),
                            ("first_bio", "**第一作者简介：** "),
                            ("en_title", "**英文题名：** "), ("en_authors", "**英文作者：** "),
                            ("en_aff", "**英文单位：** "), ("cls", "**中图分类号：** ")]:
            if s.startswith(prefix):
                if key == "cls":
                    meta[key] = s.replace("**", "").strip()
                else:
                    meta[key] = s[len(prefix):].strip().replace("**", "")
    idx_zh_abs = next(i for i, l in enumerate(lines) if l.strip() == "## 摘要")
    idx_en_abs = next(i for i, l in enumerate(lines) if l.strip() == "## Abstract")
    idx_body = next(i for i, l in enumerate(lines) if l.strip() == "## 0 引言")
    idx_figcap = next(i for i, l in enumerate(lines) if l.strip() == "## 图注")
    zh_abs_lines = []
    for l in lines[idx_zh_abs + 1:idx_en_abs]:
        if l.strip().startswith("**关键词：**"):
            meta["zh_keywords"] = l.strip()[len("**关键词：**"):].strip()
        elif l.strip() and not l.strip().startswith("#"):
            zh_abs_lines.append(l.strip())
    meta["zh_abstract"] = "".join(zh_abs_lines)
    en_abs_lines = []
    for l in lines[idx_en_abs + 1:idx_body]:
        if l.strip().startswith("**Keywords:**"):
            meta["en_keywords"] = l.strip()[len("**Keywords:**"):].strip()
        elif l.strip() and not l.strip().startswith("#"):
            en_abs_lines.append(l.strip())
    meta["en_abstract"] = " ".join(en_abs_lines)

    i = idx_body + 1
    in_refs = False
    while i < idx_figcap:
        s = lines[i].strip()
        if not s:
            i += 1; continue
        if s.startswith("## 参考文献"):
            body.append(("refs_heading", "参考文献"))
            in_refs = True; i += 1; continue
        if in_refs:
            if re.match(r"^\[\d+\]", s):
                refs.append(s)
            elif refs:
                refs[-1] += " " + s
            i += 1; continue
        m = re.match(r"^表\s*(\d+)\s+", s)
        is_table_caption = False
        if m and not s.startswith("**"):
            j0 = i + 1
            while j0 < len(lines) and not lines[j0].strip():
                j0 += 1
            if j0 < len(lines) and lines[j0].strip().startswith("**Table"):
                is_table_caption = True
        if is_table_caption:
            tnum = int(m.group(1))
            cap_cn = s
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            cap_en = ""
            if j < len(lines) and lines[j].strip().startswith("**Table"):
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
            body.append(("table", tnum))
            i = j; continue
        if s.startswith("### "):
            body.append(("h2", s[4:].strip()))
        elif s.startswith("## "):
            body.append(("h1", s[3:].strip()))
        else:
            body.append(("p", s))
        i += 1
    for l in lines[idx_figcap + 1:]:
        s = l.strip()
        if s.startswith("**Figure"):
            figures.append(s)
    return meta, body, tables, refs, figures


def make_gray_figures():
    GRAY_DIR.mkdir(parents=True, exist_ok=True)
    records = []
    for i in (1, 2, 3):
        src = FIG_DIR / f"Figure{i}.png"
        im = Image.open(src)
        gray = im.convert("L")
        out_png = GRAY_DIR / f"Figure{i}.png"
        out_tif = GRAY_DIR / f"Figure{i}.tif"
        gray.save(out_png, dpi=(600, 600), optimize=True)
        gray.save(out_tif, dpi=(600, 600), compression="tiff_lzw")
        chk_png = Image.open(out_png)
        chk_tif = Image.open(out_tif)
        rec = {
            "figure": i,
            "source_png": str(src),
            "source_sha256": sha256(src),
            "source_size": list(im.size),
            "source_mode": im.mode,
            "gray_png": str(out_png),
            "gray_png_sha256": sha256(out_png),
            "gray_png_bytes": out_png.stat().st_size,
            "gray_png_size": list(chk_png.size),
            "gray_png_mode": chk_png.mode,
            "gray_png_dpi": [round(float(x), 2) for x in chk_png.info.get("dpi", (0, 0))],
            "gray_tif": str(out_tif),
            "gray_tif_sha256": sha256(out_tif),
            "gray_tif_bytes": out_tif.stat().st_size,
            "gray_tif_size": list(chk_tif.size),
            "gray_tif_mode": chk_tif.mode,
            "gray_tif_dpi": [round(float(x), 2) for x in chk_tif.info.get("dpi", (0, 0))],
        }
        assert tuple(rec["gray_png_size"]) == tuple(im.size), rec
        assert rec["gray_png_mode"] == "L" and rec["gray_tif_mode"] == "L", rec
        assert abs(rec["gray_png_dpi"][0] - 600) < 0.1 and abs(rec["gray_png_dpi"][1] - 600) < 0.1, rec
        records.append(rec)
    GRAY_META.write_text(json.dumps({"figures": records}, ensure_ascii=False, indent=2), encoding="utf-8")
    return records


def bool_str(v):
    return "true" if v else "false"


def main():
    assert sha256(SRC_MD) == EXPECTED_MD_SHA, f"source md sha changed: {sha256(SRC_MD)}"
    gray_records = make_gray_figures()
    text = SRC_MD.read_text(encoding="utf-8")
    meta, body, tables, refs, figures = parse_manuscript(text)
    assert len(tables) == 4, f"tables={len(tables)}"
    assert len(refs) == 20, f"refs={len(refs)}"
    assert len(figures) == 3, f"figures={len(figures)}"
    assert [t["num"] for t in tables] == [1, 2, 3, 4]
    assert len(tables[0]["blocks"]) == 1
    assert len(tables[1]["blocks"]) == 2 and len(tables[2]["blocks"]) == 2
    assert len(tables[3]["blocks"]) == 1

    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = FONT_EN; st.font.size = Pt(BODY)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
    st.paragraph_format.space_before = Pt(0); st.paragraph_format.space_after = Pt(0)

    pPr = st.element.get_or_add_pPr()
    op = OxmlElement("w:overflowPunct"); op.set(qn("w:val"), "0")
    sp = pPr.find(qn("w:spacing"))
    if sp is not None:
        sp.addprevious(op)
    else:
        pPr.append(op)

    sec1 = doc.sections[0]
    set_margins(sec1); set_columns(sec1, 1, 0)

    fp = sec1.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("第 "); set_run(r, 8.0, cn=FONT_CN)
    fr = add_page_field(fp); set_run(fr, 8.0, cn=FONT_CN)
    r = fp.add_run(" 页"); set_run(r, 8.0, cn=FONT_CN)

    # ===== Header block (single column) =====
    para(doc, meta["title"], size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
         cn=FONT_HEI, before=0, after=3, line=22)
    para(doc, meta["authors"], size=12, align=WD_ALIGN_PARAGRAPH.CENTER, cn=FONT_KAI, after=1, line=15)
    para(doc, f"（{meta['aff']}）", size=9, align=WD_ALIGN_PARAGRAPH.CENTER, after=2, line=12)
    corr = meta.get("corr", "").replace("通信作者：", "")
    first = meta.get("first", "").replace("第一作者：", "")
    para(doc, f"通信作者：{corr}", size=7.5, align=WD_ALIGN_PARAGRAPH.CENTER, cn=FONT_CN, after=0, line=9.5)
    para(doc, f"第一作者：{first}", size=7.5, align=WD_ALIGN_PARAGRAPH.CENTER, cn=FONT_CN, after=3, line=9.5)

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Pt(18)
    p.paragraph_format.line_spacing = Pt(12.0)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("摘要："); set_run(r, 9, True, cn=FONT_HEI)
    r = p.add_run(meta["zh_abstract"]); set_run(r, 9, False, cn=FONT_CN)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = Pt(12.0)
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run("关键词："); set_run(r, 9, True, cn=FONT_HEI)
    r = p.add_run(meta["zh_keywords"]); set_run(r, 9, False, cn=FONT_CN)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = Pt(12.0)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(meta["cls"]); set_run(r, 9, False, cn=FONT_CN)

    para(doc, meta["en_title"], size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
         cn=FONT_EN, en=FONT_EN, after=1.5, line=15)
    para(doc, meta["en_authors"], size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER,
         cn=FONT_EN, en=FONT_EN, after=1, line=13)
    para(doc, meta["en_aff"], size=9, align=WD_ALIGN_PARAGRAPH.CENTER,
         cn=FONT_EN, en=FONT_EN, after=2.5, line=11.5)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Pt(18)
    p.paragraph_format.line_spacing = Pt(11.5)
    p.paragraph_format.space_after = Pt(1.5)
    r = p.add_run("Abstract: "); set_run(r, 9, True, cn=FONT_EN, en=FONT_EN)
    add_marked_text(p, meta["en_abstract"], 9, cn=FONT_EN)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = Pt(11.5)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("Keywords: "); set_run(r, 9, True, cn=FONT_EN, en=FONT_EN)
    r = p.add_run(meta["en_keywords"]); set_run(r, 9, False, cn=FONT_EN, en=FONT_EN)
    if meta.get("first_bio"):
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = Pt(10.5)
        p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(0)
        r = p.add_run("第一作者简介："); set_run(r, 7.5, True, cn=FONT_HEI)
        r = p.add_run(meta["first_bio"]); set_run(r, 7.5, False, cn=FONT_CN)

    def new_sec(num_cols):
        sec = doc.add_section(WD_SECTION.CONTINUOUS)
        set_margins(sec)
        set_columns(sec, num_cols, COL_GAP_TWIPS if num_cols == 2 else 0)
        return sec

    # ===== Section 2: two-column body =====
    new_sec(2)

    def add_body_paragraph(t, size=BODY):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if "http" in t else WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Pt(size * 2)
        p.paragraph_format.line_spacing = Pt(LINE)
        p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
        add_marked_text(p, t, size)
        return p

    table_widths = {
        1: [3.35, 1.45, 2.75, 1.25, 2.75, 1.25, 2.75, 1.55],
        2: {"A": [3.25, 1.35, 1.65, 3.35, 2.35, 2.35, 2.50],
            "B": [3.10, 3.50, 3.50, 3.50, 3.50]},
        3: {"A": [6.20, 10.60],
            "B": [4.40, 3.10, 4.40, 4.90]},
        4: [3.05, 1.50, 1.65, 2.95, 2.95, 4.70],
    }
    table_font = {1: 7.5, 2: 7.5, 3: 7.5, 4: 7.5}

    def emit_table(rows, widths, fs):
        nrows, ncols = len(rows), len(rows[0])
        table = doc.add_table(rows=nrows, cols=ncols)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(table)
        clear_cell_margins(table)
        if not widths or len(widths) != ncols:
            widths = [TABLE_W / ncols] * ncols
        s = sum(widths)
        widths = [w * TABLE_W / s for w in widths]
        set_table_fixed_width(table, widths)
        repeat_header(table.rows[0])
        for ri, rowvals in enumerate(rows):
            for ci in range(ncols):
                cell = table.cell(ri, ci)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                txt = rowvals[ci] if ci < len(rowvals) else ""
                cp = cell.paragraphs[0]
                cp.alignment = WD_ALIGN_PARAGRAPH.CENTER if (ri == 0 or len(txt) < 16) else WD_ALIGN_PARAGRAPH.LEFT
                cp.paragraph_format.space_before = Pt(0); cp.paragraph_format.space_after = Pt(0)
                cp.paragraph_format.line_spacing = Pt(fs + 1.0)
                r = cp.add_run(txt); set_run(r, fs, ri == 0, cn=FONT_CN)
                if ri == 0:
                    set_cell_border(cell, bottom={"sz": 8, "val": "single", "color": "000000"})

    fig_widths = {1: 15.6, 2: 15.8, 3: 15.8}

    def emit_table_and_figure(tnum):
        tb = tables[tnum - 1]
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = Pt(10.0); p.paragraph_format.keep_with_next = True
        r = p.add_run(tb["cap_cn"]); set_run(r, CAP_FONT, True, cn=FONT_HEI)
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = Pt(9.5); p.paragraph_format.keep_with_next = True
        r = p.add_run(tb["cap_en"]); set_run(r, CAP_FONT, True, cn=FONT_EN, en=FONT_EN)
        fs = table_font.get(tnum, TABLE_FONT)
        tw = table_widths.get(tnum)
        for bi, blk in enumerate(tb["blocks"]):
            if blk["label"]:
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.space_before = Pt(1.5); p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = Pt(fs + 2.0); p.paragraph_format.keep_with_next = True
                r = p.add_run(blk["label"]); set_run(r, CAP_FONT, True, cn=FONT_HEI)
                widths = tw.get(blk["label"].split(" ")[1]) if isinstance(tw, dict) else tw
            else:
                widths = tw if not isinstance(tw, dict) else None
            emit_table(blk["rows"], widths, fs)
        if tb["note"]:
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = Pt(9.2)
            p.paragraph_format.space_before = Pt(1); p.paragraph_format.space_after = Pt(2)
            r = p.add_run(tb["note"]); set_run(r, CAP_FONT, False, cn=FONT_CN)
        else:
            para(doc, "", size=4, after=2, line=4)
        if tnum in (1, 2, 3):
            cap = figures[tnum - 1]
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0; p.paragraph_format.keep_with_next = True
            run = p.add_run()
            run.add_picture(str(GRAY_DIR / f"Figure{tnum}.png"), width=Cm(fig_widths.get(tnum, 15.5)))
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = Pt(9.5)
            p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(3)
            m = re.match(r"^\*\*(Figure \d+)\*\*\s*(.*)$", cap)
            if m:
                r = p.add_run(m.group(1) + " "); set_run(r, CAP_FONT, True, cn=FONT_EN, en=FONT_EN)
                r = p.add_run(m.group(2)); set_run(r, CAP_FONT, False, cn=FONT_CN)
            else:
                add_marked_text(p, cap, CAP_FONT)

    for kind, val in body:
        if kind == "table":
            new_sec(1)
            emit_table_and_figure(val)
            new_sec(2)
        elif kind == "h1":
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = Pt(LINE)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(val); set_run(r, BODY, True, cn=FONT_HEI)
        elif kind == "h2":
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1); p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = Pt(LINE)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(val); set_run(r, BODY, True, cn=FONT_HEI)
        elif kind == "refs_heading":
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = Pt(LINE)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(val); set_run(r, BODY, True, cn=FONT_HEI)
            for ref in refs:
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.left_indent = Pt(15)
                p.paragraph_format.first_line_indent = Pt(-15)
                p.paragraph_format.line_spacing = Pt(10.6)
                p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
                r = p.add_run(ref); set_run(r, 7.5, False, cn=FONT_CN)
        else:
            add_body_paragraph(val)

    doc.save(OUT_DOCX)

    # read-back checks
    d2 = Document(OUT_DOCX)
    paras = [p.text for p in d2.paragraphs if p.text.strip()]
    cols = [s._sectPr.xpath("./w:cols/@w:num") for s in d2.sections]
    media = []
    with zipfile.ZipFile(OUT_DOCX) as z:
        media = sorted([n for n in z.namelist() if n.startswith("word/media/")],
                       key=lambda n: int(re.search(r"(\d+)", Path(n).stem).group(1)) if re.search(r"(\d+)", Path(n).stem) else 0)
        media_hashes = [hashlib.sha256(z.read(n)).hexdigest() for n in media]
    gray_hashes = [sha256(GRAY_DIR / f"Figure{i}.png") for i in (1, 2, 3)]
    check = {
        "src_md": str(SRC_MD), "src_sha256": sha256(SRC_MD),
        "out_docx": str(OUT_DOCX), "out_bytes": OUT_DOCX.stat().st_size,
        "out_sha256": sha256(OUT_DOCX),
        "sections": len(d2.sections),
        "cols": [c[0] if c else "1" for c in cols],
        "tables": len(d2.tables),
        "table_rows": [len(t.rows) for t in d2.tables],
        "table_cols": [len(t.columns) for t in d2.tables],
        "figures_embedded": len(d2.inline_shapes),
        "refs": len(refs),
        "body_items": len(body),
        "title_present": meta["title"] in paras,
        "en_title_present": meta["en_title"] in paras,
        "zh_abstract_chars": len(meta["zh_abstract"]),
        "en_abstract_words": len(meta["en_abstract"].split()),
        "table_caps_en": [t["cap_en"] for t in tables],
        "figure_caps": figures,
        "gray_figures": gray_records,
        "embedded_media": media,
        "embedded_media_hashes": media_hashes,
        "gray_hashes": gray_hashes,
        "embedded_media_match_gray": media_hashes == gray_hashes,
    }
    OUT_CHECK.write_text(json.dumps(check, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in check.items() if k not in ("gray_figures",)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
