"""
Premium luxury PDF generator for English reports.
"""
import io
import logging
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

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


def _register_font(lang: str) -> str:
    return "Helvetica"


def _styles(fn="Helvetica"):
    b = getSampleStyleSheet()
    bd = "Helvetica-Bold"
    return {
        "cover_title": ParagraphStyle("CT", parent=b["Title"], fontSize=32,
            textColor=GOLD, alignment=TA_CENTER, fontName=bd, spaceAfter=16, leading=40),
        "cover_subtitle": ParagraphStyle("CS", parent=b["Normal"], fontSize=14,
            textColor=DEEP_PURPLE, alignment=TA_CENTER, fontName=fn, spaceAfter=40, leading=20),
        "section": ParagraphStyle("S", parent=b["Heading1"], fontSize=18,
            textColor=PURPLE, spaceBefore=24, spaceAfter=12, fontName=bd, keepWithNext=True, leading=22),
        "subsection": ParagraphStyle("SS", parent=b["Heading2"], fontSize=13,
            textColor=DEEP_PURPLE, spaceBefore=14, spaceAfter=8, fontName=bd, keepWithNext=True, leading=16),
        "body": ParagraphStyle("B", parent=b["BodyText"], fontSize=10, leading=15,
            textColor=colors.black, alignment=TA_JUSTIFY, spaceAfter=10, spaceBefore=4, fontName=fn),
        "table_cell": ParagraphStyle("TC", parent=b["BodyText"], fontSize=9, leading=13,
            textColor=colors.black, alignment=TA_JUSTIFY, fontName=fn),
        "table_header": ParagraphStyle("TH", parent=b["BodyText"], fontSize=10, leading=12,
            textColor=colors.white, fontName=bd),
        "footer": ParagraphStyle("F", parent=b["Normal"], fontSize=8,
            textColor=colors.grey, alignment=TA_CENTER, spaceBefore=12, fontName=fn),
        "year_title": ParagraphStyle("YT", parent=b["Heading1"], fontSize=20,
            textColor=GOLD, alignment=TA_CENTER, spaceAfter=16, spaceBefore=12, fontName=bd, leading=24),
        "toc": ParagraphStyle("TOC", parent=b["Normal"], fontSize=11,
            textColor=colors.black, leftIndent=20, spaceAfter=8, leading=16, fontName=fn),
        "label": ParagraphStyle("LBL", parent=b["Normal"], fontSize=9,
            textColor=DEEP_PURPLE, fontName=bd, leading=12),
    }


def _hf(canvas, doc):
    canvas.saveState()
    fn = getattr(doc, "_fn", "Helvetica")
    canvas.setLineWidth(1)
    canvas.setStrokeColor(LIGHT_GOLD)
    canvas.line(MARGIN_L, 50, A4[0]-MARGIN_R, 50)
    canvas.setFont(fn, 7)
    canvas.setFillColor(colors.grey)
    canvas.drawString(MARGIN_L, 42, f"Astro Aacharya — {getattr(doc,'_label','')}")
    canvas.drawRightString(A4[0]-MARGIN_R, 42, f"{getattr(doc,'_pg','Page')} {doc.page}")
    canvas.restoreState()


def _pb(s):
    s.append(PageBreak())


def _sp(s, h=12):
    s.append(Spacer(1, h))


def _esc(text):
    t = re.sub(r'<[^>]+>', ' ', str(text or ""))
    t = t.replace("&", "&amp;")
    return " ".join(t.split())


def _make_flowable(text: str, style):
    return Paragraph(text, style)


def _cell(text, st, header=False, mx=320):
    raw = str(text or "")
    if len(raw) > mx:
        raw = raw[:mx-3].rsplit(" ", 1)[0] + "..."
    style = st["table_header"] if header else st["table_cell"]
    return Paragraph(_esc(raw), style)


def _heading(s, st, text):
    s.append(_make_flowable(text, st["section"]))
    s.append(HRFlowable(width="100%", thickness=1, color=GOLD, spaceAfter=10, spaceBefore=4))


def _sub(s, st, text):
    s.append(_make_flowable(text, st["subsection"]))


def _para(s, st, text):
    if not text:
        return
    t = str(text).strip().replace("\n", "<br/>")
    t = re.sub(r'&(?!amp;|lt;|gt;|quot;|apos;)', '&amp;', t)
    s.append(Paragraph(t, st["body"]))


def _field(s, st, label, content):
    if not content:
        return
    s.append(_make_flowable(f"<b>{_esc(label)}</b>", st["subsection"]))
    _para(s, st, content)
    _sp(s, 6)


def _table(s, rows, cw=None, st=None):
    if not rows or not st:
        return
    if not cw:
        cw = [PAGE_W*0.32, PAGE_W*0.68]
    total = sum(cw)
    if total > PAGE_W:
        cw = [w * PAGE_W/total for w in cw]
    wrapped = [[_cell(c, st, ri==0) for c in row] for ri, row in enumerate(rows)]
    t = Table(wrapped, colWidths=cw, repeatRows=1, splitByRow=1)
    cmds = [
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("TOPPADDING",(0,0),(-1,-1),8), ("BOTTOMPADDING",(0,0),(-1,-1),8),
        ("LEFTPADDING",(0,0),(-1,-1),6), ("RIGHTPADDING",(0,0),(-1,-1),6),
        ("GRID",(0,0),(-1,-1),0.5,colors.lightgrey),
        ("BACKGROUND",(0,0),(-1,0),PURPLE),
    ]
    if len(rows) > 1:
        cmds.append(("BACKGROUND",(0,1),(0,-1),LAVENDER))
    t.setStyle(TableStyle(cmds))
    s.append(t)
    _sp(s, 16)


def _cover(s, st, payload, rtype):
    u = payload["user"]
    _sp(s, 60)
    s.append(Paragraph("✦", ParagraphStyle("dec", alignment=TA_CENTER, fontSize=24, textColor=GOLD, fontName=st["body"].fontName)))
    _sp(s, 10)
    s.append(Paragraph("ASTRO AACHARYA", st["cover_title"]))
    _sp(s, 6)
    s.append(Paragraph("✦", ParagraphStyle("dec2", alignment=TA_CENTER, fontSize=16, textColor=DARK_GOLD, fontName=st["body"].fontName)))
    _sp(s, 30)
    labels = {
        "combined":   "Premium Numerology & Astrology Report",
        "numerology": "Premium Numerology Report",
        "astrology":  "Premium Astrology Report",
    }
    cover_text = labels.get(rtype, "")
    s.append(Paragraph(f'<font color="#D4AF37"><b>{_esc(cover_text)}</b></font>', st["cover_subtitle"]))
    _sp(s, 50)
    rows = [
        ["Prepared For", u["full_name"]],
        ["Date of Birth", u["date_of_birth"]],
        ["Birth Time", u["birth_time"]],
        ["Birth Place", u["birth_place"]],
    ]
    if rtype in ("combined","numerology"):
        rows.append(["Prediction Period", payload.get("prediction_years_label", "")])
    _table(s, rows, [140, PAGE_W-140], st)
    _pb(s)


def _toc(s, st, rtype):
    _heading(s, st, "Table of Contents")
    num_items = [
        "1. Sacred Birth Details","2. Core Numerology Numbers",
        "3. Detailed Number Analysis","5a. Life Path — Overview & Insights",
        "5b. Life Path — Personality & Career","5c. Life Path — Financial & Relationships",
        "5d. Life Path — Marriage & Health","5e. Life Path — Spiritual Path & Strengths",
        "5f. Life Path — Shadow Patterns & Chakra","6. Lo Shu Grid",
        "7. Missing & Repeated Numbers","8. Lucky Colors, Numbers & Days",
        "9. Year-Wise Summary","10. Year-Wise Detailed Forecasts",
        "11. Sacred Remedies","12. Final Spiritual Message",
    ]
    ast_items = [
        "1. Sacred Birth Details",
        "2. Astrology-Style Birth Profile",
        "3. Zodiac Sign Deep Profile",
        "4. Ascendant & Moon Sign Deep-Dive",
        "5. Cosmic Chart Synthesis",
        "6. Planetary Positions & Interpretations",
        "7. House Placements & Significations",
        "8. Yoga & Dosha Analysis",
        "9. Astrological Predictions",
        "10. Kundali Birth Chart",
        "11. Year-Wise Astrology Forecast",
        "12. Final Spiritual Message",
    ]
    com_items = [
        "1. Sacred Birth Details","2. Core Numerology Numbers",
        "3. Detailed Number Analysis","4. Astrology-Style Birth Profile",
        "5a. Life Path — Overview & Insights","5b. Life Path — Personality & Career",
        "5c. Life Path — Financial & Relationships","5d. Life Path — Marriage & Health",
        "5e. Life Path — Spiritual Path & Strengths","5f. Life Path — Shadow Patterns & Chakra",
        "6. Lo Shu Grid","7. Missing & Repeated Numbers",
        "8. Lucky Colors, Numbers & Days",
        "9. Year-Wise Summary","10. Year-Wise Detailed Forecasts",
        "11. Sacred Remedies","12. Final Spiritual Message",
    ]
    items = {"numerology":num_items,"astrology":ast_items,"combined":com_items}.get(rtype,com_items)
    for item in items:
        s.append(_make_flowable(item, st["toc"]))
    _pb(s)


def _loshu_cell(num, count, st, fn="Helvetica"):
    bd = "Helvetica-Bold"
    label = "✓" if count > 0 else "—"
    content = f"<b>{num}</b><br/>Count: {count} {label}"
    style = ParagraphStyle(
        "LC", parent=st["table_cell"], alignment=TA_CENTER, fontSize=11, leading=15,
        fontName=bd if count > 0 else fn,
        textColor=DEEP_PURPLE if count > 0 else colors.grey,
    )
    return _make_flowable(content, style)


def _loshu_grid(s, st, grid, fn="Helvetica"):
    order = [[4,9,2],[3,5,7],[8,1,6]]
    data = [[_loshu_cell(n, grid[n], st, fn) for n in row] for row in order]
    cw = PAGE_W/3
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


def generate_premium_pdf(filepath: str, payload: dict, report_type: str = "combined", lang: str = "en"):
    """Generate premium English-only PDF report."""
    fn = _register_font(lang)
    st = _styles(fn)

    doc = SimpleDocTemplate(
        filepath,
        pagesize=A4,
        leftMargin=MARGIN_L,
        rightMargin=MARGIN_R,
        topMargin=MARGIN_T,
        bottomMargin=MARGIN_B
    )
    doc._fn = fn
    labels_map = {
        "combined": "Combined Report",
        "numerology": "Numerology Report",
        "astrology": "Astrology Report"
    }
    doc._label = labels_map.get(report_type, "Report")
    doc._pg = "Page"

    s = []

    try:
        _cover(s, st, payload, report_type)
    except Exception as _e:
        log.error(f"PDF section 'Cover' failed: {_e}")
        _para(s, st, "[Cover unavailable]")

    try:
        _toc(s, st, report_type)
    except Exception as _e:
        log.error(f"PDF section 'TOC' failed: {_e}")

    try:
        _heading(s, st, "1. Sacred Birth Details")
        u = payload["user"]
        birth_rows = [
            ["Prepared For", u["full_name"]],
            ["Date of Birth", u["date_of_birth"]],
            ["Birth Time", u["birth_time"]],
            ["Birth Place", u["birth_place"]],
        ]
        if report_type in ("combined", "numerology"):
            birth_rows.append(["Prediction Period", payload.get("prediction_years_label", "")])
        _table(s, birth_rows, [140, PAGE_W - 140], st)
        _pb(s)
    except Exception as _e:
        log.error(f"PDF section '1. Sacred Birth Details' failed: {_e}")
        _para(s, st, "[Section unavailable]")
        _pb(s)

    if report_type in ("combined", "numerology"):
        try:
            _heading(s, st, "2. Core Numerology Numbers")
            num = payload["numerology"]
            core_rows = [
                ["Core Vibration", "Vibration Value"],
                ["Life Path (Sacred Destiny)", str(num["life_path"])],
                ["Destiny (Expression)", str(num["destiny"])],
                ["Soul Urge (Heart Desire)", str(num["soul"])],
                ["Personality", str(num["personality"])],
                ["Birthday Energy", str(num["birthday"])],
                ["Maturity Number (After 35)", str(num["maturity"])],
            ]
            _table(s, core_rows, [PAGE_W * 0.65, PAGE_W * 0.35], st)
            master_list = num.get("master_numbers", [])
            if master_list:
                _sub(s, st, "Master Numbers Present in Profile")
                for m in master_list:
                    _para(s, st, f"✦ Active Master Number {m['value']} in {m['field'].replace('_', ' ').title()} field.")
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '2. Core Numerology Numbers' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "3. Detailed Number Analysis")
            analyses = payload["core_analyses"]
            for key, label in [
                ("life_path", "Life Path Number"),
                ("destiny",   "Destiny Number"),
                ("soul",      "Soul Urge Number"),
                ("personality","Personality Number"),
                ("birthday",  "Birthday Number"),
                ("maturity",  "Maturity Number"),
            ]:
                block = analyses.get(key, {})
                num_val = block.get("number", "")
                title   = block.get("title", "")
                raw_summary = block.get("summary", "")
                if isinstance(raw_summary, dict):
                    summary = " ".join(
                        str(v) for v in raw_summary.values() if v and not isinstance(v, dict)
                    )
                else:
                    summary = raw_summary or ""
                heading_text = label + f" {num_val}"
                if title:
                    heading_text += f" — {title}"
                _field(s, st, heading_text, summary)
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '3. Detailed Number Analysis' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

    if report_type in ("combined", "astrology"):
        try:
            section_label = "4. Astrology-Style Birth Profile" if report_type == "combined" else "2. Astrology-Style Birth Profile"
            _heading(s, st, section_label)
            astro = payload.get("astro_report", {})
            _field(s, st, "Solar Sign (Sun Sign)",       astro.get("sun_sign", ""))
            _field(s, st, "Zodiac Element & Ruler",      f"{astro.get('zodiac_element','')} — Ruled by {astro.get('zodiac_ruler','')}")
            _field(s, st, "Moon Sign",                   astro.get("moon_sign", ""))
            _field(s, st, "Moon Element",                astro.get("moon_element", ""))
            _field(s, st, "Ascendant (Rising Sign)",     f"{astro.get('ascendant','')} at {astro.get('ascendant_degree','')}° — Ruler: {astro.get('ascendant_ruler','')}")
            _field(s, st, "Moon Archetype",              astro.get("moon_archetype", ""))
            _field(s, st, "Rising Energy",               astro.get("rising_energy", ""))
            _field(s, st, "Dominant Planet",             astro.get("dominant_planet", ""))
            _field(s, st, "Birth Place Influence",       astro.get("birth_place_influence", ""))

            if report_type == "astrology":
                _pb(s)
                # ── 3. Zodiac Profile ──────────────────────────────────────────
                _heading(s, st, "3. Zodiac Sign Deep Profile")
                _field(s, st, "Solar Sign & Traits",   astro.get("sun_traits", ""))
                traits   = astro.get("zodiac_traits", [])
                strengths = astro.get("zodiac_strengths", [])
                weaknesses = astro.get("zodiac_weaknesses", [])
                compat   = astro.get("zodiac_compatibility", [])
                if traits:
                    _para(s, st, f"<b>Core Traits:</b> {', '.join(traits)}")
                if strengths:
                    _para(s, st, f"<b>Strengths:</b> {', '.join(strengths)}")
                if weaknesses:
                    _para(s, st, f"<b>Weaknesses to Watch:</b> {', '.join(weaknesses)}")
                if compat:
                    _para(s, st, f"<b>Compatible Signs:</b> {', '.join(compat)}")
                _pb(s)

                # ── 4. Ascendant & Moon Deep-Dive ─────────────────────────────
                _heading(s, st, "4. Ascendant & Moon Sign Deep-Dive")
                _sub(s, st, "Ascendant (Rising Sign)")
                _para(s, st, f"Your Ascendant is <b>{astro.get('ascendant','')}</b> at {astro.get('ascendant_degree','')}°, ruled by <b>{astro.get('ascendant_ruler','')}</b>.")
                asc_traits = astro.get("ascendant_traits", [])
                if asc_traits:
                    _para(s, st, f"Ascendant traits: {', '.join(asc_traits)}. These shape your outward personality and how the world perceives you.")
                _sp(s, 8)
                _sub(s, st, "Moon Sign — Emotional Archetype")
                _para(s, st, f"Your Moon is in <b>{astro.get('moon_sign','')}</b> ({astro.get('moon_element','')} element), ruled by {astro.get('moon_ruler','Moon')}.")
                moon_traits = astro.get("moon_traits", [])
                if moon_traits:
                    _para(s, st, f"Emotional traits: {', '.join(moon_traits)}")
                if astro.get("moon_emotional_nature"):
                    _field(s, st, "Emotional Nature", astro["moon_emotional_nature"])
                _field(s, st, "Moon Archetype Insight", astro.get("moon_archetype", ""))
                _field(s, st, "Rising Energy", astro.get("rising_energy", ""))
                _pb(s)

                # ── 5. Cosmic Summary & Chart Synthesis ───────────────────────
                _heading(s, st, "5. Cosmic Chart Synthesis")
                _field(s, st, "Complete Chart Summary",  astro.get("chart_summary", ""))
                _field(s, st, "Cosmic Blueprint",        astro.get("cosmic_summary", ""))
                _field(s, st, "Birth Place Influence",   astro.get("birth_place_influence", ""))
                _pb(s)

                # ── 6. Planetary Positions & Analysis ────────────────────────
                _heading(s, st, "6. Planetary Positions & Interpretations")
                planets = astro.get("planet_positions", {})
                planet_analysis = astro.get("planet_analysis", {})
                if planets:
                    planet_rows = [["Planet", "Sign", "Deg", "House", "Nature", "Badge", "Gemstone"]]
                    for name in ["Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn","Rahu","Ketu"]:
                        p = planets.get(name)
                        if not p:
                            continue
                        gem = p.get("gemstone") or p.get("recommended_gem", "")
                        # simple emoji badge mapping for visual cue
                        GEM_BADGE = {
                            "Ruby": "🔴", "Red Coral": "🔴", "Hessonite": "🟤",
                            "Emerald": "🟢", "Pearl": "⚪", "Diamond": "💎",
                            "Blue Sapphire": "🔵", "Sapphire": "🔵", "Cat's Eye": "🟣",
                            "Yellow Sapphire": "🟡", "Garnet": "🟠"
                        }
                        badge = GEM_BADGE.get(gem, "") if gem else ""
                        planet_rows.append([name, p.get("sign",""), str(p.get("degree","")),
                                            str(p.get("house","")), p.get("nature",""), badge, gem])
                    _table(s, planet_rows, [PAGE_W*0.10, PAGE_W*0.14, PAGE_W*0.08,
                                            PAGE_W*0.09, PAGE_W*0.38, PAGE_W*0.06, PAGE_W*0.15], st)
                    _sub(s, st, "Planet-by-Planet Interpretation")
                    for name in ["Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn","Rahu","Ketu"]:
                        interp = planet_analysis.get(name, "")
                        p = planets.get(name, {})
                        if isinstance(interp, dict):
                            summary = interp.get("summary", "")
                            details = interp.get("details", [])
                            if summary:
                                _para(s, st, f"<b>{name}:</b> {summary}")
                            # print more details when available
                            for detail in details[:8]:
                                _para(s, st, f"  • {detail}")
                        elif interp:
                            _para(s, st, f"<b>{name}:</b> {interp}")

                        # Enriched planet suggestions (gemstones, mantras, health notes)
                        if p:
                            gem = p.get("gemstone") or p.get("recommended_gem")
                            mantra = p.get("mantra")
                            health = p.get("health_notes", [])
                            exdeb = p.get("exalt_debilitation", [])
                            if gem:
                                _para(s, st, f"  → Suggested Gemstone / Stone: {gem}")
                            if mantra:
                                _para(s, st, f"  → Recommended Mantra: {mantra}")
                            if health:
                                _para(s, st, f"  → Health Notes: {', '.join(health)}")
                            if exdeb:
                                _para(s, st, f"  → Exalt/Debilitation Notes: {', '.join(exdeb)}")
                else:
                    _para(s, st, "Astrological planet positions are unavailable for this chart.")
                _pb(s)

                # ── 7. House Placements & Analysis ───────────────────────────
                _heading(s, st, "7. House Placements & Significations")
                houses = astro.get("houses", {})
                house_analysis = astro.get("house_analysis", {})
                if houses:
                    house_rows = [["House", "Sign", "Deg", "Ruler", "Signification"]]
                    keys = sorted(houses, key=lambda n: int(n.split("_")[-1])
                                  if isinstance(n, str) and "_" in n else int(n))
                    for hk in keys:
                        h = houses[hk]
                        house_rows.append([
                            str(h.get("number", hk)), h.get("sign",""),
                            str(h.get("degree","")), h.get("ruler",""),
                            h.get("signification","")[:60],
                        ])
                    _table(s, house_rows, [PAGE_W*0.08, PAGE_W*0.13, PAGE_W*0.07,
                                           PAGE_W*0.12, PAGE_W*0.60], st)
                    _sub(s, st, "House-by-House Analysis")
                    # render extended house narratives when present
                    extended = astro.get("house_analysis", {}).get("extended_houses", {})
                    for hk in keys:
                        eh = extended.get(hk)
                        if eh:
                            _para(s, st, f"<b>House {eh.get('number','')} ({eh.get('sign','')}):</b> {eh.get('brief','')}")
                            # longer narrative
                            _para(s, st, eh.get('extended_narrative',''))
                            _para(s, st, f"Actionable Advice: {eh.get('actionable_advice','')}")
                        else:
                            interp = house_analysis.get(hk, "")
                            if isinstance(interp, dict):
                                summary = interp.get("summary", "")
                                details = interp.get("details", [])
                                if summary:
                                    _para(s, st, f"<b>House {houses[hk].get('number', hk)}:</b> {summary}")
                                for detail in details[:3]:
                                    _para(s, st, f"  • {detail}")
                            elif interp:
                                _para(s, st, f"<b>House {houses[hk].get('number', hk)}:</b> {interp}")
                else:
                    _para(s, st, "House placements could not be calculated with the available birth details.")
                _pb(s)

                # ── 8. Yoga & Dosha Analysis ──────────────────────────────────
                _heading(s, st, "8. Yoga & Dosha Analysis")
                if astro.get("yoga_summary"):
                    _sub(s, st, "Yoga Overview")
                    _para(s, st, astro["yoga_summary"])
                if astro.get("yogas"):
                    for cat, items in astro["yogas"].items():
                        if not items:
                            continue
                        cat_label = cat.replace("_", " ").title()
                        _sub(s, st, cat_label)
                        if isinstance(items, list):
                            for item in items:
                                name = item.get('name', cat)
                                desc = item.get('description','')
                                detailed_narrative = item.get('detailed_narrative', '')
                                effects = item.get("effects", [])
                                enhancement_tips = item.get("enhancement_tips", [])
                                remedy = item.get("remedy", [])
                                
                                _para(s, st, f"<b>✦ {name}</b>")
                                if detailed_narrative:
                                    _para(s, st, detailed_narrative)
                                if effects:
                                    _para(s, st, f"  <b>Effects:</b> {', '.join(effects)}")
                                if isinstance(enhancement_tips, list) and enhancement_tips:
                                    _para(s, st, f"  <b>Enhancement Tips:</b> {', '.join(enhancement_tips[:3])}")
                                if isinstance(remedy, list) and remedy:
                                    _para(s, st, f"  <b>Remedies:</b> {', '.join(remedy[:3])}")
                                _sp(s, 6)
                _sp(s, 12)
                if astro.get("dosha_summary"):
                    _sub(s, st, "Dosha Overview")
                    _para(s, st, astro["dosha_summary"])
                if astro.get("doshas"):
                    _sub(s, st, "Dosha Details")
                    for name, details in astro["doshas"].items():
                        if not isinstance(details, dict):
                            continue
                        label = name.replace("_", " ").title()
                        if details.get("present"):
                            sev = details.get("severity", "")
                            detailed_narrative = details.get("detailed_narrative", details.get('description', ''))
                            effects = details.get("effects", [])
                            remedies = details.get("remedies", [])
                            lifestyle_changes = details.get("lifestyle_changes", [])
                            
                            _para(s, st, f"<b>✦ {label}</b> [Severity: {sev}]")
                            if detailed_narrative:
                                _para(s, st, detailed_narrative)
                            if effects:
                                _para(s, st, f"  <b>Effects:</b> {', '.join(effects[:4])}")
                            if remedies:
                                _para(s, st, f"  <b>Remedies:</b> {', '.join(remedies[:3])}")
                            if lifestyle_changes:
                                _para(s, st, f"  <b>Lifestyle Changes:</b> {', '.join(lifestyle_changes[:3])}")
                            _sp(s, 6)
                        else:
                            _para(s, st, f"<b>✦ {label}</b>: No affliction detected — this is favorable.")
                dosha_remedies = astro.get("dosha_remedies", {})
                if dosha_remedies:
                    _sub(s, st, "General Remedies")
                    for dname, dremedy in list(dosha_remedies.items())[:5]:
                        _para(s, st, f"  • {dremedy}")
                _pb(s)

                # ── 9. Astrological Predictions ────────────────────────────────
                _heading(s, st, "9. Astrological Predictions")
                career_pred = astro.get("astro_career", {})
                if career_pred:
                    _sub(s, st, "Career & Life Path")
                    if career_pred.get("suitable_careers"):
                        _para(s, st, f"<b>Suitable Fields:</b> {', '.join(career_pred['suitable_careers'])}")
                    if career_pred.get("growth_potential"):
                        _para(s, st, f"<b>Growth Potential:</b> {career_pred['growth_potential']}")
                    if career_pred.get("advice"):
                        _para(s, st, f"<b>Advice:</b> {career_pred['advice']}")
                wealth_pred = astro.get("astro_wealth", {})
                if wealth_pred:
                    _sub(s, st, "Wealth & Finance")
                    if wealth_pred.get("wealth_potential"):
                        _para(s, st, f"<b>Wealth Potential:</b> {wealth_pred['wealth_potential']}")
                    if wealth_pred.get("investment_advice"):
                        _para(s, st, f"<b>Investment Advice:</b> {wealth_pred['investment_advice']}")
                    if wealth_pred.get("caution"):
                        _para(s, st, f"<b>Caution:</b> {wealth_pred['caution']}")
                rel_pred = astro.get("astro_relationships", {})
                if rel_pred:
                    _sub(s, st, "Relationships & Marriage")
                    if rel_pred.get("compatible_signs"):
                        _para(s, st, f"<b>Compatible Signs:</b> {', '.join(rel_pred['compatible_signs'])}")
                    if rel_pred.get("love_potential"):
                        _para(s, st, f"<b>Love Potential:</b> {rel_pred['love_potential']}")
                    if rel_pred.get("relationship_advice"):
                        _para(s, st, f"<b>Advice:</b> {rel_pred['relationship_advice']}")
                health_pred = astro.get("astro_health", {})
                if health_pred:
                    _sub(s, st, "Health & Vitality")
                    if health_pred.get("vulnerable_areas"):
                        _para(s, st, f"<b>Areas to Watch:</b> {', '.join(health_pred['vulnerable_areas'])}")
                    if health_pred.get("advice"):
                        _para(s, st, f"<b>Advice:</b> {health_pred['advice']}")
                    if health_pred.get("mental_health"):
                        _para(s, st, f"<b>Mental Health:</b> {health_pred['mental_health']}")
                spi_pred = astro.get("astro_spiritual", {})
                if spi_pred:
                    _sub(s, st, "Spiritual Growth")
                    if spi_pred.get("recommended_practices"):
                        _para(s, st, f"<b>Recommended Practices:</b> {spi_pred['recommended_practices']}")
                    if spi_pred.get("spiritual_potential"):
                        _para(s, st, f"<b>Spiritual Potential:</b> {spi_pred['spiritual_potential']}")
                    if spi_pred.get("advice"):
                        _para(s, st, f"<b>Guidance:</b> {spi_pred['advice']}")
                _pb(s)

                # ── 10. Five-Year Forecast ────────────────────────────────────
                _heading(s, st, "10. Five-Year Forecast")
                # astro_yearly_predictions is a list from generate_5yr_astro_forecast
                # astro_yearly_forecast may also carry yearly_forecasts dict (report builder path)
                yearly_pred_list = astro.get("astro_yearly_predictions", [])
                yf_data = astro.get("astro_yearly_forecast", {})
                yearly_forecasts = yf_data.get("yearly_forecasts", {}) if isinstance(yf_data, dict) else {}

                if yearly_pred_list:
                    # Primary path: list of dicts from generate_5yr_astro_forecast
                    for yd in yearly_pred_list:
                        yr = yd.get("year", "")
                        _sub(s, st, f"Year {yr}")
                        if yd.get("theme"):
                            _para(s, st, f"<b>Theme:</b> {yd['theme']}")
                        if yd.get("energy"):
                            _para(s, st, f"<b>Energy:</b> {yd['energy']}")
                        if yd.get("career"):
                            _para(s, st, f"<b>Career:</b> {yd['career']}")
                        if yd.get("relationships"):
                            _para(s, st, f"<b>Relationships:</b> {yd['relationships']}")
                        if yd.get("health"):
                            _para(s, st, f"<b>Health:</b> {yd['health']}")
                        if yd.get("spiritual"):
                            _para(s, st, f"<b>Spiritual:</b> {yd['spiritual']}")
                        fav = ", ".join(str(m) for m in yd.get("favorable_months", []))
                        cau = ", ".join(str(m) for m in yd.get("caution_months", []))
                        if fav:
                            _para(s, st, f"Favorable months: {fav}  |  Caution months: {cau}")
                        if yd.get("overall_rating"):
                            _para(s, st, f"<b>Overall:</b> {yd['overall_rating']}")
                        _sp(s, 10)
                elif yearly_forecasts:
                    # Fallback path: dict-of-dicts from astrology_report_builder
                    if yf_data.get("five_year_summary"):
                        _sub(s, st, "Five-Year Overview")
                        _para(s, st, yf_data["five_year_summary"])
                        _sp(s, 12)
                    for year_str in sorted(yearly_forecasts.keys()):
                        year_data = yearly_forecasts[year_str]
                        year = year_data.get("year", year_str)
                        overall_theme = year_data.get("overall_theme", "")
                        _sub(s, st, f"Year {year}")
                        if overall_theme:
                            _para(s, st, f"<b>Theme:</b> {overall_theme}")
                        career = year_data.get("career_forecast", {})
                        if career:
                            _para(s, st, f"<b>Career:</b> {career.get('outlook', '')} {career.get('advice', '')}")
                        wealth = year_data.get("wealth_forecast", {})
                        if wealth:
                            _para(s, st, f"<b>Wealth:</b> {wealth.get('outlook', '')} {wealth.get('caution', '')}")
                        rel = year_data.get("relationship_forecast", {})
                        if rel:
                            _para(s, st, f"<b>Relationships:</b> {rel.get('outlook', '')} {rel.get('advice', '')}")
                        health = year_data.get("health_forecast", {})
                        if health:
                            _para(s, st, f"<b>Health:</b> {health.get('outlook', '')} Focus: {', '.join(health.get('recommendations', [])[:2])}")
                        spiritual = year_data.get("spiritual_forecast", {})
                        if spiritual:
                            _para(s, st, f"<b>Spiritual:</b> {spiritual.get('spiritual_growth', '')} Practice: {spiritual.get('deity_focus', '')}")
                        if year_data.get("success_mantra"):
                            _para(s, st, f"<i>✦ {year_data['success_mantra']}</i>")
                        _sp(s, 10)
                else:
                    _para(s, st, "Five-year forecast not available.")
                _pb(s)
            else:
                # combined mode — show ascendant / moon sign / chart summary too
                _sub(s, st, "Ascendant & Moon Sign")
                _para(s, st, f"Ascendant: {astro.get('ascendant','')} at {astro.get('ascendant_degree','')}° (ruler: {astro.get('ascendant_ruler','')})")
                if astro.get("moon_emotional_nature"):
                    _field(s, st, "Emotional Nature (Moon in " + astro.get("moon_sign","") + ")",
                           astro["moon_emotional_nature"])
                _field(s, st, "Chart Summary", astro.get("chart_summary",""))
                _pb(s)
        except Exception as _e:
            log.error(f"PDF section '4. Astrology Profile' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

    if report_type in ("combined", "numerology"):
        try:
            lp_full = payload["core_analyses"]["life_path"].get("full", {})
        except Exception as _e:
            log.error(f"PDF: could not load life_path full data: {_e}")
            lp_full = {}

        try:
            _heading(s, st, "5a. Life Path — Overview & Insights")
            _field(s, st, "Vibration Archetype", lp_full.get("title", ""))
            _field(s, st, "Core Personality", lp_full.get("personality", ""))
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '5a' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "5b. Life Path — Personality & Career")
            _field(s, st, "Personality Profile", lp_full.get("personality", ""))
            _field(s, st, "Ideal Career Paths", lp_full.get("career", ""))
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '5b' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "5c. Life Path — Financial & Relationships")
            _field(s, st, "Financial & Wealth Karma", lp_full.get("financial", ""))
            _field(s, st, "Relationship Archetype", lp_full.get("relationships", ""))
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '5c' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "5d. Life Path — Marriage & Health")
            _field(s, st, "Marriage Compatibility", lp_full.get("marriage", ""))
            _field(s, st, "Health & Vitality", lp_full.get("health", ""))
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '5d' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "5e. Life Path — Spiritual Path & Strengths")
            _field(s, st, "Spiritual Mission", lp_full.get("spiritual", ""))
            _field(s, st, "Core Strengths", lp_full.get("strengths", ""))
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '5e' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "5f. Life Path — Shadow Patterns & Chakra")
            _field(s, st, "Shadow Patterns (Weaknesses)", lp_full.get("weaknesses", ""))
            _field(s, st, "Governing Energy Center (Chakra)", lp_full.get("chakra", ""))
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '5f' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "6. Lo Shu Grid")
            _loshu_grid(s, st, payload["loshu"]["grid"], fn)
            _sp(s, 10)
            _para(s, st, payload["loshu_detailed"]["overview"])
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '6. Lo Shu Grid' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "7. Missing & Repeated Numbers")
            _sub(s, st, "Missing Numbers Analysis")
            missing_an = payload["loshu_detailed"]["missing_analysis"]
            if missing_an:
                for item in missing_an:
                    _para(s, st, f"✦ <b>Number {item['number']}</b>: {item['analysis']}")
            else:
                _para(s, st, "No missing numbers in your Lo Shu grid — you have a balanced distribution.")
            _sp(s, 12)
            _sub(s, st, "Repeated Numbers Analysis")
            repeated_an = payload["loshu_detailed"]["repeated_analysis"]
            if repeated_an:
                for item in repeated_an:
                    _para(s, st, f"✦ <b>Number {item['number']} (Count: {item['count']})</b>: {item['analysis']}")
            else:
                _para(s, st, "No repeated numbers in your Lo Shu grid.")
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '7. Missing & Repeated' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "8. Lucky Colors, Numbers & Days")
            num_info = payload["numerology"]
            lucky_items = [
                ["Category", "Lucky Values"],
                ["Lucky Colors", ", ".join(c for c in num_info["lucky_colors"])],
                ["Lucky Days", ", ".join(d for d in num_info["lucky_days"])],
                ["Lucky Numbers", ", ".join(str(n) for n in num_info["lucky_numbers"])],
            ]
            _table(s, lucky_items, [PAGE_W * 0.35, PAGE_W * 0.65], st)
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '8. Lucky' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "9. Year-Wise Summary")
            summary_rows = [
                ["Year", "Personal Year", "Universal Year", "Theme", "Energy"]
            ]
            for row in payload["yearly_summary"]:
                summary_rows.append([
                    str(row["year"]),
                    str(row["personal_year"]),
                    str(row["universal_year"]),
                    row["theme"],
                    str(row["energy"])
                ])
            _table(s, summary_rows, [45, 70, 70, PAGE_W - 235, 50], st)
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '9. Year-Wise Summary' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "10. Year-Wise Detailed Forecasts")
            for pred in payload["yearly_predictions"]:
                try:
                    py    = pred["personal_year_number"]
                    uy    = pred["universal_year_number"]
                    yr    = pred["year"]
                    score = pred.get("energy_score", 0)
                    filled = int(score / 10)
                    bar = "|" * filled + "-" * (10 - filled)

                    _sub(s, st, f"Year {yr} — Personal Year {py} | Universal Year {uy}")
                    _para(s, st, f"<b>Core Theme:</b> {pred['theme']} | Energy: {score}% [{bar}]")
                    _field(s, st, "Year Overview",            pred.get("year_overview", ""))
                    _field(s, st, "Key Advice",               pred.get("key_advice", ""))
                    _field(s, st, "Career",                   pred.get("career", ""))
                    _field(s, st, "Finance",                  pred.get("financial", ""))
                    _field(s, st, "Relationships",            pred.get("relationships", ""))
                    _field(s, st, "Health",                   pred.get("health", ""))
                    _field(s, st, "Spiritual",                pred.get("spiritual", ""))
                    _field(s, st, "Opportunities",            pred.get("opportunities", ""))
                    _field(s, st, "Challenges",               pred.get("challenges", ""))
                    _field(s, st, "Remedies",                 pred.get("remedies", ""))
                    _field(s, st, "Universal Year Influence", pred.get("universal_influence", ""))
                    _field(s, st, "Life Path Compatibility",  pred.get("life_path_compatibility", ""))
                    lucky   = ", ".join(pred.get("lucky_months", []))
                    caution = ", ".join(pred.get("caution_months", []))
                    if lucky:
                        _para(s, st, f"<b>Best Months:</b> {lucky}")
                    if caution:
                        _para(s, st, f"<b>Caution Months:</b> {caution}")
                    for q in pred.get("quarterly_forecasts", []):
                        _para(s, st, f"<b>{q['quarter']} (Personal Quarter {q['personal_quarter_number']}):</b> {q.get('forecast', '')}")
                    _pb(s)
                except Exception as _pe:
                    log.error(f"PDF yearly prediction year={pred.get('year','?')} failed: {_pe}")
                    _pb(s)
        except Exception as _e:
            log.error(f"PDF section '10. Year-Wise Forecasts' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        try:
            _heading(s, st, "11. Sacred Remedies")
            _para(s, st, "Perform the following remedies to align your energies and dissolve cosmic blocks:")
            for idx, remedy in enumerate(payload["remedies"]):
                _para(s, st, f"<b>{idx+1}.</b> {remedy}")
            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '11. Sacred Remedies' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

    # ── Kundali Birth Chart & Year-Wise Forecast (astrology / combined) ──
    if report_type in ("astrology", "combined"):
        astro = payload.get("astro_report", {})
        is_combined = report_type == "combined"
        kundali_label = "12. Kundali Birth Chart" if is_combined else "10. Kundali Birth Chart"
        yearly_label = "13. Year-Wise Astrology Forecast" if is_combined else "11. Year-Wise Astrology Forecast"

        # ── Kundali Birth Chart ───────────────────────────────────────
        try:
            _heading(s, st, kundali_label)
            planets = astro.get("planet_positions", {})
            houses  = astro.get("houses", {})

            # Map planets to houses
            house_planets = {i: [] for i in range(1, 13)}
            for pname in ["Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn","Rahu","Ketu"]:
                p = planets.get(pname)
                if p:
                    h = p.get("house", 0)
                    if 1 <= h <= 12:
                        house_planets[h].append(pname[:3])

            _kc_style = ParagraphStyle("KC", parent=st["table_cell"],
                                       alignment=TA_CENTER, fontSize=8, leading=11)
            _kc_bold  = ParagraphStyle("KCB", parent=st["table_cell"],
                                       alignment=TA_CENTER, fontSize=9, leading=13,
                                       textColor=DEEP_PURPLE)

            def _kundali_cell(h_num):
                sign  = houses.get(f"House_{h_num}", {}).get("sign", "") if houses else ""
                plist = " ".join(house_planets[h_num]) if house_planets[h_num] else ""
                content = f"<b>{h_num}</b><br/>{sign}"
                if plist:
                    content += f"<br/><font size='7' color='#4B0082'>{plist}</font>"
                return Paragraph(content, _kc_style)

            # Centre cell: Lagna sign + ascendant info
            asc_sign = astro.get("ascendant", "")
            asc_deg  = astro.get("ascendant_degree", "")
            lagna_h1 = houses.get("House_1", {}).get("sign", "") if houses else asc_sign
            lagna_content = (
                f"<b><font color='#4B0082'>॥ कुंडली ॥</font></b><br/>"
                f"<b>Lagna</b><br/>{lagna_h1}"
            )
            if asc_deg:
                lagna_content += f"<br/><font size='7'>{asc_deg}°</font>"
            CENTRE = Paragraph(lagna_content, ParagraphStyle(
                "KCTR", parent=st["table_cell"], alignment=TA_CENTER,
                fontSize=9, leading=13, textColor=DEEP_PURPLE))

            # ── Proper North-Indian 4×4 Kundali grid ──────────────────
            # Layout (house numbers at each cell):
            #   [12][1 ][2 ][3 ]
            #   [11][  CTR  ][4 ]
            #   [10][  CTR  ][5 ]
            #   [9 ][8 ][7 ][6 ]
            # Cells (1,1),(1,2),(2,1),(2,2) are merged into one centre block.
            EMPTY = Paragraph("", ParagraphStyle("KE", fontSize=8))
            cw = [PAGE_W / 4] * 4
            rh = [PAGE_W / 4] * 4  # square cells

            grid_rows = [
                [_kundali_cell(12), _kundali_cell(1),  _kundali_cell(2),  _kundali_cell(3)],
                [_kundali_cell(11), CENTRE,             EMPTY,             _kundali_cell(4)],
                [_kundali_cell(10), EMPTY,              EMPTY,             _kundali_cell(5)],
                [_kundali_cell(9),  _kundali_cell(8),  _kundali_cell(7),  _kundali_cell(6)],
            ]

            kt = Table(grid_rows, colWidths=cw, rowHeights=rh)
            kt.setStyle(TableStyle([
                # Outer border
                ("BOX",           (0,0),  (-1,-1), 2,   GOLD),
                # Inner grid
                ("INNERGRID",     (0,0),  (-1,-1), 0.8, GOLD),
                # Merge centre 2×2 cells
                ("SPAN",          (1,1),  (2,2)),
                # Backgrounds
                ("BACKGROUND",    (0,0),  (-1,-1), CREAM),
                ("BACKGROUND",    (1,1),  (2,2),   LAVENDER),
                # Diagonal lines for centre cell (drawn via LINEABOVE/LINEBELOW pairs)
                # Top-left to bottom-right diagonal of centre block
                ("LINEBELOW",     (0,0),  (0,0),   0,   CREAM),  # placeholder keep
                # Alignment
                ("ALIGN",         (0,0),  (-1,-1), "CENTER"),
                ("VALIGN",        (0,0),  (-1,-1), "MIDDLE"),
                ("TOPPADDING",    (0,0),  (-1,-1), 4),
                ("BOTTOMPADDING", (0,0),  (-1,-1), 4),
                ("LEFTPADDING",   (0,0),  (-1,-1), 3),
                ("RIGHTPADDING",  (0,0),  (-1,-1), 3),
                # Bold border around the centre
                ("BOX",           (1,1),  (2,2),   1.5, DEEP_PURPLE),
            ]))
            s.append(kt)
            _sp(s, 10)

            # Legend
            legend_rows = [
                ["★ Strong", "^ Exalted", "□ Debilitated"],
                ["↑ Beneficial", "↓ Malefic", "• Conjunction"],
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

            # ── Detailed Chart Summary ────────────────────────────────
            house_analysis = astro.get("house_analysis", {})

            # Overall chart overview
            _sub(s, st, "Chart Overview")
            chart_sum = astro.get("chart_summary", "")
            if chart_sum:
                _para(s, st, chart_sum)
            _sp(s, 6)

            # Key trinity: Ascendant, Moon, Sun
            asc   = astro.get("ascendant", "")
            asc_d = astro.get("ascendant_degree", "")
            asc_r = astro.get("ascendant_ruler", "")
            moon  = astro.get("moon_sign", "")
            sun   = astro.get("sun_sign", "")
            dom_p = astro.get("dominant_planet", "")
            if asc or moon or sun:
                _sub(s, st, "The Trinity: Sun · Moon · Ascendant")
                if sun:
                    _para(s, st, f"<b>Sun (Soul Identity):</b> Your Sun in <b>{sun}</b> defines your core identity, purpose, and the life direction your soul is meant to walk.")
                if moon:
                    _para(s, st, f"<b>Moon (Emotional Self):</b> Moon in <b>{moon}</b> governs your emotional instincts, subconscious patterns, and what truly nourishes you.")
                if asc:
                    _para(s, st, f"<b>Ascendant / Lagna (Outer Mask):</b> {asc} rising at {asc_d}°, ruled by <b>{asc_r}</b>, shapes how the world perceives you and how you instinctively approach every new situation.")
                if dom_p:
                    _para(s, st, f"<b>Dominant Planet:</b> <b>{dom_p}</b> carries the most weight in your chart, colouring your personality, motivations, and recurring life themes.")
                _sp(s, 6)

            # Per-house summaries
            if house_analysis:
                _sub(s, st, "House-by-House Summary")
                HOUSE_NAMES = {
                    1: "Self & Personality", 2: "Wealth & Speech",
                    3: "Siblings & Courage", 4: "Home & Comforts",
                    5: "Creativity & Children", 6: "Health & Enemies",
                    7: "Marriage & Partnerships", 8: "Transformation & Longevity",
                    9: "Fortune & Dharma", 10: "Career & Status",
                    11: "Gains & Social Circle", 12: "Losses & Liberation",
                }
                for h in range(1, 13):
                    ha = house_analysis.get(f"House_{h}", {})
                    if not ha:
                        continue
                    h_sign = houses.get(f"House_{h}", {}).get("sign", "") if houses else ""
                    h_planets = ", ".join(house_planets[h]) if house_planets[h] else "—"
                    label = f"House {h} — {HOUSE_NAMES.get(h, '')}"
                    sign_txt = f" ({h_sign})" if h_sign else ""
                    planet_txt = f" | Planets: {h_planets}" if house_planets[h] else ""
                    _para(s, st, f"<b>{label}{sign_txt}{planet_txt}</b>")
                    summary = ha.get("summary", "")
                    if summary:
                        _para(s, st, summary)
                    _sp(s, 4)

            # Yoga & Dosha highlights
            yoga_sum  = astro.get("yoga_summary", "")
            dosha_sum = astro.get("dosha_summary", "")
            if yoga_sum or dosha_sum:
                _sub(s, st, "Yogas & Doshas")
                if yoga_sum:
                    _para(s, st, f"<b>Yogas:</b> {yoga_sum}")
                if dosha_sum:
                    _para(s, st, f"<b>Doshas:</b> {dosha_sum}")

            _pb(s)
        except Exception as _e:
            log.error(f"PDF section '{kundali_label}' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

        # ── Year-Wise Astrology Forecast ─────────────────────────────
        try:
            _heading(s, st, yearly_label)
            yearly = astro.get("astro_yearly_predictions", [])
            if not yearly:
                _para(s, st, "Year-wise forecast not available.")
            else:
                # Summary table
                sum_rows = [["Year", "Theme", "Energy", "Overall"]]
                for yr_data in yearly:
                    sum_rows.append([
                        str(yr_data.get("year", "")),
                        yr_data.get("theme", "")[:50],
                        str(yr_data.get("energy", "")),
                        str(yr_data.get("overall_rating", "")),
                    ])
                _table(s, sum_rows, [45, PAGE_W*0.55, PAGE_W*0.18, PAGE_W*0.17], st)
                _pb(s)
                # Detailed yearly breakdown
                for yr_data in yearly:
                    yr = yr_data.get("year", "")
                    _sub(s, st, f"Year {yr} — {yr_data.get('theme','')}")
                    _para(s, st, f"<b>Energy Level:</b> {yr_data.get('energy','')}  |  <b>Overall:</b> {yr_data.get('overall_rating','')}")
                    if yr_data.get("career"):
                        _para(s, st, f"<b>Career:</b> {yr_data['career']}")
                    if yr_data.get("relationships"):
                        _para(s, st, f"<b>Relationships:</b> {yr_data['relationships']}")
                    if yr_data.get("health"):
                        _para(s, st, f"<b>Health:</b> {yr_data['health']}")
                    if yr_data.get("spiritual"):
                        _para(s, st, f"<b>Spiritual:</b> {yr_data['spiritual']}")
                    fav = ", ".join(str(m) for m in yr_data.get("favorable_months", []))
                    cau = ", ".join(str(m) for m in yr_data.get("caution_months", []))
                    if fav:
                        _para(s, st, f"<b>Favorable Months:</b> {fav}  |  <b>Caution Months:</b> {cau}")
                    _sp(s, 8)
                _pb(s)
        except Exception as _e:
            log.error(f"PDF section '11. Astro Yearly' failed: {_e}")
            _para(s, st, "[Section unavailable]")
            _pb(s)

    try:
        msg_label = "12. Final Spiritual Message" if report_type != "astrology" else "12. Final Spiritual Message"
        _heading(s, st, msg_label)
        _para(s, st, payload["spiritual_message"])
    except Exception as _e:
        log.error(f"PDF section 'Final Spiritual Message' failed: {_e}")

    doc.build(s, onFirstPage=_hf, onLaterPages=_hf)


def generate_pdf_report(report_data, output_path, report_type: str = "combined", language: str = "en"):
    """Compatibility wrapper used by report export flows.

    Dispatches to language-specific PDF generators when available.
    """
    out = str(output_path)
    try:
        # If report_data is produced by the new builder (has cover_page), adapt
        if isinstance(report_data, dict) and "cover_page" in report_data:
            payload = {}
            # user
            b = report_data.get("birth_details") or {}
            cp = report_data.get("cover_page") or {}
            payload["user"] = {
                "full_name": b.get("name") or cp.get("name"),
                "date_of_birth": b.get("birth_date") or cp.get("birth_date"),
                "birth_time": b.get("birth_time") or cp.get("birth_time"),
                "birth_place": b.get("birth_place") or cp.get("birth_place"),
            }
            # astro_report mapping
            ar = {}
            za = report_data.get("zodiac_analysis", {})
            ar["sun_sign"] = za.get("zodiac_sign")
            ar["sun_traits"] = za.get("traits")
            ar["extended_interpretation"] = za.get("extended_interpretation")
            ar["recommended_gems"] = za.get("recommended_gems")
            # ascendant / moon
            asc = report_data.get("ascendant_analysis", {})
            moon = report_data.get("moon_sign_analysis", {})
            ar["ascendant"] = asc.get("ascendant")
            ar["ascendant_degree"] = asc.get("degree")
            ar["ascendant_ruler"] = asc.get("ruler")
            ar["moon_sign"] = moon.get("moon_sign")
            ar["moon_element"] = moon.get("element")
            # planets/houses
            pp = report_data.get("planet_positions", {})
            ar["planet_positions"] = pp.get("planets") or {}
            ar["planet_analysis"] = pp.get("analysis") or {}
            ha = report_data.get("house_analysis", {})
            ar["houses"] = ha.get("houses") or {}
            ar["house_analysis"] = ha.get("analysis") or {}
            ar["house_significations"] = ha.get("significations") or {}
            # yogas/doshas/predictions
            ar["yogas"] = report_data.get("yogas", {})
            ar["yoga_summary"] = report_data.get("yogas", {}).get("summary", "")
            ar["doshas"] = report_data.get("doshas", {})
            ar["dosha_summary"] = report_data.get("doshas", {}).get("summary", "")
            ar["astro_career"] = report_data.get("career_guidance", {})
            ar["astro_wealth"] = report_data.get("wealth_guidance", {})
            ar["astro_relationships"] = report_data.get("relationship_analysis", {})
            ar["astro_health"] = report_data.get("health_analysis", {})
            ar["astro_spiritual"] = report_data.get("spiritual_growth", {})
            ar["astro_yearly_forecast"] = report_data.get("five_year_forecast", {})
            ar["chart_summary"] = report_data.get("final_guidance", {}).get("summary", "") if isinstance(report_data.get("final_guidance"), dict) else report_data.get("final_guidance", "")
            payload["astro_report"] = ar
            payload["spiritual_message"] = (report_data.get("final_guidance") or {}).get("message", "") if isinstance(report_data.get("final_guidance"), dict) else report_data.get("final_guidance", "")
            report_data = payload

        if language and language.startswith("mr"):
            from backend.app.services.pdf import generator_marathi as gm
            gm.generate_premium_pdf(out, report_data, report_type, lang="mr")
            return
        if language and language.startswith("hi"):
            from backend.app.services.pdf import generator_hindi as gh
            gh.generate_premium_pdf(out, report_data, report_type, lang="hi")
            return
        # Default to English premium generator in this module
        generate_premium_pdf(out, report_data, report_type, lang=language or "en")
    except Exception as e:
        raise
