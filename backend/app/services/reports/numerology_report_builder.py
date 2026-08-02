from datetime import datetime
from typing import Dict, Any

from backend.app.services.numerology.calculator import (
    calculate_life_path,
    calculate_destiny_number,
    calculate_soul_number,
    calculate_personality_number,
    calculate_maturity_number,
    calculate_personal_year,
    calculate_birthday_number,
    calculate_universal_year,
    calculate_personal_year,
    calculate_maturity_number,
    calculate_life_path,
    calculate_birthday_number,
    calculate_universal_year,
)
from backend.app.services.numerology.interpretations import (
    get_life_path_interpretation,
    get_destiny_interpretation,
    get_soul_interpretation,
    get_personality_interpretation,
    get_maturity_interpretation,
    get_personal_year_interpretation,
    get_loshu_interpretation,
)


def build_numerology_report(
    name: str,
    birth_date: str,
    language: str = "en",
) -> Dict[str, Any]:
    """
    Build a complete numerology report with all 38 sections.
    
    Args:
        name: User's name
        birth_date: Birth date in YYYY-MM-DD format
        language: Report language (en, mr, hi, gu, ta, te, kn, bn)
    
    Returns:
        Complete numerology report data
    """
    try:
        dt = datetime.strptime(birth_date, "%Y-%m-%d")
        day = dt.day
        month = dt.month
        year = dt.year
        
        # Calculate all numerology components
        life_path = calculate_life_path(date_str)
        destiny = calculate_destiny_number(name)
        soul = calculate_soul_number(name)
        personality = calculate_personality_number(name)
        maturity = calculate_maturity_number(life_path, destiny)
        personal_year = calculate_personal_year(date_str, datetime.now().year)
        birthday = calculate_birthday_number(date_str)
        universal_year = calculate_universal_year(datetime.now().year)
        loshu = {}  # numerology loshu logic is not currently available in this module
        
        # Build complete report with all 38 sections
        report = {
            # Section 1: Cover Page
            "cover_page": _build_cover_page(name, birth_date, language),
            
            # Section 2: User Information
            "user_information": _build_user_information(name, birth_date),
            
            # Section 3: Life Path Analysis
            "life_path_analysis": _build_life_path_analysis(life_path, language),
            
            # Section 4: Destiny Analysis
            "destiny_analysis": _build_destiny_analysis(destiny, language),
            
            # Section 5: Soul Analysis
            "soul_analysis": _build_soul_analysis(soul, language),
            
            # Section 6: Personality Analysis
            "personality_analysis": _build_personality_analysis(personality, language),
            
            # Section 7: Birthday Number
            "birthday_number": _build_birthday_number(day, language),
            
            # Section 8: Maturity Number
            "maturity_number": _build_maturity_number(maturity, language),
            
            # Section 9: Master Numbers
            "master_numbers": _build_master_numbers(life_path, destiny, soul, personality, language),
            
            # Section 10: Karmic Debt Numbers
            "karmic_debt_numbers": _build_karmic_debt_numbers(karmic_debt, language),
            
            # Section 11: Lo Shu Grid
            "loshu_grid": _build_loshu_grid(loshu, language),
            
            # Section 12: Missing Numbers
            "missing_numbers": _build_missing_numbers(loshu, language),
            
            # Section 13: Repeated Numbers
            "repeated_numbers": _build_repeated_numbers(loshu, language),
            
            # Section 14: Strengths
            "strengths": _build_strengths(life_path, destiny, personality, language),
            
            # Section 15: Weaknesses
            "weaknesses": _build_weaknesses(life_path, destiny, personality, language),
            
            # Section 16: Communication Style
            "communication_style": _build_communication_style(personality, language),
            
            # Section 17: Leadership Style
            "leadership_style": _build_leadership_style(life_path, personality, language),
            
            # Section 18: Career Guidance
            "career_guidance": _build_career_guidance(life_path, destiny, language),
            
            # Section 19: Business Potential
            "business_potential": _build_business_potential(destiny, personality, language),
            
            # Section 20: Financial Outlook
            "financial_outlook": _build_financial_outlook(life_path, destiny, language),
            
            # Section 21: Relationship Analysis
            "relationship_analysis": _build_relationship_analysis(soul, personality, language),
            
            # Section 22: Marriage Guidance
            "marriage_guidance": _build_marriage_guidance(soul, life_path, language),
            
            # Section 23: Health Tendencies
            "health_tendencies": _build_health_tendencies(life_path, language),
            
            # Section 24: Spiritual Growth
            "spiritual_growth": _build_spiritual_growth(soul, maturity, language),
            
            # Section 25: Lucky Numbers
            "lucky_numbers": _build_lucky_numbers(life_path, destiny, soul, personality, language),
            
            # Section 26: Lucky Colors
            "lucky_colors": _build_lucky_colors(life_path, language),
            
            # Section 27: Lucky Days
            "lucky_days": _build_lucky_days(life_path, language),
            
            # Section 28: Lucky Directions
            "lucky_directions": _build_lucky_directions(life_path, language),
            
            # Section 29: Gemstone Recommendations
            "gemstone_recommendations": _build_gemstone_recommendations(life_path, language),
            
            # Section 30: Chakra Guidance
            "chakra_guidance": _build_chakra_guidance(life_path, language),
            
            # Section 31: Personalized Remedies
            "personalized_remedies": _build_personalized_remedies(karmic_debt, language),
            
            # Section 32: Personal Year Analysis
            "personal_year_analysis": _build_personal_year_analysis(personal_year, language),
            
            # Section 33: Current Year Forecast
            "current_year_forecast": _build_current_year_forecast(personal_year, language),
            
            # Section 34: Next 5 Year Forecast
            "five_year_forecast": _build_five_year_forecast(day, month, year, language),
            
            # Section 35: Opportunities
            "opportunities": _build_opportunities(life_path, destiny, language),
            
            # Section 36: Challenges
            "challenges": _build_challenges(karmic_debt, life_path, language),
            
            # Section 37: Action Plan
            "action_plan": _build_action_plan(life_path, destiny, soul, personality, language),
            
            # Section 38: Final Numerology Guidance
            "final_guidance": _build_final_guidance(life_path, destiny, soul, personality, language),
            
            # Metadata
            "metadata": {
                "report_type": "numerology",
                "language": language,
                "generated_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "birth_date": birth_date,
                "name": name,
            },
        }
        
        return report
    except Exception as e:
        return {
            "error": str(e),
            "metadata": {
                "report_type": "numerology",
                "language": language,
                "generated_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            },
        }


def _build_cover_page(name: str, birth_date: str, language: str) -> Dict[str, Any]:
    """Build cover page section."""
    return {
        "title": "Astro Aacharya",
        "subtitle": "Comprehensive Numerology Report",
        "name": name,
        "birth_date": birth_date,
        "report_date": datetime.now().strftime("%Y-%m-%d"),
        "language": language,
    }


def _build_user_information(name: str, birth_date: str) -> Dict[str, Any]:
    """Build user information section."""
    dt = datetime.strptime(birth_date, "%Y-%m-%d")
    return {
        "name": name,
        "birth_date": birth_date,
        "birth_day": dt.day,
        "birth_month": dt.month,
        "birth_year": dt.year,
        "age": (datetime.now() - dt).days // 365,
    }


def _build_life_path_analysis(life_path: int, language: str) -> Dict[str, Any]:
    """Build life path analysis section."""
    interpretation = get_life_path_interpretation(life_path)
    return {
        "life_path_number": life_path,
        "interpretation": interpretation,
        "life_purpose": interpretation.get("life_purpose", ""),
        "challenges": interpretation.get("challenges", []),
        "opportunities": interpretation.get("opportunities", []),
    }


def _build_destiny_analysis(destiny: int, language: str) -> Dict[str, Any]:
    """Build destiny analysis section."""
    interpretation = get_destiny_interpretation(destiny)
    return {
        "destiny_number": destiny,
        "interpretation": interpretation,
        "life_purpose": interpretation.get("life_purpose", ""),
        "talents": interpretation.get("talents", []),
    }


def _build_soul_analysis(soul: int, language: str) -> Dict[str, Any]:
    """Build soul analysis section."""
    interpretation = get_soul_interpretation(soul)
    return {
        "soul_number": soul,
        "interpretation": interpretation,
        "inner_desires": interpretation.get("inner_desires", []),
        "emotional_needs": interpretation.get("emotional_needs", []),
    }


def _build_personality_analysis(personality: int, language: str) -> Dict[str, Any]:
    """Build personality analysis section."""
    interpretation = get_personality_interpretation(personality)
    return {
        "personality_number": personality,
        "interpretation": interpretation,
        "traits": interpretation.get("traits", []),
        "how_others_see_you": interpretation.get("how_others_see_you", ""),
    }


def _build_birthday_number(day: int, language: str) -> Dict[str, Any]:
    """Build birthday number section."""
    return {
        "birthday_number": day,
        "special_talents": f"Your birthday number {day} indicates special talents and abilities",
        "influence": "This number influences your personality and life path",
    }


def _build_maturity_number(maturity: int, language: str) -> Dict[str, Any]:
    """Build maturity number section."""
    interpretation = get_maturity_interpretation(maturity)
    return {
        "maturity_number": maturity,
        "interpretation": interpretation,
        "later_life_focus": interpretation.get("later_life_focus", ""),
    }


def _build_master_numbers(life_path: int, destiny: int, soul: int, personality: int, language: str) -> Dict[str, Any]:
    """Build master numbers section."""
    master_numbers = []
    if life_path in [11, 22, 33]:
        master_numbers.append(f"Life Path {life_path}")
    if destiny in [11, 22, 33]:
        master_numbers.append(f"Destiny {destiny}")
    if soul in [11, 22, 33]:
        master_numbers.append(f"Soul {soul}")
    if personality in [11, 22, 33]:
        master_numbers.append(f"Personality {personality}")
    
    return {
        "master_numbers": master_numbers,
        "significance": "Master numbers indicate higher spiritual potential and greater challenges",
        "interpretation": "Master numbers carry both greater potential and greater responsibility",
    }


def _build_karmic_debt_numbers(karmic_debt: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build karmic debt numbers section."""
    return {
        "karmic_debt_numbers": karmic_debt.get("numbers", []),
        "interpretation": karmic_debt.get("interpretation", ""),
        "lessons": karmic_debt.get("lessons", []),
        "remedies": karmic_debt.get("remedies", []),
    }


def _build_loshu_grid(loshu: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build Lo Shu grid section."""
    return {
        "grid": loshu.get("grid", {}),
        "interpretation": get_loshu_interpretation(loshu),
        "missing_numbers": loshu.get("missing", []),
        "repeated_numbers": loshu.get("repeated", []),
    }


def _build_missing_numbers(loshu: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build missing numbers section."""
    missing = loshu.get("missing", [])
    interpretations = {
        1: "Missing 1: May lack self-confidence and initiative",
        2: "Missing 2: May struggle with partnerships and diplomacy",
        3: "Missing 3: May lack creative expression",
        4: "Missing 4: May struggle with stability and hard work",
        5: "Missing 5: May resist change and adventure",
        6: "Missing 6: May struggle with responsibility and family",
        7: "Missing 7: May lack spiritual inclination",
        8: "Missing 8: May struggle with material success",
        9: "Missing 9: May lack humanitarian perspective",
    }
    
    return {
        "missing_numbers": missing,
        "interpretations": [interpretations.get(n, "") for n in missing],
        "advice": "Focus on developing qualities of missing numbers through conscious effort",
    }


def _build_repeated_numbers(loshu: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build repeated numbers section."""
    repeated = loshu.get("repeated", {})
    return {
        "repeated_numbers": repeated,
        "interpretation": "Repeated numbers indicate amplified qualities and strengths",
        "advice": "Leverage your strong numbers while working on missing ones",
    }


def _build_strengths(life_path: int, destiny: int, personality: int, language: str) -> Dict[str, Any]:
    """Build strengths section."""
    return {
        "life_path_strengths": get_life_path_interpretation(life_path).get("strengths", []),
        "destiny_strengths": get_destiny_interpretation(destiny).get("strengths", []),
        "personality_strengths": get_personality_interpretation(personality).get("strengths", []),
        "overall_strengths": [
            "Unique combination of numbers creates special abilities",
            "Potential for personal growth and achievement",
            "Capacity for spiritual development",
        ],
    }


def _build_weaknesses(life_path: int, destiny: int, personality: int, language: str) -> Dict[str, Any]:
    """Build weaknesses section."""
    return {
        "life_path_weaknesses": get_life_path_interpretation(life_path).get("weaknesses", []),
        "destiny_weaknesses": get_destiny_interpretation(destiny).get("weaknesses", []),
        "personality_weaknesses": get_personality_interpretation(personality).get("weaknesses", []),
        "advice": "Awareness of weaknesses is the first step to overcoming them",
    }


def _build_communication_style(personality: int, language: str) -> Dict[str, Any]:
    """Build communication style section."""
    styles = {
        1: "Direct and confident communication",
        2: "Diplomatic and sensitive communication",
        3: "Expressive and creative communication",
        4: "Practical and structured communication",
        5: "Versatile and adventurous communication",
        6: "Nurturing and responsible communication",
        7: "Analytical and intuitive communication",
        8: "Authoritative and business-oriented communication",
        9: "Inspiring and humanitarian communication",
        11: "Intuitive and visionary communication",
        22: "Practical and visionary communication",
        33: "Compassionate and healing communication",
    }
    
    return {
        "communication_style": styles.get(personality, "Unique communication style"),
        "advice": "Adapt your communication style to different situations and audiences",
    }


def _build_leadership_style(life_path: int, personality: int, language: str) -> Dict[str, Any]:
    """Build leadership style section."""
    return {
        "leadership_potential": "High" if life_path in [1, 8, 11, 22, 33] else "Moderate",
        "leadership_style": get_life_path_interpretation(life_path).get("leadership_style", ""),
        "advice": "Develop leadership skills through practice and mentorship",
    }


def _build_career_guidance(life_path: int, destiny: int, language: str) -> Dict[str, Any]:
    """Build career guidance section."""
    careers = {
        1: ["Leadership", "Entrepreneurship", "Management"],
        2: ["Counseling", "Diplomacy", "Teaching"],
        3: ["Communication", "Arts", "Media"],
        4: ["Engineering", "Administration", "Construction"],
        5: ["Sales", "Travel", "Entertainment"],
        6: ["Healthcare", "Education", "Service"],
        7: ["Research", "Spirituality", "Analysis"],
        8: ["Finance", "Business", "Management"],
        9: ["Humanitarian work", "Teaching", "Arts"],
        11: ["Spiritual leadership", "Counseling", "Innovation"],
        22: ["Large-scale projects", "International business", "Architecture"],
        33: ["Healing", "Teaching", "Humanitarian work"],
    }
    
    return {
        "suitable_careers": careers.get(life_path, careers.get(destiny, ["Various fields"])),
        "career_advice": "Choose a career that aligns with your life purpose",
    }


def _build_business_potential(destiny: int, personality: int, language: str) -> Dict[str, Any]:
    """Build business potential section."""
    return {
        "business_potential": "High" if destiny in [1, 5, 8, 22] else "Moderate",
        "business_advice": get_destiny_interpretation(destiny).get("business_advice", ""),
        "entrepreneurial_traits": get_personality_interpretation(personality).get("entrepreneurial_traits", []),
    }


def _build_financial_outlook(life_path: int, destiny: int, language: str) -> Dict[str, Any]:
    """Build financial outlook section."""
    return {
        "financial_potential": "Strong" if destiny in [8, 22] else "Moderate",
        "investment_advice": "Diversify investments and seek professional advice",
        "savings_habits": "Develop consistent savings habits for long-term security",
    }


def _build_relationship_analysis(soul: int, personality: int, language: str) -> Dict[str, Any]:
    """Build relationship analysis section."""
    return {
        "relationship_needs": get_soul_interpretation(soul).get("relationship_needs", []),
        "compatibility": get_personality_interpretation(personality).get("compatibility", []),
        "relationship_advice": "Understanding your own needs helps in building healthy relationships",
    }


def _build_marriage_guidance(soul: int, life_path: int, language: str) -> Dict[str, Any]:
    """Build marriage guidance section."""
    return {
        "marriage_potential": "Strong" if soul in [2, 6] else "Moderate",
        "ideal_partner": get_soul_interpretation(soul).get("ideal_partner", ""),
        "marriage_advice": "Communication and understanding are key to successful marriage",
    }


def _build_health_tendencies(life_path: int, language: str) -> Dict[str, Any]:
    """Build health tendencies section."""
    health_areas = {
        1: ["Head", "Heart"],
        2: ["Digestive system", "Nervous system"],
        3: ["Respiratory system", "Throat"],
        4: ["Muscles", "Bones"],
        5: ["Nervous system", "Digestive system"],
        6: ["Heart", "Reproductive system"],
        7: ["Nervous system", "Mental health"],
        8: ["Circulatory system", "Bones"],
        9: ["Immune system", "Nervous system"],
        11: ["Nervous system", "Mental health"],
        22: ["Nervous system", "Circulatory system"],
        33: ["Heart", "Immune system"],
    }
    
    return {
        "vulnerable_areas": health_areas.get(life_path, ["General health"]),
        "health_advice": "Regular exercise, balanced diet, and stress management are essential",
    }


def _build_spiritual_growth(soul: int, maturity: int, language: str) -> Dict[str, Any]:
    """Build spiritual growth section."""
    return {
        "spiritual_potential": "High" if soul in [7, 9, 11, 22, 33] else "Moderate",
        "spiritual_path": get_soul_interpretation(soul).get("spiritual_path", ""),
        "practices": ["Meditation", "Mindfulness", "Self-reflection", "Service to others"],
    }


def _build_lucky_numbers(life_path: int, destiny: int, soul: int, personality: int) -> Dict[str, Any]:
    """Build lucky numbers section."""
    return {
        "primary_lucky_number": life_path,
        "secondary_lucky_numbers": [destiny, soul, personality],
        "lucky_dates": [life_path, destiny, soul, personality],
    }


def _build_lucky_colors(life_path: int, language: str) -> Dict[str, Any]:
    """Build lucky colors section."""
    colors = {
        1: ["Red", "Gold"],
        2: ["White", "Silver"],
        3: ["Yellow", "Orange"],
        4: ["Green", "Brown"],
        5: ["Blue", "Gray"],
        6: ["Pink", "Rose"],
        7: ["Violet", "Purple"],
        8: ["Black", "Dark Blue"],
        9: ["All colors", "White"],
        11: ["Silver", "White"],
        22: ["Gold", "White"],
        33: ["Crimson", "White"],
    }
    
    return {
        "lucky_colors": colors.get(life_path, ["Blue", "White"]),
        "usage": "Wear these colors for important events and decisions",
    }


def _build_lucky_days(life_path: int, language: str) -> Dict[str, Any]:
    """Build lucky days section."""
    days = {
        1: [1, 10, 19, 28],
        2: [2, 11, 20, 29],
        3: [3, 12, 21, 30],
        4: [4, 13, 22, 31],
        5: [5, 14, 23],
        6: [6, 15, 24],
        7: [7, 16, 25],
        8: [8, 17, 26],
        9: [9, 18, 27],
        11: [11, 22, 29],
        22: [22, 4, 13],
        33: [3, 12, 21, 30],
    }
    
    return {
        "lucky_days": days.get(life_path, [1, 10, 19, 28]),
        "advice": "Plan important activities on these lucky days",
    }


def _build_lucky_directions(life_path: int, language: str) -> Dict[str, Any]:
    """Build lucky directions section."""
    directions = {
        1: ["East", "South"],
        2: ["North", "West"],
        3: ["East", "North-East"],
        4: ["South", "South-West"],
        5: ["North", "East"],
        6: ["North-West", "South-East"],
        7: ["North", "East"],
        8: ["South", "West"],
        9: ["South-East", "North-West"],
        11: ["East", "North"],
        22: ["South", "West"],
        33: ["All directions"],
    }
    
    return {
        "lucky_directions": directions.get(life_path, ["East", "North"]),
        "advice": "Face these directions for important decisions and activities",
    }


def _build_gemstone_recommendations(life_path: int, language: str) -> Dict[str, Any]:
    """Build gemstone recommendations section."""
    gemstones = {
        1: {"gemstone": "Ruby", "benefits": "Energy, courage, leadership"},
        2: {"gemstone": "Pearl", "benefits": "Peace, emotional balance"},
        3: {"gemstone": "Yellow Sapphire", "benefits": "Wisdom, communication"},
        4: {"gemstone": "Emerald", "benefits": "Stability, prosperity"},
        5: {"gemstone": "Diamond", "benefits": "Clarity, success"},
        6: {"gemstone": "Blue Sapphire", "benefits": "Discipline, relationships"},
        7: {"gemstone": "Amethyst", "benefits": "Spirituality, intuition"},
        8: {"gemstone": "Blue Sapphire", "benefits": "Success, wealth"},
        9: {"gemstone": "Red Coral", "benefits": "Energy, humanitarian work"},
        11: {"gemstone": "Silver", "benefits": "Intuition, spiritual growth"},
        22: {"gemstone": "Gold", "benefits": "Success, manifestation"},
        33: {"gemstone": "Amethyst", "benefits": "Healing, compassion"},
    }
    
    return gemstones.get(life_path, {"gemstone": "Crystal", "benefits": "General benefits"})


def _build_chakra_guidance(life_path: int, language: str) -> Dict[str, Any]:
    """Build chakra guidance section."""
    chakras = {
        1: {"chakra": "Root Chakra", "location": "Base of spine"},
        2: {"chakra": "Sacral Chakra", "location": "Lower abdomen"},
        3: {"chakra": "Solar Plexus", "location": "Upper abdomen"},
        4: {"chakra": "Heart Chakra", "location": "Center of chest"},
        5: {"chakra": "Throat Chakra", "location": "Throat"},
        6: {"chakra": "Third Eye", "location": "Forehead"},
        7: {"chakra": "Crown Chakra", "location": "Top of head"},
        8: {"chakra": "Root Chakra", "location": "Base of spine"},
        9: {"chakra": "Crown Chakra", "location": "Top of head"},
        11: {"chakra": "Crown Chakra", "location": "Top of head"},
        22: {"chakra": "Root and Crown", "location": "Base and top"},
        33: {"chakra": "Heart Chakra", "location": "Center of chest"},
    }
    
    return chakras.get(life_path, {"chakra": "All Chakras", "location": "Throughout body"})


def _build_personalized_remedies(karmic_debt: Dict[str, Any], language: str) -> Dict[str, Any]:
    """Build personalized remedies section."""
    return {
        "karmic_remedies": karmic_debt.get("remedies", []),
        "general_remedies": [
            "Practice meditation daily",
            "Perform acts of charity",
            "Speak truth and practice honesty",
            "Respect elders and seek blessings",
            "Maintain purity in thoughts and actions",
        ],
    }


def _build_personal_year_analysis(personal_year: int, language: str) -> Dict[str, Any]:
    """Build personal year analysis section."""
    interpretation = get_personal_year_interpretation(personal_year)
    return {
        "personal_year_number": personal_year,
        "interpretation": interpretation,
        "theme": interpretation.get("theme", ""),
        "focus_areas": interpretation.get("focus_areas", []),
    }


def _build_current_year_forecast(personal_year: int, language: str) -> Dict[str, Any]:
    """Build current year forecast section."""
    interpretation = get_personal_year_interpretation(personal_year)
    return {
        "year": datetime.now().year,
        "personal_year": personal_year,
        "forecast": interpretation.get("forecast", ""),
        "opportunities": interpretation.get("opportunities", []),
        "challenges": interpretation.get("challenges", []),
    }


def _build_five_year_forecast(day: int, month: int, year: int, language: str) -> Dict[str, Any]:
    """Build 5-year forecast section."""
    current_year = datetime.now().year
    forecast = []
    
    for i in range(5):
        forecast_year = current_year + i
        personal_year = calculate_personal_year(day, month, year, forecast_year)
        interpretation = get_personal_year_interpretation(personal_year)
        
        forecast.append({
            "year": forecast_year,
            "personal_year": personal_year,
            "theme": interpretation.get("theme", ""),
            "forecast": interpretation.get("forecast", ""),
        })
    
    return {"forecast": forecast}


def _build_opportunities(life_path: int, destiny: int, language: str) -> Dict[str, Any]:
    """Build opportunities section."""
    return {
        "career_opportunities": get_life_path_interpretation(life_path).get("opportunities", []),
        "personal_growth_opportunities": get_destiny_interpretation(destiny).get("opportunities", []),
        "spiritual_opportunities": ["Meditation", "Self-reflection", "Service"],
    }


def _build_challenges(karmic_debt: Dict[str, Any], life_path: int, language: str) -> Dict[str, Any]:
    """Build challenges section."""
    return {
        "karmic_challenges": karmic_debt.get("lessons", []),
        "life_path_challenges": get_life_path_interpretation(life_path).get("challenges", []),
        "advice": "Face challenges with courage and use them as growth opportunities",
    }


def _build_action_plan(life_path: int, destiny: int, soul: int, personality: int, language: str) -> Dict[str, Any]:
    """Build action plan section."""
    return {
        "short_term_goals": [
            "Develop your strengths",
            "Address your weaknesses",
            "Practice regular meditation",
            "Maintain positive attitude",
        ],
        "long_term_goals": [
            "Align career with life purpose",
            "Build meaningful relationships",
            "Achieve spiritual growth",
            "Create lasting legacy",
        ],
        "daily_practices": [
            "Morning meditation",
            "Gratitude journaling",
            "Affirmations",
            "Mindful living",
        ],
    }


def _build_final_guidance(life_path: int, destiny: int, soul: int, personality: int, language: str) -> Dict[str, Any]:
    """Build final guidance section."""
    return {
        "summary": f"Your Life Path {life_path} indicates {get_life_path_interpretation(life_path).get('life_purpose', '')}",
        "key_insights": [
            f"Life Path {life_path}: Your core purpose and direction",
            f"Destiny {destiny}: Your ultimate goals and achievements",
            f"Soul {soul}: Your inner desires and emotional needs",
            f"Personality {personality}: How others perceive you",
        ],
        "final_advice": "Use this numerology report as a guide for self-discovery and personal growth. Remember that numbers indicate potential, but your choices and actions determine your destiny. Stay true to your authentic self and pursue your life purpose with dedication and courage.",
        "blessing": "May your journey be filled with wisdom, growth, and fulfillment.",
    }
