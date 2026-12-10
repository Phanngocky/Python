"""
Bộ khung thiết kế slide PowerPoint chuẩn 16:9 cho Giáo trình Python Kỹ thuật.
Hỗ trợ đầy đủ tiếng Việt (Segoe UI / Consolas), bảng biểu, hộp mã nguồn tối,
khung thẻ nội dung và chèn hình ảnh giữ nguyên tỷ lệ khung hình.
"""
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# Bảng màu chủ đạo (Kỹ thuật hiện đại - Navy & Electric Blue)
NAVY = RGBColor(0x0F, 0x29, 0x42)
BLUE = RGBColor(0x1B, 0x6C, 0xA8)
SKY = RGBColor(0x38, 0xBD, 0xF8)
LIGHT_BLUE = RGBColor(0x93, 0xC5, 0xFD)
BG_LIGHT = RGBColor(0xF7, 0xF9, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)
BORDER_GRAY = RGBColor(0xCB, 0xD5, 0xE1)
ROW_ALT = RGBColor(0xEE, 0xF4, 0xFA)

CODE_HEADER = RGBColor(0x0F, 0x17, 0x2A)
CODE_BG = RGBColor(0x1E, 0x29, 0x3B)
CODE_FG = RGBColor(0xE2, 0xE8, 0xF0)

NOTE_BG = RGBColor(0xFE, 0xF3, 0xC7)
NOTE_BORDER = RGBColor(0xD9, 0x77, 0x06)
NOTE_TEXT = RGBColor(0x78, 0x35, 0x0F)

FONT_MAIN = "Segoe UI"
FONT_CODE = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def new_deck(chapter_short_label):
    """Tạo đối tượng Presentation 16:9 mới kèm nhãn chương dùng cho footer."""
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    prs._chapter_label = chapter_short_label
    return prs


def _set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_rect(slide, x, y, w, h, fill_color, border_color=None, border_pt=1.0, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if border_color is not None:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    if rounded:
        try:
            shp.adjustments[0] = 0.04
        except Exception:
            pass
    return shp


def _add_textbox(slide, x, y, w, h, text="", font_size=15, bold=False, color=TEXT_DARK,
                 font_name=FONT_MAIN, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    if text:
        p = tf.paragraphs[0]
        p.alignment = align
        run = p.add_run()
        run.text = text
        run.font.name = font_name
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.color.rgb = color
    return tb


def _add_bullets_to_tf(tf, bullets, font_size=14, color=TEXT_DARK, space_after=7):
    tf.word_wrap = True
    for idx, item in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.18
        if isinstance(item, tuple):
            lead, rest = item
            r0 = p.add_run()
            r0.text = "▪ " + lead + " "
            r0.font.name = FONT_MAIN
            r0.font.size = Pt(font_size)
            r0.font.bold = True
            r0.font.color.rgb = NAVY
            r1 = p.add_run()
            r1.text = rest
            r1.font.name = FONT_MAIN
            r1.font.size = Pt(font_size)
            r1.font.color.rgb = color
        else:
            r = p.add_run()
            r.text = "▪ " + item
            r.font.name = FONT_MAIN
            r.font.size = Pt(font_size)
            r.font.color.rgb = color


def _add_chrome(prs, slide, title):
    """Thêm thanh tiêu đề trên, dải nhấn màu xanh và chân trang kèm số slide."""
    _set_bg(slide, BG_LIGHT)
    _add_rect(slide, 0, 0, 13.333, 0.92, NAVY)
    _add_rect(slide, 0, 0.92, 13.333, 0.06, SKY)

    _add_textbox(
        slide, 0.55, 0.14, 9.8, 0.65, title,
        font_size=23, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE,
    )
    _add_textbox(
        slide, 10.45, 0.22, 2.35, 0.48, prs._chapter_label,
        font_size=11.5, bold=True, color=LIGHT_BLUE, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
    )

    # Footer
    _add_rect(slide, 0.55, 7.00, 12.23, 0.015, BORDER_GRAY)
    _add_textbox(
        slide, 0.55, 7.04, 9.8, 0.34,
        f"Kỹ thuật lập trình với Python  |  {prs._chapter_label}",
        font_size=10, color=TEXT_MUTED,
    )
    page_num = len(prs.slides)
    _add_textbox(
        slide, 11.6, 7.04, 1.18, 0.34, f"Trang {page_num}",
        font_size=10, bold=True, color=BLUE, align=PP_ALIGN.RIGHT,
    )


def _add_note_bar(slide, note_text, y=6.20, h=0.64):
    _add_rect(slide, 0.55, y, 12.23, h, NOTE_BG, border_color=NOTE_BORDER, border_pt=1.0, rounded=True)
    _add_textbox(
        slide, 0.72, y + 0.05, 11.9, h - 0.10, "Lưu ý: " + note_text,
        font_size=12.5, bold=True, color=NOTE_TEXT, anchor=MSO_ANCHOR.MIDDLE,
    )


def add_cover_slide(prs, chapter_tag, title, subtitle, meta_items):
    """Tạo slide bìa chương chuyên nghiệp nền Navy."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _set_bg(slide, NAVY)

    # Dải trang trí hình học bên trái và góc phải
    _add_rect(slide, 0, 0, 0.38, 7.5, SKY)
    _add_rect(slide, 0.38, 0, 0.12, 7.5, BLUE)
    _add_rect(slide, 10.7, 0, 2.633, 7.5, RGBColor(0x13, 0x35, 0x54))
    _add_rect(slide, 10.7, 0, 0.06, 7.5, BLUE)

    # Nhãn môn học & chương
    _add_textbox(
        slide, 1.0, 0.85, 9.2, 0.45, "GIÁO TRÌNH KỸ THUẬT LẬP TRÌNH VỚI PYTHON",
        font_size=13, bold=True, color=LIGHT_BLUE,
    )
    badge = _add_rect(slide, 1.0, 1.48, 2.7, 0.46, BLUE, rounded=True)
    _add_textbox(
        slide, 1.0, 1.48, 2.7, 0.46, chapter_tag,
        font_size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
    )

    # Tiêu đề chính và phụ đề
    _add_textbox(slide, 1.0, 2.20, 9.3, 1.85, title, font_size=35, bold=True, color=WHITE)
    _add_textbox(slide, 1.0, 4.15, 9.2, 0.95, subtitle, font_size=17, color=LIGHT_BLUE)

    # Thẻ thông tin thời lượng / đối tượng ở dưới
    _add_rect(slide, 1.0, 5.45, 9.2, 1.35, RGBColor(0x16, 0x3A, 0x5C), border_color=SKY, border_pt=1.0, rounded=True)
    tb = _add_textbox(slide, 1.25, 5.58, 8.7, 1.1)
    tf = tb.text_frame
    for idx, line in enumerate(meta_items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(4)
        r = p.add_run()
        r.text = "•  " + line
        r.font.name = FONT_MAIN
        r.font.size = Pt(13.5)
        r.font.color.rgb = WHITE

    # Trang trí mã code nhỏ bên cột phải
    _add_textbox(
        slide, 10.95, 2.2, 2.15, 3.2,
        "import numpy\nimport scipy\nimport cv2\n\n# 32h LT\n# 30h TH\n# 10 Labs",
        font_size=14, color=RGBColor(0x64, 0x99, 0xC8), font_name=FONT_CODE,
    )
    return slide


def add_cards_slide(prs, title, cards, note=None):
    """
    Tạo slide gồm 2 hoặc 3 thẻ nội dung xếp ngang.
    cards: list các dict {'heading': str, 'bullets': list[str | tuple], 'accent': RGBColor (tùy chọn)}
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _add_chrome(prs, slide, title)

    n = len(cards)
    gap = 0.28
    total_w = 12.23
    card_w = (total_w - gap * (n - 1)) / n
    card_h = 4.80 if note else 5.58
    y0 = 1.22

    accents = [BLUE, SKY, NAVY]
    for i, card in enumerate(cards):
        x = 0.55 + i * (card_w + gap)
        acc = card.get("accent", accents[i % len(accents)])
        _add_rect(slide, x, y0, card_w, card_h, WHITE, border_color=BORDER_GRAY, border_pt=1.0, rounded=True)
        _add_rect(slide, x, y0, card_w, 0.12, acc)
        _add_textbox(slide, x + 0.18, y0 + 0.20, card_w - 0.36, 0.48, card["heading"],
                     font_size=16.5, bold=True, color=NAVY)
        tb = _add_textbox(slide, x + 0.18, y0 + 0.72, card_w - 0.36, card_h - 0.85)
        _add_bullets_to_tf(tb.text_frame, card["bullets"], font_size=card.get("font_size", 13.5), space_after=6)

    if note:
        _add_note_bar(slide, note)
    return slide


def add_two_col_code_slide(prs, title, left_heading, bullets, code_title, code_text,
                           code_font_size=12, note=None):
    """Tạo slide 2 cột: bên trái lý thuyết dạng thẻ, bên phải hộp mã nguồn nền tối."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _add_chrome(prs, slide, title)

    h_box = 4.80 if note else 5.58
    y0 = 1.22

    # Cột trái (Lý thuyết)
    _add_rect(slide, 0.55, y0, 5.55, h_box, WHITE, border_color=BORDER_GRAY, border_pt=1.0, rounded=True)
    _add_rect(slide, 0.55, y0, 5.55, 0.10, BLUE)
    _add_textbox(slide, 0.75, y0 + 0.18, 5.15, 0.45, left_heading, font_size=16.5, bold=True, color=NAVY)
    tb_l = _add_textbox(slide, 0.75, y0 + 0.68, 5.15, h_box - 0.80)
    _add_bullets_to_tf(tb_l.text_frame, bullets, font_size=13.5, space_after=6)

    # Cột phải (Hộp mã nguồn tối)
    x_r, w_r = 6.35, 6.43
    _add_rect(slide, x_r, y0, w_r, h_box, CODE_BG, border_color=CODE_HEADER, border_pt=1.0, rounded=True)
    _add_rect(slide, x_r, y0, w_r, 0.42, CODE_HEADER)
    _add_textbox(slide, x_r + 0.18, y0 + 0.05, w_r - 0.36, 0.32, code_title,
                 font_size=11.5, bold=True, color=SKY, font_name=FONT_CODE, anchor=MSO_ANCHOR.MIDDLE)

    tb_c = _add_textbox(slide, x_r + 0.16, y0 + 0.48, w_r - 0.32, h_box - 0.56)
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True
    for idx, line in enumerate(code_text.strip("\n").split("\n")):
        p = tf_c.paragraphs[0] if idx == 0 else tf_c.add_paragraph()
        p.line_spacing = 1.12
        r = p.add_run()
        r.text = line
        r.font.name = FONT_CODE
        r.font.size = Pt(code_font_size)
        r.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8) if line.lstrip().startswith("#") else CODE_FG

    if note:
        _add_note_bar(slide, note)
    return slide


def add_table_slide(prs, title, headers, rows, col_widths=None, note=None, font_size=12.5):
    """Tạo slide bảng tổng hợp chuẩn đẹp mắt."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _add_chrome(prs, slide, title)

    n_rows = len(rows) + 1
    n_cols = len(headers)
    total_w = 12.23
    max_h = 4.75 if note else 5.45
    row_h = min(0.75, max_h / n_rows)
    table_h = row_h * n_rows

    tbl_shape = slide.shapes.add_table(n_rows, n_cols, Inches(0.55), Inches(1.25), Inches(total_w), Inches(table_h))
    tbl = tbl_shape.table

    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)
    else:
        for i in range(n_cols):
            tbl.columns[i].width = Inches(total_w / n_cols)

    # Header row
    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_MAIN
        r.font.size = Pt(font_size + 0.5)
        r.font.bold = True
        r.font.color.rgb = WHITE

    # Body rows
    for r_idx, row_vals in enumerate(rows, start=1):
        bg_c = WHITE if r_idx % 2 == 1 else ROW_ALT
        for c_idx, val in enumerate(row_vals):
            cell = tbl.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_c
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = str(val)
            r.font.name = FONT_MAIN
            r.font.size = Pt(font_size)
            r.font.bold = (c_idx == 0)
            r.font.color.rgb = NAVY if c_idx == 0 else TEXT_DARK

    if note:
        _add_note_bar(slide, note)
    return slide


def _place_fitted_image(slide, img_path, box_x, box_y, box_w, box_h):
    """Chèn ảnh vào khung (box_x, box_y, box_w, box_h) giữ đúng tỷ lệ gốc, căn giữa."""
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = box_w / box_h
    if ratio > box_ratio:
        w = box_w
        h = box_w / ratio
    else:
        h = box_h
        w = box_h * ratio
    x = box_x + (box_w - w) / 2.0
    y = box_y + (box_h - h) / 2.0
    slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), Inches(w), Inches(h))


def add_image_split_slide(prs, title, img_path, side_heading, bullets, caption=None):
    """Tạo slide ảnh minh họa bên trái (giữ tỷ lệ gốc) và giải thích bên phải."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _add_chrome(prs, slide, title)

    # Khung ảnh bên trái
    _add_rect(slide, 0.55, 1.22, 7.35, 5.58, WHITE, border_color=BORDER_GRAY, border_pt=1.0, rounded=True)
    img_h = 4.90 if caption else 5.30
    _place_fitted_image(slide, img_path, 0.70, 1.35, 7.05, img_h)
    if caption:
        _add_textbox(slide, 0.70, 6.32, 7.05, 0.38, caption,
                     font_size=11, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    # Khung giải thích bên phải
    _add_rect(slide, 8.15, 1.22, 4.63, 5.58, WHITE, border_color=BORDER_GRAY, border_pt=1.0, rounded=True)
    _add_rect(slide, 8.15, 1.22, 4.63, 0.10, BLUE)
    _add_textbox(slide, 8.35, 1.40, 4.23, 0.48, side_heading, font_size=16, bold=True, color=NAVY)
    tb = _add_textbox(slide, 8.35, 1.92, 4.23, 4.75)
    _add_bullets_to_tf(tb.text_frame, bullets, font_size=13.5, space_after=7)
    return slide


def add_full_image_slide(prs, title, img_path, takeaway):
    """Tạo slide hiển thị hình đa biểu đồ kích thước lớn kèm thanh tóm tắt ở dưới."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _add_chrome(prs, slide, title)

    _add_rect(slide, 0.55, 1.20, 12.23, 4.88, WHITE, border_color=BORDER_GRAY, border_pt=1.0, rounded=True)
    _place_fitted_image(slide, img_path, 0.72, 1.30, 11.89, 4.68)
    _add_note_bar(slide, takeaway, y=6.20, h=0.64)
    return slide


def save_deck(prs, out_path):
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))
    print(f"Đã tạo slide: {out_path.name} ({len(prs.slides)} trang)")
