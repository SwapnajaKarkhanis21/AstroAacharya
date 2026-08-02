"""
Marathi ascendant (lagna) data — sign names, rulers, traits in Marathi.
"""
from typing import Dict, Any
from backend.app.services.astrology.zodiac_mr import SIGN_NAMES_MR, PLANET_NAMES_MR


def calculate_ascendant_mr(birth_date: str, birth_time: str,
                             latitude: float, longitude: float) -> Dict[str, Any]:
    """Vedic Lagna via proper LST + Lahiri ayanamsha, with Marathi labels."""
    try:
        from backend.app.services.astrology.vedic_engine import VedicChart
        chart = VedicChart(birth_date, birth_time,
                           latitude or 20.59, longitude or 78.96)
        lagna = chart.lagna
        ascendant_en = lagna["sign"]
        ascendant_mr = SIGN_NAMES_MR.get(ascendant_en, ascendant_en)
        ruler_en = lagna["ruler"]
        ruler_mr = PLANET_NAMES_MR.get(ruler_en, ruler_en)
        return {
            "ascendant":    ascendant_mr,
            "ascendant_en": ascendant_en,
            "degree":       lagna["degree"],
            "ruler":        ruler_mr,
            "traits":       _get_ascendant_traits_mr(ascendant_en),
        }
    except Exception as e:
        return {"ascendant": "अज्ञात", "ascendant_en": "Unknown",
                "degree": 0, "ruler": "अज्ञात", "traits": [], "error": str(e)}


def _get_ascendant_traits_mr(ascendant: str) -> list:
    traits_map = {
        "Aries":       ["थेट", "ठामपणे बोलणारा", "अग्रणी", "स्वतंत्र", "उत्साही"],
        "Taurus":      ["स्थिर", "विश्वासार्ह", "संयमी", "व्यावहारिक", "संवेदनशील"],
        "Gemini":      ["जिज्ञासू", "संवादकुशल", "जुळवून घेणारा", "बौद्धिक", "सामाजिक"],
        "Cancer":      ["पालनपोषण करणारा", "संरक्षक", "अंतर्ज्ञानी", "भावनिक", "कुटुंबप्रेमी"],
        "Leo":         ["आत्मविश्वासी", "करिष्माई", "सर्जनशील", "उदार", "अभिमानी"],
        "Virgo":       ["विश्लेषक", "तपशीलाकडे लक्ष देणारा", "मदत करणारा", "नम्र", "व्यावहारिक"],
        "Libra":       ["मुत्सद्दी", "आकर्षक", "न्यायप्रिय", "सामाजिक", "सुसंवादी"],
        "Scorpio":     ["तीव्र", "रहस्यमय", "दृढ", "सूक्ष्म निरीक्षक", "परिवर्तनशील"],
        "Sagittarius": ["आशावादी", "साहसी", "तत्त्वज्ञानी", "प्रामाणिक", "स्वातंत्र्यप्रिय"],
        "Capricorn":   ["महत्त्वाकांक्षी", "शिस्तबद्ध", "जबाबदार", "व्यावहारिक", "संयमी"],
        "Aquarius":    ["नावीन्यशील", "स्वतंत्र", "मानवतावादी", "बौद्धिक", "अपारंपरिक"],
        "Pisces":      ["करुणाशील", "अंतर्ज्ञानी", "कलात्मक", "संवेदनशील", "आध्यात्मिक"],
    }
    return traits_map.get(ascendant, [])
