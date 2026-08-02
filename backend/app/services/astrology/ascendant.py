from typing import Dict, Any


def calculate_ascendant(birth_date: str, birth_time: str,
                         latitude: float, longitude: float) -> Dict[str, Any]:
    """
    Calculate Vedic Lagna (Ascendant) using proper Local Sidereal Time +
    Lahiri ayanamsha via the VedicChart engine.
    """
    try:
        from backend.app.services.astrology.vedic_engine import VedicChart
        chart = VedicChart(birth_date, birth_time,
                           latitude or 20.59, longitude or 78.96)
        lagna = chart.lagna
        return {
            "ascendant": lagna["sign"],
            "degree":    lagna["degree"],
            "ruler":     lagna["ruler"],
            "traits":    _get_ascendant_traits(lagna["sign"]),
        }
    except Exception as e:
        return {
            "ascendant": "Unknown",
            "degree": 0,
            "ruler": "Unknown",
            "traits": [],
            "error": str(e),
        }


def _get_ascendant_traits(ascendant: str) -> list[str]:
    """Get personality traits based on ascendant sign."""
    traits_map = {
        "Aries": ["Direct", "Assertive", "Pioneering", "Independent", "Energetic"],
        "Taurus": ["Steady", "Reliable", "Patient", "Practical", "Sensual"],
        "Gemini": ["Curious", "Communicative", "Adaptable", "Intellectual", "Social"],
        "Cancer": ["Nurturing", "Protective", "Intuitive", "Emotional", "Family-oriented"],
        "Leo": ["Confident", "Charismatic", "Creative", "Generous", "Proud"],
        "Virgo": ["Analytical", "Detail-oriented", "Helpful", "Modest", "Practical"],
        "Libra": ["Diplomatic", "Charming", "Fair", "Social", "Harmonious"],
        "Scorpio": ["Intense", "Mysterious", "Determined", "Perceptive", "Transformative"],
        "Sagittarius": ["Optimistic", "Adventurous", "Philosophical", "Honest", "Freedom-loving"],
        "Capricorn": ["Ambitious", "Disciplined", "Responsible", "Practical", "Reserved"],
        "Aquarius": ["Innovative", "Independent", "Humanitarian", "Intellectual", "Unconventional"],
        "Pisces": ["Compassionate", "Intuitive", "Artistic", "Sensitive", "Spiritual"],
    }
    return traits_map.get(ascendant, [])
