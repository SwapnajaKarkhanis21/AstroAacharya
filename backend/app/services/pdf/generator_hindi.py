"""
Premium PDF generator — Hindi reports.

Approach:
  - All Devanagari text is rendered via HarfBuzz shaping → freetype-py glyph
    rasterisation → PIL composite → RLImage.  This gives correct jod-akshar
    (conjunct consonant) and matra placement because HarfBuzz applies the full
    OpenType GSUB/GPOS tables (akhn, pres, blws, abvs, psts, haln, kern …).
  - Falls back to plain PIL draw.text() when uharfbuzz / freetype-py are absent.
  - English body content that contains no Devanagari uses native ReportLab
    Paragraph for efficiency.
  - Footer drawn via PIL image on canvas so the Devanagari page label is crisp.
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

from backend.app.services.astrology.zodiac_hi import PLANET_NAMES_HI

# Hindi display names for PDF tables (English keys kept internally for lookup)
_GEM_NAMES_HI = {
    "Ruby": "माणिक",
    "Red Coral": "मूँगा",
    "Hessonite": "गोमेद",
    "Emerald": "पन्ना",
    "Pearl": "मोती",
    "Diamond": "हीरा",
    "Blue Sapphire": "नीलम",
    "Sapphire": "नीलम",
    "Cat's Eye": "लहसुनिया",
    "Yellow Sapphire": "पुखराज",
    "Garnet": "गार्नेट",
}
_PLANET_ABBR_HI = {
    "Sun": "सू", "Moon": "चं", "Mercury": "बु", "Venus": "शु",
    "Mars": "मं", "Jupiter": "गु", "Saturn": "श", "Rahu": "रा", "Ketu": "के",
}
_GEM_BADGE = {
    "Ruby": "🔴", "Red Coral": "🔴", "Hessonite": "🟤",
    "Emerald": "🟢", "Pearl": "⚪", "Diamond": "💎",
    "Blue Sapphire": "🔵", "Sapphire": "🔵", "Cat's Eye": "🟣",
    "Yellow Sapphire": "🟡", "Garnet": "🟠",
}

# ── HarfBuzz + freetype-py shaping pipeline ──────────────────────────────────
# uharfbuzz  : shapes Unicode → glyph IDs + advances (correct jod akshar)
# freetype-py: rasterises each shaped glyph into a bitmap for PIL to composite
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

from backend.app.services.astrology.zodiac_hi import PLANET_NAMES_HI

_PLANET_ORDER = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Rahu", "Ketu"]
_PLANET_ABBR_HI = {
    "Sun": "सू", "Moon": "चं", "Mercury": "बु", "Venus": "शु",
    "Mars": "मं", "Jupiter": "गु", "Saturn": "श", "Rahu": "रा", "Ketu": "के",
}
_GEM_NAMES_HI = {
    "Ruby": "माणिक", "Red Coral": "मूंगा", "Hessonite": "गोमेद",
    "Emerald": "पन्ना", "Pearl": "मोती", "Diamond": "हीरा",
    "Blue Sapphire": "नीलम", "Sapphire": "नीलम", "Cat's Eye": "लहसुनिया",
    "Yellow Sapphire": "पुखराज", "Garnet": "गार्नेट",
}

MARGIN_L = 50; MARGIN_R = 50; MARGIN_T = 58; MARGIN_B = 62
PAGE_W = A4[0] - MARGIN_L - MARGIN_R

_FONT_PATH  = None   # set by _register_font()
_FONT_INDEX = 0      # subfont index inside .ttc (if applicable)
_DPI        = 2      # 2× oversample for crispness

# Cached HarfBuzz objects (re-used across calls for performance)
_HB_FACE  = None
_HB_FONT  = None
_HB_UPEM  = 1000
_FT_FACE  = None     # freetype.Face, pixel sizes set per call


# ── Font registration ─────────────────────────────────────────────────────────

def _register_font() -> str:
    global _FONT_PATH, _FONT_INDEX, _HB_FACE, _HB_FONT, _HB_UPEM, _FT_FACE

    # Early return — already registered, avoid duplicate registration error
    if _FONT_PATH:
        return _FONT_PATH

    # (path, ttc_subfont_index)
    candidates = [
        (r"C:\Windows\Fonts\NotoSansDevanagari-Regular.ttf", 0),
        (r"C:\Windows\Fonts\NotoSansDevanagari.ttf",         0),
        (r"C:\Windows\Fonts\Mangal.ttf",                     0),
        (r"C:\Windows\Fonts\Nirmala.ttc",                    3),  # Nirmala Text Regular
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
            # Register with ReportLab
            if fp.lower().endswith(".ttc"):
                pdfmetrics.registerFont(TTFont("DevFont", fp, subfontIndex=idx))
            else:
                pdfmetrics.registerFont(TTFont("DevFont", fp))
            _FONT_PATH  = fp
            _FONT_INDEX = idx
            log.debug(f"Hindi font: {fp} (idx={idx})")

            # Build HarfBuzz face/font from raw bytes
            if _HB_AVAILABLE:
                with open(fp, "rb") as fh:
                    data = fh.read()
                blob     = hb.Blob(data)
                _HB_FACE = hb.Face(blob, index=idx)
                _HB_FONT = hb.Font(_HB_FACE)
                _HB_UPEM = _HB_FACE.upem
                _HB_FONT.scale = (_HB_UPEM, _HB_UPEM)
                hb.ot_font_set_funcs(_HB_FONT)
                # freetype face (pixel sizes set per render call)
                _FT_FACE = _ft.Face(fp, index=idx)

            return fp
        except Exception as e:
            log.debug(f"Font candidate failed {fp}: {e}")
            continue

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


# ── HarfBuzz shaping ──────────────────────────────────────────────────────────

_HB_FEATURES = {
    # Devanagari-specific GSUB features (OpenType spec order)
    "akhn": True,   # akhand — forms like क्ष, ज्ञ
    "rphf": True,   # reph form
    "blwf": True,   # below-base forms
    "half": True,   # half forms
    "pstf": True,   # post-base forms
    "vatu": True,   # vattu variants
    "cjct": True,   # conjuncts
    "pres": True,   # pre-base substitutions
    "abvs": True,   # above-base substitutions
    "blws": True,   # below-base substitutions
    "psts": True,   # post-base substitutions
    "haln": True,   # halant forms
    # Positioning
    "kern": True,
    "mark": True,
    "mkmk": True,
    "abvm": True,
    "blwm": True,
}


def _hb_shape(text: str):
    """
    Shape *text* with HarfBuzz. Returns (infos, positions, upem) or None.
    infos     : list of hb.GlyphInfo   (.codepoint = glyph id)
    positions : list of hb.GlyphPosition (.x_advance, .x_offset, .y_offset)
    """
    if not _HB_AVAILABLE or _HB_FONT is None:
        return None
    try:
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()   # sets Script=Devanagari, Dir=LTR
        hb.shape(_HB_FONT, buf, _HB_FEATURES)
        return buf.glyph_infos, buf.glyph_positions, _HB_UPEM
    except Exception as e:
        log.debug(f"HarfBuzz shape failed: {e}")
        return None


# ── freetype-py glyph rasterisation → PIL composite ──────────────────────────

def _render_shaped_line(text: str, px_size: int, fill_rgb: tuple) -> Image.Image:
    """
    Shape *text* with HarfBuzz, rasterise each glyph with freetype-py,
    composite onto a transparent PIL RGBA image.

    px_size  : font size in pixels (already DPI-scaled by caller)
    fill_rgb : (r, g, b) 0-255
    """
    shaped = _hb_shape(text)
    if shaped is None:
        return _pil_fallback_line(text, px_size, fill_rgb)

    infos, positions, upem = shaped
    scale = px_size / upem

    ft = _FT_FACE
    ft.set_pixel_sizes(0, px_size)

    # ── vertical metrics ─────────────────────────────────────────────────
    ascender  = max(int(ft.ascender  * scale) + 2, px_size)
    descender = max(abs(int(ft.descender * scale)) + 2, px_size // 4)
    img_h     = ascender + descender

    # ── canvas width: sum of advances + small left margin + right guard ──
    left_margin = 2
    total_w = left_margin + sum(int(p.x_advance * scale) for p in positions) + 4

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
            x_pen += x_adv
            continue

        bm = ft.glyph.bitmap
        if bm.width == 0 or bm.rows == 0:
            x_pen += x_adv
            continue

        bm_top  = ft.glyph.bitmap_top
        bm_left = ft.glyph.bitmap_left
        x0 = x_pen + bm_left + x_off
        y0 = ascender - bm_top - y_off
        x1 = x0 + bm.width
        y1 = y0 + bm.rows

        # Dynamically expand canvas width if a glyph overflows right edge
        if x1 > arr.shape[1]:
            extra = np.zeros((arr.shape[0], x1 - arr.shape[1] + 4, 4), dtype=np.uint8)
            arr = np.concatenate([arr, extra], axis=1)

        # Clip to canvas bounds (protect against negative x0/y0)
        cx0 = max(x0, 0);  cy0 = max(y0, 0)
        cx1 = min(x1, arr.shape[1]); cy1 = min(y1, arr.shape[0])
        sx0 = cx0 - x0;    sy0 = cy0 - y0

        if cx1 > cx0 and cy1 > cy0:
            alpha = np.array(bm.buffer, dtype=np.uint8).reshape(bm.rows, bm.width)
            a_slice = alpha[sy0:sy0 + (cy1 - cy0), sx0:sx0 + (cx1 - cx0)]
            arr[cy0:cy1, cx0:cx1, 0] = cr
            arr[cy0:cy1, cx0:cx1, 1] = cg
            arr[cy0:cy1, cx0:cx1, 2] = cb
            arr[cy0:cy1, cx0:cx1, 3] = np.maximum(
                arr[cy0:cy1, cx0:cx1, 3], a_slice
            )

        x_pen += x_adv

    return Image.fromarray(arr, "RGBA")


def _pil_fallback_line(text: str, px_size: int, fill_rgb: tuple) -> Image.Image:
    """Plain PIL draw.text fallback (no conjunct shaping)."""
    fp  = _FONT_PATH or ""
    try:
        font = ImageFont.truetype(fp, px_size, index=_FONT_INDEX)
    except Exception:
        font = ImageFont.load_default()
    dummy = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    bb    = dummy.textbbox((0, 0), text, font=font)
    w     = max(bb[2] - bb[0] + 4, 1)
    h     = max(bb[3] - bb[1] + 4, 1)
    img   = Image.new("RGBA", (w, h), (255, 255, 255, 0))
    ImageDraw.Draw(img).text((2, 2), text, font=font,
                             fill=(fill_rgb[0], fill_rgb[1], fill_rgb[2], 255))
    return img


# ── Word-wrap using HarfBuzz advance widths ───────────────────────────────────

def _shaped_line_width(text: str, px_size: int) -> int:
    """Return pixel width of *text* when shaped at *px_size*."""
    shaped = _hb_shape(text)
    if shaped is None:
        # Fallback: PIL measurement
        try:
            font = ImageFont.truetype(_FONT_PATH or "", px_size, index=_FONT_INDEX)
        except Exception:
            font = ImageFont.load_default()
        dummy = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
        return dummy.textbbox((0, 0), text, font=font)[2]
    infos, positions, upem = shaped
    scale = px_size / upem
    return sum(int(p.x_advance * scale) for p in positions)


def _wrap_shaped(text: str, px_size: int, max_px: int) -> list:
    """
    Wrap *text* into lines that fit within *max_px* pixels.
    Splits only on whitespace — never inside a word — so jod akshar clusters
    in a single Devanagari word are never broken across lines.
    """
    words   = str(text).split()
    lines   = []
    current = ""
    for word in words:
        candidate = word if not current else f"{current} {word}"
        if _shaped_line_width(candidate, px_size) <= max_px:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word   # oversized single word kept as-is
    if current:
        lines.append(current)
    return lines or [""]


# ── Main label renderer ───────────────────────────────────────────────────────

def _label_image(text: str, font_size: float, color,
                 max_w_pt: float, bold=False, center=False) -> RLImage:
    """
    Render Devanagari (or mixed) text as a PIL PNG → RLImage flowable.

    Pipeline (when HarfBuzz + freetype-py are available):
      1. Strip HTML tags from *text*.
      2. Wrap into lines using HarfBuzz advance widths.
      3. Shape + rasterise each line via HarfBuzz → freetype-py.
      4. Stack lines into a single RGBA image with proper ascender/descender.
      5. Return as RLImage sized in ReportLab points.
    """
    text = re.sub(r"<[^>]+>", "", str(text or "")).strip()
    if not text:
        buf = BytesIO()
        Image.new("RGBA", (1, 1), (255, 255, 255, 0)).save(buf, "PNG")
        buf.seek(0)
        return RLImage(buf, width=1, height=1)

    fill_rgb = _pil_rgba(color)[:3]
    px_size  = max(int(font_size * _DPI), 6)
    max_px   = int(max_w_pt * _DPI)

    lines = _wrap_shaped(text, px_size, max_px)

    # Render each line
    line_imgs = [_render_shaped_line(ln, px_size, fill_rgb) for ln in lines]

    # Stack vertically
    total_h = sum(im.height for im in line_imgs) + 2
    total_w = max(max(im.width for im in line_imgs), max_px)
    canvas  = Image.new("RGBA", (total_w, total_h), (255, 255, 255, 0))
    y_off = 0
    for im in line_imgs:
        if center:
            x_off = max(0, (total_w - im.width) // 2)
        else:
            x_off = 0
        canvas.paste(im, (x_off, y_off), mask=im)
        y_off += im.height

    buf = BytesIO()
    canvas.save(buf, "PNG")
    buf.seek(0)
    return RLImage(buf, width=max_w_pt, height=total_h / _DPI)


# ── Styles (same sizes as English generator) ─────────────────────────────────

def _styles() -> dict:
    b  = getSampleStyleSheet()
    fn = "Helvetica"
    bd = "Helvetica-Bold"
    return {
        "cover_title":    ParagraphStyle("CT", parent=b["Title"],    fontSize=32, textColor=GOLD,       alignment=TA_CENTER, fontName=bd, spaceAfter=16, leading=40),
        "cover_subtitle": ParagraphStyle("CS", parent=b["Normal"],   fontSize=14, textColor=DEEP_PURPLE, alignment=TA_CENTER, fontName=fn, spaceAfter=40, leading=20),
        "section":        ParagraphStyle("S",  parent=b["Heading1"], fontSize=18, textColor=PURPLE,     spaceBefore=24, spaceAfter=12, fontName=bd, keepWithNext=True, leading=22),
        "subsection":     ParagraphStyle("SS", parent=b["Heading2"], fontSize=13, textColor=DEEP_PURPLE, spaceBefore=14, spaceAfter=8,  fontName=bd, keepWithNext=True, leading=16),
        "body":           ParagraphStyle("B",  parent=b["BodyText"], fontSize=10, leading=15, textColor=colors.black, alignment=TA_JUSTIFY, spaceAfter=10, spaceBefore=4, fontName=fn),
        "table_cell":     ParagraphStyle("TC", parent=b["BodyText"], fontSize=9,  leading=13, textColor=colors.black, alignment=TA_JUSTIFY, fontName=fn),
        "table_header":   ParagraphStyle("TH", parent=b["BodyText"], fontSize=10, leading=12, textColor=colors.white, fontName=bd),
        "toc":            ParagraphStyle("TOC",parent=b["Normal"],   fontSize=11, textColor=colors.black, leftIndent=20, spaceAfter=8, leading=16, fontName=fn),
        "year_title":     ParagraphStyle("YT", parent=b["Heading1"], fontSize=20, textColor=GOLD, alignment=TA_CENTER, spaceAfter=16, spaceBefore=12, fontName=bd, leading=24),
    }


# ── Page header/footer ───────────────────────────────────────────────────────

def _hf(canvas, doc):
    canvas.saveState()
    canvas.setLineWidth(1)
    canvas.setStrokeColor(LIGHT_GOLD)
    canvas.line(MARGIN_L, 50, A4[0]-MARGIN_R, 50)
    label = getattr(doc, "_label", "")
    page  = doc.page
    if _FONT_PATH:
        try:
            footer_text = f"ज्योतिष आचार्य — {label}   |   पृष्ठ {page}"
            px = 14 * _DPI
            im = _render_shaped_line(footer_text, px, (128, 128, 128))
            # Composite onto white bg for ReportLab
            bg = Image.new("RGBA", im.size, (255, 255, 255, 0))
            bg.paste(im, mask=im)
            from reportlab.lib.utils import ImageReader
            buf = BytesIO(); bg.save(buf, "PNG"); buf.seek(0)
            ir  = ImageReader(buf)
            max_w = A4[0] - MARGIN_L - MARGIN_R
            canvas.drawImage(ir, MARGIN_L, 34,
                             width=min(im.width / _DPI, max_w),
                             height=im.height / _DPI, mask="auto")
            canvas.restoreState(); return
        except Exception as e:
            log.debug(f"Footer shaped render failed: {e}")
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.grey)
    canvas.drawString(MARGIN_L, 42, f"ज्योतिष आचार्य — {label}")
    canvas.drawRightString(A4[0]-MARGIN_R, 42, f"पृष्ठ {page}")
    canvas.restoreState()


# ── Flow helpers (mirror English generator exactly) ──────────────────────────

def _pb(s): s.append(PageBreak())
def _sp(s, h=12): s.append(Spacer(1, h))


def _esc(text):
    t = re.sub(r'<[^>]+>', ' ', str(text or ""))
    t = t.replace("&", "&amp;")
    return " ".join(t.split())


def _dv(text: str, style, max_w=PAGE_W, bold=False, center=False):
    """Return a PIL RLImage for a Devanagari label string."""
    return _label_image(text, style.fontSize, style.textColor,
                        max_w, bold=bold, center=center)


def _heading(s, st, text):
    s.append(_dv(text, st["section"], bold=True))
    s.append(HRFlowable(width="100%", thickness=1, color=GOLD, spaceAfter=10, spaceBefore=4))


def _sub(s, st, text):
    s.append(_dv(text, st["subsection"], bold=True))


def _para(s, st, text):
    """Body content — routes Devanagari through PIL renderer, Latin through Paragraph."""
    if not text:
        return
    text = str(text).strip()
    # Split on <br/> or newlines so multi-line content renders correctly
    t = re.sub(r"<br\s*/?>", "\n", text, flags=re.IGNORECASE)
    t = re.sub(r"</?(?:b|i|strong|em)>", "", t, flags=re.IGNORECASE)
    for block in [p.strip() for p in t.splitlines() if p.strip()]:
        if _has_devanagari(block):
            # Hindi text must go through HarfBuzz → PIL pipeline
            s.append(_dv(block, st["body"]))
        else:
            safe = re.sub(r'&(?!amp;|lt;|gt;|quot;|apos;)', '&amp;', block)
            s.append(Paragraph(safe, st["body"]))


def _field(s, st, label: str, content: str):
    """Devanagari label (PIL) + body content (PIL for Hindi, Paragraph for English)."""
    if not content:
        return
    s.append(_dv(label, st["subsection"], bold=True))
    _para(s, st, content)
    _sp(s, 6)


def _cell(text, st, header=False, mx=320):
    raw = str(text or "")
    if len(raw) > mx:
        raw = raw[:mx-3].rsplit(" ", 1)[0] + "..."
    style = st["table_header"] if header else st["table_cell"]
    # Devanagari text must go through PIL — Paragraph can't shape it.
    # Pass mx directly as the max width so the RLImage fits the column.
    if _has_devanagari(raw):
        color = style.textColor
        return _label_image(raw, style.fontSize, color, mx, bold=header)
    return Paragraph(_esc(raw), style)


def _table(s, rows, cw=None, st=None):
    if not rows or not st:
        return
    if not cw:
        cw = [PAGE_W*0.32, PAGE_W*0.68]
    total = sum(cw)
    if total > PAGE_W:
        cw = [w*PAGE_W/total for w in cw]

    # Cell padding is 6pt each side — subtract so image fits inside cell
    PAD = 6
    def make_cell(text, col_idx, is_header):
        col_w = cw[col_idx] if col_idx < len(cw) else cw[-1]
        inner_w = max(col_w - PAD * 2, 20)
        return _cell(text, st, header=is_header, mx=inner_w)

    wrapped = [
        [make_cell(c, ci, ri == 0) for ci, c in enumerate(row)]
        for ri, row in enumerate(rows)
    ]
    t = Table(wrapped, colWidths=cw, repeatRows=1, splitByRow=1)
    cmds = [
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("TOPPADDING",(0,0),(-1,-1),8), ("BOTTOMPADDING",(0,0),(-1,-1),8),
        ("LEFTPADDING",(0,0),(-1,-1),PAD), ("RIGHTPADDING",(0,0),(-1,-1),PAD),
        ("GRID",(0,0),(-1,-1),0.5,colors.lightgrey),
        ("BACKGROUND",(0,0),(-1,0),PURPLE),
    ]
    if len(rows) > 1:
        cmds.append(("BACKGROUND",(0,1),(0,-1),LAVENDER))
    t.setStyle(TableStyle(cmds))
    s.append(t)
    _sp(s, 16)


def _loshu_cell(num, count, st):
    label   = "✓" if count > 0 else "—"
    content = f"<b>{num}</b><br/>गणना: {count} {label}"
    style   = ParagraphStyle(
        "LC", parent=st["table_cell"], alignment=TA_CENTER,
        fontSize=11, leading=15,
        fontName="Helvetica-Bold" if count > 0 else "Helvetica",
        textColor=DEEP_PURPLE if count > 0 else colors.grey,
    )
    return Paragraph(content, style)


def _loshu_grid(s, st, grid):
    order = [[4,9,2],[3,5,7],[8,1,6]]
    data  = [[_loshu_cell(n, grid[n], st) for n in row] for row in order]
    cw    = PAGE_W/3
    t = Table(data, colWidths=[cw,cw,cw], rowHeights=[60,60,60])
    t.setStyle(TableStyle([
        ("GRID",(0,0),(-1,-1),1.5,PURPLE),
        ("ALIGN",(0,0),(-1,-1),"CENTER"),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("BACKGROUND",(0,0),(-1,-1),CREAM),
        ("TOPPADDING",(0,0),(-1,-1),8),
        ("BOTTOMPADDING",(0,0),(-1,-1),8),
    ]))
    s.append(t)
    _sp(s, 16)


# ── Cover ─────────────────────────────────────────────────────────────────────

def _cover(s, st, payload, rtype):
    u = payload["user"]
    _sp(s, 60)
    s.append(Paragraph("✦", ParagraphStyle("dec",  alignment=TA_CENTER, fontSize=24, textColor=GOLD,      fontName="Helvetica")))
    _sp(s, 10)
    s.append(_dv("ज्योतिष आचार्य", st["cover_title"], bold=True, center=True))
    _sp(s, 6)
    s.append(Paragraph("✦", ParagraphStyle("dec2", alignment=TA_CENTER, fontSize=16, textColor=DARK_GOLD, fontName="Helvetica")))
    _sp(s, 30)
    labels = {
        "combined":   "प्रीमियम ज्योतिष विज्ञान एवं संख्या विज्ञान रिपोर्ट",
        "numerology": "प्रीमियम संख्या विज्ञान रिपोर्ट",
        "astrology":  "प्रीमियम ज्योतिष विज्ञान रिपोर्ट",
    }
    s.append(_dv(labels.get(rtype, ""), st["cover_subtitle"], center=True))
    _sp(s, 50)
    rows = [
        ["तैयार किया गया", u["full_name"]],
        ["जन्म तारीख",     u["date_of_birth"]],
        ["जन्म समय",       u["birth_time"]],
        ["जन्म स्थान",     u["birth_place"]],
    ]
    if rtype in ("combined", "numerology"):
        rows.append(["भविष्य कालावधि", payload.get("prediction_years_label", "")])
    _table(s, rows, [140, PAGE_W-140], st)
    _pb(s)


# ── TOC ───────────────────────────────────────────────────────────────────────

def _toc(s, st, rtype):
    _heading(s, st, "विषय सूची")
    num_items = [
        "१. पवित्र जन्म विवरण", "२. मुख्य संख्या विज्ञान संख्या",
        "३. विस्तृत संख्या विश्लेषण",
        "५अ. जीवन पथ — अवलोकन और अंतर्दृष्टि",
        "५ब. जीवन पथ — व्यक्तित्व और करियर",
        "५क. जीवन पथ — वित्तीय और संबंध",
        "५ड. जीवन पथ — विवाह और स्वास्थ्य",
        "५ई. जीवन पथ — आध्यात्मिक मार्ग और शक्तियाँ",
        "५फ. जीवन पथ — छायांकन पैटर्न और चक्र",
        "६. लो शु ग्रिड", "७. लापता और दोहराई गई संख्याएं",
        "८. भाग्यशाली रंग, संख्या और दिन",
        "९. वर्षभर सारांश", "१०. वर्षभर विस्तृत पूर्वानुमान",
        "११. पवित्र उपचार",
        "१२. अंतिम आध्यात्मिक संदेश",
    ]
    ast_items = [
        "१. पवित्र जन्म विवरण",
        "२. ज्योतिष-शैली जन्म प्रोफाइल",
        "३. राशि चिन्ह विस्तृत प्रोफाइल",
        "४. लग्न और चंद्र राशि विश्लेषण",
        "५. ब्रह्मांडीय चार्ट संश्लेषण",
        "६. ग्रह स्थिति और व्याख्या",
        "७. भाव स्थिति और विश्लेषण",
        "८. योग और दोष विश्लेषण",
        "९. ज्योतिषीय भविष्यवाणियाँ",
        "१०. कुंडली जन्म चार्ट",
        "११. वर्षभर ज्योतिष पूर्वानुमान",
        "१२. अंतिम आध्यात्मिक संदेश",
    ]
    com_items = [
        "१. पवित्र जन्म विवरण", "२. मुख्य संख्या विज्ञान संख्या",
        "३. विस्तृत संख्या विश्लेषण", "४. ज्योतिष-शैली जन्म प्रोफाइल",
        "५अ. जीवन पथ — अवलोकन और अंतर्दृष्टि",
        "५ब. जीवन पथ — व्यक्तित्व और करियर",
        "५क. जीवन पथ — वित्तीय और संबंध",
        "५ड. जीवन पथ — विवाह और स्वास्थ्य",
        "५ई. जीवन पथ — आध्यात्मिक मार्ग और शक्तियाँ",
        "५फ. जीवन पथ — छायांकन पैटर्न और चक्र",
        "६. लो शु ग्रिड", "७. लापता और दोहराई गई संख्याएं",
        "८. भाग्यशाली रंग, संख्या और दिन",
        "९. वर्षभर सारांश", "१०. वर्षभर विस्तृत पूर्वानुमान",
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
                         report_type: str = "combined", lang: str = "hi"):
    _register_font()
    st = _styles()

    doc = SimpleDocTemplate(filepath, pagesize=A4,
        leftMargin=MARGIN_L, rightMargin=MARGIN_R,
        topMargin=MARGIN_T, bottomMargin=MARGIN_B)
    doc._label = {"combined":"संयुक्त रिपोर्ट","numerology":"संख्या विज्ञान रिपोर्ट",
                  "astrology":"ज्योतिष विज्ञान रिपोर्ट"}.get(report_type, "रिपोर्ट")

    s = []

    try:
        _cover(s, st, payload, report_type)
    except Exception as e:
        log.error(f"Cover: {e}"); _para(s, st, "[कवर उपलब्ध नहीं]")

    try:
        _toc(s, st, report_type)
    except Exception as e:
        log.error(f"TOC: {e}")

    # ── 1. Birth Details ──────────────────────────────────────────────────────
    try:
        _heading(s, st, "१. पवित्र जन्म विवरण")
        u = payload["user"]
        rows = [
            ["तैयार किया गया", u["full_name"]],
            ["जन्म तारीख",     u["date_of_birth"]],
            ["जन्म समय",       u["birth_time"]],
            ["जन्म स्थान",     u["birth_place"]],
        ]
        if report_type in ("combined", "numerology"):
            rows.append(["भविष्य कालावधि", payload.get("prediction_years_label","")])
        _table(s, rows, [140, PAGE_W-140], st)
        _pb(s)
    except Exception as e:
        log.error(f"S1: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

    # ── 2 & 3. Numerology ─────────────────────────────────────────────────────
    if report_type in ("combined", "numerology"):
        try:
            _heading(s, st, "२. मुख्य संख्या विज्ञान संख्या")
            num = payload["numerology"]
            core_rows = [
                ["मुख्य कंपन",                   "मान"],
                ["जीवन पथ (पवित्र भाग्य)",      str(num["life_path"])],
                ["नियति (अभिव्यक्ति)",         str(num["destiny"])],
                ["आत्मिक आवेग (हृदय इच्छा)",    str(num["soul"])],
                ["व्यक्तित्व",                  str(num["personality"])],
                ["जन्मदिन ऊर्जा",              str(num["birthday"])],
                ["परिपक्वता संख्या (35 के बाद)",str(num["maturity"])],
            ]
            _table(s, core_rows, [PAGE_W*0.65, PAGE_W*0.35], st)
            for m in num.get("master_numbers", []):
                field_name = {"life_path": "जीवन पथ", "destiny": "नियति", "soul": "आत्मिक आवेग", "personality": "व्यक्तित्व"}.get(m['field'].lower(), m['field'].replace('_',' '))
                _para(s, st, f"✦ मास्टर संख्या {m['value']} सक्रिय है {field_name} क्षेत्र में।")
            _pb(s)
        except Exception as e:
            log.error(f"S2: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

        try:
            _heading(s, st, "३. विस्तृत संख्या विश्लेषण")
            analyses = payload["core_analyses"]
            for key, label in [
                ("life_path",  "जीवन पथ संख्या"),
                ("destiny",    "नियति संख्या"),
                ("soul",       "आत्मिक आवेग संख्या"),
                ("personality","व्यक्तित्व संख्या"),
                ("birthday",   "जन्मदिन संख्या"),
                ("maturity",   "परिपक्वता संख्या"),
            ]:
                block = analyses.get(key, {})
                htxt  = f"{label} {block.get('number','')}"
                if block.get("title"):
                    htxt += f" — {block['title']}"
                raw_summary = block.get("summary", "")
                if isinstance(raw_summary, dict):
                    summary_text = " ".join(
                        str(v) for v in raw_summary.values() if v and not isinstance(v, dict)
                    )
                else:
                    summary_text = raw_summary or ""
                _field(s, st, htxt, summary_text)
            _pb(s)
        except Exception as e:
            log.error(f"S3: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

    # ── 4. Astrology profile ──────────────────────────────────────────────────
    if report_type in ("combined", "astrology"):
        try:
            sec = "४. ज्योतिष-शैली जन्म प्रोफाइल" if report_type == "combined" else "२. ज्योतिष-शैली जन्म प्रोफाइल"
            _heading(s, st, sec)
            astro = payload.get("astro_report", {})
            _field(s, st, "सौर राशि",          astro.get("sun_sign",""))
            _field(s, st, "राशि तत्व और स्वामी",           f"{astro.get('zodiac_element','')} — {astro.get('zodiac_ruler','')} द्वारा शासित")
            _field(s, st, "चंद्र राशि",                    astro.get("moon_sign",""))
            _field(s, st, "चंद्र तत्व",                    astro.get("moon_element",""))
            _field(s, st, "लग्न (उदय राशि)",               f"{astro.get('ascendant','')} पर {astro.get('ascendant_degree','')}° — स्वामी: {astro.get('ascendant_ruler','')}")
            _field(s, st, "चंद्र पुरातत्त्व",                 astro.get("moon_archetype",""))
            _field(s, st, "उदय ऊर्जा",                     astro.get("rising_energy",""))
            _field(s, st, "प्रमुख ग्रह",                   astro.get("dominant_planet",""))
            _field(s, st, "जन्म स्थान प्रभाव",              astro.get("birth_place_influence",""))

            if report_type == "astrology":
                _pb(s)
                # ── 3. Zodiac Profile ──────────────────────────────────────────
                _heading(s, st, "३. राशि चिन्ह विस्तृत प्रोफाइल")
                _field(s, st, "सौर राशि और लक्षण", astro.get("sun_traits",""))
                traits    = astro.get("zodiac_traits", [])
                strengths = astro.get("zodiac_strengths", [])
                weaknesses= astro.get("zodiac_weaknesses", [])
                compat    = astro.get("zodiac_compatibility", [])
                if traits:
                    _para(s, st, f"<b>मुख्य लक्षण:</b> {', '.join(traits)}")
                if strengths:
                    _para(s, st, f"<b>शक्तियाँ:</b> {', '.join(strengths)}")
                if weaknesses:
                    _para(s, st, f"<b>कमजोरियाँ:</b> {', '.join(weaknesses)}")
                if compat:
                    _para(s, st, f"<b>अनुकूल राशियाँ:</b> {', '.join(compat)}")
                _pb(s)

                # ── 4. Ascendant & Moon Deep-Dive ─────────────────────────────
                _heading(s, st, "४. लग्न और चंद्र राशि विश्लेषण")
                _sub(s, st, "लग्न (उदय राशि)")
                _para(s, st, f"आपका लग्न <b>{astro.get('ascendant','')}</b> है, {astro.get('ascendant_degree','')}° पर, स्वामी <b>{astro.get('ascendant_ruler','')}</b>.")
                asc_traits = astro.get("ascendant_traits", [])
                if asc_traits:
                    _para(s, st, f"लग्न लक्षण: {', '.join(asc_traits)}.")
                _sp(s, 8)
                _sub(s, st, "चंद्र राशि — भावनात्मक स्वभाव")
                _para(s, st, f"आपकी चंद्र राशि <b>{astro.get('moon_sign','')}</b> ({astro.get('moon_element','')} तत्व) है.")
                moon_traits = astro.get("moon_traits", [])
                if moon_traits:
                    _para(s, st, f"भावनात्मक लक्षण: {', '.join(moon_traits)}")
                if astro.get("moon_emotional_nature"):
                    _field(s, st, "भावनात्मक स्वभाव", astro["moon_emotional_nature"])
                _field(s, st, "चंद्र पुरातत्त्व अंतर्दृष्टि", astro.get("moon_archetype",""))
                _field(s, st, "उदय ऊर्जा विवरण",             astro.get("rising_energy",""))
                _pb(s)

                # ── 5. Cosmic Summary ─────────────────────────────────────────
                _heading(s, st, "५. ब्रह्मांडीय चार्ट संश्लेषण")
                _field(s, st, "संपूर्ण चार्ट सारांश", astro.get("chart_summary",""))
                _field(s, st, "ब्रह्मांडीय खाका",     astro.get("cosmic_summary",""))
                _field(s, st, "जन्म स्थान प्रभाव",     astro.get("birth_place_influence",""))
                _pb(s)

                # ── 6. Planetary Positions ────────────────────────────────────
                _heading(s, st, "६. ग्रह स्थिति और व्याख्या")
                planets = astro.get("planet_positions", {})
                planet_analysis = astro.get("planet_analysis", {})
                if planets:
                    pr = [["ग्रह","राशि","डिग्री","भाव","प्रकृति","बैज","रत्न"]]
                    for name in _PLANET_ORDER:
                        p = planets.get(name)
                        if p:
                            gem_en = p.get("gemstone") or p.get("recommended_gem", "")
                            gem = _GEM_NAMES_HI.get(gem_en, gem_en) if gem_en else ""
                            GEM_BADGE = {
                                "Ruby": "🔴", "Red Coral": "🔴", "Hessonite": "🟤",
                                "Emerald": "🟢", "Pearl": "⚪", "Diamond": "💎",
                                "Blue Sapphire": "🔵", "Sapphire": "🔵", "Cat's Eye": "🟣",
                                "Yellow Sapphire": "🟡", "Garnet": "🟠"
                            }
                            badge = GEM_BADGE.get(gem_en, "") if gem_en else ""
                            pr.append([PLANET_NAMES_HI.get(name, name), p.get("sign",""), str(p.get("degree","")),
                                       str(p.get("house","")), p.get("nature",""), badge, gem])
                    _table(s, pr, [PAGE_W*0.10,PAGE_W*0.14,PAGE_W*0.08,PAGE_W*0.09,PAGE_W*0.38,PAGE_W*0.06,PAGE_W*0.15], st)
                    _sub(s, st, "ग्रह-दर-ग्रह विश्लेषण")
                    for name in _PLANET_ORDER:
                        interp = planet_analysis.get(name, "")
                        p = planets.get(name, {})
                        name_hi = PLANET_NAMES_HI.get(name, name)
                        if isinstance(interp, dict):
                            summary = interp.get("summary", "")
                            details = interp.get("details", [])
                            if summary:
                                _para(s, st, f"<b>{name_hi}:</b> {summary}")
                            for detail in details[:8]:
                                _para(s, st, f"  • {detail}")
                        elif interp:
                            _para(s, st, f"<b>{name_hi}:</b> {interp}")

                        if p:
                            gem_en = p.get("gemstone") or p.get("recommended_gem")
                            gem = _GEM_NAMES_HI.get(gem_en, gem_en) if gem_en else ""
                            mantra = p.get("mantra")
                            health = p.get("health_notes", [])
                            exdeb = p.get("exalt_debilitation", [])
                            if gem:
                                _para(s, st, f"  → प्रस्तावित रत्न: {gem}")
                            if mantra:
                                _para(s, st, f"  → मंत्र: {mantra}")
                            if health:
                                _para(s, st, f"  → आरोग्य संबंधी टिप्स: {', '.join(health)}")
                            if exdeb:
                                _para(s, st, f"  → उत्कर्ष/दुर्बलता: {', '.join(exdeb)}")
                else:
                    _para(s, st, "इस चार्ट के लिए ग्रह स्थिति उपलब्ध नहीं है।")
                _pb(s)

                # ── 7. House Placements ───────────────────────────────────────
                _heading(s, st, "७. भाव स्थिति और विश्लेषण")
                houses = astro.get("houses", {})
                house_analysis = astro.get("house_analysis", {})
                if houses:
                    hr = [["भाव","राशि","डिग्री","स्वामी","प्रासंगिकता"]]
                    keys = sorted(houses, key=lambda n: int(n.split("_")[-1]) if isinstance(n,str) and "_" in n else int(n))
                    for hk in keys:
                        h = houses[hk]
                        hr.append([str(h.get("number",hk)), h.get("sign",""),
                                   str(h.get("degree","")), h.get("ruler",""),
                                   h.get("signification","")[:60]])
                    _table(s, hr, [PAGE_W*0.08,PAGE_W*0.13,PAGE_W*0.07,PAGE_W*0.12,PAGE_W*0.60], st)
                    _sub(s, st, "भाव-दर-भाव विश्लेषण")
                    extended = astro.get("house_analysis", {}).get("extended_houses", {})
                    for hk in keys:
                        eh = extended.get(hk)
                        if eh:
                            _para(s, st, f"<b>भाव {eh.get('number','')} ({eh.get('sign','')}):</b> {eh.get('brief','')}")
                            _para(s, st, eh.get('extended_narrative',''))
                            _para(s, st, f"उपाय / सलाह: {eh.get('actionable_advice','')}")
                        else:
                            interp = house_analysis.get(hk,"")
                            if isinstance(interp, dict):
                                summary = interp.get("summary", "")
                                details = interp.get("details", [])
                                if summary:
                                    _para(s, st, f"<b>भाव {houses[hk].get('number',hk)}:</b> {summary}")
                                for detail in details[:3]:
                                    _para(s, st, f"  • {detail}")
                            elif interp:
                                _para(s, st, f"<b>भाव {houses[hk].get('number',hk)}:</b> {interp}")
                else:
                    _para(s, st, "उपलब्ध जन्म विवरण से भाव स्थिति की गणना नहीं की जा सकी।")
                _pb(s)

                # ── 8. Yoga & Dosha Analysis ──────────────────────────────────
                _heading(s, st, "८. योग और दोष विश्लेषण")
                if astro.get("yoga_summary"):
                    _sub(s, st, "योग अवलोकन")
                    _para(s, st, astro["yoga_summary"])
                if astro.get("yogas"):
                    for cat, items in astro["yogas"].items():
                        if not items:
                            continue
                        cat_names = {"rajayoga": "राज योग", "dhanyoga": "धन योग", "ayushyoga": "आयु योग", "other": "अन्य योग"}
                        cat_label = cat_names.get(cat.lower(), cat.replace("_"," "))
                        _sub(s, st, cat_label)
                        if isinstance(items, list):
                            for item in items:
                                name = item.get('name', cat)
                                detailed_narrative = item.get('detailed_narrative', '')
                                effects = item.get("effects", [])
                                enhancement_tips = item.get("enhancement_tips", [])
                                remedy = item.get("remedy", [])
                                
                                _para(s, st, f"✦ <b>{name}</b>")
                                if detailed_narrative:
                                    _para(s, st, detailed_narrative)
                                if effects:
                                    _para(s, st, f"  <b>प्रभाव:</b> {', '.join(effects[:4])}")
                                if isinstance(enhancement_tips, list) and enhancement_tips:
                                    _para(s, st, f"  <b>वृद्धि सुझाव:</b> {', '.join(enhancement_tips[:3])}")
                                if isinstance(remedy, list) and remedy:
                                    _para(s, st, f"  <b>उपाय:</b> {', '.join(remedy[:3])}")
                                _sp(s, 6)
                _sp(s, 12)
                if astro.get("dosha_summary"):
                    _sub(s, st, "दोष अवलोकन")
                    _para(s, st, astro["dosha_summary"])
                if astro.get("doshas"):
                    _sub(s, st, "दोष विवरण")
                    for name, details in astro["doshas"].items():
                        if not isinstance(details, dict):
                            continue
                        dosha_names = {"kalsarpa": "कालसर्प दोष", "mangal": "मंगल दोष", "pitru": "पित्रु दोष", "parivartan": "परिवर्तन दोष"}
                        label = dosha_names.get(name.lower(), name.replace("_"," "))
                        if details.get("present"):
                            sev = details.get("severity","")
                            detailed_narrative = details.get("detailed_narrative", details.get('description', ''))
                            effects = details.get("effects", [])
                            remedies = details.get("remedies", [])
                            lifestyle_changes = details.get("lifestyle_changes", [])
                            
                            _para(s, st, f"✦ <b>{label}</b> [गंभीरता: {sev}]")
                            if detailed_narrative:
                                _para(s, st, detailed_narrative)
                            if effects:
                                _para(s, st, f"  <b>प्रभाव:</b> {', '.join(effects[:4])}")
                            if remedies:
                                _para(s, st, f"  <b>उपाय:</b> {', '.join(remedies[:3])}")
                            if lifestyle_changes:
                                _para(s, st, f"  <b>जीवनशैली परिवर्तन:</b> {', '.join(lifestyle_changes[:3])}")
                            _sp(s, 6)
                        else:
                            _para(s, st, f"✦ <b>{label}</b>: कोई दोष नहीं — यह शुभ संकेत है।")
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
                _heading(s, st, "९. ज्योतिषीय भविष्यवाणियाँ")
                career_pred = astro.get("astro_career", {})
                if career_pred:
                    _sub(s, st, "करियर और जीवन मार्ग")
                    if career_pred.get("suitable_careers"):
                        _para(s, st, f"<b>उपयुक्त क्षेत्र:</b> {', '.join(career_pred['suitable_careers'])}")
                    if career_pred.get("growth_potential"):
                        _para(s, st, f"<b>विकास संभावना:</b> {career_pred['growth_potential']}")
                    if career_pred.get("advice"):
                        _para(s, st, f"<b>सलाह:</b> {career_pred['advice']}")
                wealth_pred = astro.get("astro_wealth", {})
                if wealth_pred:
                    _sub(s, st, "धन और वित्त")
                    if wealth_pred.get("wealth_potential"):
                        _para(s, st, f"<b>धन संभावना:</b> {wealth_pred['wealth_potential']}")
                    if wealth_pred.get("investment_advice"):
                        _para(s, st, f"<b>निवेश सलाह:</b> {wealth_pred['investment_advice']}")
                    if wealth_pred.get("caution"):
                        _para(s, st, f"<b>सावधानी:</b> {wealth_pred['caution']}")
                rel_pred = astro.get("astro_relationships", {})
                if rel_pred:
                    _sub(s, st, "संबंध और विवाह")
                    if rel_pred.get("compatible_signs"):
                        _para(s, st, f"<b>अनुकूल राशियाँ:</b> {', '.join(rel_pred['compatible_signs'])}")
                    if rel_pred.get("love_potential"):
                        _para(s, st, f"<b>प्रेम संभावना:</b> {rel_pred['love_potential']}")
                    if rel_pred.get("relationship_advice"):
                        _para(s, st, f"<b>सलाह:</b> {rel_pred['relationship_advice']}")
                health_pred = astro.get("astro_health", {})
                if health_pred:
                    _sub(s, st, "स्वास्थ्य और जीवनशक्ति")
                    if health_pred.get("vulnerable_areas"):
                        _para(s, st, f"<b>ध्यान देने योग्य क्षेत्र:</b> {', '.join(health_pred['vulnerable_areas'])}")
                    if health_pred.get("advice"):
                        _para(s, st, f"<b>सलाह:</b> {health_pred['advice']}")
                    if health_pred.get("mental_health"):
                        _para(s, st, f"<b>मानसिक स्वास्थ्य:</b> {health_pred['mental_health']}")
                spi_pred = astro.get("astro_spiritual", {})
                if spi_pred:
                    _sub(s, st, "आध्यात्मिक विकास")
                    if spi_pred.get("recommended_practices"):
                        _para(s, st, f"<b>अनुशंसित अभ्यास:</b> {spi_pred['recommended_practices']}")
                    if spi_pred.get("spiritual_potential"):
                        _para(s, st, f"<b>आध्यात्मिक संभावना:</b> {spi_pred['spiritual_potential']}")
                    if spi_pred.get("advice"):
                        _para(s, st, f"<b>मार्गदर्शन:</b> {spi_pred['advice']}")
                _pb(s)

                # ── 10. पाँच साल का पूर्वानुमान ────────────────────────────────────
                _heading(s, st, "१०. पाँच साल का पूर्वानुमान")
                # astro_yearly_predictions is a list from generate_5yr_astro_forecast_hi
                # astro_yearly_forecast may also carry yearly_forecasts dict (report builder path)
                yearly_pred_list = astro.get("astro_yearly_predictions", [])
                yf_data = astro.get("astro_yearly_forecast", {})
                yearly_forecasts = yf_data.get("yearly_forecasts", {}) if isinstance(yf_data, dict) else {}

                if yearly_pred_list:
                    # Primary path: list of dicts from generate_5yr_astro_forecast_hi
                    for yd in yearly_pred_list:
                        yr = yd.get("year", "")
                        _sub(s, st, f"वर्ष {yr}")
                        if yd.get("theme"):
                            _para(s, st, f"<b>थीम:</b> {yd['theme']}")
                        if yd.get("energy"):
                            _para(s, st, f"<b>ऊर्जा:</b> {yd['energy']}")
                        if yd.get("career"):
                            _para(s, st, f"<b>करियर:</b> {yd['career']}")
                        if yd.get("relationships"):
                            _para(s, st, f"<b>रिश्ते:</b> {yd['relationships']}")
                        if yd.get("health"):
                            _para(s, st, f"<b>स्वास्थ्य:</b> {yd['health']}")
                        if yd.get("spiritual"):
                            _para(s, st, f"<b>आध्यात्मिक:</b> {yd['spiritual']}")
                        fav = ", ".join(str(m) for m in yd.get("favorable_months", []))
                        cau = ", ".join(str(m) for m in yd.get("caution_months", []))
                        if fav:
                            _para(s, st, f"अनुकूल महीने: {fav}  |  सावधानी महीने: {cau}")
                        if yd.get("overall_rating"):
                            _para(s, st, f"<b>समग्र:</b> {yd['overall_rating']}")
                        _sp(s, 10)
                elif yearly_forecasts:
                    # Fallback path: dict-of-dicts from astrology_report_builder
                    if yf_data.get("five_year_summary"):
                        _sub(s, st, "पाँच साल का अवलोकन")
                        _para(s, st, yf_data["five_year_summary"])
                        _sp(s, 12)
                    for year_str in sorted(yearly_forecasts.keys()):
                        year_data = yearly_forecasts[year_str]
                        year = year_data.get("year", year_str)
                        overall_theme = year_data.get("overall_theme", "")
                        _sub(s, st, f"वर्ष {year}")
                        if overall_theme:
                            _para(s, st, f"<b>थीम:</b> {overall_theme}")
                        career = year_data.get("career_forecast", {})
                        if career:
                            _para(s, st, f"<b>करियर:</b> {career.get('outlook', '')} {career.get('advice', '')}")
                        wealth = year_data.get("wealth_forecast", {})
                        if wealth:
                            _para(s, st, f"<b>धन:</b> {wealth.get('outlook', '')} {wealth.get('caution', '')}")
                        rel = year_data.get("relationship_forecast", {})
                        if rel:
                            _para(s, st, f"<b>रिश्ते:</b> {rel.get('outlook', '')} {rel.get('advice', '')}")
                        health = year_data.get("health_forecast", {})
                        if health:
                            _para(s, st, f"<b>स्वास्थ्य:</b> {health.get('outlook', '')} फोकस: {', '.join(health.get('recommendations', [])[:2])}")
                        spiritual = year_data.get("spiritual_forecast", {})
                        if spiritual:
                            _para(s, st, f"<b>आध्यात्मिक:</b> {spiritual.get('spiritual_growth', '')} देवता: {spiritual.get('deity_focus', '')}")
                        if year_data.get("success_mantra"):
                            _para(s, st, f"✦ {year_data['success_mantra']}")
                        _sp(s, 10)
                else:
                    _para(s, st, "पाँच साल का पूर्वानुमान उपलब्ध नहीं है।")
                _pb(s)
            else:
                # combined mode
                _sub(s, st, "लग्न और चंद्र राशि")
                _para(s, st, f"लग्न: {astro.get('ascendant','')} पर {astro.get('ascendant_degree','')}° (स्वामी: {astro.get('ascendant_ruler','')})")
                if astro.get("moon_emotional_nature"):
                    _field(s, st, f"भावनात्मक स्वभाव (चंद्र {astro.get('moon_sign','')} में)",
                           astro["moon_emotional_nature"])
                _field(s, st, "चार्ट सारांश", astro.get("chart_summary",""))
                _pb(s)
        except Exception as e:
            log.error(f"S4: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

    # ── 5a–5f. Life Path ─────────────────────────────────────────────────────
    if report_type in ("combined", "numerology"):
        try:
            lp_full = payload["core_analyses"]["life_path"].get("full", {})
        except Exception as e:
            log.error(f"lp_full: {e}"); lp_full = {}

        lp_sections = [
            ("५अ. जीवन पथ — अवलोकन और अंतर्दृष्टि",
             [("कंपन प्रतीक","title"),("मूल व्यक्तित्व","personality")]),
            ("५ब. जीवन पथ — व्यक्तित्व और करियर",
             [("व्यक्तित्व विवरण","personality"),("आदर्श करियर मार्ग","career")]),
            ("५क. जीवन पथ — वित्तीय और संबंध",
             [("वित्त और संपत्ति कर्म","financial"),("संबंध प्रतीक","relationships")]),
            ("५ड. जीवन पथ — विवाह और स्वास्थ्य",
             [("विवाह अनुकूलता","marriage"),("स्वास्थ्य और जीवनशक्ति","health")]),
            ("५ई. जीवन पथ — आध्यात्मिक मार्ग और शक्तियाँ",
             [("आध्यात्मिक मिशन","spiritual"),("मूल शक्तियाँ","strengths")]),
            ("५फ. जीवन पथ — छायांकन पैटर्न और चक्र",
             [("छाया पैटर्न (कमजोरियाँ)","weaknesses"),("शासी ऊर्जा केंद्र (चक्र)","chakra")]),
        ]

        for heading_text, fields in lp_sections:
            try:
                _heading(s, st, heading_text)
                for label, key in fields:
                    _field(s, st, label, lp_full.get(key,""))
                _pb(s)
            except Exception as e:
                log.error(f"LP {heading_text[:4]}: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

        # ── 6. Lo Shu Grid ────────────────────────────────────────────────────
        try:
            _heading(s, st, "६. लो शु ग्रिड")
            _loshu_grid(s, st, payload["loshu"]["grid"])
            _sp(s, 10)
            _para(s, st, payload["loshu_detailed"]["overview"])
            _pb(s)
        except Exception as e:
            log.error(f"S6: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

        # ── 7. Missing & Repeated ─────────────────────────────────────────────
        try:
            _heading(s, st, "७. लापता और दोहराई गई संख्याएं")
            _sub(s, st, "लापता संख्या विश्लेषण")
            missing = payload["loshu_detailed"]["missing_analysis"]
            if missing:
                for item in missing:
                    _para(s, st, f"✦ <b>संख्या {item['number']}</b>: {item['analysis']}")
            else:
                _para(s, st, "आपके लो शु ग्रिड में कोई लापता संख्या नहीं है — वितरण संतुलित है।")
            _sp(s, 12)
            _sub(s, st, "दोहराई गई संख्या विश्लेषण")
            repeated = payload["loshu_detailed"]["repeated_analysis"]
            if repeated:
                for item in repeated:
                    _para(s, st, f"✦ <b>संख्या {item['number']} (गणना: {item['count']})</b>: {item['analysis']}")
            else:
                _para(s, st, "आपके लो शु ग्रिड में कोई दोहराई गई संख्या नहीं है।")
            _pb(s)
        except Exception as e:
            log.error(f"S7: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

        # ── 8. Lucky ──────────────────────────────────────────────────────────
        try:
            _heading(s, st, "८. भाग्यशाली रंग, संख्या और दिन")
            ni = payload["numerology"]
            _table(s, [
                ["श्रेणी",          "सौभाग्यपूर्ण मान"],
                ["सौभाग्यपूर्ण रंग", ", ".join(ni["lucky_colors"])],
                ["सौभाग्यपूर्ण दिन",  ", ".join(ni["lucky_days"])],
                ["सौभाग्यपूर्ण संख्याएं", ", ".join(str(n) for n in ni["lucky_numbers"])],
            ], [PAGE_W*0.35, PAGE_W*0.65], st)
            _pb(s)
        except Exception as e:
            log.error(f"S8: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

        # ── 9. Remedies ───────────────────────────────────────────────────────
        try:
            _heading(s, st, "९. वर्षभर सारांश")
            rows = [["वर्ष","व्यक्तिगत वर्ष","सार्वभौमिक वर्ष","थीम","ऊर्जा"]]
            for row in payload["yearly_summary"]:
                rows.append([str(row["year"]), str(row["personal_year"]),
                             str(row["universal_year"]), row["theme"], str(row["energy"])])
            _table(s, rows, [45,70,70,PAGE_W-235,50], st)
            _pb(s)
        except Exception as e:
            log.error(f"S9: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

        # ── 10. Yearly Forecasts ──────────────────────────────────────────────
        try:
            _heading(s, st, "१०. वर्षभर विस्तृत पूर्वानुमान")
            for pred in payload["yearly_predictions"]:
                try:
                    py, uy, yr = pred["personal_year_number"], pred["universal_year_number"], pred["year"]
                    score = pred.get("energy_score", 0)
                    bar   = "|"*int(score/10) + "-"*(10-int(score/10))
                    _sub(s, st, f"वर्ष {yr} — व्यक्तिगत वर्ष {py} | सार्वभौमिक वर्ष {uy}")
                    _para(s, st, f"<b>मुख्य विषय:</b> {pred['theme']} | ऊर्जा: {score}% [{bar}]")
                    _field(s, st, "वर्ष अवलोकन",            pred.get("year_overview",""))
                    _field(s, st, "मुख्य सलाह",               pred.get("key_advice",""))
                    _field(s, st, "करियर",                   pred.get("career",""))
                    _field(s, st, "वित्त",                    pred.get("financial",""))
                    _field(s, st, "संबंध",                   pred.get("relationships",""))
                    _field(s, st, "स्वास्थ्य",                 pred.get("health",""))
                    _field(s, st, "आध्यात्मिक",              pred.get("spiritual",""))
                    _field(s, st, "अवसर",                    pred.get("opportunities",""))
                    _field(s, st, "चुनौतियाँ",               pred.get("challenges",""))
                    _field(s, st, "उपाय",                    pred.get("remedies",""))
                    _field(s, st, "सार्वभौमिक वर्ष प्रभाव",   pred.get("universal_influence",""))
                    _field(s, st, "जीवन पथ संगतता",          pred.get("life_path_compatibility",""))
                    lucky   = ", ".join(pred.get("lucky_months",[]))
                    caution = ", ".join(pred.get("caution_months",[]))
                    if lucky:   _para(s, st, f"<b>सर्वश्रेष्ठ महीने:</b> {lucky}")
                    if caution: _para(s, st, f"<b>सावधानी महीने:</b> {caution}")
                    for q in pred.get("quarterly_forecasts",[]):
                        _para(s, st, f"<b>{q['quarter']} (व्यक्तिगत त्रैमासिक {q['personal_quarter_number']}):</b> {q.get('forecast','')}")
                    _pb(s)
                except Exception as pe:
                    log.error(f"Pred {pred.get('year','?')}: {pe}"); _pb(s)
        except Exception as e:
            log.error(f"S10: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

        # ── 11. पवित्र उपचार ──────────────────────────────────────────────────
        try:
            _heading(s, st, "११. पवित्र उपचार")
            _para(s, st, "अपनी ऊर्जाओं को संरेखित करने और ब्रह्मांडीय बाधाओं को दूर करने के लिए निम्न उपचार करें:")
            for idx, remedy in enumerate(payload["remedies"]):
                _para(s, st, f"<b>{idx+1}.</b> {remedy}")
            _pb(s)
        except Exception as e:
            log.error(f"S11rem: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

    # ── Kundali Birth Chart & Year-Wise Forecast (astrology / combined) ────
    if report_type in ("astrology", "combined"):
        astro = payload.get("astro_report", {})
        is_combined = report_type == "combined"
        kundali_label = "१२. कुंडली जन्म चार्ट" if is_combined else "१०. कुंडली जन्म चार्ट"
        yearly_label = "१३. वर्षभर ज्योतिष पूर्वानुमान" if is_combined else "११. वर्षभर ज्योतिष पूर्वानुमान"

        # ── कुंडली जन्म चार्ट ─────────────────────────────────────────
        try:
            _heading(s, st, kundali_label)
            planets = astro.get("planet_positions", {})
            houses  = astro.get("houses", {})

            house_planets = {i: [] for i in range(1, 13)}
            for pname in _PLANET_ORDER:
                p = planets.get(pname)
                if p:
                    h = p.get("house", 0)
                    if 1 <= h <= 12:
                        house_planets[h].append(_PLANET_ABBR_HI.get(pname, pname[:2]))

            # Cell width available per house cell (points)
            _KC_W = PAGE_W / 4 - 6   # subtract padding

            def _kc(h_num):
                """Render a house cell as a HarfBuzz-shaped RLImage so Devanagari renders correctly."""
                sign  = houses.get(f"House_{h_num}", {}).get("sign", "") if houses else ""
                plist = " ".join(house_planets[h_num]) if house_planets[h_num] else ""
                # Build plain-text lines (no HTML — _label_image strips tags anyway)
                lines = [str(h_num), sign]
                if plist:
                    lines.append(plist)
                text = "\n".join(lines)
                return _label_image(text, 8, colors.black, _KC_W, center=True)

            # Centre cell: Lagna — rendered via HarfBuzz so Devanagari is correct
            asc_sign = astro.get("ascendant", "")
            asc_deg  = astro.get("ascendant_degree", "")
            lagna_h1 = houses.get("House_1", {}).get("sign", "") if houses else asc_sign
            _ctr_lines = ["॥ कुंडली ॥", "लग्न", lagna_h1]
            if asc_deg:
                _ctr_lines.append(f"{asc_deg}\u00b0")
            CENTRE = _label_image("\n".join(_ctr_lines), 9, DEEP_PURPLE, _KC_W * 2, center=True)
            EMPTY  = Spacer(1, 1)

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
            # Legend — render each label as a shaped image so Devanagari is correct
            _leg_w = PAGE_W / 3 - 4
            legend_items = [
                ("★ बलवान", "^ उच्च", "□ नीच"),
                ("↑ शुभ",  "↓ अशुभ",  "• युति"),
            ]
            leg_rows = []
            for row_items in legend_items:
                leg_rows.append([
                    _label_image(cell, 8, colors.grey, _leg_w, center=True)
                    for cell in row_items
                ])
            legend_table = Table(leg_rows, colWidths=[PAGE_W/3]*3)
            legend_table.setStyle(TableStyle([
                ("ALIGN",          (0,0), (-1,-1), "CENTER"),
                ("VALIGN",         (0,0), (-1,-1), "MIDDLE"),
                ("TOPPADDING",     (0,0), (-1,-1), 3),
                ("BOTTOMPADDING",  (0,0), (-1,-1), 3),
            ]))
            s.append(legend_table)
            _sp(s, 8)

            # ── विस्तृत चार्ट सारांश ──────────────────────────────────
            house_analysis = astro.get("house_analysis", {})

            # समग्र चार्ट अवलोकन
            _sub(s, st, "चार्ट अवलोकन")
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
                    _para(s, st, f"<b>सूर्य (आत्म पहचान):</b> <b>{sun}</b> में सूर्य आपकी मूल पहचान, उद्देश्य और जीवन दिशा को परिभाषित करता है।")
                if moon:
                    _para(s, st, f"<b>चंद्र (भावनात्मक स्व):</b> <b>{moon}</b> में चंद्र आपकी भावनात्मक प्रवृत्तियों, अवचेतन पैटर्न और आपको वास्तव में क्या पोषित करता है, यह दर्शाता है।")
                if asc:
                    _para(s, st, f"<b>लग्न (बाहरी व्यक्तित्व):</b> {asc_d}° पर {asc} लग्न, स्वामी <b>{asc_r}</b>, दुनिया आपको कैसे देखती है और आप हर नई परिस्थिति में स्वाभाविक रूप से कैसे प्रतिक्रिया करते हैं, यह आकार देता है।")
                if dom_p:
                    _para(s, st, f"<b>प्रमुख ग्रह:</b> <b>{dom_p}</b> आपके चार्ट में सबसे अधिक प्रभावशाली है, जो आपके व्यक्तित्व, प्रेरणाओं और जीवन के आवर्ती विषयों को रंग देता है।")
                _sp(s, 6)

            # प्रत्येक भाव का सारांश
            if house_analysis:
                _sub(s, st, "भाव-दर-भाव सारांश")
                HOUSE_NAMES = {
                    1: "स्वयं एवं व्यक्तित्व", 2: "धन एवं वाणी",
                    3: "भाई-बहन एवं साहस", 4: "घर एवं सुख",
                    5: "सृजन एवं संतान", 6: "स्वास्थ्य एवं शत्रु",
                    7: "विवाह एवं साझेदारी", 8: "परिवर्तन एवं आयु",
                    9: "भाग्य एवं धर्म", 10: "करियर एवं प्रतिष्ठा",
                    11: "लाभ एवं सामाजिक मंडल", 12: "व्यय एवं मोक्ष",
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

            # योग एवं दोष
            yoga_sum  = astro.get("yoga_summary", "")
            dosha_sum = astro.get("dosha_summary", "")
            if yoga_sum or dosha_sum:
                _sub(s, st, "योग एवं दोष")
                if yoga_sum:
                    _para(s, st, f"<b>योग:</b> {yoga_sum}")
                if dosha_sum:
                    _para(s, st, f"<b>दोष:</b> {dosha_sum}")

            _pb(s)
        except Exception as e:
            log.error(f"S10-Kundali: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

        # ── 11. वर्षभर ज्योतिष पूर्वानुमान ──────────────────────────────
        try:
            _heading(s, st, yearly_label)
            yearly = astro.get("astro_yearly_predictions", [])
            if not yearly:
                _para(s, st, "वर्षभर पूर्वानुमान उपलब्ध नहीं है।")
            else:
                sum_rows = [["वर्ष", "थीम", "ऊर्जा", "समग्र"]]
                for yd in yearly:
                    sum_rows.append([
                        str(yd.get("year", "")),
                        yd.get("theme", "")[:50],
                        str(yd.get("energy", "")),
                        str(yd.get("overall_rating", "")),
                    ])
                _table(s, sum_rows, [45, PAGE_W*0.55, PAGE_W*0.18, PAGE_W*0.17], st)
                _pb(s)
                for yd in yearly:
                    yr = yd.get("year", "")
                    _sub(s, st, f"वर्ष {yr} — {yd.get('theme','')}")
                    _para(s, st, f"<b>ऊर्जा स्तर:</b> {yd.get('energy','')}  |  <b>समग्र:</b> {yd.get('overall_rating','')}")
                    if yd.get("career"):        _para(s, st, f"<b>करियर:</b> {yd['career']}")
                    if yd.get("relationships"): _para(s, st, f"<b>संबंध:</b> {yd['relationships']}")
                    if yd.get("health"):        _para(s, st, f"<b>स्वास्थ्य:</b> {yd['health']}")
                    if yd.get("spiritual"):     _para(s, st, f"<b>आध्यात्मिक:</b> {yd['spiritual']}")
                    fav = ", ".join(str(m) for m in yd.get("favorable_months", []))
                    cau = ", ".join(str(m) for m in yd.get("caution_months", []))
                    if fav: _para(s, st, f"<b>अनुकूल महीने:</b> {fav}  |  <b>सावधानी महीने:</b> {cau}")
                    _sp(s, 8)
                _pb(s)
        except Exception as e:
            log.error(f"PDF section '{yearly_label}' failed: {e}"); _para(s, st, "[विभाग उपलब्ध नहीं]"); _pb(s)

    # ── 12. Spiritual message ─────────────────────────────────────────────────
    try:
        lbl = "१२. अंतिम आध्यात्मिक संदेश"
        _heading(s, st, lbl)
        _para(s, st, payload["spiritual_message"])
    except Exception as e:
        log.error(f"Spiritual: {e}")

    doc.build(s, onFirstPage=_hf, onLaterPages=_hf)
