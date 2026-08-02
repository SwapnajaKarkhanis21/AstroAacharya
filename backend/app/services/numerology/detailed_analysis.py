"""
Extended detailed analysis — multi-paragraph deterministic content.
"""

from datetime import date, datetime

from backend.app.services.numerology.calculator import _parse_dob, reduce_number
from backend.app.services.numerology.interpretations import _get_data

# Deep dive per core number (1-9, 11, 22, 33)
NUMBER_DEEP_DIVE = {
    1: (
        "As a Number 1 soul, you carry the primal spark of creation. Your path is not to follow "
        "but to illuminate the way for others. Throughout life you will be tested to stand alone "
        "with conviction — each test strengthens your ability to manifest ideas into reality. "
        "You are designed for pioneering work: new ventures, leadership roles, and situations "
        "where initiative matters more than consensus. When balanced, you inspire; when imbalanced, "
        "isolation and pride may block your growth. Anchor yourself in humility and daily gratitude."
    ),
    2: (
        "Number 2 is the sacred diplomat of numerology. Your gift is sensing undercurrents in "
        "people and environments that others miss. You thrive in partnership, mediation, and "
        "supportive roles where emotional intelligence is currency. Your challenge is learning "
        "that your sensitivity is strength — not weakness requiring apology. Boundaries and "
        "self-worth practices will transform relationships from dependency into divine union."
    ),
    3: (
        "The Number 3 vibration is joy made visible. You came to express, communicate, and "
        "uplift through creativity. Words, art, performance, and social connection are your "
        "channels of dharma. Scattered energy is your primary shadow — focus and completion "
        "rituals will turn talent into legacy. When you speak your truth with optimism, doors "
        "open in media, teaching, and artistic fields."
    ),
    4: (
        "Number 4 builds temples brick by brick. Your soul chose discipline, structure, and "
        "reliable effort as spiritual practice. Success comes through steady persistence. "
        "You are trustworthy in crisis; others depend on your steadiness. Rigidity and fear of "
        "change are lessons to soften through flexibility exercises and walks in nature."
    ),
    5: (
        "Freedom is your scripture. Number 5 seeks experience, travel, and transformation. "
        "You adapt faster than most and thrive in dynamic environments. The shadow is restlessness "
        "and impulsive choices — anchor with breathwork, daily routines, and ethical boundaries. "
        "Marketing, sales, journalism, and adventure careers align with your cosmic design."
    ),
    6: (
        "Number 6 is the heart of the home. Service, beauty, family, and responsibility define "
        "your path. You heal through presence and create harmony where there was conflict. "
        "Martyrdom and over-control are traps — love yourself with the devotion you give others. "
        "Marriage, design, healthcare, and counseling are natural expressions of your vibration."
    ),
    7: (
        "The mystic seeker — Number 7 walks between worlds. Analysis, spirituality, and solitude "
        "refine your wisdom. You are not meant for superficial crowds; depth is your requirement. "
        "Trust periods of withdrawal as incubation, not failure. Research, science, metaphysics, "
        "and writing suit your introspective mastery."
    ),
    8: (
        "Number 8 commands the material plane with karmic intensity. Power, wealth, and authority "
        "are your classroom. Ethical use of influence determines whether karma rewards or corrects. "
        "You can build empires and lift communities when ego serves mission. Balance ambition with "
        "charity, discipline with compassion."
    ),
    9: (
        "The humanitarian completion number. Number 9 feels the world's pain and beauty equally. "
        "You are here to finish cycles, forgive, and serve beyond self. Artistic and philanthropic "
        "paths fulfill you. Learn release — what ends makes space for soul-aligned beginnings."
    ),
    11: (
        "Master Number 11 — the intuitive illuminator. Heightened nervous sensitivity and spiritual "
        "vision are your gifts. You inspire without trying but must ground visions in daily practice "
        "or anxiety overwhelms. Teaching, healing, and inspirational leadership are your calling."
    ),
    22: (
        "Master Number 22 — the master builder. You dream in cathedrals, not cottages. Large-scale "
        "projects, organizations, and legacy structures are your arena. Pressure is constant; "
        "delegate, rest, and align only with ethical missions worthy of your scale."
    ),
    33: (
        "Master Number 33 — the master teacher. Christ consciousness in service: healing through love, "
        "teaching through compassion. You uplift masses but must heal self first. Retreat, seva, "
        "and heart-centered leadership define your highest expression."
    ),
}

ZODIAC_SIGNS = [
    ("Capricorn", (1, 1), (1, 19), "Saturn — discipline, ambition, legacy building."),
    ("Aquarius", (1, 20), (2, 18), "Uranus — innovation, humanitarian vision, independence."),
    ("Pisces", (2, 19), (3, 20), "Neptune — intuition, compassion, artistic depth."),
    ("Aries", (3, 21), (4, 19), "Mars — courage, initiative, pioneering fire."),
    ("Taurus", (4, 20), (5, 20), "Venus — stability, sensuality, material mastery."),
    ("Gemini", (5, 21), (6, 20), "Mercury — communication, wit, intellectual curiosity."),
    ("Cancer", (6, 21), (7, 22), "Moon — nurturing, emotional depth, home focus."),
    ("Leo", (7, 23), (8, 22), "Sun — charisma, creativity, noble leadership."),
    ("Virgo", (8, 23), (9, 22), "Mercury — precision, service, analytical healing."),
    ("Libra", (9, 23), (10, 22), "Venus — balance, justice, partnership harmony."),
    ("Scorpio", (10, 23), (11, 21), "Pluto — transformation, intensity, rebirth."),
    ("Sagittarius", (11, 22), (12, 21), "Jupiter — wisdom, expansion, spiritual quest."),
]

RISING_BY_HOUR = [
    ((0, 4), (
        "Introspective / Mystical Rising — You were born in the still heart of night, endowing you with a naturally contemplative and perceptive inner life. "
        "You perceive subtleties others overlook and are drawn to depth over surface. Night hours recharge you; silence is your sanctuary. "
        "Your intuition borders on the psychic — trust the quiet inner voice that speaks clearest in darkness. "
        "Spiritual study, meditation, and solitary creative work are your most powerful channels. "
        "Remedy: Light a ghee lamp at dusk and sit in silence for 5 minutes to honour your nocturnal soul."
    )),
    ((4, 8), (
        "Dawn / Renewal Rising — Born as the earth turns toward the sun, you carry a perpetual energy of fresh starts and disciplined beginnings. "
        "Health, morning routines, and purposeful effort define your best days. You work best with early hours and long-term consistency. "
        "Others perceive you as reliable, grounded, and self-motivated. Opportunities come through steady preparation rather than sudden luck. "
        "Your vitality is your greatest resource — protect it with wholesome food, early sleep, and regular physical practice. "
        "Remedy: Surya namaskar at sunrise and brief gratitude journaling each morning align you with this rising's full power."
    )),
    ((8, 12), (
        "Solar / Visibility Rising — Born when the sun climbs high, you are naturally inclined toward public life, recognition, and forward momentum. "
        "Career growth, social presence, and leadership opportunities find you when you show up authentically. "
        "Your energy peaks mid-morning and your creative thinking is sharpest before noon. "
        "People notice you; use that visibility with intention and generosity rather than ego. "
        "This rising supports entrepreneurship, media presence, and positions of influence. "
        "Remedy: Begin important work or meetings in the morning hours; connect with the sun consciously each day."
    )),
    ((12, 16), (
        "Midday / Expression Rising — Born at the zenith of the day, your nature is communicative, creatively charged, and socially magnetic. "
        "Words, ideas, and self-expression are your most powerful tools. You think out loud and inspire others through conversation and storytelling. "
        "Creative fields, writing, teaching, counselling, and performance align with your midday energy signature. "
        "Guard against scattered energy — focus and completion are your growth edges. "
        "Remedy: Channel your expressive gifts into a daily creative practice, even if brief; consistency transforms talent into legacy."
    )),
    ((16, 20), (
        "Twilight / Relational Rising — Born at the golden hour, you carry a naturally harmonious and emotionally attuned presence. "
        "Relationships, beauty, art, and deep human connection are your true currency. You thrive when giving and receiving genuine care. "
        "Partnerships — personal and professional — are where your greatest growth and joy live. "
        "You have a refined aesthetic sense and the ability to create warmth wherever you are. "
        "Remedy: Spend time near water or in nature at dusk; maintain a gratitude practice focused on relationships."
    )),
    ((20, 24), (
        "Evening / Reflective Rising — Born as the day quiets, you carry wisdom, depth, and a strong orientation toward home, family, and inner life. "
        "You are a natural contemplator who processes experiences deeply before acting. Spiritual study, ancestral connection, and long-term thinking suit you. "
        "Evening hours are your most productive; honour this by protecting your nights from excessive noise or digital stimulation. "
        "Your strength grows through reflection, prayer, and conscious rituals around rest and sleep. "
        "Remedy: A brief evening meditation or reading of sacred or inspiring text before sleep strengthens this rising's gifts."
    )),
]

MISSING_NUMBER_DEEP = {
    1: "Missing 1 indicates lessons in self-confidence and independent decision-making. Develop leadership through small daily choices. Affirm: 'I am worthy to lead my life.'",
    2: "Missing 2 suggests learning patience, cooperation, and emotional diplomacy. Practice listening without fixing. Partnership skills grow through vulnerability.",
    3: "Missing 3 calls for creative expression and joyful communication. Sing, write, or speak affirmations daily to activate this energy.",
    4: "Missing 4 requires building structure — routines, budgets, organized spaces. Grounding creates the stability your chart seeks.",
    5: "Missing 5 invites healthy change, travel, and adaptability. Short trips and new experiences balance rigidity.",
    6: "Missing 6 emphasizes home, family, and beauty. Nurture your living space and relationships with conscious care.",
    7: "Missing 7 points to spiritual study and solitude. Meditation and scripture reading awaken inner wisdom.",
    8: "Missing 8 highlights financial discipline and ethical power. Track expenses and practice fair leadership.",
    9: "Missing 9 teaches release and compassion. Forgive, donate, and complete unfinished emotional cycles.",
}

REPEATED_NUMBER_DEEP = {
    1: "Repeated 1 amplifies leadership — guard against ego and dominance.",
    2: "Repeated 2 intensifies sensitivity — emotional mastery is key.",
    3: "Repeated 3 multiplies creativity — channel into focused projects.",
    4: "Repeated 4 doubles discipline — avoid rigidity and overwork.",
    5: "Repeated 5 magnifies change — ground impulsive tendencies.",
    6: "Repeated 6 strengthens nurturing — balance giving with self-care.",
    7: "Repeated 7 deepens spirituality — avoid isolation.",
    8: "Repeated 8 amplifies karma and wealth themes — stay ethical.",
    9: "Repeated 9 heightens completion energy — let go gracefully.",
}


def _resolve_sign(dob: date) -> tuple:
    m, d = dob.month, dob.day
    for name, (sm, sd), (em, ed), traits in ZODIAC_SIGNS:
        if sm == em:
            if (sm, sd) <= (m, d) <= (em, ed):
                return name, traits
        elif sm > em:  # Capricorn wrap
            if (m, d) >= (sm, sd) or (m, d) <= (em, ed):
                return name, traits
        else:
            if (sm, sd) <= (m, d) <= (em, ed):
                return name, traits
    return "Capricorn", ZODIAC_SIGNS[0][3]


def _rising_from_time(birth_time: str) -> str:
    try:
        parts = birth_time.replace(".", ":").split(":")
        hour = int(parts[0])
        if len(parts) > 1 and "pm" in birth_time.lower() and hour < 12:
            hour += 12
    except (ValueError, IndexError):
        hour = 12
    for (h0, h1), text in RISING_BY_HOUR:
        if h0 <= hour < h1:
            return text
    return RISING_BY_HOUR[2][1]


def get_number_deep_analysis(number: int) -> str:
    if number in NUMBER_DEEP_DIVE:
        return NUMBER_DEEP_DIVE[number]
    return NUMBER_DEEP_DIVE.get(reduce_number(number, False), NUMBER_DEEP_DIVE[9])


def get_all_core_number_analyses(numerology: dict) -> dict:
    """Detailed paragraph for each calculated number."""
    lp = numerology["life_path"]
    return {
        "life_path": {
            "number": lp,
            "title": _get_data(lp)["title"],
            "summary": get_number_deep_analysis(lp),
            "full": _get_data(lp),
        },
        "destiny": {
            "number": numerology["destiny"],
            "summary": get_number_deep_analysis(numerology["destiny"]),
        },
        "soul": {
            "number": numerology["soul"],
            "summary": get_number_deep_analysis(numerology["soul"]),
        },
        "personality": {
            "number": numerology["personality"],
            "summary": get_number_deep_analysis(numerology["personality"]),
        },
        "birthday": {
            "number": numerology["birthday"],
            "summary": (
                f"Your Birthday Number {numerology['birthday']} reveals special talents activated on your birth day. "
                + get_number_deep_analysis(numerology["birthday"])
            ),
        },
        "maturity": {
            "number": numerology["maturity"],
            "summary": (
                f"Maturity Number {numerology['maturity']} describes who you become after age 35–40 — your evolved self. "
                + get_number_deep_analysis(numerology["maturity"])
            ),
        },
    }


def get_loshu_detailed(loshu: dict) -> dict:
    """Expanded Lo Shu narrative."""
    missing = loshu.get("missing_numbers", [])
    repeated = loshu.get("repeated_numbers", [])
    planes = loshu.get("planes", {})

    missing_text = [
        {"number": n, "analysis": MISSING_NUMBER_DEEP.get(n, "")}
        for n in missing
    ]
    repeated_text = [
        {"number": r["number"], "count": r["count"], "analysis": REPEATED_NUMBER_DEEP.get(r["number"], "")}
        for r in repeated
    ]

    overview = (
        f"Your Lo Shu Grid maps innate strengths and karmic gaps from your date of birth. "
        f"Mental plane is {planes['mental_plane']['level']} (score {planes['mental_plane']['score']}), "
        f"emotional plane is {planes['emotional_plane']['level']} (score {planes['emotional_plane']['score']}), "
        f"and practical plane is {planes['practical_plane']['level']} (score {planes['practical_plane']['score']}). "
    )
    if missing:
        overview += f"Missing digits {', '.join(str(n) for n in missing)} are growth areas requiring conscious activation. "
    if repeated:
        overview += "Repeated digits show amplified energies to master with awareness."

    return {
        "overview": overview,
        "missing_analysis": missing_text,
        "repeated_analysis": repeated_text,
        "planes": planes,
    }


def get_astro_style_report(date_of_birth, birth_time: str, birth_place: str) -> dict:
    """Deterministic astrology-style profile from birth data (no AI)."""
    dob = _parse_dob(date_of_birth)
    sign, sign_traits = _resolve_sign(dob)
    rising = _rising_from_time(birth_time)
    birth_day_num = reduce_number(dob.day)
    moon_data = _get_data(birth_day_num)
    moon_style = moon_data["title"]
    moon_desc = moon_data.get("personality", moon_data.get("description", ""))

    # Build richer moon archetype string
    moon_archetype_text = moon_style
    if moon_desc:
        # Trim to first two sentences for concise display
        sentences = [s.strip() for s in moon_desc.replace("।", ".").split(".") if s.strip()]
        short_desc = ". ".join(sentences[:2]) + ("." if sentences else "")
        moon_archetype_text = f"{moon_style} — {short_desc}"

    return {
        "sun_sign": sign,
        "sun_traits": sign_traits,
        "rising_energy": rising,
        "moon_archetype": moon_archetype_text,
        "birth_day_number": birth_day_num,
        "birth_place_influence": (
            f"Birth place '{birth_place}' anchors your chart to earthly coordinates. "
            f"Geographic energy blends with your {sign} solar nature — this location carries its own karmic imprint that colours your early environment, "
            f"subconscious conditioning, and the cultural archetypes through which you instinctively interpret the world. "
            f"For remedies and practices, honour local land energy: connect with regional sacred sites, use locally sourced herbs or flowers, "
            f"and acknowledge the ancestral lineages rooted in your place of birth. "
            f"The latitude and longitude of '{birth_place}' subtly modulate your Ascendant degree and house cusps."
        ),
        "cosmic_summary": (
            f"Born under {sign} solar influence with {moon_style} emotional undertones (Birth Day {birth_day_num}), "
            f"your chart weaves together: {sign_traits} "
            f"{rising} "
            f"Your solar sign shapes your conscious identity and life direction; your moon archetype reveals the emotional operating system beneath. "
            f"Together, these layers paint a portrait of someone whose outer expression and inner world carry distinct but complementary energies. "
            f"Integrate this astrological profile with your Life Path numerology for a complete, multi-dimensional soul portrait."
        ),
    }
