from datetime import datetime, timedelta
from typing import Dict, Any, List


def generate_predictions(
    zodiac_sign: str,
    ascendant: str,
    moon_sign: str,
    planet_positions: Dict[str, Dict[str, Any]],
    current_date: str
) -> Dict[str, Any]:
    """
    Generate astrology predictions based on birth chart and current planetary positions.
    
    Note: This is a simplified prediction system. For production use, integrate with
    proper ephemeris data and transit calculations.
    """
    try:
        dt = datetime.strptime(current_date, "%Y-%m-%d")
        
        predictions = {
            "career": _generate_career_predictions(zodiac_sign, ascendant, planet_positions),
            "wealth": _generate_wealth_predictions(zodiac_sign, moon_sign, planet_positions),
            "relationships": _generate_relationship_predictions(zodiac_sign, moon_sign, planet_positions),
            "health": _generate_health_predictions(zodiac_sign, planet_positions),
            "spiritual": _generate_spiritual_predictions(zodiac_sign, planet_positions),
            "yearly_forecast": _generate_yearly_forecast(zodiac_sign, dt.year),
            "monthly_forecast": _generate_monthly_forecast(zodiac_sign, dt.month, dt.year),
            "current_period": _generate_current_period_analysis(zodiac_sign, dt),
        }
        
        return {
            "predictions": predictions,
            "prediction_date": current_date,
            "summary": _generate_prediction_summary(predictions),
        }
    except Exception as e:
        return {
            "predictions": {},
            "prediction_date": current_date,
            "summary": "",
            "error": str(e),
        }


def _generate_career_predictions(zodiac_sign: str, ascendant: str, planet_positions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    career_fields = {
        "Aries": ["Military", "Sports", "Leadership roles", "Entrepreneurship"],
        "Taurus": ["Banking", "Real estate", "Agriculture", "Arts"],
        "Gemini": ["Communication", "Journalism", "Teaching", "Sales"],
        "Cancer": ["Healthcare", "Hospitality", "Real estate", "Counseling"],
        "Leo": ["Entertainment", "Management", "Politics", "Creative fields"],
        "Virgo": ["Healthcare", "Analysis", "Writing", "Service industry"],
        "Libra": ["Law", "Diplomacy", "Arts", "Fashion"],
        "Scorpio": ["Research", "Medicine", "Psychology", "Investigation"],
        "Sagittarius": ["Education", "Travel", "Publishing", "Philosophy"],
        "Capricorn": ["Administration", "Engineering", "Finance", "Management"],
        "Aquarius": ["Technology", "Humanitarian work", "Science", "Innovation"],
        "Pisces": ["Arts", "Spirituality", "Healing", "Creative fields"],
    }
    _career_advice = {
        "Aries":       "Your leadership energy and passion drive you forward in any field. Taking initiative on new projects is natural for you.",
        "Taurus":      "Your reliability, persistence and practicality give you long-term career success. Financial management is your strength.",
        "Gemini":      "Your communication and versatility open doors in many sectors. Media, education and commerce hold special opportunities.",
        "Cancer":      "Your empathy and nurturing instincts make you successful in healthcare and counseling.",
        "Leo":         "Your charismatic presence and creativity make you shine in entertainment, leadership and public life.",
        "Virgo":       "Your analytical ability, attention to detail and service ethic make you excel in healthcare and research.",
        "Libra":       "Your diplomacy, sense of justice and artistic talent lead you to success in law, mediation and creative fields.",
        "Scorpio":     "Your investigative drive, focus and capacity for transformation make you excel in medicine, psychology and research.",
        "Sagittarius": "Your philosophical outlook, love of learning and adventurous spirit lead to success in education, travel and publishing.",
        "Capricorn":   "Your discipline, ambition and long-term vision make you outstanding in administration, finance and management.",
        "Aquarius":    "Your innovative thinking and humanitarian values lead to success in technology, science and social enterprise.",
        "Pisces":      "Your compassion, creativity and intuition bring success in arts, healing and spiritual fields.",
    }
    _career_challenges = {
        "Aries":       "Impatience and impulsive decisions can hinder progress. Practising patience with colleagues and superiors is key.",
        "Taurus":      "Resistance to change and stubbornness can create career obstacles. Stay open to learning new skills.",
        "Gemini":      "Scattered focus and inability to stay on one subject can slow progress. Staying committed to a single goal is essential.",
        "Cancer":      "Emotional decision-making and over-sensitivity at work can cause problems. Maintaining professionalism is important.",
        "Leo":         "Ego and expecting constant praise can hinder collaboration. Working effectively as a team player is vital.",
        "Virgo":       "Perfectionism and excessive criticism can create team problems. Accepting that good is sometimes good enough helps.",
        "Libra":       "Indecisiveness and conflict-avoidance can make important decisions difficult. Developing assertiveness is key.",
        "Scorpio":     "Excessive secrecy and need to control can hinder collaboration. Openness with trusted colleagues helps.",
        "Sagittarius": "Fear of commitment and over-optimism can lead to major decisions without proper preparation.",
        "Capricorn":   "Overworking and neglecting social aspects can be counterproductive long-term.",
        "Aquarius":    "Rebellious tendencies and difficulty adapting to established systems can create career friction.",
        "Pisces":      "Escapism and lack of boundaries can hinder professional responsibilities. Grounding practices help.",
    }
    jh = planet_positions.get("Jupiter", {}).get("house", 0)
    sh = planet_positions.get("Saturn", {}).get("house", 0)
    mh = planet_positions.get("Mars", {}).get("house", 0)
    return {
        "suitable_careers":  career_fields.get(zodiac_sign, []),
        "growth_potential":  "High" if jh in [1, 5, 9, 11] else "Moderate",
        "stability":         "Strong" if sh in [1, 4, 7, 10] else "Moderate",
        "favorable_period":  "Next 6 months show positive career growth. Jupiter's influence may bring new opportunities.",
        "challenges":        _career_challenges.get(zodiac_sign, "Focus on patience and persistence."),
        "advice":            _career_advice.get(zodiac_sign, "Leverage your natural strengths and seek mentorship."),
        "mars_influence":    f"Mars in House {mh} indicates " + ("high action energy and drive." if mh in [1, 3, 6, 10, 11] else "a need to manage energy carefully."),
        "jupiter_guidance":  f"Jupiter in House {jh} indicates " + ("an excellent period for career advancement." if jh in [1, 5, 9, 11] else "steady effort will eventually yield rewards."),
        "saturn_lesson":     f"Saturn in House {sh} indicates " + ("stability and discipline in work will be rewarding." if sh in [3, 6, 10, 11] else "hard work and patience are required."),
        "key_mantra":        "Keep your efforts consistent — success is the fruit of time.",
    }


def _generate_wealth_predictions(zodiac_sign: str, moon_sign: str, planet_positions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    investment_advice = {
        "Aries":       "Aggressive investments in growth sectors suit your risk appetite.",
        "Taurus":      "Stable investments in real estate and blue-chip stocks align with your nature.",
        "Gemini":      "A diversified portfolio with trading opportunities keeps your interest.",
        "Cancer":      "Safe investments with a focus on property provide emotional security.",
        "Leo":         "Investments in luxury goods, entertainment and creative industries.",
        "Virgo":       "Conservative investments with detailed analysis and careful screening.",
        "Libra":       "A balanced portfolio with a focus on partnerships and joint ventures.",
        "Scorpio":     "Strategic long-term investments and research-driven decisions.",
        "Sagittarius": "International investments and carefully evaluated speculative opportunities.",
        "Capricorn":   "Conservative investments with steady, reliable growth over time.",
        "Aquarius":    "Innovative investments in technology, startups and social enterprises.",
        "Pisces":      "Intuitive investment decisions guided by research and professional advice.",
    }
    _wealth_strengths = {
        "Aries":       "Entrepreneurial spirit, bold investments and quick decision-making drive financial success.",
        "Taurus":      "Real estate, long-term savings and practical financial planning are your strengths.",
        "Gemini":      "Commerce, information technology and multiple income streams suit you well.",
        "Cancer":      "Property, food industry and care services offer strong financial growth.",
        "Leo":         "Creative industries, entertainment and leadership roles bring good income.",
        "Virgo":       "Healthcare, analysis and service sectors provide stable financial progress.",
        "Libra":       "Art, fashion, law and partnership businesses bring financial success.",
        "Scorpio":     "Research, finance and inherited wealth offer financial gains.",
        "Sagittarius": "Education, publishing and international trade bring financial opportunities.",
        "Capricorn":   "Management, real estate and long-term investments bring success.",
        "Aquarius":    "Technology, startups and social enterprises build wealth.",
        "Pisces":      "Arts, spiritual services, healing and creative fields bring financial growth.",
    }
    _savings_advice = {
        "Aries":       "Avoid impulsive spending. Build an emergency fund and set aside a fixed monthly amount.",
        "Taurus":      "Long-term investments are your best option. Consider gold, property or fixed deposits.",
        "Gemini":      "Create multiple income streams. Avoid putting all your money in one place.",
        "Cancer":      "Home and family-related investments give you satisfaction. Consider property purchase.",
        "Leo":         "Control luxury spending. Invest in creative industries.",
        "Virgo":       "Keep a detailed budget and track expenses. Health investment is beneficial.",
        "Libra":       "Use legal contracts in business partnerships. Build a balanced portfolio.",
        "Scorpio":     "Practise patience in long-term investments. Plan inheritance and insurance carefully.",
        "Sagittarius": "Research thoroughly before international investments. Avoid high-risk speculation.",
        "Capricorn":   "Systematic saving and disciplined investing are your strengths. Start retirement planning early.",
        "Aquarius":    "Consider tech startups and social enterprise investments.",
        "Pisces":      "Seek a financial advisor's guidance. Avoid emotionally-driven spending.",
    }
    vh = planet_positions.get("Venus", {}).get("house", 0)
    jh = planet_positions.get("Jupiter", {}).get("house", 0)
    sh = planet_positions.get("Saturn", {}).get("house", 0)
    return {
        "wealth_potential":   "High" if vh in [2, 5, 9, 11] else "Moderate",
        "investment_advice":  investment_advice.get(zodiac_sign, "Maintain a diversified investment portfolio."),
        "wealth_strengths":   _wealth_strengths.get(zodiac_sign, "Identify and leverage your sector strengths."),
        "savings_advice":     _savings_advice.get(zodiac_sign, "Maintain an emergency fund and regular savings."),
        "favorable_period":   f"Jupiter in House {jh} " + ("indicates an excellent financial period." if jh in [2, 5, 9, 11] else "suggests steady financial effort is needed."),
        "caution":            "Avoid impulsive financial decisions. " + (f"Saturn in House {sh} advises careful expense management." if sh in [8, 12] else f"Saturn in House {sh} rewards financial discipline."),
        "venus_influence":    f"Venus in House {vh} " + ("signals financial prosperity and abundance." if vh in [2, 5, 9, 11] else "calls for careful financial planning."),
        "key_mantra":         "Earning money is hard — but smart planning makes keeping it simple.",
    }


def _generate_relationship_predictions(zodiac_sign: str, moon_sign: str, planet_positions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    compatibility_signs = {
        "Aries": ["Leo", "Sagittarius", "Gemini"],
        "Taurus": ["Virgo", "Capricorn", "Cancer"],
        "Gemini": ["Libra", "Aquarius", "Aries"],
        "Cancer": ["Scorpio", "Pisces", "Taurus"],
        "Leo": ["Aries", "Sagittarius", "Gemini"],
        "Virgo": ["Taurus", "Capricorn", "Cancer"],
        "Libra": ["Gemini", "Aquarius", "Leo"],
        "Scorpio": ["Cancer", "Pisces", "Virgo"],
        "Sagittarius": ["Aries", "Leo", "Libra"],
        "Capricorn": ["Taurus", "Virgo", "Scorpio"],
        "Aquarius": ["Gemini", "Libra", "Sagittarius"],
        "Pisces": ["Cancer", "Scorpio", "Taurus"],
    }
    _rel_style = {
        "Aries":       "You are enthusiastic and initiative-taking in love. Honesty and directness are important to you in relationships.",
        "Taurus":      "You build trust slowly but are deeply loyal. A stable, long-term relationship is what you seek.",
        "Gemini":      "Intellectual connection and lively conversation are essential for you. Monotonous relationships feel stifling.",
        "Cancer":      "You give yourself completely in relationships. Emotional security and home-like warmth are what you need.",
        "Leo":         "You are generous and passionate in love. You do everything to make your partner feel special.",
        "Virgo":       "You express love through service and thoughtful care. Perfectionism can sometimes create relationship tension.",
        "Libra":       "A balanced and harmonious relationship is your ideal. Compromise comes naturally to you.",
        "Scorpio":     "You are completely committed in relationships. A deep, trust-based bond is what you need.",
        "Sagittarius": "Freedom and adventure in a relationship attract you most. A partner who is also your best friend is your dream.",
        "Capricorn":   "Serious, long-term commitment appeals to you. Practical love is your hallmark.",
        "Aquarius":    "A relationship built on friendship and shared ideals is what you need. Emotional closeness can sometimes feel challenging.",
        "Pisces":      "A dreamy, spiritually connected partnership is your deepest aspiration.",
    }
    _rel_growth = {
        "Aries":       "Learning to balance independence with togetherness will deepen your relationships.",
        "Taurus":      "Accepting change and giving your partner space to grow will strengthen the bond.",
        "Gemini":      "Developing emotional depth and maintaining long-term commitment is your key growth area.",
        "Cancer":      "Releasing past wounds and extending full trust to your partner will elevate your love life.",
        "Leo":         "Cultivating humility and giving your partner equal standing will make love more beautiful.",
        "Virgo":       "Lowering the bar for perfection and accepting your partner as they are strengthens the relationship.",
        "Libra":       "Expressing your own needs and finding the courage to say no creates healthier balance.",
        "Scorpio":     "Releasing control and extending full trust is the pathway to profound love.",
        "Sagittarius": "Embracing commitment and living fully in the present makes relationships more meaningful.",
        "Capricorn":   "Learning to express emotions and balancing work with love elevates your relationship.",
        "Aquarius":    "Embracing emotional closeness and valuing your partner's feelings deepens the bond.",
        "Pisces":      "Setting practical boundaries and avoiding self-dissolution keeps the relationship healthy.",
    }
    vh = planet_positions.get("Venus", {}).get("house", 0)
    mh = planet_positions.get("Moon", {}).get("house", 0)
    return {
        "compatible_signs":    compatibility_signs.get(zodiac_sign, []),
        "love_potential":      "Strong" if vh in [1, 5, 7, 11] else "Moderate",
        "relationship_style":  _rel_style.get(zodiac_sign, "A balanced and honest relationship is ideal for you."),
        "growth_area":         _rel_growth.get(zodiac_sign, "Focus on communication and deeper understanding."),
        "marriage_timing":     f"Favorable period in next 1-2 years. Venus is in House {vh}.",
        "relationship_advice": "Communication, trust and mutual respect are the pillars of a healthy relationship.",
        "challenges":          "Balancing personal space with togetherness is important for all signs.",
        "moon_influence":      f"Moon in House {mh} indicates " + ("an emotionally rich and deep inner life." if mh in [1, 4, 7, 11] else "working on emotional stability is beneficial."),
        "venus_influence":     f"Venus in House {vh} indicates " + ("love and relationships are in a favourable phase." if vh in [1, 5, 7, 11] else "some patience may be needed before love blossoms."),
        "key_mantra":          "True love is accepting each other exactly as you are.",
    }


def _generate_health_predictions(zodiac_sign: str, planet_positions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    body_parts = {
        "Aries": ["Head", "Brain", "Eyes"],
        "Taurus": ["Throat", "Neck", "Thyroid"],
        "Gemini": ["Lungs", "Arms", "Shoulders"],
        "Cancer": ["Chest", "Stomach", "Digestive system"],
        "Leo": ["Heart", "Spine", "Upper back"],
        "Virgo": ["Intestines", "Nervous system", "Digestion"],
        "Libra": ["Kidneys", "Lower back", "Bladder"],
        "Scorpio": ["Reproductive system", "Excretory system"],
        "Sagittarius": ["Hips", "Thighs", "Liver"],
        "Capricorn": ["Bones", "Knees", "Skin"],
        "Aquarius": ["Circulatory system", "Ankles", "Calves"],
        "Pisces": ["Feet", "Immune system", "Lymphatic system"],
    }
    _health_advice = {
        "Aries":       "Monitor blood pressure and head area. Regular exercise is essential. Anger management and meditation keep you well.",
        "Taurus":      "Have regular throat and thyroid checks. A balanced diet and comfortable lifestyle are ideal for you.",
        "Gemini":      "Care for your nervous system and lungs. Meditation and breathing exercises are particularly beneficial.",
        "Cancer":      "Pay special attention to the digestive system and emotional health. Stress management and nutritious food are important.",
        "Leo":         "Care for your heart and spine. Regular cardio exercise and creative activities improve health.",
        "Virgo":       "Focus on the digestive and nervous systems. Use meditation and mindfulness to reduce perfectionism-related stress.",
        "Libra":       "Look after your kidneys and lower back. A balanced diet and adequate hydration are essential.",
        "Scorpio":     "Attend to the reproductive system and emotional health. Deep breathing and meditation are especially beneficial.",
        "Sagittarius": "Care for your hips, thighs and liver. An active lifestyle and outdoor activities keep you healthy.",
        "Capricorn":   "Give regular care to bones, knees and teeth. Maintaining a disciplined diet and exercise routine is essential.",
        "Aquarius":    "Watch the circulatory and nervous systems. Group activities and mental stimulation are important for health.",
        "Pisces":      "Care for your feet and immune system. Spiritual practice and emotional boundaries help you stay healthy.",
    }
    _preventive = {
        "Aries":       "Annual blood pressure, eye and blood tests are recommended.",
        "Taurus":      "Annual thyroid, dental and neck check-ups are advised.",
        "Gemini":      "Lung, respiratory and nervous system screening is recommended.",
        "Cancer":      "Digestive system, chest and blood sugar checks are important.",
        "Leo":         "Heart check-up, ECG and spinal examination are recommended.",
        "Virgo":       "Intestinal, digestive and nervous system screening is advised.",
        "Libra":       "Kidney, back and bladder tests are recommended.",
        "Scorpio":     "Reproductive system, hormone and blood tests are advised.",
        "Sagittarius": "Liver, hip and blood sugar checks are recommended.",
        "Capricorn":   "Bone density, knee and skin examinations are recommended.",
        "Aquarius":    "Circulatory, ECG and pulse checks are advised.",
        "Pisces":      "Immune system, feet and lymphatic system checks are recommended.",
    }
    sh = planet_positions.get("Saturn", {}).get("house", 0)
    mh = planet_positions.get("Mars", {}).get("house", 0)
    caution = sh in [6, 8, 12]
    return {
        "vulnerable_areas":    body_parts.get(zodiac_sign, []),
        "health_caution":      caution,
        "health_advice":       _health_advice.get(zodiac_sign, "Regular exercise and a balanced diet are recommended."),
        "preventive_measures": _preventive.get(zodiac_sign, "Annual health check-ups are recommended."),
        "mental_health":       "Regular meditation, pranayama and stress management practice keeps mental health excellent.",
        "saturn_influence":    f"Saturn in House {sh} " + ("calls for special attention to health." if caution else "indicates health is likely to remain stable."),
        "mars_influence":      f"Mars in House {mh} " + ("indicates high physical energy." if mh in [1, 3, 6, 10] else "calls for careful management of physical energy."),
        "recommended_yoga":    "Choose yoga and pranayama suited to your sign. Daily meditation is invaluable for mental health.",
        "diet_advice":         "Include fresh, sattvic and balanced food in your diet. Avoid junk food and excessively spicy meals.",
        "key_mantra":          "Health is real wealth — take care of it today.",
    }


def _generate_spiritual_predictions(zodiac_sign: str, planet_positions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    spiritual_practices = {
        "Aries":       "Meditation on the fire element, physical yoga and sun worship",
        "Taurus":      "Mantra chanting, grounding practices and nature immersion",
        "Gemini":      "Study of scriptures, journaling and breath work",
        "Cancer":      "Devotional practices, moon rituals and ancestral prayers",
        "Leo":         "Heart-centred meditation, creative visualisation and service",
        "Virgo":       "Selfless service (seva), Ayurvedic practices and detailed study of philosophy",
        "Libra":       "Balance and harmony meditation, partner yoga and sacred art",
        "Scorpio":     "Intensive meditation, shadow work and transformational practices",
        "Sagittarius": "Pilgrimage, philosophical discourse and seeking higher teachings",
        "Capricorn":   "Traditional and disciplined practice, karma yoga and structured meditation",
        "Aquarius":    "Group meditation, humanitarian service and cosmic consciousness",
        "Pisces":      "Devotion, prayer, dream journaling and surrender",
    }
    _spiritual_lessons = {
        "Aries":       "Seeking the divine through action and courage is your path. Bravery, initiative and service are your spiritual tools.",
        "Taurus":      "Experiencing the divine through nature, beauty and simple gratitude is your spiritual path.",
        "Gemini":      "Knowledge, communication and the exchange of ideas is your spiritual practice. Curiosity is your spiritual gift.",
        "Cancer":      "Devotion, nurturing and serving family is your spiritual karma. Lunar worship brings you peace.",
        "Leo":         "Creativity, generosity and spreading love is your spiritual work. Heart-centred practice is best for you.",
        "Virgo":       "Selfless service, purity and humility are your spiritual virtues. 'Service is worship' is your guiding principle.",
        "Libra":       "Experiencing the divine through justice, balance and beauty is your path.",
        "Scorpio":     "Deep contemplation on death, rebirth and transformation is your spiritual path. A natural draw to mystical sciences.",
        "Sagittarius": "Seeking truth, philosophy and pilgrimage is your spiritual journey. 'Knowledge is the highest worship.'",
        "Capricorn":   "Karma, duty and disciplined practice are your spiritual foundations.",
        "Aquarius":    "Service to humanity and social justice is your spiritual path. Universal brotherhood is your goal.",
        "Pisces":      "Devotion, surrender and compassion are your spiritual essence. Merging with the universe is your ultimate aim.",
    }
    jh = planet_positions.get("Jupiter", {}).get("house", 0)
    kh = planet_positions.get("Ketu",    {}).get("house", 0)
    return {
        "spiritual_potential":    "High" if jh in [1, 5, 9, 12] else "Moderate",
        "moksha_potential":        "Strong" if kh in [12] else "Moderate",
        "recommended_practices":  spiritual_practices.get(zodiac_sign, "Meditation and mindfulness"),
        "spiritual_lesson":        _spiritual_lessons.get(zodiac_sign, "Continue the journey of seeking inner peace."),
        "spiritual_growth":        "Gradual but certain progress with consistent, sincere practice.",
        "advice":                  "Follow your inner guidance and intuition — they never mislead you.",
        "jupiter_guidance":        f"Jupiter in House {jh} " + ("is an exceptionally favourable time for spiritual progress." if jh in [1, 5, 9, 12] else "encourages keeping spiritual practice consistent."),
        "ketu_influence":          f"Ketu in House {kh} " + ("signals a strong pull toward liberation and spiritual depth." if kh in [12, 9] else "invites detachment and inner enquiry."),
        "recommended_mantra":      "Chanting your planetary mantra, Gayatri Mantra or your chosen deity's mantra daily is most effective.",
        "key_mantra":              "Every breath is an opportunity — living with awareness is the highest spiritual practice.",
    }


def _generate_yearly_forecast(zodiac_sign: str, year: int) -> Dict[str, Any]:
    """Generate yearly forecast."""
    # Simplified yearly forecast based on zodiac sign
    yearly_themes = {
        "Aries": "Year of new beginnings and leadership opportunities",
        "Taurus": "Year of stability and financial growth",
        "Gemini": "Year of communication and networking",
        "Cancer": "Year of emotional growth and family focus",
        "Leo": "Year of creativity and recognition",
        "Virgo": "Year of service and health improvement",
        "Libra": "Year of partnerships and balance",
        "Scorpio": "Year of transformation and deep insights",
        "Sagittarius": "Year of expansion and adventure",
        "Capricorn": "Year of achievement and career success",
        "Aquarius": "Year of innovation and social connections",
        "Pisces": "Year of spiritual growth and intuition",
    }
    
    return {
        "year": year,
        "theme": yearly_themes.get(zodiac_sign, "Year of growth and opportunities"),
        "favorable_months": [3, 6, 9, 12],
        "challenging_months": [1, 5, 8],
        "key_focus_areas": ["Career", "Relationships", "Health", "Finance"],
        "overall_rating": "Positive",
    }


def _generate_monthly_forecast(zodiac_sign: str, month: int, year: int) -> Dict[str, Any]:
    """Generate monthly forecast."""
    monthly_advice = {
        1: "Focus on new beginnings and setting goals",
        2: "Work on relationships and partnerships",
        3: "Take initiative on career opportunities",
        4: "Focus on stability and financial planning",
        5: "Communication and networking are highlighted",
        6: "Focus on health and service to others",
        7: "Relationships and partnerships are favored",
        8: "Deep transformation and introspection",
        9: "Expansion and learning opportunities",
        10: "Career achievements and recognition",
        11: "Social connections and networking",
        12: "Reflection and planning for next year",
    }
    
    return {
        "month": month,
        "year": year,
        "advice": monthly_advice.get(month, "Stay balanced and focused"),
        "favorable_days": [5, 10, 15, 20, 25],
        "challenges": "Minor obstacles may arise mid-month",
        "opportunities": "New opportunities towards month-end",
    }


def _generate_current_period_analysis(zodiac_sign: str, current_date: datetime) -> Dict[str, Any]:
    """Generate current period analysis."""
    current_month = current_date.month
    current_quarter = (current_month - 1) // 3 + 1
    
    return {
        "current_date": current_date.strftime("%Y-%m-%d"),
        "current_quarter": f"Q{current_quarter}",
        "period_focus": _get_quarter_focus(current_quarter),
        "energy_level": "High",
        "recommended_actions": [
            "Set clear goals",
            "Maintain work-life balance",
            "Focus on health and wellness",
            "Nurture relationships",
            "Continue spiritual practices",
        ],
    }


def _get_quarter_focus(quarter: int) -> str:
    """Get the focus area for a quarter."""
    focus_areas = {
        1: "New beginnings and goal setting",
        2: "Growth and expansion",
        3: "Harvest and achievements",
        4: "Reflection and planning",
    }
    return focus_areas.get(quarter, "")


def _generate_prediction_summary(predictions: Dict[str, Any]) -> str:
    """Generate a summary of all predictions."""
    career = predictions["career"]["growth_potential"]
    wealth = predictions["wealth"]["wealth_potential"]
    love = predictions["relationships"]["love_potential"]
    health = predictions["health"]["health_caution"]
    
    summary = (
        f"Career potential: {career}. "
        f"Wealth potential: {wealth}. "
        f"Love potential: {love}. "
        f"Health caution required: {'Yes' if health else 'No'}. "
        f"Overall, this is a favorable period for growth and progress."
    )
    
    return summary


# ── 5-Year Astrology Forecast ─────────────────────────────────────────────────

_YEARLY_CAREER = {
    "Aries":       ["Focus on leadership roles and new projects.", "Entrepreneurial ventures show promise.", "Steady career growth through persistence.", "Recognition and promotions likely.", "Consolidate achievements and plan ahead."],
    "Taurus":      ["Stability in current role; avoid hasty changes.", "Financial rewards from hard work.", "Good year for skill development.", "New opportunities emerge; evaluate carefully.", "Long-term planning pays off."],
    "Gemini":      ["Communication skills open new doors.", "Networking leads to career opportunities.", "Learning new skills accelerates growth.", "Collaboration brings unexpected gains.", "Focus and discipline yield results."],
    "Cancer":      ["Career through nurturing relationships.", "Home-based or creative work flourishes.", "Steady progress; trust your instincts.", "Recognition from senior colleagues.", "Consolidate and plan next phase."],
    "Leo":         ["Creative and leadership roles shine.", "Public recognition and visibility increase.", "Build on past achievements.", "New ventures with strong potential.", "Year for career reinvention."],
    "Virgo":       ["Detail-oriented work brings rewards.", "Service and healthcare fields flourish.", "Skill refinement opens new paths.", "Analytical strengths recognized.", "Steady gains through consistent effort."],
    "Libra":       ["Partnerships and collaborations thrive.", "Diplomatic skills valued at work.", "Legal and creative fields favored.", "Balance between work and relationships.", "New alliances lead to opportunities."],
    "Scorpio":     ["Research and investigation roles excel.", "Transformation in career direction possible.", "Strategic moves yield power.", "Hidden opportunities come to light.", "Intensity focused on meaningful work."],
    "Sagittarius": ["Teaching, travel, and philosophy thrive.", "International connections open doors.", "Higher education boosts career.", "Expansion in current role.", "Adventure and learning guide the path."],
    "Capricorn":   ["Ambition and discipline rewarded.", "Management and leadership roles grow.", "Structured effort brings long-term gains.", "Recognition from authority figures.", "Year for building lasting legacy."],
    "Aquarius":    ["Technology and innovation roles shine.", "Humanitarian work brings fulfillment.", "Unconventional paths succeed.", "Teamwork and networks valued.", "Future-oriented thinking rewarded."],
    "Pisces":      ["Creative and spiritual work flourishes.", "Healing professions bring recognition.", "Intuition guides career decisions.", "Artistic talents rewarded.", "Service to others opens unexpected doors."],
}

_YEARLY_HEALTH = {
    "Aries":       ["High energy; manage stress and impulsiveness.", "Active lifestyle essential; avoid overexertion.", "Steady health; maintain routine.", "Mental health focus needed.", "Good year for wellness routines."],
    "Taurus":      ["Watch throat and neck; maintain diet.", "Steady health with care.", "Rest and rejuvenation important.", "Physical activity boosts vitality.", "Preventive care pays dividends."],
    "Gemini":      ["Nervous system needs attention; rest well.", "Lung health; breathe and relax.", "Mental wellness practices essential.", "Steady energy with mindful habits.", "Positive health outlook with care."],
    "Cancer":      ["Emotional health linked to physical well-being.", "Digestive health needs attention.", "Rest and home comfort healing.", "Intuitive self-care most effective.", "Nurturing habits sustain vitality."],
    "Leo":         ["Heart health; manage ego-related stress.", "Vitality high; channel energy wisely.", "Back and spine care important.", "Generous spirit supports well-being.", "Creative outlets support health."],
    "Virgo":       ["Digestive and nervous system focus.", "Detailed self-care routines work well.", "Avoid over-worry; trust the body.", "Steady health with practical habits.", "Service and routine balance health."],
    "Libra":       ["Kidney and lower back care.", "Balance in all things supports health.", "Social connections boost well-being.", "Harmony-seeking reduces stress.", "Positive health with equilibrium."],
    "Scorpio":     ["Emotional intensity needs healthy outlets.", "Reproductive health attention needed.", "Transformative healing possible.", "Deep rest and recovery beneficial.", "Strong resilience supports recovery."],
    "Sagittarius": ["Hips and liver health important.", "Outdoor activity supports vitality.", "Optimism boosts immune system.", "Avoid excess in diet and lifestyle.", "Adventurous spirit energizes health."],
    "Capricorn":   ["Bone and knee care essential.", "Disciplined health routines work.", "Avoid overwork and burnout.", "Steady progress in wellness goals.", "Long-term health investment rewarding."],
    "Aquarius":    ["Circulatory and nervous system focus.", "Group activities support well-being.", "Innovative health approaches work.", "Mental stimulation vital for health.", "Community and purpose sustain vitality."],
    "Pisces":      ["Immune and lymphatic system care.", "Spiritual practices support healing.", "Avoid over-sensitivity to environment.", "Rest and creative outlets essential.", "Compassionate self-care most effective."],
}

_YEARLY_RELATIONSHIP = {
    "Aries":       ["Passion and initiative attract partners.", "Conflicts resolved through directness.", "New romantic connections possible.", "Commitment deepens with trust.", "Independence balanced with togetherness."],
    "Taurus":      ["Stability and loyalty strengthen bonds.", "New relationships built on trust.", "Sensual connections deepen.", "Financial harmony supports love.", "Long-term commitment favored."],
    "Gemini":      ["Communication enhances relationships.", "New connections through social activities.", "Variety and intellectual bond valued.", "Adaptability helps navigate challenges.", "Playful energy attracts partners."],
    "Cancer":      ["Emotional depth strengthens bonds.", "Home and family central to love.", "Nurturing energy attracts partners.", "Past wounds healed in relationships.", "Intuitive connection with loved ones."],
    "Leo":         ["Romantic energy high and dramatic.", "Generosity and warmth attract love.", "Creative dates and grand gestures.", "Loyalty tested and strengthened.", "Pride balanced with humility in love."],
    "Virgo":       ["Practical acts of love appreciated.", "Patience builds lasting bonds.", "Health-focused activities shared.", "Critical tendencies softened by care.", "Steady devotion deepens connection."],
    "Libra":       ["Partnership and balance in love.", "New romantic possibilities through social life.", "Diplomatic approach resolves conflicts.", "Beauty and harmony attract partners.", "Committed relationships deepen."],
    "Scorpio":     ["Intense and transformative love connections.", "Deep trust essential for intimacy.", "Jealousy overcome through honesty.", "Passionate bonds formed or renewed.", "Powerful karmic connections activated."],
    "Sagittarius": ["Freedom and adventure shared with partner.", "Long-distance or international romance.", "Philosophical compatibility important.", "Honesty strengthens relationships.", "Optimism draws positive partners."],
    "Capricorn":   ["Serious and committed relationships favored.", "Stability and responsibility valued.", "Career and love balanced with effort.", "Traditional courtship resonates.", "Long-term partnerships solidified."],
    "Aquarius":    ["Unconventional relationships thrive.", "Friendship as foundation of love.", "Humanitarian shared values connect.", "Independence within togetherness.", "Unique and electric connections formed."],
    "Pisces":      ["Dreamy and compassionate love.", "Spiritual connection with partner.", "Empathy and sacrifice strengthen bonds.", "Artistic expression shared in love.", "Boundaries needed for healthy love."],
}

_YEARLY_SPIRITUAL = {
    "Aries":       ["Pioneer new spiritual practices.", "Action-based meditation effective.", "Leadership in spiritual community.", "Fire ceremonies and sun worship.", "Courage opens spiritual doors."],
    "Taurus":      ["Earth-based rituals deeply healing.", "Mantra and chanting ground energy.", "Nature walks as moving meditation.", "Abundance consciousness cultivated.", "Steady devotion brings peace."],
    "Gemini":      ["Scriptural study and sacred texts.", "Writing and journaling as spiritual practice.", "Breath work and pranayama effective.", "Teaching others deepens knowledge.", "Curiosity as spiritual gateway."],
    "Cancer":      ["Devotional practices and bhakti yoga.", "Moon rituals and water ceremonies.", "Ancestral healing and prayers.", "Home as sacred sanctuary.", "Nurturing others as spiritual service."],
    "Leo":         ["Heart-centered meditation.", "Creative visualization and affirmations.", "Service through authentic self-expression.", "Solar energies harness spiritual power.", "Generosity as spiritual practice."],
    "Virgo":       ["Seva (selfless service) deeply fulfilling.", "Ayurvedic and healing practices.", "Detailed study of philosophy.", "Purification rituals effective.", "Mindfulness in daily service."],
    "Libra":       ["Balance and harmony meditation.", "Partner yoga and shared spiritual practices.", "Beauty as portal to the divine.", "Justice and fairness as dharmic path.", "Art and music as spiritual expression."],
    "Scorpio":     ["Intensive meditation and tantra.", "Shadow work and karmic clearing.", "Death and rebirth contemplation.", "Occult and mystical studies.", "Transformation as spiritual path."],
    "Sagittarius": ["Pilgrimage and sacred travel.", "Philosophical discourse and satsang.", "Higher teachings sought actively.", "Expansion of spiritual worldview.", "Teaching as spiritual practice."],
    "Capricorn":   ["Traditional and disciplined practice.", "Structured meditation schedules.", "Karma yoga through dedicated work.", "Ancestral lineage honored.", "Mountain and stone rituals effective."],
    "Aquarius":    ["Group meditation and collective healing.", "Humanitarian service as spiritual path.", "Astrology and cosmic consciousness.", "Innovative spiritual approaches.", "Serving humanity as highest calling."],
    "Pisces":      ["Devotion, prayer and surrender.", "Mystical and esoteric studies.", "Dream journaling and intuition.", "Compassion as spiritual discipline.", "Dissolution of ego through service."],
}


def generate_5yr_astro_forecast(
    zodiac_sign: str,
    planet_positions: Dict[str, Dict[str, Any]],
    start_year: int,
    years_ahead: int = 4,
) -> List[Dict[str, Any]]:
    """Generate 5-year astrology-based forecast (start_year through start_year+years_ahead)."""
    forecasts = []
    career_list  = _YEARLY_CAREER.get(zodiac_sign, ["Steady career growth."] * 5)
    health_list  = _YEARLY_HEALTH.get(zodiac_sign, ["Good health with care."] * 5)
    rel_list     = _YEARLY_RELATIONSHIP.get(zodiac_sign, ["Positive relationships."] * 5)
    spirit_list  = _YEARLY_SPIRITUAL.get(zodiac_sign, ["Spiritual growth continues."] * 5)

    yearly_themes = {
        "Aries": ["Year of new beginnings and bold action.", "Year of building and consolidating.", "Year of communication and connections.", "Year of home and emotional foundations.", "Year of creativity and self-expression."],
        "Taurus": ["Year of stability and financial focus.", "Year of relationship harmony.", "Year of learning and expansion.", "Year of home and property.", "Year of health and service."],
        "Gemini": ["Year of ideas and networking.", "Year of financial discernment.", "Year of personal power and presence.", "Year of partnerships and balance.", "Year of transformation and depth."],
        "Cancer": ["Year of self-discovery and new starts.", "Year of wealth and family.", "Year of siblings and communication.", "Year of home and inner healing.", "Year of creativity and children."],
        "Leo": ["Year of personal reinvention.", "Year of resources and values.", "Year of communication and travel.", "Year of home and foundation.", "Year of love and creativity."],
        "Virgo": ["Year of service and daily rhythms.", "Year of partnerships and balance.", "Year of shared resources and depth.", "Year of philosophy and expansion.", "Year of career and public recognition."],
        "Libra": ["Year of relationships and balance.", "Year of transformation and depth.", "Year of adventure and wisdom.", "Year of career achievements.", "Year of social connections and gains."],
        "Scorpio": ["Year of deep transformation.", "Year of philosophy and higher mind.", "Year of career and authority.", "Year of community and gains.", "Year of spirituality and retreat."],
        "Sagittarius": ["Year of expansion and adventure.", "Year of career recognition.", "Year of community and social impact.", "Year of inner growth and retreat.", "Year of new identity and direction."],
        "Capricorn": ["Year of achievement and ambition.", "Year of community and networks.", "Year of spiritual reflection.", "Year of self-renewal and identity.", "Year of wealth and values."],
        "Aquarius": ["Year of innovation and community.", "Year of spiritual exploration.", "Year of identity and new direction.", "Year of financial clarity.", "Year of communication and learning."],
        "Pisces": ["Year of spiritual depth and healing.", "Year of identity and new beginnings.", "Year of wealth and stability.", "Year of communication and curiosity.", "Year of home and emotional roots."],
    }
    themes = yearly_themes.get(zodiac_sign, ["Year of growth and opportunities."] * 5)

    jh = planet_positions.get("Jupiter", {}).get("house", 0)
    vh = planet_positions.get("Venus",   {}).get("house", 0)
    sh = planet_positions.get("Saturn",  {}).get("house", 0)

    for i, yr in enumerate(range(start_year, start_year + years_ahead + 1)):
        idx = i % 5
        energy = "High" if (yr - start_year) % 3 == 0 else ("Medium" if (yr - start_year) % 3 == 1 else "Building")
        forecasts.append({
            "year":         yr,
            "theme":        themes[idx],
            "energy":       energy,
            "career":       career_list[idx],
            "health":       health_list[idx],
            "relationships": rel_list[idx],
            "spiritual":    spirit_list[idx],
            "favorable_months": [3, 6, 9, 12],
            "caution_months":   [1, 5, 8],
            "overall_rating": "Positive" if jh in [1, 5, 9, 11] else "Moderate",
        })
    return forecasts
