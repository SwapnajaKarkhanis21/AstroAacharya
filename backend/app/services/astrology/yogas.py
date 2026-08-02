"""
English yoga detection — descriptions, effects, remedies and spiritual significance.
"""
from typing import Dict, Any, List


def detect_yogas(planet_positions: Dict[str, Dict[str, Any]], ascendant: str) -> Dict[str, Any]:
    try:
        yogas = {
            "raja_yogas":   _detect_raja_yogas(planet_positions, ascendant),
            "dhana_yogas":  _detect_dhana_yogas(planet_positions, ascendant),
            "arista_yogas": _detect_arista_yogas(planet_positions, ascendant),
            "other_yogas":  _detect_other_yogas(planet_positions, ascendant),
        }
        return {
            "yogas":        yogas,
            "total_yogas":  sum(len(y) for y in yogas.values()),
            "yoga_summary": _generate_yoga_summary(yogas),
        }
    except Exception as e:
        return {"yogas": {}, "total_yogas": 0, "yoga_summary": "", "error": str(e)}


# ── Raja Yogas ────────────────────────────────────────────────────────────────

_RAJA_YOGA_INFO = {
    "Gaja Kesari": {
        "description": (
            "Gaja Kesari Yoga is one of the most celebrated and auspicious yogas in Vedic astrology. "
            "It forms when Jupiter occupies a Kendra house (1st, 4th, 7th or 10th) from the Moon. "
            "Gaja means elephant — symbolising strength, wisdom and steadiness. "
            "Kesari means lion — symbolising courage, leadership and regal bearing. "
            "The union of these two forces creates extraordinary intelligence, charisma and personality in the native."
        ),
        "effects": [
            "Extraordinary intelligence and sharp analytical ability",
            "High social standing, prestige and respect",
            "Financial prosperity and material success",
            "Natural leadership qualities and wide popularity",
            "Exceptional oratory and communication skills",
            "Longevity and robust physical constitution",
            "Special progress in education, knowledge and spirituality",
            "Strong self-confidence and decisive judgment",
            "Appointment to a position of authority or government support",
            "Stability and deep contentment in life",
        ],
        "spiritual": "Gaja Kesari Yoga is not only about material success — it signals deep inner wisdom. Those born with this yoga have a natural inclination to serve humanity.",
    },
    "Kendra-Trikona": {
        "description": (
            "The Kendra-Trikona Raja Yoga is one of the most powerful combinations in Vedic astrology. "
            "It forms when the lord of a Kendra house (1st, 4th, 7th, 10th) conjoins, aspects or exchanges "
            "with the lord of a Trikona house (1st, 5th, 9th). "
            "This yoga represents the rare convergence of destiny, power and achievement."
        ),
        "effects": [
            "Prestige in government, state or high administrative positions",
            "Exceptionally elevated career success",
            "Material prosperity and widespread fame",
            "A leadership role in society",
            "Unexpected success at key life milestones",
            "Proximity to authority and power",
            "Ability to make bold and consequential decisions",
            "Enhancing the honour and reputation of one's family and lineage",
        ],
        "spiritual": "Raja Yoga is not merely about power — it carries the message of governing with responsibility and wisdom. A true Raja Yogi serves society.",
    },
}

def _detect_raja_yogas(planet_positions: Dict[str, Dict[str, Any]], ascendant: str) -> List[Dict[str, Any]]:
    raja_yogas = []
    kendra_lords  = _get_kendra_lords(ascendant)
    trikona_lords = _get_trikona_lords(ascendant)
    for kl in kendra_lords:
        for tl in trikona_lords:
            if kl in planet_positions and tl in planet_positions:
                if planet_positions[kl]["sign"] == planet_positions[tl]["sign"]:
                    info = _RAJA_YOGA_INFO["Kendra-Trikona"]
                    raja_yogas.append({
                        "name":                f"{kl}-{tl} Raja Yoga",
                        "type":                "Raja Yoga",
                        "description":         info["description"] + f" The conjunction of {kl} and {tl} creates a powerful potential for authority, power and success.",
                        "effects":             info["effects"],
                        "spiritual":           info["spiritual"],
                        "strength":            "Strong",
                        "activation_period":   f"This yoga bears fruit during the Mahadasha or Antardasha of {kl} or {tl}.",
                        "enhancement_tip":     "Thursday worship of Jupiter and regular acts of teaching and service strengthen this yoga.",
                    })
    if "Jupiter" in planet_positions and "Moon" in planet_positions:
        diff = abs(planet_positions["Jupiter"]["house"] - planet_positions["Moon"]["house"])
        if diff in [0, 4, 7]:
            info = _RAJA_YOGA_INFO["Gaja Kesari"]
            raja_yogas.append({
                "name":                "Gaja Kesari Yoga",
                "type":                "Raja Yoga",
                "description":         info["description"],
                "effects":             info["effects"],
                "spiritual":           info["spiritual"],
                "strength":            "Strong",
                "activation_period":   "This yoga bears special fruit during the Jupiter or Moon Mahadasha.",
                "enhancement_tip":     "Monday and Thursday fasting, chanting Moon-Jupiter mantras and acts of knowledge-sharing keep this yoga active.",
            })
    return raja_yogas


def _get_kendra_lords(ascendant: str) -> List[str]:
    return ["Sun", "Moon", "Venus", "Saturn"]


def _get_trikona_lords(ascendant: str) -> List[str]:
    return ["Jupiter", "Mars"]


# ── Dhana Yogas ───────────────────────────────────────────────────────────────

_DHANA_YOGA_INFO = {
    "general": {
        "description": (
            "Dhana Yogas are combinations in the horoscope that indicate financial prosperity, material success and wealth accumulation. "
            "They form when benefic planets occupy wealth houses (2nd, 5th, 9th, 11th) or Kendra-Trikona positions. "
            "The fruits of these yogas depend on the individual's effort and karma. "
            "Timely, well-directed action aligned with one's chart brings financial stability and prosperity."
        ),
        "effects": [
            "Financial stability and long-term prosperity",
            "Success in business and industry",
            "Acquisition of immovable property and vehicles",
            "Excellent sources of income",
            "Financial security for the family",
            "Good returns on investments",
            "Unexpected financial gains",
            "Acquisition of gold, jewellery and valuables",
        ],
        "spiritual": "The true purpose of Dhana Yoga is not merely to accumulate wealth — but to use it for the benefit of society. Charity and service strengthen Dhana Yoga further.",
    },
    "Lakshmi": {
        "description": (
            "Lakshmi Yoga is a magnificent yoga for wealth, luxury and happiness. "
            "It forms when Venus — the planet of Lakshmi — occupies a Kendra or Trikona house. "
            "Venus is the planet of beauty, love, art and material pleasures. "
            "Under the influence of this yoga, the native's life fills with abundance, beauty and comfort."
        ),
        "effects": [
            "Financial abundance and great material prosperity",
            "Talent for beauty, art and music",
            "A happy and harmonious married life",
            "Excellence in food, clothing and lifestyle",
            "Success in artistic and creative fields",
            "Social prestige and widespread popularity",
            "Acquisition of vehicles, homes and comforts",
            "A joyful, positive outlook on life",
            "Happiness in love and relationships",
            "All types of material comfort and worldly pleasures",
        ],
        "spiritual": "Lakshmi is not merely the goddess of wealth — she represents purity, beauty and an abundant life. Those with this yoga should remain ever-grateful and generous.",
    },
}

def _detect_dhana_yogas(planet_positions: Dict[str, Dict[str, Any]], ascendant: str) -> List[Dict[str, Any]]:
    dhana_yogas = []
    info = _DHANA_YOGA_INFO["general"]
    for planet in ["Venus", "Jupiter", "Mercury"]:
        if planet in planet_positions:
            house = planet_positions[planet]["house"]
            if house in [2, 5, 9, 11]:
                dhana_yogas.append({
                    "name":              f"{planet} in House {house} — Dhana Yoga",
                    "type":              "Dhana Yoga",
                    "description":       info["description"] + f" {planet} in House {house} indicates financial prosperity and growth of wealth.",
                    "effects":           info["effects"],
                    "spiritual":         info["spiritual"],
                    "strength":          "Moderate",
                    "activation_period": f"This yoga bears special fruit during the Mahadasha of {planet}.",
                    "enhancement_tip":   f"Remedies related to {planet} and maintaining financial discipline strengthen this yoga.",
                })
    if "Venus" in planet_positions:
        vh = planet_positions["Venus"]["house"]
        if vh in [1, 4, 5, 7, 9, 10]:
            linfo = _DHANA_YOGA_INFO["Lakshmi"]
            dhana_yogas.append({
                "name":              "Lakshmi Yoga",
                "type":              "Dhana Yoga",
                "description":       linfo["description"],
                "effects":           linfo["effects"],
                "spiritual":         linfo["spiritual"],
                "strength":          "Strong",
                "activation_period": "This yoga bears special fruit during the Venus Mahadasha and on Fridays.",
                "enhancement_tip":   "Friday Lakshmi puja, wearing white garments and acts of charity keep this yoga active.",
            })
    return dhana_yogas


# ── Arista Yogas ──────────────────────────────────────────────────────────────

_ARISTA_REMEDIES = {
    "Saturn": {
        "description": (
            "Saturn in a dusthana house (6th, 8th or 12th) increases the likelihood of delays, obstacles and harsh circumstances in life. "
            "However, this is a period of learning — Saturn does not break you, it builds you. "
            "The effects of this yoga can be mitigated through patience, service and humility."
        ),
        "effects": [
            "Sudden obstacles in career",
            "Financial delays and risk of debt",
            "Health issues related to bones, joints or skin",
            "Tension in social relationships",
            "Feelings of isolation and loneliness",
            "Risk of mental stress and depression",
            "Conflict with father or authority figures",
            "Possibility of legal difficulties",
        ],
        "remedy": [
            "Visit a Saturn temple on Saturdays and perform oil abhishek",
            "Donate black clothing, sesame seeds and iron to the needy",
            "Chant 'Om Sham Shanaishcharaya Namah' daily",
            "Observe a fast on Saturdays",
            "Serve the poor and people with disabilities",
            "Offer food to black horses or black dogs",
        ],
        "spiritual": "Saturn is the god of justice — he does not give suffering, he gives lessons. Good deeds performed during this period yield tenfold results.",
    },
    "Mars": {
        "description": (
            "Mars in a dusthana house increases the likelihood of aggression, accidents and conflict. "
            "When Mars energy is channelled into constructive work, it becomes an extraordinary force."
        ),
        "effects": [
            "Risk of accidents or surgery",
            "Conflict in married life",
            "Trouble from enemies",
            "Blood-related and heat-induced illnesses",
            "Losses from impulsive decisions",
            "Getting entangled in legal disputes",
        ],
        "remedy": [
            "Visit a Hanuman temple on Tuesdays and offer sindoor",
            "Donate red lentils and red objects to the needy",
            "Chant 'Om Am Angarakaya Namah'",
            "Observe a fast on Tuesdays",
            "Consider wearing Red Coral (on astrologer's advice)",
        ],
        "spiritual": "Mars energy is a gift — when directed correctly, it produces extraordinary achievement.",
    },
    "Rahu": {
        "description": (
            "Rahu in a dusthana house increases the likelihood of illusion, unexpected crises and uncertainty in life. "
            "Rahu is the planet of desires — spiritual practice calms its effects significantly."
        ),
        "effects": [
            "Mental restlessness and confusion",
            "Unexpected situations abroad or far from home",
            "Risk of poison, accidents and enemies",
            "Misunderstandings and conflicts in the family",
            "Risk of defamation through false accusations",
            "Possibility of being drawn toward addiction",
        ],
        "remedy": [
            "Chant Durga Saptashati or Durga mantras",
            "Donate to orphanages on Wednesdays",
            "Consider wearing Hessonite Garnet (on astrologer's advice)",
            "Perform Nag Puja on Nag Panchami",
            "Meditate before sleeping at night",
        ],
        "spiritual": "Rahu is the planet of illusion — awareness and self-knowledge are its only true remedy.",
    },
    "Ketu": {
        "description": (
            "Ketu in a dusthana house increases the likelihood of sudden changes, isolation and unexpected life situations. "
            "Ketu is the planet of liberation — its effects become favourable through spiritual practice."
        ),
        "effects": [
            "Sudden major life changes",
            "Feelings of isolation and disconnection from society",
            "Unexplained fears and anxieties",
            "Health concerns related to feet, nervous system and skin",
            "Intense spiritual seeking and longing",
            "Attachment to the past",
        ],
        "remedy": [
            "Perform Ganesha puja and chant Ganesha mantras",
            "Feed dogs and cows on Thursdays",
            "Consider wearing Cat's Eye gemstone (on astrologer's advice)",
            "Spend time in meditation and solitude",
            "Maintain a regular spiritual practice",
        ],
        "spiritual": "Ketu shows the path to the soul's liberation. Its effects are pacified through detachment from the material world.",
    },
    "Moon": {
        "description": (
            "Kemadruma Yoga forms when no planet occupies the houses on either side of the Moon. "
            "This can make the native's mind feel unstable, alone and unsupported. "
            "However, its effects are greatly reduced by Jupiter or benefic planets aspecting the Moon, or by a strong ascendant."
        ),
        "effects": [
            "Emotional instability and mood swings",
            "A sense of mental isolation",
            "Tension in the relationship with the mother",
            "Lack of self-confidence",
            "Difficulty making decisions",
            "Financial instability",
        ],
        "remedy": [
            "Fast on Mondays and worship Lord Shiva",
            "Consider wearing a Pearl gemstone",
            "Chant 'Om Somaya Namah'",
            "Donate white objects to the needy",
            "Work on repairing and nurturing the relationship with your mother",
        ],
        "spiritual": "The Moon is the planet of the mind — mental peace is the only true remedy for Kemadruma Yoga.",
    },
}

def _detect_arista_yogas(planet_positions: Dict[str, Dict[str, Any]], ascendant: str) -> List[Dict[str, Any]]:
    arista_yogas = []
    for planet in ["Saturn", "Mars", "Rahu", "Ketu"]:
        if planet in planet_positions:
            house = planet_positions[planet]["house"]
            if house in [6, 8, 12]:
                info = _ARISTA_REMEDIES[planet]
                arista_yogas.append({
                    "name":           f"{planet} in House {house} — Arista Yoga",
                    "type":           "Arista Yoga",
                    "description":    info["description"],
                    "effects":        info["effects"],
                    "remedy":         info["remedy"],
                    "spiritual":      info["spiritual"],
                    "strength":       "Moderate",
                    "important_note": f"{planet} in House {house} calls for special attention and remedies in this area of life.",
                })
    if "Moon" in planet_positions:
        info = _ARISTA_REMEDIES["Moon"]
        arista_yogas.append({
            "name":           "Kemadruma Yoga Check",
            "type":           "Arista Yoga",
            "description":    info["description"],
            "effects":        info["effects"],
            "remedy":         info["remedy"],
            "spiritual":      info["spiritual"],
            "strength":       "Weak",
            "important_note": "Whether this yoga is present can only be confirmed by examining the full chart. Please consult an astrologer.",
        })
    return arista_yogas


# ── Other Yogas ───────────────────────────────────────────────────────────────

_OTHER_YOGA_INFO = {
    "Budhaditya": {
        "description": (
            "Budhaditya Yoga forms when the Sun and Mercury occupy the same sign. "
            "This is a great yoga for knowledge, intelligence and communication skills. "
            "The Sun represents the soul and Mercury represents the intellect — their union creates "
            "powerful mental acuity, sharp reasoning and highly practical intelligence in the native."
        ),
        "effects": [
            "Extraordinary intelligence and sharp logical thinking",
            "Excellent communication skills and oratory",
            "Special talent in education, writing and research",
            "Success in commerce and business through sharp intellect",
            "Interest in technology and science",
            "Rapid learning ability",
            "Effective public speaking and oratory",
            "Easy rapport with intellectuals and scholars",
        ],
        "spiritual": "Budhaditya Yoga is the brilliance of the intellect. Its true fruit is yielded when this knowledge is used for the good of society.",
    },
    "Saraswati": {
        "description": (
            "Saraswati Yoga forms when Mercury, Venus and Jupiter all occupy Kendra or Trikona houses. "
            "This is a magnificent yoga for knowledge, art, music, literature and creativity. "
            "The three forms of Goddess Saraswati — knowledge (Jupiter), art (Venus) and language (Mercury) — "
            "coming together creates an incomparable force of creative and intellectual power."
        ),
        "effects": [
            "Special talent in art, music, dance or literature",
            "High academic ability and intellectual capacity",
            "Skill in language, poetry and writing",
            "Interest in spiritual knowledge and philosophy",
            "Prestige and recognition in the field of education",
            "Success in creative professions",
            "An important role in cultural life",
            "The ability to share and spread knowledge",
        ],
        "spiritual": "Saraswati Yoga is the blessing of knowledge. Its true manifestation occurs when the native spreads and shares that knowledge with others.",
    },
    "Viparita Raja": {
        "description": (
            "Viparita Raja Yoga is a mysterious and powerful yoga. "
            "It forms when the lords of the dusthana houses (6th, 8th, 12th) occupy each other's houses or aspect each other. "
            "This yoga gives the power to achieve unexpected success through adversity. "
            "Defeating enemies, turning crises into golden opportunities — these are the hallmarks of this yoga."
        ),
        "effects": [
            "Victory over enemies, rivals and obstacles",
            "Strength to rise from extremely difficult circumstances",
            "Crises transformed into opportunities",
            "Success through unexpected and unconventional means",
            "Remarkable resilience in adverse situations",
            "Possibility of gaining from or through enemies",
        ],
        "spiritual": "Viparita Raja Yoga is the path from darkness to light. For these individuals, adversity itself becomes the greatest teacher.",
    },
}

def _detect_other_yogas(planet_positions: Dict[str, Dict[str, Any]], ascendant: str) -> List[Dict[str, Any]]:
    other_yogas = []
    if "Sun" in planet_positions and "Mercury" in planet_positions:
        if planet_positions["Sun"]["sign"] == planet_positions["Mercury"]["sign"]:
            info = _OTHER_YOGA_INFO["Budhaditya"]
            other_yogas.append({
                "name":                "Budhaditya Yoga",
                "type":                "Benefic Yoga",
                "description":         info["description"],
                "effects":             info["effects"],
                "spiritual":           info["spiritual"],
                "strength":            "Strong",
                "activation_period":   "This yoga bears special fruit during the Sun or Mercury Mahadasha.",
                "enhancement_tip":     "Wednesday Mercury worship, using green colour and consistent investment in education keep this yoga active.",
            })
    if all(p in planet_positions for p in ["Mercury", "Venus", "Jupiter"]):
        auspicious = [1, 4, 5, 7, 9, 10]
        mh = planet_positions["Mercury"]["house"]
        vh = planet_positions["Venus"]["house"]
        jh = planet_positions["Jupiter"]["house"]
        if all(h in auspicious for h in [mh, vh, jh]):
            info = _OTHER_YOGA_INFO["Saraswati"]
            other_yogas.append({
                "name":                "Saraswati Yoga",
                "type":                "Benefic Yoga",
                "description":         info["description"],
                "effects":             info["effects"],
                "spiritual":           info["spiritual"],
                "strength":            "Strong",
                "activation_period":   "This yoga bears special fruit during the Mahadasha of Mercury, Venus or Jupiter.",
                "enhancement_tip":     "Sharing knowledge (vidyadaan), practising the arts and Saraswati puja strengthen this yoga.",
            })
    info = _OTHER_YOGA_INFO["Viparita Raja"]
    other_yogas.append({
        "name":                "Viparita Raja Yoga Check",
        "type":                "Special Yoga",
        "description":         info["description"],
        "effects":             info["effects"],
        "spiritual":           info["spiritual"],
        "strength":            "Variable",
        "activation_period":   "This yoga activates during the Mahadasha of the lords of the 6th, 8th or 12th houses.",
        "enhancement_tip":     "Facing challenges head-on and maintaining courage in adversity is the finest activation of this yoga.",
    })
    return other_yogas


# ── Summary ───────────────────────────────────────────────────────────────────

def _generate_yoga_summary(yogas: Dict[str, List[Dict[str, Any]]]) -> str:
    total = sum(len(y) for y in yogas.values())
    if total == 0:
        return (
            "No significant yogas were detected in this horoscope. "
            "Focus on strengthening the benefic planets. "
            "Regular meditation, charity and righteous living enrich life."
        )
    parts = []
    if yogas["raja_yogas"]:
        parts.append(f"{len(yogas['raja_yogas'])} Raja Yoga(s) for power and authority")
    if yogas["dhana_yogas"]:
        parts.append(f"{len(yogas['dhana_yogas'])} Dhana Yoga(s) for wealth and prosperity")
    if yogas["arista_yogas"]:
        parts.append(f"{len(yogas['arista_yogas'])} Arista Yoga(s) requiring attention and remedies")
    if yogas["other_yogas"]:
        parts.append(f"{len(yogas['other_yogas'])} other significant yoga(s)")
    return (
        "Your chart contains: " + ", ".join(parts) + ". "
        "The fruits of these yogas depend on your effort, karma and conduct. "
        "Consulting an experienced astrologer to strengthen the benefic yogas "
        "and mitigate the effects of the Arista yogas is advisable."
    )
