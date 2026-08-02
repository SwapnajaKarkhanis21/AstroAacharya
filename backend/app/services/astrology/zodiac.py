from datetime import datetime
from typing import Dict, Any

from backend.app.services.astrology.rashi_calculator import (
    get_vedic_sun_sign,
    get_vedic_sun_sign_with_details,
)


def get_zodiac_sign(
    day: int,
    month: int,
    year: int = 2000,
    birth_time: str = "12:00",
    birth_place_offset_hours: float = 5.5,
) -> str:
    """
    Return the Vedic (sidereal / Lahiri ayanamsha) sun sign.

    Uses proper astronomical calculation instead of the old Western
    tropical date-boundary lookup, which was ~23 days off for Indian astrology.

    Parameters
    ----------
    day, month, year : int
        Birth date components.
    birth_time : str
        Birth time in "HH:MM" (local time, 24h).  Defaults to noon.
    birth_place_offset_hours : float
        UTC offset of birth place (decimal hours).  Defaults to IST (+5.5).
    """
    date_str = f"{year:04d}-{month:02d}-{day:02d}"
    return get_vedic_sun_sign(date_str, birth_time, birth_place_offset_hours)


def get_zodiac_element(sign: str) -> str:
    """Get the element associated with a zodiac sign."""
    elements = {
        "Aries": "Fire",
        "Leo": "Fire",
        "Sagittarius": "Fire",
        "Taurus": "Earth",
        "Virgo": "Earth",
        "Capricorn": "Earth",
        "Gemini": "Air",
        "Libra": "Air",
        "Aquarius": "Air",
        "Cancer": "Water",
        "Scorpio": "Water",
        "Pisces": "Water",
    }
    return elements.get(sign, "Unknown")


def get_zodiac_ruler(sign: str) -> str:
    """Get the ruling planet of a zodiac sign."""
    rulers = {
        "Aries": "Mars",
        "Taurus": "Venus",
        "Gemini": "Mercury",
        "Cancer": "Moon",
        "Leo": "Sun",
        "Virgo": "Mercury",
        "Libra": "Venus",
        "Scorpio": "Mars",
        "Sagittarius": "Jupiter",
        "Capricorn": "Saturn",
        "Aquarius": "Saturn",
        "Pisces": "Jupiter",
    }
    return rulers.get(sign, "Unknown")


def analyze_zodiac(sign: str, language: str = "en") -> Dict[str, Any]:
    """Comprehensive zodiac sign analysis."""
    element = get_zodiac_element(sign)
    ruler = get_zodiac_ruler(sign)
    
    return {
        "sign": sign,
        "element": element,
        "ruling_planet": ruler,
        "traits": get_zodiac_traits(sign),
        "strengths": get_zodiac_strengths(sign),
        "weaknesses": get_zodiac_weaknesses(sign),
        "compatibility": get_zodiac_compatibility(sign),
    }


def get_zodiac_traits(sign: str) -> list[str]:
    traits_map = {
        "Aries":       ["Courageous","Determined","Confident","Enthusiastic","Passionate","Leader","Self-reliant","Action-oriented","Fearless","Inspiring","Competitive","Eager","Bold","Direct","Energetic","Ambitious","Adventurous","Independent","Initiative-taker","Capable"],
        "Taurus":      ["Reliable","Patient","Devoted","Stable","Practical","Calm","Loyal","Artistic","Enduring","Trustworthy","Financially aware","Home-loving","Beauty-appreciating","Hardworking","Warm","Emotionally stable","Thoughtful","Serious","Steadfast","Diligent"],
        "Gemini":      ["Adaptable","Curious","Witty","Communicative","Versatile","Intelligent","Quick","Humorous","Social","Innovation-loving","Playful","Information-gathering","Changeable","Expressive","Flexible","Quick to connect","Enthusiastic","Light-hearted","Alert","Eager to learn"],
        "Cancer":      ["Emotional","Intuitive","Protective","Nurturing","Loyal","Empathetic","Caring","Home-loving","Strong memory","Family-centred","Security-seeking","Emotionally deep","Receptive","Romantic","Healing energy","Forgiving","Memory-keeping","Rich inner world","Devoted","Loving"],
        "Leo":         ["Creative","Generous","Warm-hearted","Cheerful","Humorous","Leadership-oriented","Energetic","Confident","Loving","Enthusiastic","Romantic","Inspiring","Arts-loving","Strong presence","Entertaining","Regal","Joy-spreading","Loyal","Courageous","Self-aware"],
        "Virgo":       ["Analytical","Practical","Hardworking","Kind","Loyal","Disciplined","Detail-oriented","Service-minded","Reliable","Intelligent","Restrained","Problem-solving","Health-conscious","Caring","Purity-seeking","Self-demanding","Modest","Organised","Keen observer","Honest"],
        "Libra":       ["Diplomatic","Gracious","Fair-minded","Social","Cooperative","Balanced","Beauty-loving","Romantic","Friendly","Altruistic","Cultured","Considerate","Flexible","Tactful","Mediating","Peace-loving","Artistic","Just","Atmosphere-creating","Understanding"],
        "Scorpio":     ["Resourceful","Brave","Passionate","Stubborn","True","Investigative","Emotionally deep","Mysterious","Loyal","Courageous","Psychologically sharp","Intuitive","Fervent","Transformative","Deeply feeling","Soulfully deep","Analytical","Mature","Suspicious","Intense"],
        "Sagittarius": ["Generous","Idealistic","Great sense of humor","Optimistic","Honest","Adventurous","Knowledge-loving","Open-minded","Freedom-loving","Enthusiastic","Philosophical","Inspiring","Spiritual","Diversity-embracing","Visionary","Future-hopeful","Experience-seeking","Bold","Fearless","Celebratory"],
        "Capricorn":   ["Responsible","Disciplined","Self-control","Good managers","Ambitious","Practical","Emotionally cautious","Long-term thinker","Hardworking","Reliable","Mature","Traditional","Authority-respecting","Self-controlled","Loyal","Success-committed","Stability-seeking","Boundary-aware","Dutiful","Serious"],
        "Aquarius":    ["Progressive","Original","Independent","Humanitarian","Intellectual","Innovative","Experimental","Futuristic","Egalitarian","Neutral","Curious","Friendship-valuing","Rebellious","Original thinker","Visionary","Tech-savvy","Social justice advocate","Team player","Unique","Idealistic"],
        "Pisces":      ["Compassionate","Artistic","Intuitive","Gentle","Wise","Spiritual","Empathetic","Romantic","Mysterious","Emotionally fluid","Dreamy","Pain-absorbing","Self-sacrificing","Forgiving","Rich inner world","Boundlessly loving","Devotional","Creative","Divinely connected","Mystery-seeking"],
    }
    return traits_map.get(sign, [])


def get_zodiac_strengths(sign: str) -> list[str]:
    strengths_map = {
        "Aries":       ["Leadership","Initiative","Courage","Determination","Energy","Self-reliance","Decision-making","Motivation","Proactiveness","Stability in crisis","Pathfinding","Clear communication","Ambition","Achievement","Facing obstacles","Love of novelty","Strong willpower","Bold thinking","Seizing the moment","Resolve"],
        "Taurus":      ["Reliability","Patience","Stability","Practicality","Loyalty","Financial wisdom","Aesthetic sense","Endurance","Building material security","Stable emotional life","Long-term thinking","Building through effort","Keeping trust","Sense of beauty","Calm composure","Loyal relationships","Sense of pleasure","Organisation","Keeping promises","Consistent work ethic"],
        "Gemini":      ["Communication","Adaptability","Intellect","Versatility","Curiosity","Rapid learning","Social skill","Humour","Situational flexibility","Quick thinking","Information gathering","Writing skill","Networking","Creative problem-solving","Language skill","Interest in many subjects","Quick comprehension","Connecting with people","Enthusiastic presentation","Originality of ideas"],
        "Cancer":      ["Intuition","Nurturing","Loyalty","Emotional intelligence","Protectiveness","Empathy","Memory","Home-building","Deep family bonds","Healing energy","Reading others' emotions","Faithful friendship","Being a support in crisis","Creative imagination","Love and affection","Sensing unseen danger","Creating safe spaces","Emotional maturity","Maternal energy","Building trust"],
        "Leo":         ["Creativity","Generosity","Confidence","Leadership","Warmth","Charisma","Inspiring others","Entertainment","Loyalty","Courage","Uniting people","Art and expression","Regal personality","Spreading enthusiasm","Making hard decisions","Lifting others up","Creating joyful atmosphere","Flow of love","Passionate dedication","Authentic self-expression"],
        "Virgo":       ["Attention to detail","Analytical thinking","Hard work","Reliability","Practicality","Service orientation","Organisational skill","Quest for purity","Problem-solving","Health-consciousness","Efficiency","Patience","Humility","Quality standards","Methodical work","Trusted advisor","Accurate judgment","Self-sufficiency","Careful planning","Desire to be useful"],
        "Libra":       ["Diplomacy","Fairness","Social skills","Cooperation","Balance","Sense of justice","Aesthetic appreciation","Mediation","Creating harmony","Tact","Romantic nature","Love of art","Connecting with people","Understanding","Creating beauty","Resolving conflict","Seeing multiple perspectives","Cultural awareness","Altruism","Sustaining relationships"],
        "Scorpio":     ["Determination","Resourcefulness","Passion","Loyalty","Bravery","Intense intuition","Capacity for transformation","Deep loyalty","Investigative instinct","Inner strength","Truth-seeking","Understanding the occult","Regenerative capacity","Emotional depth","Leadership","Unravelling mysteries","Building deep trust","Rising from adversity","Identifying hidden truth","Indomitable willpower"],
        "Sagittarius": ["Optimism","Honesty","Philosophy","Adventure","Generosity","Thirst for knowledge","Inspiring perspective","Free thinking","Love of freedom","Plain speaking","Showing new possibilities","Cultural understanding","International outlook","Playful nature","Spiritual awareness","Inspiring others","Daring ventures","Capacity to trust","Joy and laughter","Expanding horizons"],
        "Capricorn":   ["Discipline","Ambition","Responsibility","Self-control","Management","Long-term vision","Maturity","Reliability","Hard work","Lasting success","Financial wisdom","Organisational skill","Building a legacy","Quiet leadership","Patience","Consistency","Professional skill","Practical solutions","Providing stability","Sense of duty"],
        "Aquarius":    ["Innovation","Independence","Humanitarianism","Intellect","Originality","Futuristic thinking","Social awareness","Experimentalism","Egalitarianism","Free thinking","Tech skill","Group leadership","Creative solutions","Friendly nature","Visionary thinking","Unconventional paths","Social change","Intellectual curiosity","Sense of justice","Diverse perspectives"],
        "Pisces":      ["Compassion","Intuition","Artistic ability","Wisdom","Gentleness","Empathy","Spiritual awareness","Forgiveness","Dreamy thinking","Emotional depth","Creativity","Feeling others' pain","Spirit of sacrifice","Profound love","Divine connection","Art and music","Contact with mystical realms","Devotion","Selfless service","Boundless compassion"],
    }
    return strengths_map.get(sign, [])


def get_zodiac_weaknesses(sign: str) -> list[str]:
    weaknesses_map = {
        "Aries":       ["Impatience","Moodiness","Short-tempered","Impulsive","Aggressive","Anger management","Stubbornness","Not listening","Over-competitive","Burning out quickly","Emotional impulse","Trying to do everything alone","Recklessness","Lack of restraint","Intense reaction when hurt","No long-term planning","Difficulty accepting rejection","Mistakes under pressure","Overconfidence","Difficulty delegating"],
        "Taurus":      ["Stubbornness","Possessiveness","Inflexibility","Materialistic","Self-indulgence","Resistance to change","Laziness","Excessive comfort-seeking","Jealousy","Over-attached to stability","Opposing new ideas","Not expressing emotions","Holding grudges","Over-indulgence","Financial stinginess","Monotony","Heavy nature","Risk aversion","Unnecessary worry","Excessive self-criticism"],
        "Gemini":      ["Nervousness","Inconsistency","Indecisiveness","Superficiality","Restlessness","Scattered focus","Unfinished projects","Inability to stay on one topic","Emotional coldness","Over-talking","Changing decisions","Difficulty in deep relationships","Excessive information gathering","Running from emotions","Petty arguments","Lack of consistency","Unreliability","Over-analysis","Avoiding emotional commitment","Poor concentration"],
        "Cancer":      ["Moodiness","Pessimism","Suspiciousness","Manipulative","Insecurity","Stuck in the past","Overprotectiveness","Taking on others' burdens","Fear of rejection","Self-shutting","Oversensitivity","Over-attachment","Jealousy","Difficulty letting go","Excessive worry","Neglecting own needs","Emotional manipulation","Revenge when hurt","Smothering","Losing oneself"],
        "Leo":         ["Arrogance","Stubbornness","Self-centeredness","Laziness","Inflexibility","Difficulty accepting criticism","Expecting praise","Dramatic behaviour","Need to control","Pride","Not giving others equal space","Difficulty apologising","Overspending","Attention-seeking","Envying others' success","Emotional drama","Excessive generosity to own detriment","Not acknowledging own mistakes","Mischievous behaviour","Expecting excessive loyalty"],
        "Virgo":       ["Criticism","Worry","Workaholic","All work and no play","Shyness","Perfectionism","Self-harshness","Over-analysis","Anxiety","Not enjoying own success","Harshness toward others","Suppressing emotions","Social inhibition","Difficulty asking for help","Forgetting joy","Burying oneself in work","Not living in the present","Unable to tolerate imperfection","Confined within limits","Overthinking"],
        "Libra":       ["Indecisiveness","Avoids confrontation","Self-pity","Holding grudges","Detached","Suppressing own needs","Habit of pleasing everyone","Dependence on external validation","Losing own voice","Over-compromising","Not expressing feelings directly","Unable to say no","Overvaluing others' opinions","Not making own decisions","Emotional instability","Excessive socialising","Procrastination","Emotional coldness","Changing opinions","Not being honest with self"],
        "Scorpio":     ["Jealousy","Secretiveness","Resentment","Manipulative","Obsessive","Vengeful impulse","Need to control","Suspiciousness","Lack of trust","Excessive intensity","Suppressing emotions","Difficulty releasing wounds","Excessive secrecy","Emotional exploitation","Attempting to control situations","Harsh reaction when hurt","Appearing cold outwardly","Over-thinking deeply","Unable to forgive enemies","Self-inflicted suffering"],
        "Sagittarius": ["Impatience","Bluntness","Inconsistency","Unfocused","Careless","Fear of commitment","Avoiding responsibility","Excessive optimism","Recklessness","Unable to stay in one place","Hurting others with too much honesty","Ignoring details","No long-term planning","Big decisions without preparation","Emotional detachment","Excessive need for freedom in relationships","Exaggeration","Lack of boundaries","Fear of stability","Over-trusting"],
        "Capricorn":   ["Pessimism","Stubbornness","Controlling","Unforgiving","Condescending","Suppressing emotions","Rigidity","Difficulty experiencing joy","Excessive self-pressure","Loneliness","Neglecting the social side","Work-life imbalance","Overworking","Emotional distance","Harshness toward others","Lack of flexibility","Opposing novelty","Attachment to tradition","Difficulty asking for help","Sacrificing everything for success"],
        "Aquarius":    ["Detached","Stubborn","Rebellious","Unpredictable","Emotionally distant","Avoiding closeness","Difficulty understanding emotions","Coldness in relationships","Excessive intellectualism","Suppressing emotions","Caring for humanity but neglecting loved ones","Blanket rejection of tradition","Irregularity","Neglecting practicality","Difficulty providing emotional support","Excessive independence","Difficulty blending into society","Lack of intimacy","Overly futuristic","Ignoring the present"],
        "Pisces":      ["Escapism","Over-trusting","Lazy","Sadness","Fearful","Poor grip on reality","Neglecting own needs","Lack of boundaries","Emotional exhaustion","Taking on others' suffering","Oversensitivity","Drawn toward addiction","Losing oneself","Difficulty making decisions","Susceptible to emotional manipulation","Impractical dreams","Living in fantasy","Punishing oneself","Silence when hurt","Excessive self-criticism"],
    }
    return weaknesses_map.get(sign, [])


def get_zodiac_compatibility(sign: str) -> list[str]:
    """Get compatible zodiac signs."""
    compatibility_map = {
        "Aries": ["Leo", "Sagittarius", "Gemini", "Aquarius"],
        "Taurus": ["Virgo", "Capricorn", "Cancer", "Pisces"],
        "Gemini": ["Libra", "Aquarius", "Aries", "Leo"],
        "Cancer": ["Scorpio", "Pisces", "Taurus", "Virgo"],
        "Leo": ["Aries", "Sagittarius", "Gemini", "Libra"],
        "Virgo": ["Taurus", "Capricorn", "Cancer", "Scorpio"],
        "Libra": ["Gemini", "Aquarius", "Leo", "Sagittarius"],
        "Scorpio": ["Cancer", "Pisces", "Virgo", "Capricorn"],
        "Sagittarius": ["Aries", "Leo", "Libra", "Aquarius"],
        "Capricorn": ["Taurus", "Virgo", "Scorpio", "Pisces"],
        "Aquarius": ["Gemini", "Libra", "Aries", "Sagittarius"],
        "Pisces": ["Cancer", "Scorpio", "Taurus", "Capricorn"],
    }
    return compatibility_map.get(sign, [])
