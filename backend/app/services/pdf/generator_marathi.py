"""
Premium PDF generator — Marathi reports.

Rendering pipeline:
  - HarfBuzz (uharfbuzz) shapes every Devanagari string — applies full
    OpenType GSUB/GPOS (akhn, pres, blws, abvs, psts, haln, kern …) so
    jod-akshar (conjuncts) and matras render correctly.
  - freetype-py rasterises each shaped glyph into a bitmap.
  - PIL composites glyphs onto a transparent RGBA canvas → PNG → RLImage.
  - Falls back to plain PIL draw.text() when libraries are absent.
  - English body content uses native ReportLab Paragraph for efficiency.
"""
import logging
import re
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable, Image as RLImage, PageBreak, Paragraph,
    SimpleDocTemplate, Spacer, Table, TableStyle,
)

try:
    import uharfbuzz as hb
    import freetype as _ft
    _HB_AVAILABLE = True
except Exception:
    hb = None
    _ft = None
    _HB_AVAILABLE = False

log = logging.getLogger(__name__)

PURPLE      = colors.HexColor("#4B0082")
DEEP_PURPLE = colors.HexColor("#2D1B4E")
GOLD        = colors.HexColor("#D4AF37")
LAVENDER    = colors.HexColor("#E6E6FA")
CREAM       = colors.HexColor("#FFF8F0")
LIGHT_GOLD  = colors.HexColor("#F4E4BC")
DARK_GOLD   = colors.HexColor("#B8962E")

MARGIN_L = 50; MARGIN_R = 50; MARGIN_T = 58; MARGIN_B = 62
PAGE_W = A4[0] - MARGIN_L - MARGIN_R
PAGE_H = A4[1] - MARGIN_T - MARGIN_B

_FONT_PATH  = None
_FONT_INDEX = 0
_DPI        = 2   # PDF point-to-pixel ratio (keep at 2 for correct sizing)
_QUALITY    = 3   # supersampling multiplier for sharp glyph rendering

_HB_FACE = None
_HB_FONT = None
_HB_UPEM = 1000
_FT_FACE = None


# ── Font registration ─────────────────────────────────────────────────────────

def _register_font() -> str:
    global _FONT_PATH, _FONT_INDEX, _HB_FACE, _HB_FONT, _HB_UPEM, _FT_FACE
    if _FONT_PATH:
        return _FONT_PATH
    candidates = [
        (r"C:\Windows\Fonts\NotoSansDevanagari-Regular.ttf", 0),
        (r"C:\Windows\Fonts\NotoSansDevanagari.ttf",         0),
        (r"C:\Windows\Fonts\Mangal.ttf",                     0),
        (r"C:\Windows\Fonts\Nirmala.ttc",                    0),
        (r"C:\Windows\Fonts\Nirmala.ttf",                    0),
        (r"C:\Program Files\Noto Fonts\NotoSansDevanagari-Regular.ttf", 0),
        ("/usr/share/fonts/opentype/noto/NotoSansDevanagari-Regular.ttf", 0),
        ("/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf", 0),
        ("/usr/share/fonts/truetype/mangal.ttf", 0),
    ]
    for fp, idx in candidates:
        if not Path(fp).exists():
            continue
        try:
            if fp.lower().endswith(".ttc"):
                pdfmetrics.registerFont(TTFont("DevFont", fp, subfontIndex=idx))
            else:
                pdfmetrics.registerFont(TTFont("DevFont", fp))
            _FONT_PATH  = fp
            _FONT_INDEX = idx
            if _HB_AVAILABLE:
                with open(fp, "rb") as fh:
                    data = fh.read()
                blob     = hb.Blob(data)
                _HB_FACE = hb.Face(blob, index=idx)
                _HB_FONT = hb.Font(_HB_FACE)
                _HB_UPEM = _HB_FACE.upem
                _HB_FONT.scale = (_HB_UPEM, _HB_UPEM)
                hb.ot_font_set_funcs(_HB_FONT)
                _FT_FACE = _ft.Face(fp, index=idx)
            return fp
        except Exception as e:
            log.debug(f"Font candidate failed {fp}: {e}")
    log.warning("No Devanagari font found")
    return ""


# ── Helpers ───────────────────────────────────────────────────────────────────

def _pil_rgba(c) -> tuple:
    if hasattr(c, "red"):
        return (int(c.red * 255), int(c.green * 255), int(c.blue * 255), 255)
    return (0, 0, 0, 255)


_DEVA_RANGE = re.compile(r'[\u0900-\u097F]')


def _has_devanagari(text: str) -> bool:
    return bool(_DEVA_RANGE.search(str(text or "")))


# ── HarfBuzz features ─────────────────────────────────────────────────────────

_HB_FEATURES = {
    "akhn": True, "rphf": True, "blwf": True, "half": True,
    "pstf": True, "vatu": True, "cjct": True, "pres": True,
    "abvs": True, "blws": True, "psts": True, "haln": True,
    "kern": True, "mark": True, "mkmk": True, "abvm": True, "blwm": True,
}


def _hb_shape(text: str):
    if not _HB_AVAILABLE or _HB_FONT is None:
        return None
    try:
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(_HB_FONT, buf, _HB_FEATURES)
        return buf.glyph_infos, buf.glyph_positions, _HB_UPEM
    except Exception as e:
        log.debug(f"HarfBuzz shape failed: {e}")
        return None


# ── freetype-py rasteriser ────────────────────────────────────────────────────

def _render_shaped_line(text: str, px_size: int, fill_rgb: tuple) -> Image.Image:
    shaped = _hb_shape(text)
    if shaped is None:
        return _pil_fallback_line(text, px_size, fill_rgb)

    infos, positions, upem = shaped
    scale = px_size / upem
    ft    = _FT_FACE
    ft.set_pixel_sizes(0, px_size)

    # Extra headroom for Devanagari top matras (anusvara, chandrabindu, etc.)
    ascender  = max(int(ft.ascender  * scale) + 8, px_size + 8)
    descender = max(abs(int(ft.descender * scale)) + 6, px_size // 3)
    img_h     = ascender + descender
    left_margin = 4
    total_w   = left_margin + sum(int(p.x_advance * scale) for p in positions) + 8

    arr = np.zeros((max(img_h, 1), max(total_w, 1), 4), dtype=np.uint8)
    cr, cg, cb = fill_rgb
    x_pen = left_margin

    for info, pos in zip(infos, positions):
        gid   = info.codepoint
        x_off = int(pos.x_offset  * scale)
        y_off = int(pos.y_offset  * scale)
        x_adv = int(pos.x_advance * scale)
        try:
            ft.load_glyph(gid, _ft.FT_LOAD_RENDER | _ft.FT_LOAD_TARGET_NORMAL)
        except Exception:
            x_pen += x_adv; continue
        bm = ft.glyph.bitmap
        if bm.width == 0 or bm.rows == 0:
            x_pen += x_adv; continue
        bm_top  = ft.glyph.bitmap_top
        bm_left = ft.glyph.bitmap_left
        x0 = x_pen + bm_left + x_off
        y0 = ascender - bm_top - y_off
        x1 = x0 + bm.width
        y1 = y0 + bm.rows
        if x1 > arr.shape[1]:
            extra = np.zeros((arr.shape[0], x1 - arr.shape[1] + 4, 4), dtype=np.uint8)
            arr = np.concatenate([arr, extra], axis=1)
        if y1 > arr.shape[0]:
            extra = np.zeros((y1 - arr.shape[0] + 4, arr.shape[1], 4), dtype=np.uint8)
            arr = np.concatenate([arr, extra], axis=0)
        cx0 = max(x0, 0); cy0 = max(y0, 0)
        cx1 = min(x1, arr.shape[1]); cy1 = min(y1, arr.shape[0])
        sx0 = cx0 - x0;  sy0 = cy0 - y0
        if cx1 > cx0 and cy1 > cy0:
            alpha   = np.array(bm.buffer, dtype=np.uint8).reshape(bm.rows, bm.width)
            a_slice = alpha[sy0:sy0+(cy1-cy0), sx0:sx0+(cx1-cx0)]
            arr[cy0:cy1, cx0:cx1, 0] = cr
            arr[cy0:cy1, cx0:cx1, 1] = cg
            arr[cy0:cy1, cx0:cx1, 2] = cb
            arr[cy0:cy1, cx0:cx1, 3] = np.maximum(arr[cy0:cy1, cx0:cx1, 3], a_slice)
        x_pen += x_adv

    return Image.fromarray(arr, "RGBA")


def _pil_fallback_line(text: str, px_size: int, fill_rgb: tuple) -> Image.Image:
    fp = _FONT_PATH or ""
    try:
        font = ImageFont.truetype(fp, px_size, index=_FONT_INDEX)
    except Exception:
        font = ImageFont.load_default()
    dummy = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    bb  = dummy.textbbox((0, 0), text, font=font)
    w   = max(bb[2] - bb[0] + 4, 1)
    h   = max(bb[3] - bb[1] + 4, 1)
    img = Image.new("RGBA", (w, h), (255, 255, 255, 0))
    ImageDraw.Draw(img).text((2, 2), text, font=font,
                             fill=(fill_rgb[0], fill_rgb[1], fill_rgb[2], 255))
    return img


# ── Word-wrap ─────────────────────────────────────────────────────────────────

def _shaped_line_width(text: str, px_size: int) -> int:
    shaped = _hb_shape(text)
    if shaped is None:
        try:
            font = ImageFont.truetype(_FONT_PATH or "", px_size, index=_FONT_INDEX)
        except Exception:
            font = ImageFont.load_default()
        dummy = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
        return dummy.textbbox((0, 0), text, font=font)[2]
    infos, positions, upem = shaped
    return sum(int(p.x_advance * px_size / upem) for p in positions)


def _wrap_shaped(text: str, px_size: int, max_px: int) -> list:
    words, lines, current = str(text).split(), [], ""
    for word in words:
        candidate = word if not current else f"{current} {word}"
        if _shaped_line_width(candidate, px_size) <= max_px:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines or [""]


# ── Main renderer ─────────────────────────────────────────────────────────────

def _render_text_images(text: str, font_size: float, color,
                        max_w_pt: float, bold=False, center=False) -> list[RLImage]:
    text = re.sub(r"<[^>]+>", "", str(text or "")).strip()
    if not text:
        buf = BytesIO()
        Image.new("RGBA", (1, 1), (255, 255, 255, 0)).save(buf, "PNG")
        buf.seek(0)
        return [RLImage(buf, width=1, height=1)]

    fill_rgb = _pil_rgba(color)[:3]
    px_size  = max(int(font_size * _QUALITY), 8)
    max_px   = int(max_w_pt * _QUALITY)
    lines    = _wrap_shaped(text, px_size, max_px)
    line_imgs = [_render_shaped_line(ln, px_size, fill_rgb) for ln in lines]

    # Split into page-safe chunks so ReportLab can paginate long Marathi text.
    max_chunk_h = int((PAGE_H - 10) * _QUALITY)
    chunks = []
    current = []
    current_h = 0
    for im in line_imgs:
        if current and current_h + im.height > max_chunk_h:
            chunks.append(current)
            current = [im]
            current_h = im.height
        else:
            current.append(im)
            current_h += im.height
    if current:
        chunks.append(current)

    flowables = []
    for chunk in chunks:
        total_h = sum(im.height for im in chunk) + 2
        total_w = max(max(im.width for im in chunk), max_px)
        canvas  = Image.new("RGBA", (total_w, total_h), (255, 255, 255, 0))
        y_off   = 0
        for im in chunk:
            x_off = max(0, (total_w - im.width) // 2) if center else 0
            canvas.paste(im, (x_off, y_off), mask=im)
            y_off += im.height
        buf = BytesIO()
        canvas.save(buf, "PNG")
        buf.seek(0)
        pdf_height = total_h / _QUALITY
        flowables.append(RLImage(buf, width=max_w_pt, height=pdf_height))
    return flowables


def _render(text: str, font_size: float, color,
            max_w_pt: float, bold=False, center=False) -> RLImage:
    images = _render_text_images(text, font_size, color, max_w_pt, bold=bold, center=center)
    return images[0] if images else RLImage(BytesIO(), width=1, height=1)


# ── Styles ────────────────────────────────────────────────────────────────────

def _styles():
    b  = getSampleStyleSheet()
    fn = "Helvetica"
    bd = "Helvetica-Bold"
    return {
        "cover_title":    ParagraphStyle("CT",  parent=b["Title"],    fontSize=32, textColor=GOLD,        alignment=TA_CENTER, fontName=bd, spaceAfter=20, leading=44),
        "cover_subtitle": ParagraphStyle("CS",  parent=b["Normal"],   fontSize=14, textColor=DEEP_PURPLE, alignment=TA_CENTER, fontName=fn, spaceAfter=50, leading=22),
        "section":        ParagraphStyle("S",   parent=b["Heading1"], fontSize=18, textColor=PURPLE,      spaceBefore=28, spaceAfter=14, fontName=bd, keepWithNext=True, leading=24),
        "subsection":     ParagraphStyle("SS",  parent=b["Heading2"], fontSize=13, textColor=DEEP_PURPLE, spaceBefore=18, spaceAfter=10, fontName=bd, keepWithNext=True, leading=18),
        "body":           ParagraphStyle("B",   parent=b["BodyText"], fontSize=10, leading=18, textColor=colors.black, alignment=TA_JUSTIFY, spaceAfter=12, spaceBefore=6, fontName=fn),
        "table_cell":     ParagraphStyle("TC",  parent=b["BodyText"], fontSize=9,  leading=15, textColor=colors.black, alignment=TA_JUSTIFY, fontName=fn),
        "table_header":   ParagraphStyle("TH",  parent=b["BodyText"], fontSize=10, leading=14, textColor=colors.white, fontName=bd),
        "toc":            ParagraphStyle("TOC", parent=b["Normal"],   fontSize=11, textColor=colors.black, leftIndent=20, spaceAfter=10, leading=18, fontName=fn),
        "year_title":     ParagraphStyle("YT",  parent=b["Heading1"], fontSize=20, textColor=GOLD, alignment=TA_CENTER, spaceAfter=18, spaceBefore=14, fontName=bd, leading=26),
    }


# ── Page header / footer ──────────────────────────────────────────────────────

def _hf(canvas, doc):
    canvas.saveState()
    canvas.setLineWidth(1)
    canvas.setStrokeColor(LIGHT_GOLD)
    canvas.line(MARGIN_L, 50, A4[0] - MARGIN_R, 50)
    label = getattr(doc, "_label", "")
    page  = doc.page
    if _FONT_PATH:
        try:
            from reportlab.lib.utils import ImageReader
            px   = 14 * _QUALITY
            text = f"ज्योतिष आचार्य — {label}   |   पृष्ठ {page}"
            im   = _render_shaped_line(text, px, (128, 128, 128))
            bg   = Image.new("RGBA", im.size, (255, 255, 255, 0))
            bg.paste(im, mask=im)
            buf  = BytesIO(); bg.save(buf, "PNG"); buf.seek(0)
            ir   = ImageReader(buf)
            canvas.drawImage(ir, MARGIN_L, 34,
                             width=min(im.width / _QUALITY, A4[0] - MARGIN_L - MARGIN_R),
                             height=im.height / _QUALITY, mask="auto")
            canvas.restoreState(); return
        except Exception as e:
            log.debug(f"Footer render failed: {e}")
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.grey)
    canvas.drawString(MARGIN_L, 42, f"Jyotish Aacharya — {label}")
    canvas.drawRightString(A4[0] - MARGIN_R, 42, f"Page {page}")
    canvas.restoreState()


# ── Flow helpers ──────────────────────────────────────────────────────────────

def _pb(s):        s.append(PageBreak())
def _sp(s, h=14):  s.append(Spacer(1, h))


def _esc(text):
    t = re.sub(r'<[^>]+>', ' ', str(text or ""))
    t = t.replace("&", "&amp;")
    return " ".join(t.split())


def _make_flowable(text: str, style, max_w=PAGE_W, bold=False, center=False):
    return _render(text, style.fontSize, style.textColor,
                   max_w, bold=bold, center=center)


def _dv(text: str, style, max_w=PAGE_W, bold=False, center=False):
    """Render Devanagari text as stacked RLImage — handles multi-line correctly."""
    text = re.sub(r"<[^>]+>", "", str(text or "")).strip()
    if not text:
        buf = BytesIO()
        Image.new("RGBA", (1, 1), (255, 255, 255, 0)).save(buf, "PNG")
        buf.seek(0)
        return RLImage(buf, width=1, height=1)
    fill_rgb = _pil_rgba(style.textColor)[:3]
    px_size  = max(int(style.fontSize * _QUALITY), 8)
    max_px   = int(max_w * _QUALITY)
    lines    = _wrap_shaped(text, px_size, max_px)
    line_imgs = [_render_shaped_line(ln, px_size, fill_rgb) for ln in lines]
    total_h  = sum(im.height for im in line_imgs) + 2
    total_w  = max(max(im.width for im in line_imgs), max_px)
    canvas_img = Image.new("RGBA", (total_w, total_h), (255, 255, 255, 0))
    y_off = 0
    for im in line_imgs:
        x_off = max(0, (total_w - im.width) // 2) if center else 0
        canvas_img.paste(im, (x_off, y_off), mask=im)
        y_off += im.height
    buf = BytesIO()
    canvas_img.save(buf, "PNG")
    buf.seek(0)
    return RLImage(buf, width=max_w, height=total_h / _QUALITY)


def _heading(s, st, text):
    _sp(s, 8)
    s.append(_dv(text, st["section"], bold=True))
    s.append(HRFlowable(width="100%", thickness=1, color=GOLD, spaceAfter=12, spaceBefore=4))
    _sp(s, 6)


def _sub(s, st, text):
    _sp(s, 8)
    s.append(_dv(text, st["subsection"], bold=True))
    _sp(s, 4)


def _para(s, st, text):
    if not text:
        return
    text = str(text).replace("✦", "●")
    t = re.sub(r"<br\s*/?>", "\n", text, flags=re.IGNORECASE)
    t = re.sub(r"</?(?:b|i|strong|em)>", "", t, flags=re.IGNORECASE)
    for block in [p.strip() for p in t.splitlines() if p.strip()]:
        flowables = _render_text_images(block, st["body"].fontSize,
                                        st["body"].textColor, PAGE_W)
        for flowable in flowables:
            s.append(flowable)
            _sp(s, 4)


def _field(s, st, label: str, content: str):
    if not content:
        return
    _sp(s, 6)
    s.append(_dv(label, st["subsection"], bold=True))
    _sp(s, 4)
    _para(s, st, content)
    _sp(s, 8)


def _cell(text, st, header=False, mx=320):
    raw   = str(text or "")
    style = st["table_header"] if header else st["table_cell"]
    return _dv(raw, style, max_w=mx, bold=header)


def _table(s, rows, cw=None, st=None):
    if not rows or not st:
        return
    if not cw:
        cw = [PAGE_W * 0.32, PAGE_W * 0.68]
    total = sum(cw)
    if total > PAGE_W:
        cw = [w * PAGE_W / total for w in cw]
    PAD = 6
    wrapped = [
        [_cell(c, st, ri == 0, mx=max(int(cw[ci]) - PAD * 2, 20))
         for ci, c in enumerate(row)]
        for ri, row in enumerate(rows)
    ]
    t = Table(wrapped, colWidths=cw, repeatRows=1, splitByRow=1)
    cmds = [
        ("VALIGN",        (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING",    (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING",   (0, 0), (-1, -1), PAD),
        ("RIGHTPADDING",  (0, 0), (-1, -1), PAD),
        ("GRID",          (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("BACKGROUND",    (0, 0), (-1, 0),  PURPLE),
    ]
    if len(rows) > 1:
        cmds.append(("BACKGROUND", (0, 1), (0, -1), LAVENDER))
    t.setStyle(TableStyle(cmds))
    s.append(t)
    _sp(s, 16)


def _loshu_cell(num, count, st):
    label = "✓" if count > 0 else "—"
    text  = f"{num}\nमोजणी: {count} {label}"
    color = DEEP_PURPLE if count > 0 else colors.grey
    return _render(text, 11, color, PAGE_W / 3 - 12, bold=(count > 0), center=True)


def _loshu_grid(s, st, grid):
    order = [[4, 9, 2], [3, 5, 7], [8, 1, 6]]
    data  = [[_loshu_cell(n, grid[n], st) for n in row] for row in order]
    cw    = PAGE_W / 3
    t = Table(data, colWidths=[cw, cw, cw], rowHeights=[60, 60, 60])
    t.setStyle(TableStyle([
        ("GRID",          (0, 0), (-1, -1), 1.5, PURPLE),
        ("ALIGN",         (0, 0), (-1, -1), "CENTER"),
        ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
        ("BACKGROUND",    (0, 0), (-1, -1), CREAM),
        ("TOPPADDING",    (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    s.append(t)
    _sp(s, 16)


# ── Cover ─────────────────────────────────────────────────────────────────────

def _cover(s, st, payload, rtype):
    u = payload["user"]
    _sp(s, 60)
    # OM symbol — plain ReportLab Paragraph (font has it)
    s.append(Paragraph("ॐ", ParagraphStyle("dec", alignment=TA_CENTER, fontSize=28, textColor=GOLD, fontName="Helvetica")))
    _sp(s, 12)
    # Title in Devanagari — use _dv so multi-glyph stacking works at large size
    s.append(_dv("ज्योतिष आचार्य", st["cover_title"], bold=True, center=True))
    _sp(s, 10)
    s.append(Paragraph("ॐ", ParagraphStyle("dec2", alignment=TA_CENTER, fontSize=18, textColor=DARK_GOLD, fontName="Helvetica")))
    _sp(s, 36)
    labels = {
        "combined":   "प्रीमियम संख्या शास्त्र आणि ज्योतिष अहवाल",
        "numerology": "प्रीमियम संख्या शास्त्र अहवाल",
        "astrology":  "प्रीमियम ज्योतिष अहवाल",
    }
    s.append(_dv(labels.get(rtype, ""), st["cover_subtitle"], center=True))
    _sp(s, 50)
    rows = [
        ["तयार केले",         u["full_name"]],
        ["जन्म तारीख",        u["date_of_birth"]],
        ["जन्म वेळ",          u["birth_time"]],
        ["जन्म स्थान",        u["birth_place"]],
    ]
    if rtype in ("combined", "numerology"):
        rows.append(["भविष्यवाणी कालावधी", payload.get("prediction_years_label", "")])
    _table(s, rows, [160, PAGE_W - 160], st)
    _pb(s)


# ── TOC ───────────────────────────────────────────────────────────────────────

def _toc(s, st, rtype):
    _heading(s, st, "विषय सूची")
    num_items = [
        "१. पवित्र जन्म तपशील",
        "२. मुख्य संख्या शास्त्र संख्या",
        "३. विस्तृत संख्या विश्लेषण",
        "५अ. जीवन पथ — विहंगावलोकन आणि अंतर्दृष्टि",
        "५ब. जीवन पथ — व्यक्तित्व आणि करिअर",
        "५क. जीवन पथ — आर्थिक आणि संबंध",
        "५ड. जीवन पथ — विवाह आणि आरोग्य",
        "५ई. जीवन पथ — आध्यात्मिक मार्ग आणि शक्तिशाली बिंदू",
        "५फ. जीवन पथ — सावली नमुने आणि चक्र",
        "६. लो शु ग्रीड",
        "७. गहाळ आणि पुनरावृत्ती संख्या",
        "८. भाग्यवान रंग, संख्या आणि दिवस",
        "९. वर्षभर सारांश",
        "१०. वर्षभर तपशीलवार भविष्यवाणी",
        "११. पवित्र उपचार",
        "१२. अंतिम आध्यात्मिक संदेश",
    ]
    ast_items = [
        "१. पवित्र जन्म तपशील",
        "२. ज्योतिष-शैली जन्म प्रोफाइल",
        "३. सौर चिन्ह आणि लक्षण",
        "४. चंद्र आर्केटाइप आणि उदयोन्मुख ऊर्जा",
        "५. ब्रह्मांडीय सारांश",
        "६. ग्रह स्थिती",
        "७. भाव स्थिती",
        "८. योग आणि दोष आढावा",
        "९. अंतिम आध्यात्मिक संदेश",
    ]
    com_items = [
        "१. पवित्र जन्म तपशील",
        "२. मुख्य संख्या शास्त्र संख्या",
        "३. विस्तृत संख्या विश्लेषण",
        "४. ज्योतिष-शैली जन्म प्रोफाइल",
        "५अ. जीवन पथ — विहंगावलोकन आणि अंतर्दृष्टि",
        "५ब. जीवन पथ — व्यक्तित्व आणि करिअर",
        "५क. जीवन पथ — आर्थिक आणि संबंध",
        "५ड. जीवन पथ — विवाह आणि आरोग्य",
        "५ई. जीवन पथ — आध्यात्मिक मार्ग आणि शक्तिशाली बिंदू",
        "५फ. जीवन पथ — सावली नमुने आणि चक्र",
        "६. लो शु ग्रीड",
        "७. गहाळ आणि पुनरावृत्ती संख्या",
        "८. भाग्यवान रंग, संख्या आणि दिवस",
        "९. वर्षभर सारांश",
        "१०. वर्षभर तपशीलवार भविष्यवाणी",
        "११. पवित्र उपचार",
        "१२. अंतिम आध्यात्मिक संदेश",
    ]
    items = {"numerology": num_items, "astrology": ast_items,
             "combined": com_items}.get(rtype, com_items)
    for item in items:
        s.append(_dv(item, st["toc"]))
    _pb(s)


# ── Main entry point ──────────────────────────────────────────────────────────

def generate_premium_pdf(filepath: str, payload: dict,
                         report_type: str = "combined", lang: str = "mr"):
    _register_font()
    st = _styles()

    doc = SimpleDocTemplate(filepath, pagesize=A4,
                            leftMargin=MARGIN_L, rightMargin=MARGIN_R,
                            topMargin=MARGIN_T,  bottomMargin=MARGIN_B)
    doc._label = {
        "combined":   "संयुक्त अहवाल",
        "numerology": "संख्या शास्त्र अहवाल",
        "astrology":  "ज्योतिष अहवाल",
    }.get(report_type, "अहवाल")

    s = []

    # ── Cover ────────────────────────────────────────────────────────────────
    try:
        _cover(s, st, payload, report_type)
    except Exception as e:
        log.error(f"Cover: {e}"); _para(s, st, "[कवर उपलब्ध नाही]")

    # ── TOC ──────────────────────────────────────────────────────────────────
    try:
        _toc(s, st, report_type)
    except Exception as e:
        log.error(f"TOC: {e}")

    # ── 1. पवित्र जन्म तपशील ────────────────────────────────────────────────
    try:
        _heading(s, st, "१. पवित्र जन्म तपशील")
        u = payload["user"]
        rows = [
            ["तयार केले",         u["full_name"]],
            ["जन्म तारीख",        u["date_of_birth"]],
            ["जन्म वेळ",          u["birth_time"]],
            ["जन्म स्थान",        u["birth_place"]],
        ]
        if report_type in ("combined", "numerology"):
            rows.append(["भविष्यवाणी कालावधी", payload.get("prediction_years_label", "")])
        _table(s, rows, [160, PAGE_W - 160], st)
        _pb(s)
    except Exception as e:
        log.error(f"S1: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

    # ── Numerology sections ───────────────────────────────────────────────────
    if report_type in ("combined", "numerology"):

        # ── 2. मुख्य संख्या शास्त्र संख्या ──────────────────────────────────
        try:
            _heading(s, st, "२. मुख्य संख्या शास्त्र संख्या")
            num = payload["numerology"]
            core_rows = [
                ["मूळ कंपन",                           "कंपन मूल्य"],
                ["जीवन पथ (पवित्र नियती)",              str(num["life_path"])],
                ["नियती (अभिव्यक्ति)",                  str(num["destiny"])],
                ["आत्मा आकांक्षा (हृदयाची इच्छा)",      str(num["soul"])],
                ["व्यक्तित्व",                          str(num["personality"])],
                ["जन्मदिन ऊर्जा",                       str(num["birthday"])],
                ["परिपक्वता संख्या (३५ नंतर)",           str(num["maturity"])],
            ]
            _table(s, core_rows, [PAGE_W * 0.65, PAGE_W * 0.35], st)
            for m in num.get("master_numbers", []):
                _para(s, st, f"✦ सक्रिय मास्टर संख्या {m['value']} — "
                             f"{m['field'].replace('_',' ').title()} क्षेत्रात.")
            _pb(s)
        except Exception as e:
            log.error(f"S2: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

        # ── 3. विस्तृत संख्या विश्लेषण ──────────────────────────────────────
        try:
            _heading(s, st, "३. विस्तृत संख्या विश्लेषण")
            analyses = payload["core_analyses"]
            for key, label in [
                ("life_path",   "जीवन पथ संख्या"),
                ("destiny",     "नियती संख्या"),
                ("soul",        "आत्मा आकांक्षा संख्या"),
                ("personality", "व्यक्तित्व संख्या"),
                ("birthday",    "जन्मदिन संख्या"),
                ("maturity",    "परिपक्वता संख्या"),
            ]:
                block = analyses.get(key, {})
                htxt  = f"{label} {block.get('number', '')}"
                if block.get("title"):
                    htxt += f" — {block['title']}"
                raw_summary = block.get("summary", "")
                if isinstance(raw_summary, dict):
                    # New structured format — join all text fields
                    summary_text = " ".join(
                        str(v) for v in raw_summary.values() if v and not isinstance(v, dict)
                    )
                else:
                    summary_text = raw_summary or ""
                _field(s, st, htxt, summary_text)
            _pb(s)
        except Exception as e:
            log.error(f"S3: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

    # ── Astrology section ─────────────────────────────────────────────────────
    if report_type in ("combined", "astrology"):
        try:
            sec = ("४. ज्योतिष-शैली जन्म प्रोफाइल"
                   if report_type == "combined"
                   else "२. ज्योतिष-शैली जन्म प्रोफाइल")
            _heading(s, st, sec)
            astro = payload.get("astro_report", {})
            _field(s, st, "सौर राशी (सूर्य चिन्ह)",         astro.get("sun_sign", ""))
            _field(s, st, "राशी तत्व आणि स्वामी",            f"{astro.get('zodiac_element','')} — {astro.get('zodiac_ruler','')} द्वारे शासित")
            _field(s, st, "चंद्र राशी",                       astro.get("moon_sign", ""))
            _field(s, st, "चंद्र तत्व",                       astro.get("moon_element", ""))
            _field(s, st, "लग्न (उदय राशी)",                  f"{astro.get('ascendant','')} at {astro.get('ascendant_degree','')}° — स्वामी: {astro.get('ascendant_ruler','')}")
            _field(s, st, "चंद्र आर्केटाइप",                  astro.get("moon_archetype", ""))
            _field(s, st, "उदयोन्मुख ऊर्जा",                  astro.get("rising_energy", ""))
            _field(s, st, "प्रबळ ग्रह",                       astro.get("dominant_planet", ""))
            _field(s, st, "जन्म स्थानाचा प्रभाव",              astro.get("birth_place_influence", ""))

            if report_type == "astrology":
                _pb(s)
                # ── 3. Zodiac Profile ──────────────────────────────────────────
                _heading(s, st, "३. राशी चिन्ह विस्तृत प्रोफाइल")
                _field(s, st, "सौर राशी आणि लक्षण", astro.get("sun_traits", ""))
                traits    = astro.get("zodiac_traits", [])
                strengths = astro.get("zodiac_strengths", [])
                weaknesses= astro.get("zodiac_weaknesses", [])
                compat    = astro.get("zodiac_compatibility", [])
                if traits:
                    _para(s, st, f"मुख्य लक्षण: {', '.join(traits)}")
                if strengths:
                    _para(s, st, f"शक्ती: {', '.join(strengths)}")
                if weaknesses:
                    _para(s, st, f"सुधारण्यायोग्य बाबी: {', '.join(weaknesses)}")
                if compat:
                    _para(s, st, f"अनुकूल राशी: {', '.join(compat)}")
                _pb(s)

                # ── 4. Ascendant & Moon Deep-Dive ─────────────────────────────
                _heading(s, st, "४. लग्न आणि चंद्र राशी विश्लेषण")
                _sub(s, st, "लग्न (उदय राशी)")
                _para(s, st, f"तुमचे लग्न {astro.get('ascendant','')} आहे, {astro.get('ascendant_degree','')}° वर, स्वामी {astro.get('ascendant_ruler','')}.")
                asc_traits = astro.get("ascendant_traits", [])
                if asc_traits:
                    _para(s, st, f"लग्न लक्षण: {', '.join(asc_traits)}.")
                _sp(s, 8)
                _sub(s, st, "चंद्र राशी — भावनिक स्वभाव")
                _para(s, st, f"तुमची चंद्र राशी {astro.get('moon_sign','')} ({astro.get('moon_element','')} तत्व) आहे.")
                moon_traits = astro.get("moon_traits", [])
                if moon_traits:
                    _para(s, st, f"भावनिक लक्षण: {', '.join(moon_traits)}")
                if astro.get("moon_emotional_nature"):
                    _field(s, st, "भावनिक स्वभाव", astro["moon_emotional_nature"])
                _field(s, st, "चंद्र आर्केटाइप अंतर्दृष्टि", astro.get("moon_archetype", ""))
                _field(s, st, "उदयोन्मुख ऊर्जा तपशील",        astro.get("rising_energy", ""))
                _pb(s)

                # ── 5. Cosmic Chart Synthesis ─────────────────────────────────
                _heading(s, st, "५. ब्रह्मांडीय चार्ट संश्लेषण")
                _field(s, st, "संपूर्ण चार्ट सारांश", astro.get("chart_summary", ""))
                _field(s, st, "ब्रह्मांडीय आराखडा",   astro.get("cosmic_summary", ""))
                _field(s, st, "जन्म स्थानाचा प्रभाव",  astro.get("birth_place_influence", ""))
                _pb(s)

                # ── 6. Planetary Positions & Analysis ────────────────────────
                _heading(s, st, "६. ग्रह स्थिती आणि व्याख्या")
                planets = astro.get("planet_positions", {})
                planet_analysis = astro.get("planet_analysis", {})
                if planets:
                    _PLANET_NAMES_MR = {
                        "Sun": "सूर्य", "Moon": "चंद्र", "Mercury": "बुध",
                        "Venus": "शुक्र", "Mars": "मंगळ", "Jupiter": "गुरू",
                        "Saturn": "शनि", "Rahu": "राहू", "Ketu": "केतू",
                    }
                    _GEM_NAMES_MR = {
                        "Ruby": "माणिक", "Red Coral": "मूंगा", "Hessonite": "गोमेद",
                        "Emerald": "पन्ना", "Pearl": "मोती", "Diamond": "हिरा",
                        "Blue Sapphire": "नीलम", "Sapphire": "नीलम",
                        "Cat's Eye": "लहसुनिया", "Yellow Sapphire": "पुखराज",
                        "Garnet": "गार्नेट",
                    }
                    pr = [["ग्रह", "राशी", "अंश", "भाव", "स्वभाव", "रत्न"]]
                    for name in ["Sun", "Moon", "Mercury", "Venus", "Mars",
                                 "Jupiter", "Saturn", "Rahu", "Ketu"]:
                        p = planets.get(name)
                        if p:
                            gem_en = p.get("gemstone") or p.get("recommended_gem", "")
                            gem_mr = _GEM_NAMES_MR.get(gem_en, gem_en) if gem_en else ""
                            pr.append([_PLANET_NAMES_MR.get(name, name),
                                       p.get("sign", ""),
                                       str(p.get("degree", "")),
                                       str(p.get("house", "")),
                                       p.get("nature", ""), gem_mr])
                    _table(s, pr, [PAGE_W*0.11, PAGE_W*0.14, PAGE_W*0.08,
                                   PAGE_W*0.09, PAGE_W*0.40, PAGE_W*0.18], st)
                    _sub(s, st, "ग्रह-दर-ग्रह विश्लेषण")
                    for name in ["Sun", "Moon", "Mercury", "Venus", "Mars",
                                 "Jupiter", "Saturn", "Rahu", "Ketu"]:
                        interp = planet_analysis.get(name, "")
                        p = planets.get(name, {})
                        name_mr = _PLANET_NAMES_MR.get(name, name)
                        if isinstance(interp, dict):
                            summary = interp.get("summary", "")
                            details = interp.get("details", [])
                            if summary:
                                _para(s, st, f"{name_mr}: {summary}")
                            for detail in details[:8]:
                                _para(s, st, f"  ● {detail}")
                        elif interp:
                            _para(s, st, f"{name_mr}: {interp}")

                        # enriched suggestions
                        if p:
                            gem = p.get("gemstone") or p.get("recommended_gem")
                            mantra = p.get("mantra")
                            health = p.get("health_notes", [])
                            exdeb = p.get("exalt_debilitation", [])
                            if gem:
                                _para(s, st, f"  → रत्न: {gem}")
                            if mantra:
                                _para(s, st, f"  → मंत्र: {mantra}")
                            if health:
                                _para(s, st, f"  → आरोग्य टीप: {', '.join(health)}")
                            if exdeb:
                                _para(s, st, f"  → उत्कर्ष/दुर्बलता टीप: {', '.join(exdeb)}")
                else:
                    _para(s, st, "या चार्टसाठी ग्रह स्थिती उपलब्ध नाही.")
                _pb(s)

                # ── 7. House Placements & Analysis ───────────────────────────
                _heading(s, st, "७. भाव स्थिती आणि विश्लेषण")
                houses = astro.get("houses", {})
                house_analysis = astro.get("house_analysis", {})
                if houses:
                    hr = [["भाव", "राशी", "अंश", "शासक", "महत्त्व"]]
                    keys = sorted(houses, key=lambda n: int(n.split("_")[-1])
                                  if isinstance(n, str) and "_" in n else int(n))
                    for hk in keys:
                        h = houses[hk]
                        hr.append([str(h.get("number", hk)), h.get("sign", ""),
                                   str(h.get("degree", "")), h.get("ruler", ""),
                                   h.get("signification","")[:60]])
                    _table(s, hr, [PAGE_W*0.08, PAGE_W*0.13, PAGE_W*0.07,
                                   PAGE_W*0.12, PAGE_W*0.60], st)
                    _sub(s, st, "भाव-दर-भाव विश्लेषण")
                    extended = astro.get("house_analysis", {}).get("extended_houses", {})
                    for hk in keys:
                        eh = extended.get(hk)
                        if eh:
                            _para(s, st, f"भाव {eh.get('number','')} ({eh.get('sign','')}): {eh.get('brief','')}")
                            _para(s, st, eh.get('extended_narrative',''))
                            _para(s, st, f"उपाय / शिफारस: {eh.get('actionable_advice','')}")
                        else:
                            interp = house_analysis.get(hk, "")
                            if isinstance(interp, dict):
                                summary = interp.get("summary", "")
                                details = interp.get("details", [])
                                if summary:
                                    _para(s, st, f"भाव {houses[hk].get('number', hk)}: {summary}")
                                for detail in details[:3]:
                                    _para(s, st, f"  • {detail}")
                            elif interp:
                                _para(s, st, f"भाव {houses[hk].get('number', hk)}: {interp}")
                else:
                    _para(s, st, "भाव स्थितीची गणना करता आली नाही.")
                _pb(s)

                # ── 8. Yoga & Dosha Analysis ──────────────────────────────────
                _heading(s, st, "८. योग आणि दोष विश्लेषण")
                if astro.get("yoga_summary"):
                    _sub(s, st, "योग आढावा")
                    _para(s, st, astro["yoga_summary"])
                if astro.get("yogas"):
                    _YOGA_CAT_MR = {
                        "raja_yogas":      "राज योग",
                        "dhana_yogas":     "धन योग",
                        "arista_yogas":    "अरिष्ट योग",
                        "other_yogas":     "इतर योग",
                        "parivartan_yogas":"परिवर्तन योग",
                        "nabhasa_yogas":   "नभस योग",
                        # title-case fallbacks
                        "Raja Yogas":      "राज योग",
                        "Dhana Yogas":     "धन योग",
                        "Arista Yogas":    "अरिष्ट योग",
                        "Other Yogas":     "इतर योग",
                        "Parivartan Yogas":"परिवर्तन योग",
                        "Nabhasa Yogas":   "नभस योग",
                    }
                    for cat, items in astro["yogas"].items():
                        if not items:
                            continue
                        cat_mr = _YOGA_CAT_MR.get(cat, cat.replace("_", " "))
                        _sub(s, st, cat_mr)
                        if isinstance(items, list):
                            for item in items:
                                name = item.get("name", cat_mr)
                                detailed_narrative = item.get("detailed_narrative", "")
                                effects = item.get("effects", [])
                                enhancement_tips = item.get("enhancement_tips", [])
                                remedy = item.get("remedy", [])
                                
                                _para(s, st, f"● {name}")
                                if detailed_narrative:
                                    _para(s, st, detailed_narrative)
                                if effects:
                                    _para(s, st, f"  प्रभाव: {', '.join(effects[:4])}")
                                if isinstance(enhancement_tips, list) and enhancement_tips:
                                    _para(s, st, f"  सुधार सूचना: {', '.join(enhancement_tips[:3])}")
                                if isinstance(remedy, list) and remedy:
                                    _para(s, st, f"  उपाय: {', '.join(remedy[:3])}")
                                _sp(s, 6)
                _sp(s, 12)
                if astro.get("dosha_summary"):
                    _sub(s, st, "दोष आढावा")
                    _para(s, st, astro["dosha_summary"])
                if astro.get("doshas"):
                    _sub(s, st, "दोष तपशील")
                    _DOSHA_NAMES_MR = {
                        "mangal_dosha": "मंगळ दोष", "kaal_sarp_dosha": "काळ सर्प दोष",
                        "pitra_dosha": "पितृ दोष", "shani_dosha": "शनि दोष",
                        "chandra_dosha": "चंद्र दोष",
                    }
                    for name, details in astro["doshas"].items():
                        if not isinstance(details, dict):
                            continue
                        label = _DOSHA_NAMES_MR.get(name, name.replace("_", " ").title())
                        if details.get("present"):
                            sev = details.get("severity", "")
                            detailed_narrative = details.get("detailed_narrative", details.get('description', ''))
                            effects = details.get("effects", [])
                            remedies = details.get("remedies", [])
                            lifestyle_changes = details.get("lifestyle_changes", [])
                            
                            _para(s, st, f"✦ {label} [तीव्रता: {sev}]")
                            if detailed_narrative:
                                _para(s, st, detailed_narrative)
                            if effects:
                                _para(s, st, f"  प्रभाव: {', '.join(effects[:4])}")
                            if remedies:
                                _para(s, st, f"  उपाय: {', '.join(remedies[:3])}")
                            if lifestyle_changes:
                                _para(s, st, f"  जीवनशैली बदल: {', '.join(lifestyle_changes[:3])}")
                            _sp(s, 6)
                        else:
                            _para(s, st, f"✦ {label}: कोणताही दोष आढळला नाही — हे शुभ आहे.")
                dosha_remedies = astro.get("dosha_remedies", {})
                if dosha_remedies:
                    _sub(s, st, "सामान्य उपाय")
                    for dremedy in list(dosha_remedies.values())[:5]:
                        if isinstance(dremedy, dict):
                            if dremedy.get("summary"):
                                _para(s, st, f"  • {dremedy['summary']}")
                        else:
                            _para(s, st, f"  • {dremedy}")
                _pb(s)

                # ── 9. Astrological Predictions ────────────────────────────────
                _heading(s, st, "९. ज्योतिषीय भविष्यवाण्या")
                career_pred = astro.get("astro_career", {})
                if career_pred:
                    _sub(s, st, "करिअर आणि जीवन मार्ग")
                    if career_pred.get("suitable_careers"):
                        _para(s, st, f"उपयुक्त क्षेत्रे: {', '.join(career_pred['suitable_careers'])}")
                    if career_pred.get("growth_potential"):
                        _para(s, st, f"वाढ क्षमता: {career_pred['growth_potential']}")
                    if career_pred.get("advice"):
                        _para(s, st, f"सल्ला: {career_pred['advice']}")
                wealth_pred = astro.get("astro_wealth", {})
                if wealth_pred:
                    _sub(s, st, "धन आणि वित्त")
                    if wealth_pred.get("wealth_potential"):
                        _para(s, st, f"धन क्षमता: {wealth_pred['wealth_potential']}")
                    if wealth_pred.get("investment_advice"):
                        _para(s, st, f"गुंतवणूक सल्ला: {wealth_pred['investment_advice']}")
                    if wealth_pred.get("caution"):
                        _para(s, st, f"सावधानता: {wealth_pred['caution']}")
                rel_pred = astro.get("astro_relationships", {})
                if rel_pred:
                    _sub(s, st, "संबंध आणि विवाह")
                    if rel_pred.get("compatible_signs"):
                        _para(s, st, f"अनुकूल राशी: {', '.join(rel_pred['compatible_signs'])}")
                    if rel_pred.get("love_potential"):
                        _para(s, st, f"प्रेम क्षमता: {rel_pred['love_potential']}")
                    if rel_pred.get("relationship_advice"):
                        _para(s, st, f"सल्ला: {rel_pred['relationship_advice']}")
                health_pred = astro.get("astro_health", {})
                if health_pred:
                    _sub(s, st, "आरोग्य आणि जीवनशक्ती")
                    if health_pred.get("vulnerable_areas"):
                        _para(s, st, f"लक्ष द्यावयाचे भाग: {', '.join(health_pred['vulnerable_areas'])}")
                    if health_pred.get("advice"):
                        _para(s, st, f"सल्ला: {health_pred['advice']}")
                    if health_pred.get("mental_health"):
                        _para(s, st, f"मानसिक आरोग्य: {health_pred['mental_health']}")
                spi_pred = astro.get("astro_spiritual", {})
                if spi_pred:
                    _sub(s, st, "आध्यात्मिक विकास")
                    if spi_pred.get("recommended_practices"):
                        _para(s, st, f"शिफारस केलेल्या साधना: {spi_pred['recommended_practices']}")
                    if spi_pred.get("spiritual_potential"):
                        _para(s, st, f"आध्यात्मिक क्षमता: {spi_pred['spiritual_potential']}")
                    if spi_pred.get("advice"):
                        _para(s, st, f"मार्गदर्शन: {spi_pred['advice']}")
                _pb(s)

                # ── 10. पाच वर्षांचा अंदाज ────────────────────────────────────
                _heading(s, st, "१०. पाच वर्षांचा अंदाज")
                # astro_yearly_predictions is a list from generate_5yr_astro_forecast_mr
                # astro_yearly_forecast may also carry yearly_forecasts dict (report builder path)
                yearly_pred_list = astro.get("astro_yearly_predictions", [])
                yf_data = astro.get("astro_yearly_forecast", {})
                yearly_forecasts = yf_data.get("yearly_forecasts", {}) if isinstance(yf_data, dict) else {}

                if yearly_pred_list:
                    # Primary path: list of dicts from generate_5yr_astro_forecast_mr
                    for yd in yearly_pred_list:
                        yr = yd.get("year", "")
                        _sub(s, st, f"वर्ष {yr}")
                        if yd.get("theme"):
                            _para(s, st, f"थीम: {yd['theme']}")
                        if yd.get("energy"):
                            _para(s, st, f"ऊर्जा: {yd['energy']}")
                        if yd.get("career"):
                            _para(s, st, f"करिअर: {yd['career']}")
                        if yd.get("relationships"):
                            _para(s, st, f"संबंध: {yd['relationships']}")
                        if yd.get("health"):
                            _para(s, st, f"आरोग्य: {yd['health']}")
                        if yd.get("spiritual"):
                            _para(s, st, f"आध्यात्मिक: {yd['spiritual']}")
                        fav = ", ".join(str(m) for m in yd.get("favorable_months", []))
                        cau = ", ".join(str(m) for m in yd.get("caution_months", []))
                        if fav:
                            _para(s, st, f"अनुकूल महिने: {fav}  |  सावधानी महिने: {cau}")
                        if yd.get("overall_rating"):
                            _para(s, st, f"एकूण: {yd['overall_rating']}")
                        _sp(s, 10)
                elif yearly_forecasts:
                    # Fallback path: dict-of-dicts from astrology_report_builder
                    if yf_data.get("five_year_summary"):
                        _sub(s, st, "पाच वर्षांचा विहंगावलोकन")
                        _para(s, st, yf_data["five_year_summary"])
                        _sp(s, 12)
                    for year_str in sorted(yearly_forecasts.keys()):
                        year_data = yearly_forecasts[year_str]
                        year = year_data.get("year", year_str)
                        overall_theme = year_data.get("overall_theme", "")
                        _sub(s, st, f"वर्ष {year}")
                        if overall_theme:
                            _para(s, st, f"थीम: {overall_theme}")
                        career = year_data.get("career_forecast", {})
                        if career:
                            _para(s, st, f"करिअर: {career.get('outlook', '')} {career.get('advice', '')}")
                        wealth = year_data.get("wealth_forecast", {})
                        if wealth:
                            _para(s, st, f"धन: {wealth.get('outlook', '')} {wealth.get('caution', '')}")
                        rel = year_data.get("relationship_forecast", {})
                        if rel:
                            _para(s, st, f"संबंध: {rel.get('outlook', '')} {rel.get('advice', '')}")
                        health = year_data.get("health_forecast", {})
                        if health:
                            _para(s, st, f"आरोग्य: {health.get('outlook', '')} लक्ष: {', '.join(health.get('recommendations', [])[:2])}")
                        spiritual = year_data.get("spiritual_forecast", {})
                        if spiritual:
                            _para(s, st, f"आध्यात्मिक: {spiritual.get('spiritual_growth', '')} देवता: {spiritual.get('deity_focus', '')}")
                        if year_data.get("success_mantra"):
                            _para(s, st, f"✦ {year_data['success_mantra']}")
                        _sp(s, 10)
                else:
                    _para(s, st, "पाच वर्षांचा अंदाज उपलब्ध नाही.")
                _pb(s)
            else:
                # combined mode — show ascendant / moon sign / chart summary
                _sub(s, st, "लग्न आणि चंद्र राशी")
                _para(s, st, f"लग्न: {astro.get('ascendant','')} at {astro.get('ascendant_degree','')}° (स्वामी: {astro.get('ascendant_ruler','')})")
                if astro.get("moon_emotional_nature"):
                    _field(s, st, f"भावनिक स्वभाव (चंद्र {astro.get('moon_sign','')} मध्ये)",
                           astro["moon_emotional_nature"])
                _field(s, st, "चार्ट सारांश", astro.get("chart_summary", ""))
                _pb(s)
        except Exception as e:
            log.error(f"S4: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

    # ── Life Path sections 5a-5f ──────────────────────────────────────────────
    if report_type in ("combined", "numerology"):
        try:
            lp_full = payload["core_analyses"]["life_path"].get("full", {})
        except Exception as e:
            log.error(f"lp_full: {e}"); lp_full = {}

        lp_sections = [
            ("५अ. जीवन पथ — विहंगावलोकन आणि अंतर्दृष्टि",
             [("कंपन आर्केटाइप", "title"), ("मूळ व्यक्तित्व", "personality")]),
            ("५ब. जीवन पथ — व्यक्तित्व आणि करिअर",
             [("व्यक्तित्व प्रोफाइल", "personality"), ("आदर्श करिअर मार्ग", "career")]),
            ("५क. जीवन पथ — आर्थिक आणि संबंध",
             [("आर्थिक आणि संपत्ती कर्म", "financial"), ("संबंध आर्केटाइप", "relationships")]),
            ("५ड. जीवन पथ — विवाह आणि आरोग्य",
             [("विवाह सुसंगतता", "marriage"), ("आरोग्य आणि जीवनशक्ती", "health")]),
            ("५ई. जीवन पथ — आध्यात्मिक मार्ग आणि शक्तिशाली बिंदू",
             [("आध्यात्मिक मिशन", "spiritual"), ("मूळ शक्तिशाली बिंदू", "strengths")]),
            ("५फ. जीवन पथ — सावली नमुने आणि चक्र",
             [("सावली नमुने (कमकुवतपणा)", "weaknesses"), ("शासक ऊर्जा केंद्र (चक्र)", "chakra")]),
        ]
        for heading_text, fields in lp_sections:
            try:
                _heading(s, st, heading_text)
                for label, key in fields:
                    _field(s, st, label, lp_full.get(key, ""))
                _pb(s)
            except Exception as e:
                log.error(f"LP {heading_text[:6]}: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

        # ── 6. लो शु ग्रीड ───────────────────────────────────────────────────
        try:
            _heading(s, st, "६. लो शु ग्रीड")
            _loshu_grid(s, st, payload["loshu"]["grid"])
            _sp(s, 10)
            _para(s, st, payload["loshu_detailed"]["overview"])
            _pb(s)
        except Exception as e:
            log.error(f"S6: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

        # ── 7. गहाळ आणि पुनरावृत्ती संख्या ──────────────────────────────────
        try:
            _heading(s, st, "७. गहाळ आणि पुनरावृत्ती संख्या")
            _sub(s, st, "गहाळ संख्या विश्लेषण")
            missing = payload["loshu_detailed"]["missing_analysis"]
            if missing:
                for item in missing:
                    _para(s, st, f"✦ संख्या {item['number']}: {item['analysis']}")
            else:
                _para(s, st, "तुमच्या लो शु ग्रीडमध्ये कोणत्याही गहाळ संख्या नाहीत — "
                             "तुमची वितरण संतुलित आहे.")
            _sp(s, 12)
            _sub(s, st, "पुनरावृत्ती संख्या विश्लेषण")
            repeated = payload["loshu_detailed"]["repeated_analysis"]
            if repeated:
                for item in repeated:
                    _para(s, st, f"✦ संख्या {item['number']} "
                                 f"(मोजणी: {item['count']}): {item['analysis']}")
            else:
                _para(s, st, "तुमच्या लो शु ग्रीडमध्ये कोणत्याही पुनरावृत्ती संख्या नाहीत.")
            _pb(s)
        except Exception as e:
            log.error(f"S7: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

        # ── 8. भाग्यवान रंग, संख्या आणि दिवस ────────────────────────────────
        try:
            _heading(s, st, "८. भाग्यवान रंग, संख्या आणि दिवस")
            ni = payload["numerology"]
            _table(s, [
                ["श्रेणी",          "भाग्यवान मूल्ये"],
                ["भाग्यवान रंग",    ", ".join(ni["lucky_colors"])],
                ["भाग्यवान दिवस",   ", ".join(ni["lucky_days"])],
                ["भाग्यवान संख्या", ", ".join(str(n) for n in ni["lucky_numbers"])],
            ], [PAGE_W * 0.35, PAGE_W * 0.65], st)
            _pb(s)
        except Exception as e:
            log.error(f"S8: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

        # ── 9. वर्षभर सारांश ─────────────────────────────────────────────────
        try:
            _heading(s, st, "९. वर्षभर सारांश")
            rows = [["वर्ष", "वैयक्तिक वर्ष", "सार्वत्रिक वर्ष", "थीम", "ऊर्जा"]]
            for row in payload["yearly_summary"]:
                rows.append([str(row["year"]), str(row["personal_year"]),
                             str(row["universal_year"]), row["theme"],
                             str(row["energy"])])
            _table(s, rows, [45, 70, 70, PAGE_W - 235, 50], st)
            _pb(s)
        except Exception as e:
            log.error(f"S9: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

        # ── 10. वर्षभर तपशीलवार भविष्यवाणी ──────────────────────────────────
        try:
            _heading(s, st, "१०. वर्षभर तपशीलवार भविष्यवाणी")
            for pred in payload["yearly_predictions"]:
                try:
                    py    = pred["personal_year_number"]
                    uy    = pred["universal_year_number"]
                    yr    = pred["year"]
                    score = pred.get("energy_score", 0)
                    bar   = "|" * int(score / 10) + "-" * (10 - int(score / 10))
                    _sub(s, st, f"वर्ष {yr} — वैयक्तिक वर्ष {py} | सार्वत्रिक वर्ष {uy}")
                    _para(s, st, f"मुख्य थीम: {pred['theme']} | ऊर्जा: {score}% [{bar}]")
                    _field(s, st, "वर्ष विहंगावलोकन",       pred.get("year_overview", ""))
                    _field(s, st, "मुख्य सल्ला",            pred.get("key_advice", ""))
                    _field(s, st, "करिअर",                  pred.get("career", ""))
                    _field(s, st, "वित्त",                  pred.get("financial", ""))
                    _field(s, st, "संबंध",                  pred.get("relationships", ""))
                    _field(s, st, "आरोग्य",                 pred.get("health", ""))
                    _field(s, st, "आध्यात्मिक",             pred.get("spiritual", ""))
                    _field(s, st, "संधी",                   pred.get("opportunities", ""))
                    _field(s, st, "आव्हाने",                pred.get("challenges", ""))
                    _field(s, st, "उपचार",                  pred.get("remedies", ""))
                    _field(s, st, "सार्वत्रिक वर्ष प्रभाव", pred.get("universal_influence", ""))
                    _field(s, st, "जीवन पथ सुसंगतता",       pred.get("life_path_compatibility", ""))
                    lucky   = ", ".join(pred.get("lucky_months", []))
                    caution = ", ".join(pred.get("caution_months", []))
                    if lucky:   _para(s, st, f"सर्वोत्तम महिने: {lucky}")
                    if caution: _para(s, st, f"सावधानी महिने: {caution}")
                    for q in pred.get("quarterly_forecasts", []):
                        _para(s, st,
                              f"{q['quarter']} "
                              f"(वैयक्तिक त्रैमासिक {q['personal_quarter_number']}): "
                              f"{q.get('forecast', '')}")
                    _pb(s)
                except Exception as pe:
                    log.error(f"Pred {pred.get('year','?')}: {pe}"); _pb(s)
        except Exception as e:
            log.error(f"S10: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

        # ── 11. पवित्र उपचार ──────────────────────────────────────────────────
        try:
            _heading(s, st, "११. पवित्र उपचार")
            _para(s, st, "तुमच्या ऊर्जा संरेखित करण्यासाठी आणि ब्रह्मांडीय "
                         "अवरोध दूर करण्यासाठी खालील उपचार करा:")
            for idx, remedy in enumerate(payload["remedies"]):
                _para(s, st, f"{idx+1}. {remedy}")
            _pb(s)
        except Exception as e:
            log.error(f"S11rem: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

    # ── Kundali Birth Chart & Year-Wise Forecast (astrology / combined) ──
    if report_type in ("astrology", "combined"):
        astro = payload.get("astro_report", {})
        is_combined = report_type == "combined"
        kundali_label = "१२. कुंडली जन्म तक्ता" if is_combined else "१०. कुंडली जन्म तक्ता"
        yearly_label = "१३. वर्षभर ज्योतिष अंदाज" if is_combined else "११. वर्षभर ज्योतिष अंदाज"

        # ── कुंडली जन्म तक्ता ────────────────────────────────────────────
        try:
            _heading(s, st, kundali_label)
            planets = astro.get("planet_positions", {})
            houses  = astro.get("houses", {})

            # प्रत्येक भावात कोणते ग्रह आहेत ते मॅप करा
            house_planets = {i: [] for i in range(1, 13)}
            for pname in ["Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn","Rahu","Ketu"]:
                p = planets.get(pname)
                if p:
                    h = p.get("house", 0)
                    if 1 <= h <= 12:
                        house_planets[h].append(pname[:3])

            _cell_w = PAGE_W / 4 - 6

            def _kc(h_num):
                sign  = houses.get(f"House_{h_num}", {}).get("sign", "") if houses else ""
                plist = " ".join(house_planets[h_num]) if house_planets[h_num] else ""
                txt   = f"{h_num}\n{sign}"
                if plist:
                    txt += f"\n{plist}"
                return _render(txt, 8, DEEP_PURPLE, _cell_w, center=True)

            # Centre cell: लग्न माहिती
            asc_sign = astro.get("ascendant", "")
            asc_deg  = astro.get("ascendant_degree", "")
            lagna_h1 = houses.get("House_1", {}).get("sign", "") if houses else asc_sign
            lagna_txt = f"कुंडली\nलग्न\n{lagna_h1}"
            if asc_deg:
                lagna_txt += f"\n{asc_deg}°"
            CENTRE = _render(lagna_txt, 9, DEEP_PURPLE, _cell_w * 2, center=True)
            EMPTY  = _render("", 8, DEEP_PURPLE, _cell_w, center=True)

            # ── सही उत्तर भारतीय 4×4 कुंडली ग्रिड ─────────────────
            # [12][1 ][2 ][3 ]
            # [11][  CTR  ][4 ]
            # [10][  CTR  ][5 ]
            # [9 ][8 ][7 ][6 ]
            cw = [PAGE_W / 4] * 4
            rh = [PAGE_W / 4] * 4

            grid_rows = [
                [_kc(12), _kc(1),  _kc(2),  _kc(3)],
                [_kc(11), CENTRE,  EMPTY,   _kc(4)],
                [_kc(10), EMPTY,   EMPTY,   _kc(5)],
                [_kc(9),  _kc(8),  _kc(7),  _kc(6)],
            ]

            kt = Table(grid_rows, colWidths=cw, rowHeights=rh)
            kt.setStyle(TableStyle([
                ("BOX",           (0,0),  (-1,-1), 2,   GOLD),
                ("INNERGRID",     (0,0),  (-1,-1), 0.8, GOLD),
                ("SPAN",          (1,1),  (2,2)),
                ("BACKGROUND",    (0,0),  (-1,-1), CREAM),
                ("BACKGROUND",    (1,1),  (2,2),   LAVENDER),
                ("ALIGN",         (0,0),  (-1,-1), "CENTER"),
                ("VALIGN",        (0,0),  (-1,-1), "MIDDLE"),
                ("TOPPADDING",    (0,0),  (-1,-1), 4),
                ("BOTTOMPADDING", (0,0),  (-1,-1), 4),
                ("LEFTPADDING",   (0,0),  (-1,-1), 3),
                ("RIGHTPADDING",  (0,0),  (-1,-1), 3),
                ("BOX",           (1,1),  (2,2),   1.5, DEEP_PURPLE),
            ]))
            s.append(kt)
            _sp(s, 10)
            # Legend
            legend_rows = [
                ["★ मजबूत", "^ उच्च", "□ निम्न"],
                ["↑ शुभ", "↓ अशुभ", "• युति"],
            ]
            legend_table = Table(legend_rows, colWidths=[PAGE_W/3]*3)
            legend_table.setStyle(TableStyle([
                ("ALIGN", (0,0), (-1,-1), "CENTER"),
                ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                ("FONTSIZE", (0,0), (-1,-1), 9),
                ("TOPPADDING", (0,0), (-1,-1), 3),
                ("BOTTOMPADDING", (0,0), (-1,-1), 3),
            ]))
            s.append(legend_table)
            _sp(s, 8)

            # ── विस्तृत चार्ट सारांश ──────────────────────────────────
            house_analysis = astro.get("house_analysis", {})

            # समग्र चार्ट आढावा
            _sub(s, st, "चार्ट आढावा")
            chart_sum = astro.get("chart_summary", "")
            if chart_sum:
                _para(s, st, chart_sum)
            _sp(s, 6)

            # त्रिकोण: लग्न, चंद्र, सूर्य
            asc   = astro.get("ascendant", "")
            asc_d = astro.get("ascendant_degree", "")
            asc_r = astro.get("ascendant_ruler", "")
            moon  = astro.get("moon_sign", "")
            sun   = astro.get("sun_sign", "")
            dom_p = astro.get("dominant_planet", "")
            if asc or moon or sun:
                _sub(s, st, "त्रिकोण: सूर्य · चंद्र · लग्न")
                if sun:
                    _para(s, st, f"<b>सूर्य (आत्म ओळख):</b> <b>{sun}</b> मधील सूर्य तुमची मूळ ओळख, उद्देश आणि तुमच्या आत्म्याने चालायची जीवन दिशा परिभाषित करतो.")
                if moon:
                    _para(s, st, f"<b>चंद्र (भावनिक स्व):</b> <b>{moon}</b> मधील चंद्र तुमच्या भावनिक प्रवृत्ती, अवचेतन पद्धती आणि तुम्हाला खरोखर काय पोषण देते हे दर्शवतो.")
                if asc:
                    _para(s, st, f"<b>लग्न (बाह्य व्यक्तिमत्त्व):</b> {asc_d}° वर {asc} लग्न, स्वामी <b>{asc_r}</b>, जग तुम्हाला कसे पाहते आणि तुम्ही प्रत्येक नव्या परिस्थितीत स्वाभाविकपणे कसे प्रतिसाद देता हे आकार देतो.")
                if dom_p:
                    _para(s, st, f"<b>प्रबळ ग्रह:</b> <b>{dom_p}</b> तुमच्या तक्त्यात सर्वाधिक प्रभावशाली आहे, तुमचे व्यक्तिमत्त्व, प्रेरणा आणि आवर्ती जीवन विषयांना रंग देतो.")
                _sp(s, 6)

            # प्रत्येक भावाचा सारांश
            if house_analysis:
                _sub(s, st, "भाव-दर-भाव सारांश")
                HOUSE_NAMES = {
                    1: "स्वतः आणि व्यक्तिमत्त्व", 2: "धन आणि वाणी",
                    3: "भावंडे आणि धैर्य", 4: "घर आणि सुख",
                    5: "सर्जनशीलता आणि अपत्ये", 6: "आरोग्य आणि शत्रू",
                    7: "विवाह आणि भागीदारी", 8: "परिवर्तन आणि आयुष्य",
                    9: "भाग्य आणि धर्म", 10: "करिअर आणि प्रतिष्ठा",
                    11: "लाभ आणि सामाजिक वर्तुळ", 12: "व्यय आणि मोक्ष",
                }
                for h in range(1, 13):
                    ha = house_analysis.get(f"House_{h}", {})
                    if not ha:
                        continue
                    h_sign = houses.get(f"House_{h}", {}).get("sign", "") if houses else ""
                    h_planets = ", ".join(house_planets[h]) if house_planets[h] else "—"
                    label = f"भाव {h} — {HOUSE_NAMES.get(h, '')}"
                    sign_txt = f" ({h_sign})" if h_sign else ""
                    planet_txt = f" | ग्रह: {h_planets}" if house_planets[h] else ""
                    _para(s, st, f"<b>{label}{sign_txt}{planet_txt}</b>")
                    summary = ha.get("summary", "")
                    if summary:
                        _para(s, st, summary)
                    _sp(s, 4)

            # योग आणि दोष
            yoga_sum  = astro.get("yoga_summary", "")
            dosha_sum = astro.get("dosha_summary", "")
            if yoga_sum or dosha_sum:
                _sub(s, st, "योग आणि दोष")
                if yoga_sum:
                    _para(s, st, f"<b>योग:</b> {yoga_sum}")
                if dosha_sum:
                    _para(s, st, f"<b>दोष:</b> {dosha_sum}")

            _pb(s)
        except Exception as e:
            log.error(f"S10-Kundali: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

        # ── 11. वर्षभर ज्योतिष अंदाज ────────────────────────────────────────
        try:
            _heading(s, st, yearly_label)
            yearly = astro.get("astro_yearly_predictions", [])
            if not yearly:
                _para(s, st, "वर्षभर अंदाज उपलब्ध नाही.")
            else:
                # सारांश तक्ता
                sum_rows = [["वर्ष", "थीम", "ऊर्जा", "एकूण"]]
                for yd in yearly:
                    sum_rows.append([
                        str(yd.get("year", "")),
                        yd.get("theme", "")[:48],
                        str(yd.get("energy", "")),
                        str(yd.get("overall_rating", "")),
                    ])
                _table(s, sum_rows, [40, PAGE_W*0.52, PAGE_W*0.20, PAGE_W*0.18], st)
                _pb(s)
                # तपशीलवार वार्षिक विभाग
                for yd in yearly:
                    yr = yd.get("year", "")
                    _sub(s, st, f"वर्ष {yr} — {yd.get('theme','')}")
                    _para(s, st, f"ऊर्जा पातळी: {yd.get('energy','')}  |  एकूण: {yd.get('overall_rating','')}")
                    if yd.get("career"):
                        _para(s, st, f"करिअर: {yd['career']}")
                    if yd.get("relationships"):
                        _para(s, st, f"संबंध: {yd['relationships']}")
                    if yd.get("health"):
                        _para(s, st, f"आरोग्य: {yd['health']}")
                    if yd.get("spiritual"):
                        _para(s, st, f"आध्यात्मिक: {yd['spiritual']}")
                    fav = ", ".join(str(m) for m in yd.get("favorable_months", []))
                    cau = ", ".join(str(m) for m in yd.get("caution_months", []))
                    if fav:
                        _para(s, st, f"अनुकूल महिने: {fav}  |  सावधानी महिने: {cau}")
                    _sp(s, 8)
                _pb(s)
        except Exception as e:
            log.error(f"PDF section '{yearly_label}' failed: {e}"); _para(s, st, "[विभाग उपलब्ध नाही]"); _pb(s)

    # ── 12. अंतिम आध्यात्मिक संदेश ───────────────────────────────────────────
    try:
        _heading(s, st, "१२. अंतिम आध्यात्मिक संदेश")
        _para(s, st, payload["spiritual_message"])
    except Exception as e:
        log.error(f"Spiritual: {e}")

    doc.build(s, onFirstPage=_hf, onLaterPages=_hf)
