from datetime import datetime
from typing import Dict, Any

from backend.app.services.astrology import (
    get_zodiac_sign,
    calculate_ascendant,
    calculate_moon_sign,
    calculate_planet_positions,
    calculate_houses,
    detect_yogas,
    detect_doshas,
    generate_predictions,
)
from backend.app.services.astrology.zodiac import analyze_zodiac
from backend.app.services.astrology.predictions import generate_5yr_astro_forecast
from backend.app.services.astrology.rashi_calculator import get_vedic_sun_sign_with_details


def build_astrology_report(
    birth_date: str,
    birth_time: str,
    birth_place: str,
    latitude: float,
    longitude: float,
    language: str = "en",
    name: str = "User",
) -> Dict[str, Any]:
    """
    Build a complete astrology report with all 23 sections.
    
    Args:
        birth_date: Birth date in YYYY-MM-DD format
        birth_time: Birth time in HH:MM format
        birth_place: Birth place name
        latitude: Birth place latitude
        longitude: Birth place longitude
        language: Report language (en, mr, hi, gu, ta, te, kn, bn)
        name: User's name
    
    Returns:
        Complete astrology report data
    """
    try:
        dt = datetime.strptime(birth_date, "%Y-%m-%d")
        day = dt.day
        month = dt.month
        year = dt.year
        date_str = f"{year:04d}-{month:02d}-{day:02d}"
        
        # Calculate all astrology components using full birth time for Vedic sun sign
        zodiac_sign = get_zodiac_sign(day, month, year, birth_time)
        zodiac_analysis = analyze_zodiac(zodiac_sign, language)
        zodiac_details = get_vedic_sun_sign_with_details(date_str, birth_time)
        
        ascendant_data = calculate_ascendant(birth_date, birth_time, latitude, longitude)
        moon_sign_data = calculate_moon_sign(birth_date, birth_time)
        planet_positions = calculate_planet_positions(birth_date, birth_time, latitude, longitude)
        houses_data = calculate_houses(birth_date, birth_time, latitude, longitude)
        yogas_data = detect_yogas(planet_positions, ascendant_data.get("ascendant", "Aries"))
        doshas_data = detect_doshas(planet_positions, birth_date)
        predictions_data = generate_predictions(
            zodiac_sign,
            ascendant_data.get("ascendant", "Aries"),
            moon_sign_data.get("moon_sign", "Cancer"),
            planet_positions,
            datetime.now().strftime("%Y-%m-%d"),
        )
        
        # Build complete report with all 23 sections
        report = {
            # Section 1: Cover Page
            "cover_page": _build_cover_page(name, birth_date, birth_time, birth_place, language),
            
            # Section 2: Birth Details
            "birth_details": _build_birth_details(name, birth_date, birth_time, birth_place, latitude, longitude),
            
            # Section 3: Zodiac Analysis
            "zodiac_analysis": _build_zodiac_analysis(zodiac_sign, zodiac_analysis, zodiac_details, language),
            
            # Section 4: Ascendant Analysis
            "ascendant_analysis": _build_ascendant_analysis(ascendant_data, language),
            
            # Section 5: Moon Sign Analysis
            "moon_sign_analysis": _build_moon_sign_analysis(moon_sign_data, language),
            
            # Section 6: Planet Positions
            "planet_positions": _build_planet_positions(planet_positions, language),
            
            # Section 7: House Analysis
            "house_analysis": _build_house_analysis(houses_data, language),
            
            # Section 8: Yogas
            "yogas": _build_yogas_analysis(yogas_data, language),
            
            # Section 9: Doshas
            "doshas": _build_doshas_analysis(doshas_data, language),
            
            # Section 10: Career Guidance
            "career_guidance": _build_career_guidance(predictions_data, zodiac_sign, language),
            
            # Section 11: Wealth Guidance
            "wealth_guidance": _build_wealth_guidance(predictions_data, zodiac_sign, language),
            
            # Section 12: Marriage Guidance
            "marriage_guidance": _build_marriage_guidance(predictions_data, zodiac_sign, language),
            
            # Section 13: Relationship Analysis
            "relationship_analysis": _build_relationship_analysis(predictions_data, zodiac_sign, language),
            
            # Section 14: Health Analysis
            "health_analysis": _build_health_analysis(predictions_data, zodiac_sign, language),
            
            # Section 15: Spiritual Growth
            "spiritual_growth": _build_spiritual_growth(predictions_data, zodiac_sign, language),
            
            # Section 16: Gemstone Suggestions
            "gemstone_suggestions": _build_gemstone_suggestions(zodiac_sign, language),
            
            # Section 17: Mantras
            "mantras": _build_mantras(zodiac_sign, language),
            
            # Section 18: Remedies
            "remedies": _build_remedies(doshas_data, zodiac_sign, language),
            
            # Section 19: Current Period Analysis
            "current_period": _build_current_period(predictions_data, language),
            
            # Section 20: Next 5 Year Forecast
            "five_year_forecast": _build_five_year_forecast(zodiac_sign, language, planet_positions),
            
            # Section 21: Opportunities
            "opportunities": _build_opportunities(predictions_data, zodiac_sign, language),
            
            # Section 22: Challenges
            "challenges": _build_challenges(doshas_data, zodiac_sign, language),
            
            # Section 23: Final Astrology Guidance
            "final_guidance": _build_final_guidance(predictions_data, doshas_data, zodiac_sign, language),
            
            # Metadata
            "metadata": {
                "report_type": "astrology",
                "language": language,
                "generated_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "birth_date": birth_date,
                "birth_time": birth_time,
                "birth_place": birth_place,
            },
        }
        
        return report
    except Exception as e:
        return {
            "error": str(e),
            "metadata": {
                "report_type": "astrology",
                "language": language,
                "generated_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            },
        }


def _build_cover_page(name: str, birth_date: str, birth_time: str, birth_place: str, language: str) -> Dict[str, Any]:
    """Build cover page section."""
    return {
        "title": "Astro Aacharya",
        "subtitle": "Comprehensive Astrology Report",
        "name": name,
        "birth_date": birth_date,
        "birth_time": birth_time,
        "birth_place": birth_place,
        "report_date": datetime.now().strftime("%Y-%m-%d"),
        "language": language,
    }


def _build_birth_details(name: str, birth_date: str, birth_time: str, birth_place: str, latitude: float, longitude: float) -> Dict[str, Any]:
    """Build birth details section."""
    return {
        "name": name,
        "birth_date": birth_date,
        "birth_time": birth_time,
        "birth_place": birth_place,
        "latitude": latitude,
        "longitude": longitude,
        "timezone": "Local",
    }


def _build_zodiac_analysis(sign: str, analysis: Dict[str, Any], details: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build detailed zodiac analysis section."""
    GEM_MAP = {
        "Aries": "Red Coral", "Taurus": "Diamond", "Gemini": "Emerald", "Cancer": "Pearl",
        "Leo": "Ruby", "Virgo": "Blue Sapphire", "Libra": "Diamond", "Scorpio": "Hessonite",
        "Sagittarius": "Yellow Sapphire", "Capricorn": "Blue Sapphire", "Aquarius": "Garnet", "Pisces": "Cat's Eye",
    }

    nakshatra = details.get("nakshatra") or details.get("naks", "")
    degree = round(float(details.get("degree_in_sign", 0.0)), 2) if details.get("degree_in_sign") is not None else 0.0
    element = analysis.get("element", "")
    ruling = analysis.get("ruling_planet", "")
    traits = analysis.get("traits", [])
    strengths = analysis.get("strengths", [])
    weaknesses = analysis.get("weaknesses", [])
    life_themes = analysis.get("life_themes", [])
    compatibility = analysis.get("compatibility", [])

    # COMPREHENSIVE DETAILED NARRATIVE
    core_narrative = (
        f"Your Sun, the celestial symbol of self and core identity, is positioned in {sign} at {degree}° of the zodiac "
        f"(sidereal longitude {round(details.get('sidereal_lon',0.0),2)}°). This is a deeply significant placement that shapes "
        f"your fundamental personality, life purpose, and how you express your authentic self to the world.\n\n"
        f"{sign} is a {element.lower()} sign ruled by {ruling}, a powerful planetary force that directs your will, ambition, "
        f"and creative expression. Individuals with the Sun in {sign} naturally demonstrate {', '.join(traits[:4]) or 'distinctive qualities'}, "
        f"combined with an innate ability to {'lead with vision' if element == 'Fire' else 'build stability' if element == 'Earth' else 'communicate dynamically' if element == 'Air' else 'nurture deeply'}.\n\n"
        f"Your greatest strengths in this placement include: {', '.join(strengths[:3]) or 'personal power and determination'}. "
        f"These qualities enable you to overcome obstacles, inspire others, and leave a lasting impact. However, be mindful of potential challenges: "
        f"{', '.join(weaknesses[:3]) or 'impatience or self-centeredness'}, which can arise if these energies are not channeled constructively.\n\n"
        f"You belong to the Nakshatra of {nakshatra or 'a powerful lunar mansion'}, which adds another layer of refined influence to your personality. "
        f"The primary life themes that emerge from your Sun placement are: {', '.join(life_themes[:5]) or 'self-discovery, achievement, and spiritual evolution'}. "
        f"These themes will repeat and deepen throughout your lifetime, offering rich opportunities for growth and self-realization."
    )

    detailed_interpretation = (
        f"DEEP PSYCHOLOGICAL PROFILE:\n"
        f"At your core, you are driven by a need for {ruling}-based energy: "
        f"{'self-expression and enthusiasm' if ruling == 'Sun' else 'communication and intellect' if ruling == 'Mercury' else 'harmony and aesthetics' if ruling == 'Venus' else 'ambition and structure' if ruling == 'Saturn' else 'expansion and wisdom' if ruling == 'Jupiter' else 'courage and protection' if ruling == 'Mars' else 'intuition and emotion' if ruling == 'Moon' else 'transformation and depth' if ruling == 'Pluto' else 'innovation and idealism'}. "
        f"This manifests in how you approach relationships, career, finances, and personal growth.\n\n"
        f"LIFE PURPOSE & DIRECTION:\n"
        f"Your {sign} Sun suggests a life path oriented toward {analysis.get('purpose', 'realizing your highest potential')}. "
        f"Whether conscious of it or not, you are being guided toward becoming a more authentic, powerful version of yourself. "
        f"Major turning points in your life often align with solar return periods and significant planetary transits.\n\n"
        f"COMPATIBILITY & RELATIONSHIPS:\n"
        f"Astrologically, you harmonize best with signs that complement your {element} element: {', '.join(compatibility[:3]) or 'fellow fire signs and air signs'}. "
        f"However, meaningful relationships transcend simple sun sign compatibility—the Moon, Venus, and Mars signs play equally vital roles in romantic attraction and long-term compatibility."
    )

    recommended_practices = analysis.get("recommended_practices", []) or [
        f"Daily sun salutation (Surya Namaskar) at sunrise, honoring your Sun sign's ruling planet",
        f"Meditation on your Nakshatra ({nakshatra}) for 15-20 minutes to align with lunar energies",
        f"Chanting the mantra: Om {ruling} Namah Shivaya, ideally on the day ruled by {ruling}",
        f"Wearing your recommended gemstone ({GEM_MAP.get(sign, 'Pearl')}) in a ring or pendant",
        f"Journaling monthly during the New Moon and Full Moon to track personal patterns and growth",
    ]

    return {
        "zodiac_sign": sign,
        "element": element,
        "ruling_planet": ruling,
        "traits": traits,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "compatibility": compatibility,
        "sidereal_longitude": details.get("sidereal_lon", 0.0),
        "degree_in_sign": degree,
        "tropical_longitude": details.get("tropical_lon", 0.0),
        "ayanamsha": details.get("ayanamsha", 0.0),
        "nakshatra": nakshatra,
        "sign_position": f"{details.get('sign', sign)} {degree}°",
        "core_narrative": core_narrative,
        "detailed_interpretation": detailed_interpretation,
        "interpretation": core_narrative,
        "extended_interpretation": core_narrative + "\n\n" + detailed_interpretation,
        "recommended_practices": recommended_practices,
        "recommended_gems": analysis.get("recommended_gems", [GEM_MAP.get(sign, "None")]),
        "life_themes": life_themes,
    }


def _build_ascendant_analysis(ascendant_data: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build detailed ascendant (Lagna) analysis section."""
    asc_sign = ascendant_data.get("ascendant", "Aries")
    degree = ascendant_data.get("degree", 0)
    ruler = ascendant_data.get("ruler", "Mars")
    traits = ascendant_data.get("traits", [])
    
    detailed_narrative = (
        f"Your Ascendant, or Lagna, is {asc_sign} at {degree}°. This is an extremely important factor in your birth chart, "
        f"as it represents how you appear to others and your initial approach to life. While your Sun sign represents your inner essence, "
        f"your Ascendant is the 'mask' or personality that others perceive when they first meet you.\n\n"
        f"With {asc_sign} ascending, ruled by {ruler}, you naturally project qualities of {', '.join(traits[:4]) or 'strength and authenticity'}. "
        f"People are likely to sense a {ruler}-like energy from you: "
        f"{'initiative and courage' if ruler == 'Mars' else 'wisdom and expansion' if ruler == 'Jupiter' else 'communication and adaptability' if ruler == 'Mercury' else 'beauty and charm' if ruler == 'Venus' else 'discipline and perseverance' if ruler == 'Saturn' else 'sensitivity and intuition' if ruler == 'Moon' else 'confidence and radiance' if ruler == 'Sun' else 'intrigue and depth'}.\n\n"
        f"Your physical appearance and manner of presentation are influenced by this Lagna. Often, people with {asc_sign} Ascendant share certain physical characteristics "
        f"or body language patterns associated with the sign. More importantly, your Ascendant shapes how you respond to life circumstances in the immediate moment, "
        f"serving as the protective shield and gateway through which your true self emerges.\n\n"
        f"The Ascendant Lord ({ruler}) is crucial to your destiny. Its placement, aspects, and current planetary periods (Dasha) significantly influence your life's direction, "
        f"opportunities, and challenges. Strong, well-placed Ascendant rulers often indicate a life of increasing strength and achievements."
    )
    
    behavioral_guidance = (
        f"BEHAVIORAL TENDENCIES:\n"
        f"You approach new situations with a {asc_sign.lower()}-like caution or boldness. You may be naturally {('assertive and proactive' if ruler == 'Mars' else 'optimistic and generous' if ruler == 'Jupiter' else 'curious and communicative' if ruler == 'Mercury' else 'gracious and diplomatic' if ruler == 'Venus' else 'careful and methodical' if ruler == 'Saturn' else 'emotional and intuitive')}.\n\n"
        f"PHYSICAL BODY & HEALTH:\n"
        f"{asc_sign} Ascendant individuals often have a {asc_sign.lower()}-like constitution. Pay special attention to ailments ruled by {ruler} in your physical wellness journey.\n\n"
        f"PUBLIC PERCEPTION:\n"
        f"People tend to see you as {'strong and independent' if ruler == 'Mars' else 'wise and optimistic' if ruler == 'Jupiter' else 'intelligent and witty' if ruler == 'Mercury' else 'beautiful and charming' if ruler == 'Venus' else 'responsible and steady' if ruler == 'Saturn' else 'intuitive and empathetic'}. "
        f"You have a natural magnetism or presence that draws others to you."
    )

    return {
        "ascendant": asc_sign,
        "degree": degree,
        "ruler": ruler,
        "traits": traits,
        "detailed_narrative": detailed_narrative,
        "behavioral_guidance": behavioral_guidance,
        "interpretation": detailed_narrative,
        "extended_interpretation": detailed_narrative + "\n\n" + behavioral_guidance,
    }


def _build_moon_sign_analysis(moon_sign_data: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build detailed moon sign analysis section."""
    moon_sign = moon_sign_data.get("moon_sign", "Cancer")
    element = moon_sign_data.get("element", "Water")
    ruler = moon_sign_data.get("ruler", "Moon")
    traits = moon_sign_data.get("traits", [])
    emotional_nature = moon_sign_data.get("emotional_nature", "")
    
    detailed_narrative = (
        f"Your Moon sign is {moon_sign}, positioned in the realm of emotions, inner peace, and the subconscious mind. "
        f"While your Sun represents your conscious will and identity, your Moon reflects your emotional inner world, intuitive nature, "
        f"and how you process feelings and memories.\n\n"
        f"With the Moon in {moon_sign}, a {element} sign ruled by {ruler}, your emotional nature is characterized by "
        f"{', '.join(traits[:4]) or 'deep feeling and sensitivity'}. You experience emotions with {"intensity and depth" if element == "Water" else "passion and enthusiasm" if element == "Fire" else "practicality and stability" if element == "Earth" else "logic and detachment" if element == "Air" else "complexity"}.\n\n"
        f"EMOTIONAL PATTERNS:\n"
        f"Your instinctive responses to life are shaped by {moon_sign}'s nature. You may naturally seek {'emotional security and nurturing' if ruler == 'Moon' else 'adventure and excitement' if ruler == 'Mars' else 'intellectual stimulation' if ruler == 'Mercury' else 'beauty and harmony' if ruler == 'Venus' else 'expansion and wisdom' if ruler == 'Jupiter' else 'stability and order' if ruler == 'Saturn' else 'confidence and recognition' if ruler == 'Sun' else 'depth and transformation'} in your relationships and daily life.\n\n"
        f"MENTAL PEACE & CONTENTMENT:\n"
        f"Your Moon sign reveals what brings you peace and contentment. {moon_sign} natives find inner satisfaction through "
        f"{'caring for others and creating home' if moon_sign == 'Cancer' else 'creative self-expression and recognition' if moon_sign == 'Leo' else 'service and meaningful work' if moon_sign == 'Virgo' else 'balance and partnership' if moon_sign == 'Libra' else 'deep exploration and secrets' if moon_sign == 'Scorpio' else 'adventure and learning' if moon_sign == 'Sagittarius' else 'achievement and structure' if moon_sign == 'Capricorn' else 'innovation and humanitarian ideals' if moon_sign == 'Aquarius' else 'spiritual connection and compassion' if moon_sign == 'Pisces' else 'action and boldness' if moon_sign == 'Aries' else 'comfort and material security' if moon_sign == 'Taurus' else 'communication and variety' if moon_sign == 'Gemini' else 'harmony and relationships'}.\n\n"
        f"RELATIONSHIP TO THE MOTHER & FEMININE:\n"
        f"Your Moon sign reflects your relationship with your mother and your own nurturing instincts. {moon_sign} Moons tend to "
        f"{'seek deep emotional bonds' if element == 'Water' else 'express affection openly' if element == 'Fire' else 'show care through practical means' if element == 'Earth' else 'intellectualize emotions' if element == 'Air' else 'remain mysterious about feelings'}. Understanding this helps heal any mother-related patterns and develop a healthier relationship with your own emotions."
    )
    
    spiritual_aspect = (
        f"SPIRITUAL & INTUITIVE DIMENSION:\n"
        f"The Moon governs the subconscious mind and intuition. Your {moon_sign} Moon gives you specific intuitive gifts. "
        f"You likely have {'strong psychic abilities and emotional intuition' if element == 'Water' else 'fiery inspiration and passionate knowing' if element == 'Fire' else 'grounded intuition and practical insights' if element == 'Earth' else 'intellectual intuition and rational knowing' if element == 'Air' else 'intuitive depth'}. "
        f"Meditation, dream work, and journaling are powerful practices to develop your lunar wisdom."
    )

    return {
        "moon_sign": moon_sign,
        "element": element,
        "ruler": ruler,
        "traits": traits,
        "emotional_nature": emotional_nature,
        "detailed_narrative": detailed_narrative,
        "spiritual_aspect": spiritual_aspect,
        "interpretation": detailed_narrative,
        "extended_interpretation": detailed_narrative + "\n\n" + spiritual_aspect,
    }


def _build_planet_positions(planet_positions: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build planet positions section."""
    planets = planet_positions.get("planets", {})
    analysis = planet_positions.get("planet_analysis", {})

    def _enrich_planet(pdata: dict) -> dict:
        details = pdata.get("details", []) or []
        # crude extraction heuristics from the details text
        gemstone = None
        mantra = None
        health_notes = []
        exalt_debil = []
        for line in details:
            low = line.lower()
            if "gem" in low or "stone" in low or "hessonite" in low or "ruby" in low or "pearl" in low or "sapphire" in low:
                if not gemstone:
                    gemstone = line
            if line.strip().startswith("Om ") or "mantra" in low or "namah" in low or "namaha" in low:
                if not mantra:
                    mantra = line
            if "in health" in low or "health" in low or "associated with" in low:
                health_notes.append(line)
            if "exalted" in low or "debilitat" in low:
                exalt_debil.append(line)

        enriched = {
            "sign": pdata.get("sign"),
            "degree": pdata.get("degree"),
            "house": pdata.get("house"),
            "status": pdata.get("status"),
            "nature": pdata.get("nature"),
            "summary": analysis.get(pdata.get("sign", ""), {}).get("summary", "") if isinstance(analysis, dict) else "",
            "details": details,
            "gemstone": gemstone,
            "mantra": mantra,
            "health_notes": health_notes,
            "exalt_debilitation": exalt_debil,
        }
        return enriched

    enriched_planets = {p: _enrich_planet(data) for p, data in planets.items()}

    return {
        "planets": enriched_planets,
        "analysis": analysis,
        "dominant_planet": planet_positions.get("dominant_planet", ""),
        "interpretation": (
            f"Your dominant planet is {planet_positions.get('dominant_planet', '')}. "
            f"Each planetary placement includes the sign, degree, house and detailed qualities. "
            f"Use the planet summaries to understand where your energies are strongest and where growth is supported."
        ),
    }


def _build_house_analysis(houses_data: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build detailed house analysis section."""
    houses = houses_data.get("houses", {})
    analysis = houses_data.get("house_analysis", {})
    signifs = houses_data.get("house_significations", {})

    # House meanings map
    HOUSE_MEANINGS = {
        "1": "Self, Personality, Appearance, Early Life Experiences",
        "2": "Wealth, Finances, Possessions, Speech, Family Values",
        "3": "Communication, Siblings, Short Travels, Courage, Intellect",
        "4": "Home, Mother, Property, Emotions, Inner Peace, Ancestry",
        "5": "Children, Creativity, Romance, Speculation, Education, Talents",
        "6": "Health, Enemies, Debts, Service, Work, Daily Duties",
        "7": "Marriage, Partnerships, Business Relationships, Public Image",
        "8": "Transformation, Hidden Matters, Inheritance, Longevity, Sexuality",
        "9": "Dharma, Fortune, Higher Learning, Spirituality, Foreign Travel",
        "10": "Career, Profession, Public Life, Authority, Achievement, Status",
        "11": "Gains, Friends, Social Groups, Hopes, Dreams, Elder Brother",
        "12": "Losses, Foreign Lands, Spirituality, Confinement, Secrets, Expenses",
    }

    # Build extended narratives per house
    extended_houses = {}
    for hk, h in houses.items():
        num = h.get("number")
        sign = h.get("sign", "")
        degree = h.get("degree", "")
        ruler = h.get("ruler", "")
        base_det = signifs.get(hk, {}).get("details", []) if isinstance(signifs.get(hk, {}), dict) else []
        ann = analysis.get(hk, {}) if isinstance(analysis.get(hk, {}), dict) else {}
        ann_summary = ann.get("summary", "")
        ann_details = ann.get("details", [])
        signification = signifs.get(hk, {}).get("signification", HOUSE_MEANINGS.get(str(num), "Life matters"))

        # DETAILED HOUSE NARRATIVE
        detailed_narrative = (
            f"HOUSE {num}: {signification.upper()}\n\n"
            f"House {num} in your chart is occupied by {sign} at {degree}°, ruled by {ruler}. "
            f"This placement profoundly influences the life areas governed by House {num}: {signification.lower()}.\n\n"
            f"The {sign} sign in House {num} brings a {sign.lower()}-like quality to these matters. "
            f"You are likely to approach {signification.lower()} with "
            f"{'initiative and directness' if sign == 'Aries' else 'stability and practicality' if sign == 'Taurus' else 'communication and adaptability' if sign == 'Gemini' else 'emotional depth and protectiveness' if sign == 'Cancer' else 'creativity and confidence' if sign == 'Leo' else 'analytical precision and service' if sign == 'Virgo' else 'balance and diplomacy' if sign == 'Libra' else 'depth and transformation' if sign == 'Scorpio' else 'optimism and expansion' if sign == 'Sagittarius' else 'discipline and structure' if sign == 'Capricorn' else 'innovation and idealism' if sign == 'Aquarius' else 'spirituality and compassion'}.\n\n"
            f"The ruler {ruler} plays a critical role in activating this house's potential. "
            f"Look to {ruler}'s placement in your chart for clues about how smoothly or challengingly these life areas unfold.\n\n"
            f"{ann_summary}\n\n"
        )

        # ACTIONABLE GUIDANCE
        if num == "1":
            advice = "Work on self-improvement, develop a strong sense of identity, and take care of your physical appearance and overall health. Your presence matters."
        elif num == "2":
            advice = "Build your financial security through wise investments and hard work. Develop gratitude for what you have. Family values shape your wealth consciousness."
        elif num == "3":
            advice = "Develop your communication skills and intellectual abilities. Maintain strong relationships with siblings and neighbors. Short travels bring learning."
        elif num == "4":
            advice = "Nurture your home and family relationships. Create a peaceful inner sanctuary through meditation. Resolve ancestral and mother-related patterns."
        elif num == "5":
            advice = "Express your creativity and talents boldly. Develop romantic relationships mindfully. Good timing for children and education. Speculative gains possible but use caution."
        elif num == "6":
            advice = "Maintain physical health through preventive care and discipline. Handle debts systematically. Serve others through your work. Manage conflicts diplomatically."
        elif num == "7":
            advice = "Invest in partnerships and marriage. Develop good public relationships. Be mindful of contracts and agreements. Your partner will reflect your House 7 energies."
        elif num == "8":
            advice = "Embrace transformation and spiritual depth. Explore hidden aspects of yourself. Research and investigation yield rewards. Handle inheritances wisely. Develop occult knowledge if drawn."
        elif num == "9":
            advice = "Pursue higher learning, philosophy, and spiritual knowledge. Take long-distance travels for growth. Connect with mentors and teachers. Develop dharmic purpose."
        elif num == "10":
            advice = "Build a strong, respected career. Work toward authority and public recognition. Your professional reputation is important. Long-term career planning yields success."
        elif num == "11":
            advice = "Cultivate friendships and social networks. Join groups aligned with your values. Make wishes and dreams known to the universe. Elder brother relationships matter."
        elif num == "12":
            advice = "Develop spiritual practices and meditation. Manage expenses through mindfulness. Foreign travel may bring karmic lessons. Introspection and retreat are healing. Work with the subconscious."
        else:
            advice = ann.get("advice", ann.get("remedy", f"Focus on the matters of House {num} with intentional awareness and right action."))

        extended_houses[hk] = {
            "number": num,
            "sign": sign,
            "degree": degree,
            "ruler": ruler,
            "signification": signification,
            "brief": ann_summary,
            "details": ann_details or base_det,
            "detailed_narrative": detailed_narrative,
            "extended_narrative": detailed_narrative,
            "actionable_advice": advice,
            "lifestyle_tips": [
                f"Focus on House {num} themes during transits",
                f"Meditate on your House {num} energies",
                f"Journal about your {signification.lower()} patterns",
                f"Consult the ruling planet ({ruler}) for guidance"
            ]
        }

    return {
        "houses": houses,
        "analysis": analysis,
        "significations": signifs,
        "extended_houses": extended_houses,
        "interpretation": (
            "Your house placements map out the 12 life domains where planetary energies manifest. Each house tells a unique story about different aspects of your journey. "
            "Understanding your houses helps you navigate life with greater wisdom and intention."
        ),
    }


def _build_yogas_analysis(yogas_data: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build yogas analysis section."""
    yogas = yogas_data.get("yogas", {})
    raja = yogas.get("raja_yogas", [])
    dhana = yogas.get("dhana_yogas", [])
    arista = yogas.get("arista_yogas", [])
    other = yogas.get("other_yogas", [])
    
    def enrich_yoga(yoga: dict, yoga_type: str) -> dict:
        """Add detailed narrative and effects to a yoga."""
        name = yoga.get("name", "Unknown")
        effects = yoga.get("effects", [])
        if yoga_type == "raja":
            narrative = f"{name} is a powerful raja yoga conferring leadership and success. Effects: {', '.join(effects[:5]) or 'authority, recognition, career advancement'}. Activation during major dasha of involved planets. Leverage this by taking initiative and pursuing ambitions."
        elif yoga_type == "dhana":
            narrative = f"{name} is a wealth yoga indicating prosperity. Effects: {', '.join(effects[:5]) or 'steady income, investment success, financial growth'}. Active during Jupiter/Venus dasha. Invest wisely and maintain discipline."
        elif yoga_type == "arista":
            narrative = f"{name} requires careful management. Effects: {', '.join(effects[:5]) or 'temporary obstacles, delays, challenges'} can be mitigated through spiritual practice. Focus on resilience and recommended remedies."
        else:
            narrative = f"{name} is a special yoga configuration. Effects: {', '.join(effects[:5])}. Offers unique opportunities and lessons."
        return {
            "name": name,
            "description": yoga.get("description", ""),
            "effects": effects,
            "detailed_narrative": narrative,
            "activation_period": yoga.get("activation_period", "During major planet dasha periods"),
            "spiritual_significance": yoga.get("spiritual", "Offers spiritual lessons and growth"),
            "enhancement_tips": yoga.get("enhancement_tip", ["Regular meditation", "Mantra chanting"]),
            "remedy": yoga.get("remedy", []),
            "positive_aspects": yoga.get("positive_aspects", []),
        }
    
    return {
        "raja_yogas": raja,
        "dhana_yogas": dhana,
        "arista_yogas": arista,
        "other_yogas": other,
        "total_yogas": yogas_data.get("total_yogas", 0),
        "summary": yogas_data.get("yoga_summary", ""),
        "detailed_yogas": {
            "raja": [enrich_yoga(yoga, "raja") for yoga in raja],
            "dhana": [enrich_yoga(yoga, "dhana") for yoga in dhana],
            "arista": [enrich_yoga(yoga, "arista") for yoga in arista],
            "other": [enrich_yoga(yoga, "other") for yoga in other],
        },
    }


def _build_doshas_analysis(doshas_data: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build doshas analysis section with detailed effects and remedies."""
    doshas = doshas_data.get("doshas", {})
    
    def enrich_dosha(name: str, data: dict) -> dict:
        """Add detailed narrative and remedies to a dosha."""
        severity = data.get("severity", "mild")
        effects = data.get("effects", [])
        
        if name.lower() == "mangal":
            narrative = f"Mangal Dosha (Mars affliction) at {severity} level affects marriage and relationships. Key effects: {', '.join(effects[:5]) or 'relationship delays, conflicts, impulsive behavior'}. Remedies include Mars mantra (Om Ang Angarkaya Namaha), wearing red coral, and performing Mars rituals on Tuesdays."
        elif name.lower() == "rahu":
            narrative = f"Rahu Dosha at {severity} level creates illusions and sudden changes. Effects: {', '.join(effects[:5]) or 'confusion, unexpected obstacles, deception'}. Mitigate through Ketu mantras, fasting on Saturdays, and spiritual practices focusing on detachment."
        elif name.lower() == "shani":
            narrative = f"Saturn (Shani) Dosha at {severity} level brings delays and lessons. Effects: {', '.join(effects[:5]) or 'slow progress, obstacles, but also discipline and wisdom'} when harnessed. Remedies: Saturn mantra (Om Shanicharaya Namaha), charitable giving, and service to elders."
        elif name.lower() == "ketu":
            narrative = f"Ketu Dosha at {severity} level causes detachment and spiritual awakening. Effects: {', '.join(effects[:5]) or 'isolation, spiritual inclination, sudden transformations'}. Work with this through meditation, spiritual guidance, and acceptance of karmic lessons."
        else:
            narrative = f"{name} Dosha at {severity} level. Effects: {', '.join(effects[:5])}. Requires focused remedial measures and spiritual practice."
        
        return {
            "name": name,
            "present": data.get("present", False),
            "severity": severity,
            "description": data.get("description", ""),
            "effects": effects,
            "detailed_narrative": narrative,
            "spiritual_significance": data.get("spiritual_significance", "Offers karmic lessons and growth opportunities"),
            "remedies": data.get("remedy", []) if isinstance(data, dict) else [],
            "cancellation_rules": data.get("cancellation_rules", []),
            "positive_aspects": data.get("positive_aspects", []),
            "activation_periods": f"Strongest during {name} dasha periods",
            "lifestyle_changes": [f"Focus on {name.lower()}-related spiritual practices", "Charitable giving", "Mantra recitation"],
        }
    
    active = [enrich_dosha(name, data) for name, data in doshas.items() if data.get("present", False)]
    
    return {
        "doshas": doshas,
        "active_doshas": active,
        "total_doshas": doshas_data.get("total_doshas", 0),
        "summary": doshas_data.get("dosha_summary", ""),
        "detailed_summary": (
            f"Active doshas detected: {len(active)}. " +
            (f"Key focus areas: {', '.join([d['name'] for d in active])}. " if active else "No major doshas present. ") +
            "Each dosha is manageable through targeted remedies and spiritual practices."
        ),
        "remedies": doshas_data.get("remedies", {}),
    }


def _build_career_guidance(predictions: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build career guidance section."""
    career = predictions.get("predictions", {}).get("career", {})
    return {
        "suitable_careers": career.get("suitable_careers", []),
        "growth_potential": career.get("growth_potential", ""),
        "stability": career.get("stability", ""),
        "favorable_period": career.get("favorable_period", ""),
        "challenges": career.get("challenges", ""),
        "advice": career.get("advice", ""),
        "mars_influence": career.get("mars_influence", ""),
        "jupiter_guidance": career.get("jupiter_guidance", ""),
        "saturn_lesson": career.get("saturn_lesson", ""),
    }


def _build_wealth_guidance(predictions: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build wealth guidance section."""
    wealth = predictions.get("predictions", {}).get("wealth", {})
    return {
        "wealth_potential": wealth.get("wealth_potential", ""),
        "investment_advice": wealth.get("investment_advice", ""),
        "favorable_period": wealth.get("favorable_period", ""),
        "caution": wealth.get("caution", ""),
        "savings_advice": wealth.get("savings_advice", ""),
        "wealth_strengths": wealth.get("wealth_strengths", ""),
        "venus_influence": wealth.get("venus_influence", ""),
        "key_mantra": wealth.get("key_mantra", ""),
    }


def _build_marriage_guidance(predictions: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build marriage guidance section."""
    relationships = predictions.get("predictions", {}).get("relationships", {})
    return {
        "compatible_signs": relationships.get("compatible_signs", []),
        "love_potential": relationships.get("love_potential", ""),
        "marriage_timing": relationships.get("marriage_timing", ""),
        "relationship_advice": relationships.get("relationship_advice", ""),
        "challenges": relationships.get("challenges", ""),
        "moon_influence": relationships.get("moon_influence", ""),
        "venus_influence": relationships.get("venus_influence", ""),
        "key_mantra": relationships.get("key_mantra", ""),
    }


def _build_relationship_analysis(predictions: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build relationship analysis section."""
    relationships = predictions.get("predictions", {}).get("relationships", {})
    return {
        "compatible_signs": relationships.get("compatible_signs", []),
        "love_potential": relationships.get("love_potential", ""),
        "relationship_advice": relationships.get("relationship_advice", ""),
        "family_relationships": "Focus on understanding and patience in family matters",
        "friendship": "You attract friends who share your intellectual interests",
        "growth_area": relationships.get("growth_area", ""),
        "moon_influence": relationships.get("moon_influence", ""),
        "key_mantra": relationships.get("key_mantra", ""),
    }


def _build_health_analysis(predictions: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build health analysis section."""
    health = predictions.get("predictions", {}).get("health", {})
    return {
        "vulnerable_areas": health.get("vulnerable_areas", []),
        "health_caution": health.get("health_caution", False),
        "advice": health.get("health_advice", ""),
        "preventive_measures": health.get("preventive_measures", ""),
        "mental_health": health.get("mental_health", ""),
        "saturn_influence": health.get("saturn_influence", ""),
        "mars_influence": health.get("mars_influence", ""),
        "recommended_yoga": health.get("recommended_yoga", ""),
        "diet_advice": health.get("diet_advice", ""),
    }


def _build_spiritual_growth(predictions: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build spiritual growth section."""
    spiritual = predictions.get("predictions", {}).get("spiritual", {})
    return {
        "spiritual_potential": spiritual.get("spiritual_potential", ""),
        "moksha_potential": spiritual.get("moksha_potential", ""),
        "recommended_practices": spiritual.get("recommended_practices", ""),
        "spiritual_growth": spiritual.get("spiritual_growth", ""),
        "advice": spiritual.get("advice", ""),
        "spiritual_lesson": spiritual.get("spiritual_lesson", ""),
        "jupiter_guidance": spiritual.get("jupiter_guidance", ""),
        "ketu_influence": spiritual.get("ketu_influence", ""),
        "recommended_mantra": spiritual.get("recommended_mantra", ""),
    }


def _build_gemstone_suggestions(zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build gemstone suggestions section."""
    gemstones = {
        "Aries": {"gemstone": "Red Coral", "benefits": "Energy, courage, vitality"},
        "Taurus": {"gemstone": "Emerald", "benefits": "Stability, prosperity, peace"},
        "Gemini": {"gemstone": "Emerald", "benefits": "Communication, intelligence, adaptability"},
        "Cancer": {"gemstone": "Pearl", "benefits": "Emotional balance, peace, intuition"},
        "Leo": {"gemstone": "Ruby", "benefits": "Leadership, confidence, success"},
        "Virgo": {"gemstone": "Emerald", "benefits": "Intelligence, analytical ability, health"},
        "Libra": {"gemstone": "Diamond", "benefits": "Harmony, relationships, beauty"},
        "Scorpio": {"gemstone": "Red Coral", "benefits": "Passion, transformation, courage"},
        "Sagittarius": {"gemstone": "Yellow Sapphire", "benefits": "Wisdom, fortune, spirituality"},
        "Capricorn": {"gemstone": "Blue Sapphire", "benefits": "Discipline, success, stability"},
        "Aquarius": {"gemstone": "Blue Sapphire", "benefits": "Innovation, humanitarianism, wisdom"},
        "Pisces": {"gemstone": "Yellow Sapphire", "benefits": "Spirituality, intuition, compassion"},
    }
    
    return gemstones.get(zodiac_sign, {"gemstone": "Pearl", "benefits": "Peace, emotional balance"})


def _build_mantras(zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build mantras section."""
    mantras = {
        "Aries": {"mantra": "Om Ang Angarkaya Namaha", "deity": "Lord Hanuman", "benefits": "Courage and strength"},
        "Taurus": {"mantra": "Om Shukraya Namaha", "deity": "Lord Vishnu", "benefits": "Prosperity and stability"},
        "Gemini": {"mantra": "Om Budhaya Namaha", "deity": "Lord Vishnu", "benefits": "Intelligence and communication"},
        "Cancer": {"mantra": "Om Somaya Namaha", "deity": "Lord Shiva", "benefits": "Peace and emotional balance"},
        "Leo": {"mantra": "Om Suryaya Namaha", "deity": "Lord Sun", "benefits": "Success and leadership"},
        "Virgo": {"mantra": "Om Budhaya Namaha", "deity": "Lord Vishnu", "benefits": "Intelligence and health"},
        "Libra": {"mantra": "Om Shukraya Namaha", "deity": "Goddess Lakshmi", "benefits": "Harmony and relationships"},
        "Scorpio": {"mantra": "Om Ang Angarkaya Namaha", "deity": "Lord Hanuman", "benefits": "Transformation and courage"},
        "Sagittarius": {"mantra": "Om Brihaspataye Namaha", "deity": "Lord Jupiter", "benefits": "Wisdom and fortune"},
        "Capricorn": {"mantra": "Om Shanicharaya Namaha", "deity": "Lord Shani", "benefits": "Discipline and success"},
        "Aquarius": {"mantra": "Om Shanicharaya Namaha", "deity": "Lord Shani", "benefits": "Innovation and wisdom"},
        "Pisces": {"mantra": "Om Brihaspataye Namaha", "deity": "Lord Jupiter", "benefits": "Spirituality and compassion"},
    }
    
    return mantras.get(zodiac_sign, {"mantra": "Om Namah Shivaya", "deity": "Lord Shiva", "benefits": "Peace and liberation"})


def _build_remedies(doshas_data: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build remedies section."""
    remedies = doshas_data.get("remedies", {})
    
    general_remedies = [
        "Regular meditation and yoga",
        "Offer prayers to your ruling planet's deity",
        "Donate to charity according to your capacity",
        "Respect elders and seek their blessings",
        "Maintain purity in thoughts and actions",
    ]
    
    return {
        "dosha_remedies": remedies,
        "general_remedies": general_remedies,
        "lifestyle_recommendations": [
            "Wake up early in the morning",
            "Practice gratitude daily",
            "Maintain a balanced diet",
            "Exercise regularly",
            "Spend time in nature",
        ],
    }


def _build_current_period(predictions: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build current period analysis section."""
    current = predictions.get("predictions", {}).get("current_period", {})
    recommended = current.get("recommended_actions", [])
    return {
        "current_date": current.get("current_date", ""),
        "current_quarter": current.get("current_quarter", ""),
        "period_focus": current.get("period_focus", ""),
        "energy_level": current.get("energy_level", ""),
        "recommended_actions": recommended,
        "summary": (
            f"This period focuses on {current.get('period_focus', 'personal growth')} with {current.get('energy_level', 'balanced')} energy. "
            f"Key actions: {', '.join(recommended)}."
        ),
    }


def _build_five_year_forecast(zodiac_sign: str, language: str, planet_positions: Dict[str, Any] = None) -> Dict[str, Any]:
    """Build detailed 5-year forecast section with yearly breakdowns."""
    current_year = datetime.now().year
    if planet_positions is None:
        planet_positions = {}
    
    # Generate year-wise forecasts with richer content
    yearly_forecasts = {}
    for year_offset in range(5):
        year = current_year + year_offset
        year_num = year_offset + 1
        
        # Determine Jupiter's influence (Jupiter changes signs roughly every 12-13 months)
        jupiter_phase = ["Expansion", "Growth", "Consolidation", "Reflection", "New Cycle"][year_offset % 5]
        
        yearly_forecasts[str(year)] = {
            "year": year,
            "year_number": year_num,
            "overall_theme": f"Year {year_num}: Focus on {jupiter_phase} and personal evolution",
            "career_forecast": {
                "outlook": f"Career growth with new opportunities and increased responsibilities",
                "key_months": f"January-March and September-November are favorable for career moves",
                "challenges": "Mid-year may bring challenges requiring patience and strategic thinking",
                "advice": "Take calculated risks, network actively, and maintain professional excellence",
                "opportunities": ["New projects", "Leadership roles", "Skill development", "Financial growth"],
            },
            "wealth_forecast": {
                "outlook": "Steady financial growth with wise investment opportunities",
                "income_prospects": "Income is likely to increase; diversify investments for long-term security",
                "caution": "Avoid speculative investments; focus on stable, long-term growth",
                "advice": "Plan finances carefully, save regularly, and seek expert advice for investments",
                "auspicious_months": "April, July, November are particularly favorable for financial decisions",
            },
            "relationship_forecast": {
                "outlook": "Relationships deepen; single natives may find meaningful connections",
                "marriage_timing": "Favorable for marriage if planning; January-June are auspicious months",
                "family_harmony": "Family relationships strengthen; avoid major conflicts through communication",
                "advice": "Invest time in relationships; resolve pending issues; show appreciation and care",
                "challenges": "Mid-year may require patience and understanding in relationships",
            },
            "health_forecast": {
                "outlook": "Generally good health; maintain preventive wellness practices",
                "caution_periods": f"May-July may require health monitoring; rest and recovery important",
                "recommendations": ["Regular exercise", "Balanced diet", "Stress management", "Adequate sleep"],
                "seasonal_advice": "Spring: focus on detox; Summer: stay hydrated; Fall: build immunity; Winter: rest",
                "remedies": "Yoga, meditation, and pranayama recommended for holistic wellness",
            },
            "spiritual_forecast": {
                "spiritual_growth": "Year {0} favors spiritual deepening and inner transformation".format(year),
                "recommended_practices": ["Meditation 20-30 min daily", "Mantra chanting", "Charitable giving", "Pilgrimage or spiritual travel"],
                "learning_opportunity": "Focus on karmic lessons; spiritual knowledge yields long-term benefits",
                "deity_focus": f"Worship and connect with {['Ganesh', 'Hanuman', 'Lakshmi', 'Shiva', 'Durga'][year_offset % 5]} for blessings",
                "key_message": "Balance material and spiritual pursuits for holistic well-being",
            },
            "critical_dates": [
                f"New Moon periods: important for new initiatives",
                f"Full Moon periods: completion and reflection time",
                f"Planetary transits in {zodiac_sign}: personal growth periods",
            ],
            "success_mantra": f"Year {year_num}: Stay committed to your goals, maintain faith, and take inspired action towards your dreams.",
        }
    
    return {
        "forecast": generate_5yr_astro_forecast(zodiac_sign, planet_positions, current_year),
        "yearly_forecasts": yearly_forecasts,
        "five_year_summary": (
            f"Over the next five years, {zodiac_sign} natives can expect significant personal and professional growth. "
            f"Leverage Jupiter's favorable transits, address Saturn's lessons, and maintain consistent spiritual practice. "
            f"Key success factors: patience, persistent effort, ethical choices, and faith in the cosmic plan."
        ),
    }


def _build_opportunities(predictions: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build opportunities section."""
    career = predictions.get("predictions", {}).get("career", {})
    wealth = predictions.get("predictions", {}).get("wealth", {})
    relationships = predictions.get("predictions", {}).get("relationships", {})
    spiritual = predictions.get("predictions", {}).get("spiritual", {})
    return {
        "career_opportunities": career.get("suitable_careers", []),
        "financial_opportunities": [wealth.get("investment_advice", "")],
        "relationship_opportunities": relationships.get("compatible_signs", []),
        "spiritual_opportunities": [spiritual.get("recommended_practices", "")],
        "key_opportunity_notes": [
            career.get("favorable_period", ""),
            wealth.get("favorable_period", ""),
            relationships.get("marriage_timing", ""),
            spiritual.get("jupiter_guidance", ""),
        ],
    }


def _build_challenges(doshas_data: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build challenges section."""
    doshas = doshas_data.get("doshas", {})
    active = [
        {
            "name": name,
            "severity": data.get("severity", ""),
            "description": data.get("description", ""),
        }
        for name, data in doshas.items()
        if data.get("present", False)
    ]
    return {
        "potential_challenges": [
            "Periods of uncertainty and confusion",
            "Financial fluctuations",
            "Relationship conflicts",
            "Health issues requiring attention",
            "Career obstacles",
        ],
        "dosha_challenges": active,
        "dosha_names": [name for name, data in doshas.items() if data.get("present", False)],
        "advice": "Face challenges with courage and follow tailored remedies for each active dosha.",
    }


def _build_final_guidance(predictions: Dict[str, Any], doshas_data: Dict[str, Any], zodiac_sign: str, language: str) -> Dict[str, Any]:
    """Build final guidance section."""
    summary = predictions.get("summary", "")
    dosha_summary = doshas_data.get("dosha_summary", "")
    
    return {
        "overall_summary": summary,
        "dosha_summary": dosha_summary,
        "key_takeaways": [
            "Understand your strengths and leverage them",
            "Address your weaknesses through conscious effort",
            "Follow recommended remedies for doshas",
            "Maintain positive attitude and faith",
            "Continue spiritual practices for inner growth",
        ],
        "final_advice": "This astrology report provides insights into your life path. Use this knowledge wisely to make informed decisions and create a fulfilling life. Remember that free will and conscious effort can transform any challenging aspect into an opportunity for growth.",
        "blessing": "May the stars guide you towards happiness, success, and spiritual fulfillment.",
    }
