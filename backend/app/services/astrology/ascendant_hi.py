"""
Hindi ascendant (lagna) data — sign names, rulers, traits in Hindi.
Structure mirrors ascendant_mr.py.
"""
from typing import Dict, Any
from backend.app.services.astrology.zodiac_hi import SIGN_NAMES_HI, PLANET_NAMES_HI


def calculate_ascendant_hi(birth_date: str, birth_time: str,
                            latitude: float, longitude: float) -> Dict[str, Any]:
    """Vedic Lagna via proper LST + Lahiri ayanamsha, with Hindi labels."""
    try:
        from backend.app.services.astrology.vedic_engine import VedicChart
        chart = VedicChart(birth_date, birth_time,
                           latitude or 20.59, longitude or 78.96)
        lagna = chart.lagna
        ascendant_en = lagna["sign"]
        ascendant_hi = SIGN_NAMES_HI.get(ascendant_en, ascendant_en)
        ruler_en = lagna["ruler"]
        ruler_hi = PLANET_NAMES_HI.get(ruler_en, ruler_en)
        return {
            "ascendant":    ascendant_hi,
            "ascendant_en": ascendant_en,
            "degree":       lagna["degree"],
            "ruler":        ruler_hi,
            "traits":       _get_ascendant_traits_hi(ascendant_en),
        }
    except Exception as e:
        return {"ascendant": "अज्ञात", "ascendant_en": "Unknown",
                "degree": 0, "ruler": "अज्ञात", "traits": [], "error": str(e)}


def _get_ascendant_traits_hi(ascendant: str) -> list:
    traits_map = {
        "Aries":       ["सीधे", "स्पष्टवादी", "अग्रणी", "स्वतंत्र", "उत्साही"],
        "Taurus":      ["स्थिर", "विश्वसनीय", "धैर्यशील", "व्यावहारिक", "संवेदनशील"],
        "Gemini":      ["जिज्ञासु", "संवादकुशल", "अनुकूलनशील", "बौद्धिक", "सामाजिक"],
        "Cancer":      ["पालन-पोषण करने वाला", "सुरक्षात्मक", "अंतर्ज्ञानी", "भावनात्मक", "परिवार-प्रेमी"],
        "Leo":         ["आत्मविश्वासी", "करिश्माई", "रचनात्मक", "उदार", "गर्वित"],
        "Virgo":       ["विश्लेषक", "विवरण पर ध्यान देने वाला", "सहायक", "विनम्र", "व्यावहारिक"],
        "Libra":       ["कूटनीतिक", "आकर्षक", "न्यायप्रिय", "सामाजिक", "सौहार्दपूर्ण"],
        "Scorpio":     ["तीव्र", "रहस्यमय", "दृढ", "सूक्ष्म पर्यवेक्षक", "परिवर्तनशील"],
        "Sagittarius": ["आशावादी", "साहसी", "दार्शनिक", "ईमानदार", "स्वतंत्रता-प्रेमी"],
        "Capricorn":   ["महत्वाकांक्षी", "अनुशासित", "जिम्मेदार", "व्यावहारिक", "धैर्यशील"],
        "Aquarius":    ["नवाचारी", "स्वतंत्र", "मानवतावादी", "बौद्धिक", "अपरंपरागत"],
        "Pisces":      ["करुणाशील", "अंतर्ज्ञानी", "कलात्मक", "संवेदनशील", "आध्यात्मिक"],
    }
    return traits_map.get(ascendant, [])
