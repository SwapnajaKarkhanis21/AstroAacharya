"""Verify every MR import used in report_service.py actually works."""
import sys, traceback
sys.path.insert(0, '.')

errors = []

def check(label, fn):
    try:
        fn()
        print(f"  OK  {label}")
    except Exception as e:
        print(f"  FAIL {label}: {e}")
        errors.append((label, str(e)))

print("=== Numerology MR imports ===")
check("detailed_analysis_mr.get_all_core_number_analyses",
      lambda: __import__('backend.app.services.numerology.detailed_analysis_mr', fromlist=['get_all_core_number_analyses']))
check("detailed_analysis_mr.get_astro_style_report",
      lambda: __import__('backend.app.services.numerology.detailed_analysis_mr', fromlist=['get_astro_style_report']))
check("detailed_analysis_mr.get_loshu_detailed",
      lambda: __import__('backend.app.services.numerology.detailed_analysis_mr', fromlist=['get_loshu_detailed']))

check("interpretations_mr.get_final_spiritual_message",
      lambda: __import__('backend.app.services.numerology.interpretations_mr', fromlist=['get_final_spiritual_message']))
check("interpretations_mr.get_full_interpretation",
      lambda: __import__('backend.app.services.numerology.interpretations_mr', fromlist=['get_full_interpretation']))
check("interpretations_mr.get_remedies",
      lambda: __import__('backend.app.services.numerology.interpretations_mr', fromlist=['get_remedies']))
check("interpretations_mr.DESTINY_SNIPPETS",
      lambda: __import__('backend.app.services.numerology.interpretations_mr', fromlist=['DESTINY_SNIPPETS']))
check("interpretations_mr.SOUL_SNIPPETS",
      lambda: __import__('backend.app.services.numerology.interpretations_mr', fromlist=['SOUL_SNIPPETS']))
check("interpretations_mr.PERSONALITY_SNIPPETS",
      lambda: __import__('backend.app.services.numerology.interpretations_mr', fromlist=['PERSONALITY_SNIPPETS']))
check("interpretations_mr._get_data",
      lambda: __import__('backend.app.services.numerology.interpretations_mr', fromlist=['_get_data']))

print("\n=== Predictions MR imports ===")
check("yearly_mr.generate_yearly_predictions",
      lambda: __import__('backend.app.services.predictions.yearly_mr', fromlist=['generate_yearly_predictions']))
check("yearly_mr.generate_yearly_summary_table",
      lambda: __import__('backend.app.services.predictions.yearly_mr', fromlist=['generate_yearly_summary_table']))

print("\n=== Astrology MR imports ===")
check("ascendant_mr.calculate_ascendant_mr",
      lambda: __import__('backend.app.services.astrology.ascendant_mr', fromlist=['calculate_ascendant_mr']))
check("moon_sign_mr.calculate_moon_sign_mr",
      lambda: __import__('backend.app.services.astrology.moon_sign_mr', fromlist=['calculate_moon_sign_mr']))
check("planets_mr.calculate_planet_positions_mr",
      lambda: __import__('backend.app.services.astrology.planets_mr', fromlist=['calculate_planet_positions_mr']))
check("houses_mr.calculate_houses_mr",
      lambda: __import__('backend.app.services.astrology.houses_mr', fromlist=['calculate_houses_mr']))
check("yogas_mr.detect_yogas_mr",
      lambda: __import__('backend.app.services.astrology.yogas_mr', fromlist=['detect_yogas_mr']))
check("doshas_mr.detect_doshas_mr",
      lambda: __import__('backend.app.services.astrology.doshas_mr', fromlist=['detect_doshas_mr']))
check("zodiac_mr.get_zodiac_element_mr",
      lambda: __import__('backend.app.services.astrology.zodiac_mr', fromlist=['get_zodiac_element_mr']))
check("zodiac_mr.SIGN_NAMES_MR",
      lambda: __import__('backend.app.services.astrology.zodiac_mr', fromlist=['SIGN_NAMES_MR']))
check("predictions_mr.generate_predictions_mr",
      lambda: __import__('backend.app.services.astrology.predictions_mr', fromlist=['generate_predictions_mr']))
check("predictions_mr.generate_5yr_astro_forecast_mr",
      lambda: __import__('backend.app.services.astrology.predictions_mr', fromlist=['generate_5yr_astro_forecast_mr']))

print("\n=== Enrich + Generator imports ===")
check("enrich_report.enrich_report_payload",
      lambda: __import__('backend.app.services.content.enrich_report', fromlist=['enrich_report_payload']))
check("generator_marathi.generate_premium_pdf",
      lambda: __import__('backend.app.services.pdf.generator_marathi', fromlist=['generate_premium_pdf']))
check("generator_factory.generate_premium_pdf",
      lambda: __import__('backend.app.services.pdf.generator_factory', fromlist=['generate_premium_pdf']))

print(f"\n{'='*40}")
if errors:
    print(f"FAILED: {len(errors)} errors")
    for label, msg in errors:
        print(f"  - {label}: {msg}")
    sys.exit(1)
else:
    print("ALL IMPORTS OK")
