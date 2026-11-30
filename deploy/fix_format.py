# -*- coding: utf-8 -*-
"""按参考范文统一论文格式。"""
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

DOC = Path(r"E:\基于python的轻量化web小说平台\基于Python的轻量级网络文学平台的设计与实现.docx")
TITLE = "基于Python的轻量级网络文学平台的设计与实现"

CN_FONT = "宋体"
EN_FONT = "Times New Roman"


def set_run_font(run, size=None, bold=None, cn=CN_FONT, en=EN_FONT):
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    run.font.name = en
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.append(rfonts)
    rfonts.set(qn("w:eastAsia"), cn)
    rfonts.set(qn("w:ascii"), en)
    rfonts.set(qn("w:hAnsi"), en)


def style_fonts(style, size, bold, cn=CN_FONT, en=EN_FONT):
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.name = en
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.append(rfonts)
    rfonts.set(qn("w:eastAsia"), cn)
    rfonts.set(qn("w:ascii"), en)
    rfonts.set(qn("w:hAnsi"), en)


def set_first_line_chars(pf, chars=2):
    """首行缩进按字符数（Word 的 firstLineChars）。"""
    ind = pf.element.find(qn("w:ind"))
    if ind is None:
        ind = pf.element.makeelement(qn("w:ind"), {})
        pf.element.append(ind)
    ind.set(qn("w:firstLineChars"), str(chars * 100))


def main():
    doc = Document(str(DOC))

    # ---------- 1. 版面 ----------
    for sec in doc.sections:
        sec.top_margin = Cm(3.0)
        sec.bottom_margin = Cm(2.7)
        sec.left_margin = Cm(3.0)
        sec.right_margin = Cm(3.0)
        sec.gutter = Cm(1.0)
        sec.header_distance = Cm(1.9)
        sec.footer_distance = Cm(1.7)

        # 页眉改成新标题
        for p in sec.header.paragraphs:
            if p.text.strip():
                for r in p.runs:
                    r.text = ""
                if p.runs:
                    p.runs[0].text = TITLE
                else:
                    p.text = TITLE
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    set_run_font(r, size=9, bold=False)
            for r in p.runs:
                set_run_font(r, size=9, bold=False)

        # 页脚页码字号
        for p in sec.footer.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                set_run_font(r, size=9, bold=False)

    print("[OK] 版面：边距 3/2.7/3/3，装订线 1cm，页眉 1.9/页脚 1.7")

    # ---------- 2. 正文样式 ----------
    normal = doc.styles["Normal"]
    style_fonts(normal, 12, False)
    pf = normal.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.line_spacing = Pt(32)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.first_line_indent = Pt(24)
    set_first_line_chars(pf, 2)
    print("[OK] 正文：宋体/Times 小四(12pt)，固定 32 磅，首行缩进 2 字符")

    # ---------- 3. 标题样式 ----------
    specs = {
        "Heading 1": dict(size=16, before=17, after=16.5, align=WD_ALIGN_PARAGRAPH.CENTER, indent=0),
        "Heading 2": dict(size=15, before=12, after=6, align=WD_ALIGN_PARAGRAPH.LEFT, indent=0),
        "Heading 3": dict(size=14, before=10, after=4, align=WD_ALIGN_PARAGRAPH.LEFT, indent=0),
    }
    for name, spec in specs.items():
        try:
            st = doc.styles[name]
        except KeyError:
            continue
        style_fonts(st, spec["size"], True)
        p = st.paragraph_format
        p.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        p.line_spacing = Pt(22)
        p.space_before = Pt(spec["before"])
        p.space_after = Pt(spec["after"])
        p.alignment = spec["align"]
        p.first_line_indent = Pt(spec["indent"])
    print("[OK] 标题：一级 16pt / 二级 15pt / 三级 14pt，均宋体加粗、固定 22 磅")

    # ---------- 4. 题注 ----------
    try:
        cap = doc.styles["Caption"]
        style_fonts(cap, 10.5, False)
        cp = cap.paragraph_format
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.line_spacing_rule = WD_LINE_SPACING.SINGLE
        cp.space_before = Pt(6)
        cp.space_after = Pt(6)
        cp.first_line_indent = Pt(0)
        print("[OK] 图表题注：宋体五号(10.5pt)、居中、单倍行距")
    except KeyError:
        pass

    # ---------- 5. 清理标题里的直接格式 ----------
    size_map = {"Heading 1": 16, "Heading 2": 15, "Heading 3": 14}
    fixed = 0
    for p in doc.paragraphs:
        name = p.style.name
        if name in size_map:
            for r in p.runs:
                set_run_font(r, size=size_map[name], bold=True)
            fixed += 1
    print(f"[OK] 标题段落直接格式已归一：{fixed} 个")

    # ---------- 6. 正文 run 补字体与字号（只处理未显式设置字号的）----------
    run_fixed = 0
    for p in doc.paragraphs:
        if p.style.name != "Normal":
            continue
        for r in p.runs:
            if r.font.size is None:
                set_run_font(r, size=12)
                run_fixed += 1
            else:
                # 已有字号（封面、摘要标题等）只补中文字体
                rpr = r._element.get_or_add_rPr()
                rfonts = rpr.find(qn("w:rFonts"))
                if rfonts is None:
                    rfonts = rpr.makeelement(qn("w:rFonts"), {})
                    rpr.append(rfonts)
                if rfonts.get(qn("w:eastAsia")) is None:
                    rfonts.set(qn("w:eastAsia"), CN_FONT)
    print(f"[OK] 正文字体补齐：{run_fixed} 个 run")

    # ---------- 7. 表格字号统一为 9pt 宋体 ----------
    tbl_cells = 0
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.first_line_indent = Pt(0)
                    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
                    for r in p.runs:
                        set_run_font(r, size=9)
                        tbl_cells += 1
    print(f"[OK] 表格文本统一：{tbl_cells} 个 run")

    doc.save(str(DOC))
    print("已保存：", DOC.name)


if __name__ == "__main__":
    main()