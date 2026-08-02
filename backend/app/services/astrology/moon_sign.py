"""
English moon sign data — emotional nature descriptions in English.
"""
from typing import Dict, Any, List


def calculate_moon_sign(birth_date: str, birth_time: str) -> Dict[str, Any]:
    """
    Calculate Vedic (sidereal, Lahiri) Moon sign using proper Meeus lunar
    series — accurate to ±0.5°.
    """
    try:
        from backend.app.services.astrology.vedic_engine import VedicChart
        # Moon position doesn't depend on latitude/longitude (geocentric),
        # but we still pass India defaults so lagna can be computed too.
        chart = VedicChart(birth_date, birth_time, 20.59, 78.96)
        moon_data = chart.planets["Moon"]
        moon_sign = moon_data["sign"]
        return {
            "moon_sign":          moon_sign,
            "degree":             moon_data["degree"],
            "element":            _get_moon_element(moon_sign),
            "ruler":              "Moon",
            "traits":             _get_moon_traits(moon_sign),
            "emotional_nature":   _get_emotional_nature(moon_sign),
            "strengths":          _get_moon_strengths(moon_sign),
            "challenges":         _get_moon_challenges(moon_sign),
            "relationship_style": _get_relationship_style(moon_sign),
            "spiritual_nature":   _get_spiritual_nature(moon_sign),
        }
    except Exception as e:
        return {
            "moon_sign": "Unknown", "element": "Unknown", "ruler": "Moon",
            "traits": [], "emotional_nature": "", "error": str(e),
        }


def _get_moon_element(moon_sign: str) -> str:
    elements = {
        "Aries":"Fire","Leo":"Fire","Sagittarius":"Fire",
        "Taurus":"Earth","Virgo":"Earth","Capricorn":"Earth",
        "Gemini":"Air","Libra":"Air","Aquarius":"Air",
        "Cancer":"Water","Scorpio":"Water","Pisces":"Water",
    }
    return elements.get(moon_sign, "Unknown")


def _get_moon_traits(moon_sign: str) -> List[str]:
    traits_map = {
        "Aries": [
            "Impulsive", "Emotionally direct", "Quick-tempered", "Independent", "Passionate",
            "Courageous", "Enthusiastic", "Self-reliant", "Action-oriented", "Fearless",
            "Confident", "Inspiring", "Competitive", "Impatient", "Immediate responder",
            "Natural leader", "Risk-taker", "Eager", "Bold", "Energetic",
        ],
        "Taurus": [
            "Emotionally stable", "Loyal", "Possessive", "Patient", "Sensual",
            "Practical", "Reliable", "Artistic", "Pleasure-loving", "Stubborn",
            "Enduring", "Financially aware", "Security-seeking", "Touch-sensitive",
            "Home-loving", "Beauty-appreciating", "Food-loving", "Devoted", "Hardworking", "Warm",
        ],
        "Gemini": [
            "Emotionally adaptable", "Curious", "Communicative", "Restless", "Versatile",
            "Intelligent", "Quick-witted", "Humorous", "Social", "Innovation-loving",
            "Light-hearted", "Information-gathering", "Changeable", "Fluid", "Expressive",
            "Playful", "Fun-loving", "Enthusiastic", "Flexible", "Quick to connect",
        ],
        "Cancer": [
            "Nurturing", "Sensitive", "Protective", "Intuitive", "Moody",
            "Emotionally deep", "Strong memory", "Family-centred", "Empathetic",
            "Home-loving", "Security-seeking", "Caring", "Emotionally rich",
            "Indirect in expression", "Forgiving", "Receptive", "Romantic",
            "Rich inner world", "Memory-keeping", "Healing energy",
        ],
        "Leo": [
            "Warm-hearted", "Generous", "Proud", "Dramatic", "Loyal",
            "Creative", "Entertaining", "Leadership-oriented", "Energetic", "Confident",
            "Loving", "Enthusiastic", "Romantic", "Approval-seeking",
            "Regal", "Inspiring", "Arts-loving", "Strong presence",
            "Joy-spreading", "Authentic to self",
        ],
        "Virgo": [
            "Analytical", "Helpful", "Critical", "Modest", "Worried",
            "Practical", "Disciplined", "Detail-oriented", "Service-minded",
            "Perfectionistic", "Health-conscious", "Reliable", "Caring",
            "Intelligent", "Restrained", "Problem-solving", "Purity-seeking",
            "Self-demanding", "Useful to others", "Keen observer",
        ],
        "Libra": [
            "Diplomatic", "Harmony-seeking", "Indecisive", "Charming", "Social",
            "Fair-minded", "Beauty-loving", "Cooperative", "Balanced", "Altruistic",
            "Romantic", "Cultured", "Considerate of others", "Friendly",
            "Tactful", "Mediating", "Flexible", "Atmosphere-creating",
            "Peace-loving", "Relationship-prioritising",
        ],
        "Scorpio": [
            "Intense", "Passionate", "Secretive", "Transformative", "Loyal",
            "Investigative", "Emotionally deep", "Truth-seeking", "Suspicious",
            "Courageous", "Psychologically sharp", "Controlling", "Mysterious",
            "Regenerative", "Fervent", "Intuitive", "Deeply feeling",
            "Forgiving but not forgetting", "Soulfully deep", "Agent of transformation",
        ],
        "Sagittarius": [
            "Optimistic", "Freedom-loving", "Philosophical", "Honest", "Adventurous",
            "Enthusiastic", "Humorous", "Knowledge-loving", "Bold", "Fearless",
            "Generous", "Open-minded", "Inspiring", "Spiritual",
            "Worldly", "Diversity-embracing", "Visionary",
            "Future-hopeful", "Experience-seeking", "Celebratory",
        ],
        "Capricorn": [
            "Reserved", "Ambitious", "Disciplined", "Responsible", "Pessimistic",
            "Practical", "Emotionally cautious", "Long-term thinker",
            "Hardworking", "Reliable", "Solitary", "Mature",
            "Traditional", "Authority-respecting", "Self-controlled",
            "Emotion-suppressing", "Success-committed", "Stability-seeking",
            "Loyal", "Boundary-aware",
        ],
        "Aquarius": [
            "Detached", "Independent", "Humanitarian", "Unconventional", "Intellectual",
            "Innovative", "Experimental", "Futuristic", "Social justice advocate",
            "Neutral", "Curious", "Friendship-valuing", "Egalitarian",
            "Rebellious", "Original thinker", "Team player", "Visionary",
            "Tech-savvy", "Thought-over-feeling", "Unique",
        ],
        "Pisces": [
            "Compassionate", "Intuitive", "Sensitive", "Artistic", "Escapist",
            "Dreamy", "Spiritual", "Empathetic", "Romantic", "Mysterious",
            "Emotionally fluid", "Creative", "Pain-absorbing",
            "Self-sacrificing", "Divinely connected", "Forgiving",
            "Rich inner world", "Boundlessly loving", "Devotional",
            "Mystery-seeking",
        ],
    }
    return traits_map.get(moon_sign, [])


def _get_emotional_nature(moon_sign: str) -> str:
    natures = {
        "Aries": (
            "You react to emotions with immediacy and passion. "
            "Your feelings are intense and you express them directly. "
            "You like to experience emotions independently — no pressure from others. "
            "In a crisis you don't give up; you rise with even more energy. "
            "Anger arrives quickly but departs just as fast. "
            "There is a childlike spontaneity and freshness to your emotions. "
            "You don't like to let things linger — holding on is not in your nature."
        ),
        "Taurus": (
            "You have a stable and steady emotional nature. "
            "You seek security and comfort in emotional matters. "
            "You extend trust slowly, but once given it runs very deep. "
            "Change unsettles you because you find happiness in stability. "
            "Your emotions carry a distinctive warmth and groundedness. "
            "When hurt, healing is slow but the wound runs deep. "
            "Physical pleasures and sensory experiences give you emotional fulfilment."
        ),
        "Gemini": (
            "Your emotions are changeable and adaptable. "
            "You process feelings through communication and intellectual analysis. "
            "The ability to experience contradictory emotions simultaneously is remarkable in you. "
            "You release what is on your mind by talking it through — you don't bottle things up. "
            "Variety interests you more than emotional depth. "
            "Social interaction nourishes you emotionally. "
            "Solitude weighs on you — you thrive in the company of others."
        ),
        "Cancer": (
            "You are deeply emotional and intuitive. "
            "Your feelings are strongly tied to home, family and security. "
            "You sense others' emotions without words — this is your greatest gift. "
            "Emotional memories take deep root in you and you treasure them. "
            "When hurt, you retreat into your shell — rebuilding trust takes time. "
            "Caring for others is your most natural way of expressing love. "
            "The pull of home, mother's love and family security brings you deep inner peace."
        ),
        "Leo": (
            "Your emotions are warm, generous and dramatic. "
            "You need appreciation and recognition in emotional matters. "
            "You love wholeheartedly and expect the same in return. "
            "When hurt, pride gets in the way — apologising does not come easily. "
            "Your presence brings warmth and aliveness to any atmosphere. "
            "Loyal love is the cornerstone of your emotional world. "
            "You need to feel valued — being overlooked breaks something deep inside you."
        ),
        "Virgo": (
            "You are emotionally practical and analytical. "
            "You show care through helpful actions and meticulous attention to detail. "
            "Expressing your own emotions can sometimes feel difficult. "
            "You have a tendency to worry — you constantly work to ensure everything is right. "
            "Serving others is your medium for expressing love. "
            "Imperfection is hard to tolerate — you can be demanding of yourself and others. "
            "Your emotions carry a quiet purity and genuine spirit of service."
        ),
        "Libra": (
            "You seek emotional harmony and balance. "
            "You are sensitive to the needs of others in relationships. "
            "To avoid conflict you suppress your own feelings — in the long run this causes distress. "
            "Decision-making is difficult because you naturally see every side. "
            "Beautiful surroundings, art and music nourish your emotions. "
            "In trying to keep everyone happy, you lose sight of yourself. "
            "True love and a fair-minded relationship is your soul's deepest need."
        ),
        "Scorpio": (
            "Your emotions are intense, deep and transformative. "
            "You feel things profoundly and are emotionally loyal. "
            "Once trust is broken, mending it is extremely difficult. "
            "You have the capacity for both profound love and profound hurt. "
            "Emotional wounds are not shown outwardly but are held deep inside for a long time. "
            "Transformation and resurrection are the hallmarks of your emotional world. "
            "Your very intensity gives you extraordinary power and intuition."
        ),
        "Sagittarius": (
            "Your emotional nature is optimistic and freedom-loving. "
            "You need space and adventure in emotional matters. "
            "You express feelings openly — directness is simply your way. "
            "You prefer to live in the present — old hurts don't haunt you for long. "
            "Philosophy and spirituality give you emotional equilibrium. "
            "Commitment can make you restless — the desire for freedom is ever-present. "
            "Your humour and optimism are the greatest blessings of your emotional world."
        ),
        "Capricorn": (
            "You are emotionally reserved and cautious. "
            "You take feelings seriously and approach them responsibly. "
            "Expressing emotions is difficult — your inner world is rich yet you appear calm outwardly. "
            "You express love through actions — not grand words, but dependable deeds. "
            "Early responsibilities in life bring emotional maturity at a young age. "
            "Only once success and stability are achieved do you feel truly emotionally secure. "
            "Your emotional strength lies in your quiet, steady and duty-bound nature."
        ),
        "Aquarius": (
            "You are emotionally detached and intellectual. "
            "You value independence and humanitarian ideals in relationships. "
            "The welfare of humankind concerns you more than personal feelings. "
            "Forming close bonds feels difficult — the line between friend and lover can blur. "
            "You try to understand your emotions through logic and reason. "
            "Your uniqueness and freedom are the sources of your emotional wellbeing. "
            "Find a partner who truly understands you and your emotional depth is extraordinary."
        ),
        "Pisces": (
            "You are highly sensitive, compassionate and intuitive. "
            "Your emotional boundaries can be fluid and porous. "
            "You have the capacity to take on others' suffering as your own — a blessing and a burden. "
            "Dreams, art and spirituality are your mediums for emotional expression. "
            "When reality feels too harsh, you retreat into the world of imagination. "
            "Your love is boundless and selfless — but the risk of losing yourself is real. "
            "Within your sensitivity lies your true greatness."
        ),
    }
    return natures.get(moon_sign, "")


def _get_moon_strengths(moon_sign: str) -> List[str]:
    strengths = {
        "Aries":       ["Courage to forge ahead","Immediacy of action","Natural leadership","Resilience in crisis","Pathfinding spirit"],
        "Taurus":      ["Emotional stability","Reliability","Patience and endurance","Aesthetic sensibility","Building material security"],
        "Gemini":      ["Rapid mental processing","Outstanding communication","Adaptability","Wide-ranging curiosity","Social skill"],
        "Cancer":      ["Deep intuition","Caring for others","Emotional memory","Healing energy","Profound family bonds"],
        "Leo":         ["Warm heart","Ability to inspire","Creativity","Loyalty","Self-confidence"],
        "Virgo":       ["Attention to detail","Analytical ability","Service orientation","Practicality","Dependability"],
        "Libra":       ["Diplomacy","Sense of fairness","Aesthetic appreciation","Cooperation","Achieving balance"],
        "Scorpio":     ["Intense intuition","Capacity for transformation","Deep loyalty","Investigative instinct","Inner strength"],
        "Sagittarius": ["Optimism","Generosity","Philosophical outlook","Courage","Inspiring perspective"],
        "Capricorn":   ["Discipline","Responsibility","Long-term vision","Maturity","Dependability"],
        "Aquarius":    ["Original thinking","Humanitarianism","Independence","Innovation","Social awareness"],
        "Pisces":      ["Compassion","Creativity","Spiritual awareness","Forgiveness","Intuition"],
    }
    return strengths.get(moon_sign, [])


def _get_moon_challenges(moon_sign: str) -> List[str]:
    challenges = {
        "Aries":       ["Impatience","Impulsive decisions","Anger management","Difficulty cooperating","Loneliness"],
        "Taurus":      ["Stubbornness","Resistance to change","Possessiveness","Financial anxiety","Inertia"],
        "Gemini":      ["Emotional inconsistency","Poor concentration","Surface-level relating","Indecisiveness","Anxiety"],
        "Cancer":      ["Mood swings","Difficulty releasing the past","Over-protectiveness","Insecurity","Emotional manipulation"],
        "Leo":         ["Ego","Craving approval","Dramatising","Stubbornness","Difficulty accepting criticism"],
        "Virgo":       ["Overcritical nature","Anxiety","Perfectionism","Self-harshness","Suppressing feelings"],
        "Libra":       ["Indecisiveness","Conflict avoidance","Suppressing own needs","Dependence on external validation","Wavering opinions"],
        "Scorpio":     ["Suspicion","Vengeful impulses","Need to control","Difficulty releasing wounds","Excessive secrecy"],
        "Sagittarius": ["Fear of commitment","Bluntness","Avoiding responsibility","Restlessness","Excessive optimism"],
        "Capricorn":   ["Suppressing emotions","Rigidity","Difficulty experiencing joy","Excessive self-pressure","Loneliness"],
        "Aquarius":    ["Emotional detachment","Avoiding intimacy","Stubbornness","Difficulty with feelings","Rebelliousness"],
        "Pisces":      ["Poor grasp of reality","Neglecting own needs","Escapism","Lack of boundaries","Emotional exhaustion"],
    }
    return challenges.get(moon_sign, [])


def _get_relationship_style(moon_sign: str) -> str:
    styles = {
        "Aries":       "You are enthusiastic and initiative-taking in relationships. Love starts quickly but sustaining momentum can be a challenge.",
        "Taurus":      "You build trust slowly, but once committed you are fiercely loyal. You need a stable, long-term relationship.",
        "Gemini":      "You need a relationship with intellectual connection and lively conversation. A monotonous partnership feels suffocating to you.",
        "Cancer":      "You are completely devoted in relationships. Emotional security and a home-like warmth are the soul of your partnerships.",
        "Leo":         "You are generous and passionate in love. You do everything in your power to make your partner feel special and cherished.",
        "Virgo":       "You express love through acts of service and thoughtful care. Perfectionism can sometimes create tension in relationships.",
        "Libra":       "You need an equal, harmonious and beautiful partnership. You are always willing to compromise to avoid conflict.",
        "Scorpio":     "You are totally committed in relationships — no superficiality tolerated. Deep, intense and transformative bonds attract you.",
        "Sagittarius": "You need a relationship that offers freedom and adventure. A partner who is also your best friend appeals to you most.",
        "Capricorn":   "You are slow but certain in relationships. Long-term commitment and practical love are your hallmarks.",
        "Aquarius":    "You need a relationship built on friendship and shared ideals. Emotional closeness can feel threatening at first.",
        "Pisces":      "You are dreamy and romantic in relationships. A spiritually connected partnership is your deepest aspiration.",
    }
    return styles.get(moon_sign, "")


def _get_spiritual_nature(moon_sign: str) -> str:
    spiritual = {
        "Aries":       "Your spiritual growth comes through action and courage. You are one who seeks the divine on the battlefield of life, not only in silent contemplation.",
        "Taurus":      "You experience the divine through nature, music and beauty. Enjoying the material world with gratitude is your spiritual meditation.",
        "Gemini":      "Your spirituality comes through knowledge, reading and discussion. Exchanging ideas is your form of spiritual practice.",
        "Cancer":      "Your spirituality is rooted in home, family and ancestors. Lunar worship and ancestral rites bring you deep inner peace.",
        "Leo":         "Your spirituality is expressed through creativity and love. Bringing light to the world is your spiritual practice.",
        "Virgo":       "Your spirituality manifests as service. 'Service is worship' is your life's guiding principle.",
        "Libra":       "You experience the divine through balance, justice and beauty. Helping others find fairness is your spiritual work.",
        "Scorpio":     "Your spirituality is bound up with death, rebirth and transformation. Occult sciences and meditation draw you deep.",
        "Sagittarius": "Philosophy, pilgrimage and higher knowledge satisfy your spiritual hunger. The search for truth is your life mission.",
        "Capricorn":   "Your spirituality lives in karma and duty. Living a disciplined life and contributing to society is your form of meditation.",
        "Aquarius":    "Service to humanity and social transformation are your spiritual goals. Your faith is in universal brotherhood.",
        "Pisces":      "You are naturally spiritual. Meditation, devotion and service bring you divine experience. Merging with the universe is your ultimate goal.",
    }
    return spiritual.get(moon_sign, "")
