"""Quick smoke-test for Hindi + Marathi PDF generation."""
import sys, traceback
sys.path.insert(0, r"C:\Users\Admin\Desktop\astro_aacharya")

SAMPLE_PAYLOAD = {
    "user": {
        "full_name": "राम शर्मा",
        "date_of_birth": "1990-01-15",
        "birth_time": "10:30",
        "birth_place": "मुंबई",
    },
    "prediction_years_label": "2025–2030",
    "numerology": {
        "life_path": 7, "destiny": 3, "soul": 5,
        "personality": 2, "birthday": 15, "maturity": 10,
        "master_numbers": [],
        "lucky_colors": ["Blue", "White"],
        "lucky_days": ["Monday", "Friday"],
        "lucky_numbers": [3, 7, 21],
    },
    "core_analyses": {
        "life_path": {
            "number": 7, "title": "The Seeker",
            "summary": "Life path 7 is the seeker of truth.",
            "full": {
                "title": "The Seeker",
                "personality": "Introspective and analytical.",
                "career": "Researcher, analyst, scientist.",
                "financial": "Steady but cautious.",
                "relationships": "Deep and meaningful.",
                "marriage": "Needs spiritual connection.",
                "health": "Prone to overthinking.",
                "spiritual": "Strong spiritual path.",
                "strengths": "Wisdom, insight, research.",
                "weaknesses": "Isolation, overthinking.",
                "chakra": "Third Eye Chakra.",
            }
        },
        "destiny":     {"number": 3, "title": "The Creator", "summary": "Creative expression."},
        "soul":        {"number": 5, "title": "The Free Spirit", "summary": "Freedom and adventure."},
        "personality": {"number": 2, "title": "The Peacemaker", "summary": "Harmony seeker."},
        "birthday":    {"number": 15, "title": "Birthday 15", "summary": "Creative and nurturing."},
        "maturity":    {"number": 10, "title": "The Wheel", "summary": "Major life cycles."},
    },
    "loshu": {"grid": {1:2, 2:1, 3:0, 4:1, 5:2, 6:0, 7:3, 8:1, 9:1}},
    "loshu_detailed": {
        "overview": "Your Lo Shu grid shows a balanced distribution.",
        "missing_analysis": [{"number": 3, "analysis": "Missing 3 indicates creative blocks."}],
        "repeated_analysis": [{"number": 7, "count": 3, "analysis": "Three 7s amplify spiritual energy."}],
    },
    "remedies": ["Wear blue sapphire", "Chant Om Namah Shivaya daily", "Meditate at sunrise"],
    "yearly_summary": [
        {"year": 2025, "personal_year": 5, "universal_year": 9, "theme": "Freedom", "energy": 75},
        {"year": 2026, "personal_year": 6, "universal_year": 1, "theme": "Responsibility", "energy": 80},
    ],
    "yearly_predictions": [
        {
            "year": 2025, "personal_year_number": 5, "universal_year_number": 9,
            "theme": "Freedom and Change", "energy_score": 75,
            "year_overview": "A year of significant change and new horizons.",
            "key_advice": "Embrace change and stay adaptable.",
            "career": "New opportunities in career.",
            "financial": "Moderate financial year.",
            "relationships": "Focus on communication.",
            "health": "Stay active and energized.",
            "spiritual": "Deepen your practice.",
            "opportunities": "Travel and learning.",
            "challenges": "Avoid impulsiveness.",
            "remedies": "Wear green tourmaline.",
            "universal_influence": "Global transformation year.",
            "life_path_compatibility": "7 and 9 work well together.",
            "lucky_months": ["March", "July"],
            "caution_months": ["June", "November"],
            "quarterly_forecasts": [
                {"quarter": "Q1", "personal_quarter_number": 2, "forecast": "Steady growth."},
            ],
        }
    ],
    "spiritual_message": "You are on a divine path. Trust the universe.",
    "astro_report": {
        "sun_sign": "Capricorn — disciplined and ambitious.",
        "moon_archetype": "Cancer moon — nurturing and intuitive.",
        "rising_energy": "Scorpio rising — intense and magnetic.",
        "birth_place_influence": "Mumbai influences with Mercury energy.",
        "sun_traits": "Capricorn traits: practical, patient, disciplined.",
        "cosmic_summary": "A powerful cosmic alignment.",
        "planet_positions": {
            "Sun": {"sign": "Capricorn", "degree": 25.3, "house": 10, "nature": "Neutral"},
            "Moon": {"sign": "Cancer", "degree": 12.1, "house": 4, "nature": "Benefic"},
        },
        "houses": {
            "house_1": {"number": 1, "sign": "Scorpio", "degree": 5.0, "ruler": "Mars"},
            "house_10": {"number": 10, "sign": "Leo", "degree": 3.2, "ruler": "Sun"},
        },
        "yoga_summary": "Gajakesari yoga present.",
        "dosha_summary": "Mild Mangal dosha.",
        "yogas": {"raj_yogas": [{"name": "Gajakesari", "description": "Moon-Jupiter conjunction."}]},
        "doshas": {"mangal_dosha": {"present": True, "description": "Mars in 7th house."}},
    },
}

def test(lang, rtype="combined"):
    from backend.app.services.pdf.generator_factory import generate_premium_pdf
    out = f"test_output_{lang}_{rtype}.pdf"
    try:
        generate_premium_pdf(out, SAMPLE_PAYLOAD, report_type=rtype, lang=lang)
        print(f"  OK → {out}")
    except Exception as e:
        print(f"  FAIL [{lang}/{rtype}]: {e}")
        traceback.print_exc()

print("=== Hindi ===")
test("hi", "combined")
test("hi", "numerology")

print("=== Marathi ===")
test("mr", "combined")
test("mr", "numerology")

print("=== English ===")
test("en", "combined")
