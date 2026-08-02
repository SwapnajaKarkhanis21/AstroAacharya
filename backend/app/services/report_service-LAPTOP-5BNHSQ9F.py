"""
Report orchestration — numerology, predictions, interpretations, PDF.
"""

import json
from datetime import datetime
from pathlib import Path

from sqlalchemy.orm import Session

from backend.app.models.payment import Payment
from backend.app.models.report import Report
from backend.app.models.user import User
from backend.app.services.astrology import (
    get_zodiac_sign,
    calculate_ascendant,
    calculate_moon_sign,
    calculate_planet_positions,
    calculate_houses,
    detect_yogas,
    detect_doshas,
)
from backend.app.services.astrology.zodiac import get_zodiac_element, get_zodiac_ruler, get_zodiac_strengths, get_zodiac_weaknesses, get_zodiac_traits, get_zodiac_compatibility
from backend.app.services.astrology.predictions import generate_predictions
from backend.app.services.numerology.calculator import generate_full_numerology
from backend.app.services.numerology.detailed_analysis import (
    get_all_core_number_analyses,
    get_astro_style_report,
    get_loshu_detailed,
)
from backend.app.services.numerology.interpretations import (
    get_final_spiritual_message,
    get_full_interpretation,
    get_remedies,
)
from backend.app.services.numerology.loshu import analyze_loshu
from backend.app.services.pdf.generator_factory import generate_premium_pdf
from backend.app.services.predictions.yearly import (
    generate_yearly_predictions,
    generate_yearly_summary_table,
)
from backend.app.services.content.enrich_report import enrich_report_payload
from backend.app.utils import generate_report_code, safe_filename, serialize_report_data

# Absolute path to project root — works regardless of CWD
_ROOT = Path(__file__).resolve().parents[3]
REPORTS_DIR = _ROOT / "backend" / "reports"
UPLOADS_DIR = _ROOT / "uploads"


def _parse_lat_long(birth_place: str) -> tuple[float, float]:
    if not birth_place:
        return 0.0, 0.0

    import re

    match = re.search(r"([-+]?\d{1,3}(?:\.\d+)?)[, ]+([-+]?\d{1,3}(?:\.\d+)?)", birth_place)
    if not match:
        return 0.0, 0.0

    try:
        return float(match.group(1)), float(match.group(2))
    except ValueError:
        return 0.0, 0.0


def _extend_astro_report(report: dict, birth_date, birth_time: str, birth_place: str, lang: str = "en") -> dict:
    lat, lon = _parse_lat_long(birth_place)

    if isinstance(birth_date, str):
        birth_date_obj = datetime.strptime(birth_date[:10], "%Y-%m-%d").date()
    else:
        birth_date_obj = birth_date

    birth_date_str = str(birth_date_obj)

    # ── Choose language-specific astrology modules ──────────────────────────
    if lang == "mr":
        from backend.app.services.astrology.ascendant_mr   import calculate_ascendant_mr
        from backend.app.services.astrology.moon_sign_mr   import calculate_moon_sign_mr
        from backend.app.services.astrology.planets_mr     import calculate_planet_positions_mr
        from backend.app.services.astrology.houses_mr      import calculate_houses_mr
        from backend.app.services.astrology.yogas_mr       import detect_yogas_mr
        from backend.app.services.astrology.doshas_mr      import detect_doshas_mr
        from backend.app.services.astrology.zodiac_mr      import (
            get_zodiac_element_mr, get_zodiac_ruler_mr,
            get_zodiac_traits_mr, get_zodiac_strengths_mr,
            get_zodiac_weaknesses_mr, get_zodiac_compatibility_mr,
            SIGN_NAMES_MR,
        )
        from backend.app.services.astrology.predictions_mr import generate_predictions_mr

        ascendant    = calculate_ascendant_mr(birth_date_str, birth_time, lat, lon)
        moon_report  = calculate_moon_sign_mr(birth_date_str, birth_time)
        planets      = calculate_planet_positions_mr(birth_date_str, birth_time, lat, lon)
        houses       = calculate_houses_mr(birth_date_str, birth_time, lat, lon)
        # yogas/doshas need English planet sign keys for logic — pass raw English planets
        from backend.app.services.astrology import (
            calculate_planet_positions as _calc_planets_en,
            detect_yogas as _detect_yogas_en,
        )
        planets_en   = _calc_planets_en(birth_date_str, birth_time, lat, lon)
        asc_en       = ascendant.get("ascendant_en", "Aries")
        yogas        = detect_yogas_mr(planets_en.get("planets", {}), asc_en)
        doshas       = detect_doshas_mr(planets_en.get("planets", {}), birth_date_str)

        zodiac_sign_en  = report.get("sun_sign_en") or get_zodiac_sign(birth_date_obj.day, birth_date_obj.month, birth_date_obj.year, birth_time)
        zodiac_sign_mr  = SIGN_NAMES_MR.get(zodiac_sign_en, zodiac_sign_en)
        local_sun_sign  = report.get("sun_sign", zodiac_sign_mr)
        z_element       = get_zodiac_element_mr(zodiac_sign_en)
        z_ruler         = get_zodiac_ruler_mr(zodiac_sign_en)
        z_traits        = get_zodiac_traits_mr(zodiac_sign_en)
        z_strengths     = get_zodiac_strengths_mr(zodiac_sign_en)
        z_weaknesses    = get_zodiac_weaknesses_mr(zodiac_sign_en)
        z_compat        = get_zodiac_compatibility_mr(zodiac_sign_en)

        predictions_data = generate_predictions_mr(
            zodiac_sign_en,
            asc_en,
            moon_report.get("moon_sign_en", "Aries"),
            planets_en.get("planets", {}),
            birth_date_str,
        )

        from backend.app.services.astrology.predictions_mr import generate_5yr_astro_forecast_mr
        from datetime import datetime as _dt
        _start_yr = _dt.now().year
        astro_5yr = generate_5yr_astro_forecast_mr(
            zodiac_sign_en, planets_en.get("planets", {}), _start_yr, years_ahead=4
        )

        chart_summary = (
            f"तुमचा तक्ता {local_sun_sign} सूर्यासह, "
            f"{moon_report.get('moon_sign', 'अज्ञात')} चंद्रासह "
            f"आणि {ascendant.get('ascendant', 'अज्ञात')} लग्नासह "
            f"{ascendant.get('degree', '')}° वर एकत्र येतो. "
            f"स्वामी ग्रह: {z_ruler} (सूर्य), {moon_report.get('ruler','चंद्र')} (चंद्र), "
            f"{ascendant.get('ruler','अज्ञात')} (लग्न)."
        )

        report.update({
            "zodiac_sign":           zodiac_sign_mr,
            "zodiac_element":        z_element,
            "zodiac_ruler":          z_ruler,
            "zodiac_traits":         z_traits,
            "zodiac_strengths":      z_strengths,
            "zodiac_weaknesses":     z_weaknesses,
            "zodiac_compatibility":  z_compat,
            "ascendant":             ascendant.get("ascendant", "अज्ञात"),
            "ascendant_degree":      ascendant.get("degree", ""),
            "ascendant_ruler":       ascendant.get("ruler", "अज्ञात"),
            "ascendant_traits":      ascendant.get("traits", []),
            "moon_sign":             moon_report.get("moon_sign", "अज्ञात"),
            "moon_element":          moon_report.get("element", "अज्ञात"),
            "moon_ruler":            moon_report.get("ruler", "चंद्र"),
            "moon_traits":           moon_report.get("traits", []),
            "moon_emotional_nature": moon_report.get("emotional_nature", ""),
            "planet_positions":      planets.get("planets", {}),
            "planet_analysis":       planets.get("planet_analysis", {}),
            "dominant_planet":       planets.get("dominant_planet", "अज्ञात"),
            "houses":                houses.get("houses", {}),
            "house_analysis":        houses.get("house_analysis", {}),
            "yogas":                 yogas.get("yogas", {}),
            "yoga_summary":          yogas.get("yoga_summary", ""),
            "doshas":                doshas.get("doshas", {}),
            "dosha_summary":         doshas.get("dosha_summary", ""),
            "dosha_remedies":        doshas.get("remedies", {}),
            "astro_career":          predictions_data.get("predictions", {}).get("career", {}),
            "astro_wealth":          predictions_data.get("predictions", {}).get("wealth", {}),
            "astro_relationships":   predictions_data.get("predictions", {}).get("relationships", {}),
            "astro_health":          predictions_data.get("predictions", {}).get("health", {}),
            "astro_spiritual":       predictions_data.get("predictions", {}).get("spiritual", {}),
            "astro_yearly_forecast": predictions_data.get("predictions", {}).get("yearly_forecast", {}),
            "astro_yearly_predictions": astro_5yr,
            "chart_summary":         chart_summary,
        })
        return report

    # ── Hindi path ──────────────────────────────────────────────────────────
    if lang == "hi":
        from backend.app.services.astrology.ascendant_hi   import calculate_ascendant_hi
        from backend.app.services.astrology.moon_sign_hi   import calculate_moon_sign_hi
        from backend.app.services.astrology.planets_hi     import calculate_planet_positions_hi
        from backend.app.services.astrology.houses_hi      import calculate_houses_hi
        from backend.app.services.astrology.yogas_hi       import detect_yogas_hi
        from backend.app.services.astrology.doshas_hi      import detect_doshas_hi
        from backend.app.services.astrology.zodiac_hi      import (
            get_zodiac_element_hi, get_zodiac_ruler_hi,
            get_zodiac_traits_hi, get_zodiac_strengths_hi,
            get_zodiac_weaknesses_hi, get_zodiac_compatibility_hi,
            SIGN_NAMES_HI,
        )
        from backend.app.services.astrology.predictions_hi import generate_predictions_hi

        ascendant    = calculate_ascendant_hi(birth_date_str, birth_time, lat, lon)
        moon_report  = calculate_moon_sign_hi(birth_date_str, birth_time)
        planets      = calculate_planet_positions_hi(birth_date_str, birth_time, lat, lon)
        houses       = calculate_houses_hi(birth_date_str, birth_time, lat, lon)
        from backend.app.services.astrology import (
            calculate_planet_positions as _calc_planets_en,
        )
        planets_en   = _calc_planets_en(birth_date_str, birth_time, lat, lon)
        asc_en       = ascendant.get("ascendant_en", "Aries")
        yogas        = detect_yogas_hi(planets_en.get("planets", {}), asc_en)
        doshas       = detect_doshas_hi(planets_en.get("planets", {}), birth_date_str)

        zodiac_sign_en  = report.get("sun_sign_en") or get_zodiac_sign(birth_date_obj.day, birth_date_obj.month, birth_date_obj.year, birth_time)
        zodiac_sign_hi  = SIGN_NAMES_HI.get(zodiac_sign_en, zodiac_sign_en)
        local_sun_sign  = report.get("sun_sign", zodiac_sign_hi)
        z_element       = get_zodiac_element_hi(zodiac_sign_en)
        z_ruler         = get_zodiac_ruler_hi(zodiac_sign_en)
        z_traits        = get_zodiac_traits_hi(zodiac_sign_en)
        z_strengths     = get_zodiac_strengths_hi(zodiac_sign_en)
        z_weaknesses    = get_zodiac_weaknesses_hi(zodiac_sign_en)
        z_compat        = get_zodiac_compatibility_hi(zodiac_sign_en)

        predictions_data = generate_predictions_hi(
            zodiac_sign_en,
            asc_en,
            moon_report.get("moon_sign_en", "Aries"),
            planets_en.get("planets", {}),
            birth_date_str,
        )

        from backend.app.services.astrology.predictions_hi import generate_5yr_astro_forecast_hi
        from datetime import datetime as _dt
        _start_yr = _dt.now().year
        astro_5yr = generate_5yr_astro_forecast_hi(
            zodiac_sign_en, planets_en.get("planets", {}), _start_yr, years_ahead=4
        )

        chart_summary = (
            f"आपकी कुंडली {local_sun_sign} सूर्य के साथ, "
            f"{moon_report.get('moon_sign', 'अज्ञात')} चंद्र के साथ "
            f"और {ascendant.get('ascendant', 'अज्ञात')} लग्न के साथ "
            f"{ascendant.get('degree', '')}° पर मिलती है। "
            f"स्वामी ग्रह: {z_ruler} (सूर्य), {moon_report.get('ruler','चंद्र')} (चंद्र), "
            f"{ascendant.get('ruler','अज्ञात')} (लग्न)।"
        )

        report.update({
            "zodiac_sign":              zodiac_sign_hi,
            "zodiac_element":           z_element,
            "zodiac_ruler":             z_ruler,
            "zodiac_traits":            z_traits,
            "zodiac_strengths":         z_strengths,
            "zodiac_weaknesses":        z_weaknesses,
            "zodiac_compatibility":     z_compat,
            "ascendant":                ascendant.get("ascendant", "अज्ञात"),
            "ascendant_degree":         ascendant.get("degree", ""),
            "ascendant_ruler":          ascendant.get("ruler", "अज्ञात"),
            "ascendant_traits":         ascendant.get("traits", []),
            "moon_sign":                moon_report.get("moon_sign", "अज्ञात"),
            "moon_element":             moon_report.get("element", "अज्ञात"),
            "moon_ruler":               moon_report.get("ruler", "चंद्र"),
            "moon_traits":              moon_report.get("traits", []),
            "moon_emotional_nature":    moon_report.get("emotional_nature", ""),
            "planet_positions":         planets.get("planets", {}),
            "planet_analysis":          planets.get("planet_analysis", {}),
            "dominant_planet":          planets.get("dominant_planet", "अज्ञात"),
            "houses":                   houses.get("houses", {}),
            "house_analysis":           houses.get("house_analysis", {}),
            "yogas":                    yogas.get("yogas", {}),
            "yoga_summary":             yogas.get("yoga_summary", ""),
            "doshas":                   doshas.get("doshas", {}),
            "dosha_summary":            doshas.get("dosha_summary", ""),
            "dosha_remedies":           doshas.get("remedies", {}),
            "astro_career":             predictions_data.get("predictions", {}).get("career", {}),
            "astro_wealth":             predictions_data.get("predictions", {}).get("wealth", {}),
            "astro_relationships":      predictions_data.get("predictions", {}).get("relationships", {}),
            "astro_health":             predictions_data.get("predictions", {}).get("health", {}),
            "astro_spiritual":          predictions_data.get("predictions", {}).get("spiritual", {}),
            "astro_yearly_forecast":    predictions_data.get("predictions", {}).get("yearly_forecast", {}),
            "astro_yearly_predictions": astro_5yr,
            "chart_summary":            chart_summary,
        })
        return report

    # ── English path ─────────────────────────────────────────────────────────
    ascendant   = calculate_ascendant(birth_date_str, birth_time, lat, lon)
    moon_report = calculate_moon_sign(birth_date_str, birth_time)
    planets     = calculate_planet_positions(birth_date_str, birth_time, lat, lon)
    houses      = calculate_houses(birth_date_str, birth_time, lat, lon)
    yogas       = detect_yogas(planets.get("planets", {}), ascendant.get("ascendant", "Aries"))
    doshas      = detect_doshas(planets.get("planets", {}), birth_date_str)
    zodiac_sign = get_zodiac_sign(birth_date_obj.day, birth_date_obj.month, birth_date_obj.year, birth_time)

    z_element = get_zodiac_element(zodiac_sign)
    z_ruler   = get_zodiac_ruler(zodiac_sign)

    predictions_data = generate_predictions(
        zodiac_sign,
        ascendant.get("ascendant", "Aries"),
        moon_report.get("moon_sign", "Aries"),
        planets.get("planets", {}),
        birth_date_str,
    )

    from backend.app.services.astrology.predictions import generate_5yr_astro_forecast
    from datetime import datetime as _dt
    _start_yr = _dt.now().year
    astro_5yr = generate_5yr_astro_forecast(
        zodiac_sign, planets.get("planets", {}), _start_yr, years_ahead=4
    )

    report.update({
        "zodiac_sign":           zodiac_sign,
        "zodiac_element":        z_element,
        "zodiac_ruler":          z_ruler,
        "zodiac_traits":         get_zodiac_traits(zodiac_sign),
        "zodiac_strengths":      get_zodiac_strengths(zodiac_sign),
        "zodiac_weaknesses":     get_zodiac_weaknesses(zodiac_sign),
        "zodiac_compatibility":  get_zodiac_compatibility(zodiac_sign),
        "ascendant":             ascendant.get("ascendant", "Unknown"),
        "ascendant_degree":      ascendant.get("degree", "Unknown"),
        "ascendant_ruler":       ascendant.get("ruler", "Unknown"),
        "ascendant_traits":      ascendant.get("traits", []),
        "moon_sign":             moon_report.get("moon_sign", "Unknown"),
        "moon_element":          moon_report.get("element", "Unknown"),
        "moon_ruler":            moon_report.get("ruler", "Moon"),
        "moon_traits":           moon_report.get("traits", []),
        "moon_emotional_nature": moon_report.get("emotional_nature", ""),
        "planet_positions":      planets.get("planets", {}),
        "planet_analysis":       planets.get("planet_analysis", {}),
        "dominant_planet":       planets.get("dominant_planet", "Unknown"),
        "houses":                houses.get("houses", {}),
        "house_analysis":        houses.get("house_analysis", {}),
        "yogas":                 yogas.get("yogas", {}),
        "yoga_summary":          yogas.get("yoga_summary", ""),
        "doshas":                doshas.get("doshas", {}),
        "dosha_summary":         doshas.get("dosha_summary", ""),
        "dosha_remedies":        doshas.get("remedies", {}),
        "astro_career":          predictions_data.get("predictions", {}).get("career", {}),
        "astro_wealth":          predictions_data.get("predictions", {}).get("wealth", {}),
        "astro_relationships":   predictions_data.get("predictions", {}).get("relationships", {}),
        "astro_health":          predictions_data.get("predictions", {}).get("health", {}),
        "astro_spiritual":       predictions_data.get("predictions", {}).get("spiritual", {}),
        "astro_yearly_forecast": predictions_data.get("predictions", {}).get("yearly_forecast", {}),
        "astro_yearly_predictions": astro_5yr,
        "chart_summary": (
            f"Your chart blends Sun in {report.get('sun_sign', zodiac_sign)} "
            f"with Moon in {moon_report.get('moon_sign', 'Unknown')} "
            f"and Ascendant in {ascendant.get('ascendant', 'Unknown')} at "
            f"{ascendant.get('degree', 'Unknown')}°. "
            f"Ruling planets: {z_ruler} (Sun), {moon_report.get('ruler','Moon')} (Moon), "
            f"{ascendant.get('ruler','Unknown')} (Ascendant)."
        ),
    })
    return report


def build_report_payload(full_name: str, date_of_birth, birth_time: str, birth_place: str, lang: str = "en") -> dict:
    """Assemble complete deterministic report data."""
    if lang == "mr":
        from backend.app.services.numerology.detailed_analysis_mr import (
            get_all_core_number_analyses as get_core_analyses,
            get_astro_style_report as get_astro_report,
            get_loshu_detailed as get_loshu_details,
        )
        from backend.app.services.numerology.interpretations_mr import (
            get_final_spiritual_message as get_spiritual_message,
            get_full_interpretation as get_interpretation,
            get_remedies as get_report_remedies,
        )
        from backend.app.services.predictions.yearly_mr import (
            generate_yearly_predictions as get_yearly_predictions,
            generate_yearly_summary_table as get_yearly_summary,
        )
    elif lang == "hi":
        from backend.app.services.numerology.detailed_analysis_hi import (
            get_all_core_number_analyses as get_core_analyses,
            get_astro_style_report as get_astro_report,
            get_loshu_detailed as get_loshu_details,
        )
        from backend.app.services.numerology.interpretations_hi import (
            get_final_spiritual_message as get_spiritual_message,
            get_full_interpretation as get_interpretation,
            get_remedies as get_report_remedies,
        )
        try:
            from backend.app.services.predictions.yearly_hi import (
                generate_yearly_predictions as get_yearly_predictions,
                generate_yearly_summary_table as get_yearly_summary,
            )
        except ModuleNotFoundError:
            from backend.app.services.predictions.yearly import (
                generate_yearly_predictions as get_yearly_predictions,
                generate_yearly_summary_table as get_yearly_summary,
            )
    else:
        get_core_analyses = get_all_core_number_analyses
        get_astro_report = get_astro_style_report
        get_loshu_details = get_loshu_detailed
        get_spiritual_message = get_final_spiritual_message
        get_interpretation = get_full_interpretation
        get_report_remedies = get_remedies
        get_yearly_predictions = generate_yearly_predictions
        get_yearly_summary = generate_yearly_summary_table

    numerology = generate_full_numerology(full_name, date_of_birth, lang=lang)
    loshu = analyze_loshu(date_of_birth)
    interpretation = get_interpretation(numerology)
    remedies = get_report_remedies(numerology["life_path"], loshu["missing_numbers"])
    # Year-wise: current year + next 4 years (5 total, e.g. 2026–2030)
    start_year = datetime.now().year
    yearly = get_yearly_predictions(
        date_of_birth,
        numerology["life_path"],
        start_year=start_year,
        years_ahead=4,
    )
    spiritual_message = get_spiritual_message(numerology["life_path"], full_name)

    astro_report = get_astro_report(date_of_birth, birth_time, birth_place)
    payload = {
        "language": lang,
        "user": {
            "full_name": full_name,
            "date_of_birth": str(date_of_birth),
            "birth_time": birth_time,
            "birth_place": birth_place,
        },
        "numerology": numerology,
        "loshu": loshu,
        "loshu_detailed": get_loshu_details(loshu),
        "core_analyses": get_core_analyses(numerology),
        "astro_report": _extend_astro_report(astro_report, date_of_birth, birth_time, birth_place, lang=lang),
        "interpretation": interpretation,
        "remedies": remedies,
        "yearly_predictions": yearly,
        "yearly_summary": get_yearly_summary(yearly),
        "prediction_years_label": f"{start_year} – {start_year + 4}",
        "spiritual_message": spiritual_message,
        "generated_at": datetime.utcnow().isoformat(),
    }
    if lang == "mr":
        # Expand life_path full data so PDF sections 5a-5f get detailed content
        lp = payload["numerology"]["life_path"]
        from backend.app.services.numerology.interpretations_mr import _get_data as _get_data_mr
        payload["core_analyses"]["life_path"]["full"] = _get_data_mr(lp)
        return enrich_report_payload(payload, lang)
    if lang == "hi":
        # For Hindi we also expand the life_path full data and include detailed
        # missing-number guides so the PDF generator can render full Hindi content.
        lp = payload["numerology"]["life_path"]
        from backend.app.services.numerology.interpretations_hi import _get_data as _get_data_hi, MISSING_NUMBER_REMEDIES_DETAILED
        payload["core_analyses"]["life_path"]["full"] = _get_data_hi(lp)
        # Attach detailed missing-number guides (if any) so templates can use them
        missing = payload.get("loshu", {}).get("missing_numbers", [])
        if missing:
            payload["missing_number_details"] = [MISSING_NUMBER_REMEDIES_DETAILED.get(n) for n in missing if n in MISSING_NUMBER_REMEDIES_DETAILED]
        return enrich_report_payload(payload, lang)
    return enrich_report_payload(payload, lang)


def create_user_and_report(db: Session, data: dict) -> tuple:
    """Create or reuse user + pending report, return (user, report)."""
    from datetime import datetime as dt

    dob = data["date_of_birth"]
    if isinstance(dob, str):
        dob = dt.strptime(dob[:10], "%Y-%m-%d").date()

    user = None
    if data.get("email"):
        user = db.query(User).filter(User.email == data.get("email")).first()
    if not user and data.get("phone"):
        user = db.query(User).filter(User.phone == data.get("phone")).first()

    if user:
        user.full_name = data["full_name"]
        user.date_of_birth = dob
        user.birth_time = data["birth_time"]
        user.birth_place = data["birth_place"]
        if data.get("email"):
            user.email = data.get("email")
        if data.get("phone"):
            user.phone = data.get("phone")
        db.add(user)
        db.flush()
    else:
        user = User(
            full_name=data["full_name"],
            email=data.get("email"),
            phone=data.get("phone"),
            date_of_birth=dob,
            birth_time=data["birth_time"],
            birth_place=data["birth_place"],
        )
        db.add(user)
        db.flush()

    code = generate_report_code()
    while db.query(Report).filter(Report.report_code == code).first():
        code = generate_report_code()

    rtype = data.get("report_type", "combined")
    if rtype not in ("combined", "numerology", "astrology"):
        rtype = "combined"

    requested_language = data.get("language", "en") or "en"
    if requested_language not in {"en", "hi", "mr"}:
        requested_language = "en"

    report = Report(
        user_id=user.id,
        report_code=code,
        report_type=rtype,
        language=requested_language,
        status="pending_payment",
    )
    db.add(report)
    db.commit()
    db.refresh(user)
    db.refresh(report)
    return user, report


def generate_and_save_pdf(db: Session, report: Report, user: User) -> str:
    """
    Build numerology data, generate in target language using native content,
    generate PDF, and update the report record.

    The report generation flow now supports English, Hindi, and Marathi at the PDF
    rendering layer. Static report labels and headings are localized for Hindi / Marathi
    and Devanagari fonts are used for proper rendering.
    """
    import logging
    log = logging.getLogger(__name__)

    rtype = report.report_type or "combined"
    lang = report.language if report.language in {"en", "hi", "mr"} else "en"

    payload = build_report_payload(
        user.full_name,
        user.date_of_birth,
        user.birth_time,
        user.birth_place,
        lang=lang,
    )
    payload["report_type"] = rtype

    # Persist payload snapshot to DB
    report.report_data = serialize_report_data(payload)
    report.status = "generating"
    db.commit()

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"{safe_filename(user.full_name)}_{report.report_code}.pdf"
    output_path = REPORTS_DIR / filename

    generate_premium_pdf(str(output_path), payload, report_type=rtype, lang=lang)

    report.pdf_path = f"/generated-reports/{filename}"
    report.status = "ready"
    report.updated_at = datetime.utcnow()
    db.commit()

    log.info(f"PDF ready: {output_path} (lang={lang}, type={rtype})")
    return report.pdf_path


def approve_report_and_generate(db: Session, report_id: int) -> dict:
    """Admin approval triggers PDF generation."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        return {"success": False, "message": "Report not found"}
    user = db.query(User).filter(User.id == report.user_id).first()
    if not user:
        return {"success": False, "message": "User not found"}

    payment = (
        db.query(Payment)
        .filter(Payment.report_id == report.id)
        .order_by(Payment.id.desc())
        .first()
    )
    if payment and payment.status != "verified":
        payment.status = "verified"
        payment.verified_at = datetime.utcnow()

    report.status = "approved"
    db.commit()

    pdf_path = generate_and_save_pdf(db, report, user)
    return {
        "success": True,
        "message": "Report generated successfully",
        "pdf_path": pdf_path,
        "report_code": report.report_code,
    }
