"""
English dosha detection — descriptions, effects and remedies in English.
"""
from typing import Dict, Any, List


def detect_doshas(planet_positions: Dict[str, Dict[str, Any]], birth_date: str) -> Dict[str, Any]:
    try:
        doshas = {
            "mangal_dosha":    _detect_mangal_dosha(planet_positions, birth_date),
            "kaal_sarp_dosha": _detect_kaal_sarp_dosha(planet_positions),
            "pitra_dosha":     _detect_pitra_dosha(planet_positions),
            "shani_dosha":     _detect_shani_dosha(planet_positions),
            "chandra_dosha":   _detect_chandra_dosha(planet_positions),
        }
        return {
            "doshas":        doshas,
            "total_doshas":  sum(1 for d in doshas.values() if d["present"]),
            "dosha_summary": _generate_dosha_summary(doshas),
            "remedies":      _generate_remedies(doshas),
        }
    except Exception as e:
        return {"doshas": {}, "total_doshas": 0, "dosha_summary": "", "remedies": {}, "error": str(e)}


# ── Mangal Dosha ─────────────────────────────────────────────────────────────

def _detect_mangal_dosha(planet_positions: Dict[str, Dict[str, Any]], birth_date: str) -> Dict[str, Any]:
    if "Mars" not in planet_positions:
        return {"present": False, "description": "", "severity": "None"}
    mars_house = planet_positions["Mars"]["house"]
    mars_sign  = planet_positions["Mars"].get("sign", "")
    if mars_house in [1, 4, 7, 8, 12]:
        severity = "High" if mars_house in [7, 8] else "Moderate"
        return {
            "present":     True,
            "description": (
                f"Mars is placed in House {mars_house} ({mars_sign}), creating Mangal Dosha. "
                f"Mars is the planet of energy, courage and assertiveness. "
                f"When placed in the 1st, 4th, 7th, 8th or 12th house, it can affect "
                f"marital life, family harmony and health. "
                f"This dosha can be mitigated through pre-marital matching or Vedic remedies."
            ),
            "severity":               severity,
            "house":                  mars_house,
            "effects":                _get_mangal_dosha_effects(mars_house),
            "spiritual_significance": _mangal_spiritual(mars_house),
            "cancellation_rules":     _mangal_cancellation(),
        }
    return {"present": False, "description": "", "severity": "None"}


def _get_mangal_dosha_effects(house: int) -> List[str]:
    effects_map = {
        1: [
            "Delay in marriage or difficulty finding a suitable partner",
            "Aggressive, impulsive and short-tempered personality traits",
            "Physical health challenges including blood pressure and inflammatory conditions",
            "Frequent arguments and conflicts with spouse or life partner",
            "Tendency towards rash decisions and hasty actions",
            "Mental restlessness, anxiety and an inability to stay calm",
            "A domineering attitude that can alienate close relationships",
            "Accidents or injuries involving fire, sharp instruments or vehicles",
            "Elevated energy levels that, if uncontrolled, cause self-harm",
            "Difficulty accepting authority or following instructions from superiors",
            "Competitive nature that turns even minor disagreements into battles",
            "Skin disorders, fevers and conditions arising from excess heat (pitta) in the body",
            "Career setbacks due to impulsive communication or confrontational behaviour",
            "Strained friendships and social relationships due to a forceful personality",
            "Strong sexual drive that, if unregulated, leads to inappropriate attachments",
            "Potential for head injuries or frequent headaches",
            "Difficulty maintaining long-term partnerships, professional or personal",
            "Some impact on overall longevity if other malefic combinations are present",
            "Excessive ambition that overrides ethical boundaries",
            "Risk of financial loss through hasty investments or impulsive spending",
        ],
        4: [
            "Chronic tension and conflicts in domestic and family life",
            "High risk of vehicle accidents, particularly with two-wheelers or fast vehicles",
            "Disputes over ancestral or self-acquired property and real estate",
            "Strained, difficult or adversarial relationship with the mother",
            "Persistent lack of peace and harmony within the home environment",
            "Challenges in purchasing or settling in a permanent home",
            "Sudden losses related to land, vehicles or household assets",
            "A restless mind that prevents emotional contentment at home",
            "Possibility of the native or a family member suffering from heart-related ailments",
            "Tension between family members leading to frequent quarrels",
            "Negative impact on the native's academic performance during schooling",
            "Tendency to relocate frequently without finding a stable, settled base",
            "Emotional distance from family members, feeling like a stranger at home",
            "Financial strain caused by unexpected home-related expenses or repairs",
            "Loss of maternal inheritance or disputes with maternal relatives",
            "Risk of fire accidents or damage to the home through heat or electrical faults",
            "Difficulty inheriting or benefiting from ancestral wealth",
            "Mother's health may be a source of ongoing worry and expenditure",
            "Suppressed childhood trauma that resurfaces and affects adult relationships",
            "Challenges in building emotional security and a sense of belonging",
        ],
        7: [
            "Serious marital discord, frequent quarrels and deep incompatibility with spouse",
            "Elevated risk of divorce, separation or prolonged legal battles over the marriage",
            "Adverse impact on the spouse's health, vitality or longevity",
            "Significant problems in business partnerships, including betrayal or financial loss",
            "Growing emotional distance, coldness and indifference within the marriage",
            "Financial struggles and power struggles within the marital relationship",
            "Delayed marriage or multiple failed relationships before settling down",
            "Domineering or controlling behaviour that damages the marital bond",
            "Spouse may also carry anger issues or aggressive traits",
            "Interference from in-laws or third parties creating marital tension",
            "Legal disputes arising from partnerships, contracts or business dealings",
            "Sexual incompatibility or dissatisfaction leading to frustration in marriage",
            "The native may attract an aggressive, impulsive or manipulative partner",
            "Risk of physical altercations or domestic volatility in severe cases",
            "Loss of social standing or reputation connected to marital breakdowns",
            "Financial dependency on the spouse creating resentment and power imbalance",
            "Difficulty finding compromise or middle ground in important decisions",
            "Deep-seated fear of commitment that creates self-sabotage in relationships",
            "Second marriage may be more stable but still carries karmic challenges",
            "Career setbacks caused by distraction from marital or partnership conflicts",
        ],
        8: [
            "Adverse effect on the spouse's longevity, health or overall well-being",
            "Sudden and unexpected financial losses, often through misfortune or theft",
            "High risk of accidents, surgeries or serious physical injuries",
            "Bitter disputes over inheritance, wills or ancestral property",
            "Damage or harm orchestrated by hidden enemies working behind the scenes",
            "Mental trauma, emotional shock or psychological disturbances",
            "Chronic or hidden illnesses that are difficult to diagnose or treat",
            "Difficulty benefiting from insurance, legacies or others' financial support",
            "Danger from occult practices, black magic or negative spiritual energies",
            "Intense transformative crises that force drastic life changes",
            "Marital life marked by secrecy, mistrust and hidden tensions",
            "The native may face life-threatening situations, especially during Mars dashas",
            "Complicated joint finances with a partner, leading to betrayal or loss",
            "Deep-seated fear of death, loss or sudden change affecting mental health",
            "Possibility of encountering violence, crime or dangerous circumstances",
            "Obsessive tendencies, jealousy or possessiveness in close relationships",
            "Reproductive health challenges or complications in childbirth",
            "Setbacks in research, investigation or any work requiring deep excavation",
            "Hidden debts or financial liabilities surfacing at inopportune moments",
            "Spiritual and psychic sensitivity that, without proper guidance, causes distress",
        ],
        12: [
            "Persistent mental stress, overthinking and chronic sleep disorders",
            "Financial instability driven by unnecessary, impulsive and lavish expenditure",
            "Circumstances that force the native to live far from the spouse or family",
            "Physical separation in married life due to career, travel or estrangement",
            "Secret or illicit relationships creating scandal, guilt and social damage",
            "Deviation from spiritual or ethical principles, leading to moral confusion",
            "High expenditure on hospitalisation, foreign travel or legal matters",
            "Tendency toward substance abuse, escapism or addictive behaviours",
            "Difficulties in foreign countries or loss of assets in overseas ventures",
            "Nightmares, disturbed sleep and fear of the unknown during night hours",
            "Isolation, loneliness and a pervasive sense of being misunderstood",
            "Emotional or physical affairs conducted in secrecy causing long-term harm",
            "Imprisonment, detention or confinement in some form in extreme cases",
            "Loss of energy and vitality due to excessive expenditure of physical resources",
            "Spiritual seeking without discipline, leading to confusion rather than clarity",
            "Unfulfilled desires and a nagging sense that something important is missing",
            "Impulsive donations or charity without discernment, leading to financial strain",
            "Challenges in foreign lands including legal troubles or health crises abroad",
            "Unconscious self-destructive patterns undermining long-term goals",
            "Marital dissatisfaction arising from neglect, emotional unavailability or betrayal",
        ],
    }
    return effects_map.get(house, [])


def _mangal_spiritual(house: int) -> str:
    return (
        f"Mangal Dosha is not merely an obstacle — it is a spiritual lesson. "
        f"Mars in House {house} teaches you to develop patience, compassion and "
        f"harmony in relationships. With the right remedies and self-awareness, "
        f"this dosha can be transformed into a source of strength."
    )


def _mangal_cancellation() -> List[str]:
    return [
        "Dosha cancels when both partners have Mangal Dosha (mutual cancellation)",
        "Mars in its own sign (Aries/Scorpio) reduces the dosha's intensity",
        "Jupiter's aspect on Mars significantly reduces the dosha",
        "Exalted Mars (in Capricorn) does not create dosha",
        "Some schools hold that Ketu conjunct Mars cancels the dosha",
    ]


# ── Kaal Sarp Dosha ──────────────────────────────────────────────────────────

def _detect_kaal_sarp_dosha(planet_positions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    if "Rahu" not in planet_positions or "Ketu" not in planet_positions:
        return {"present": False, "description": "", "severity": "None"}
    rahu_house = planet_positions["Rahu"]["house"]
    ketu_house = planet_positions["Ketu"]["house"]
    total   = len([p for p in planet_positions if p not in ["Rahu", "Ketu"]])
    between = total // 2 if abs(rahu_house - ketu_house) == 6 else 0
    if between == total:
        ktype = _determine_kaal_sarp_type(rahu_house)
        return {
            "present":     True,
            "description": (
                f"All planets are enclosed between Rahu (House {rahu_house}) and "
                f"Ketu (House {ketu_house}) — indicating {ktype} Kaal Sarp Dosha. "
                f"This dosha can create unexpected obstacles, struggles and delays in life. "
                f"However, with proper spiritual practice and remedies, it can be transformed "
                f"into profound inner growth."
            ),
            "severity":               "High",
            "type":                   ktype,
            "rahu_house":             rahu_house,
            "ketu_house":             ketu_house,
            "effects":                _kaal_sarp_effects(rahu_house),
            "positive_aspects":       _kaal_sarp_positives(),
            "spiritual_significance": _kaal_sarp_spiritual(),
        }
    return {"present": False, "description": "", "severity": "None"}


def _determine_kaal_sarp_type(rahu_house: int) -> str:
    types = {
        1: "Anant", 2: "Kulik", 3: "Vasuki",
        4: "Shankhapal", 5: "Padma", 6: "Mahapadma",
        7: "Takshak", 8: "Karkotak", 9: "Shankhachud",
        10: "Ghatak", 11: "Vishdhar", 12: "Sheshnag",
    }
    return types.get(rahu_house, "Unknown")


def _kaal_sarp_effects(rahu_house: int) -> List[str]:
    common = [
        "Repeated unexpected difficulties in life",
        "Sudden reversals in career",
        "Lack of financial stability",
        "Abrupt changes in relationships",
        "Constant burden of the past",
        "Lack of self-confidence",
        "Disturbing or intense dreams at night",
        "Delayed results despite sincere efforts",
    ]
    house_specific = {
        1:  ["Impact on health and personality", "Feeling of isolation"],
        7:  ["Problems in marital and business partnerships"],
        10: ["Obstacles in career and social reputation"],
    }
    return common + house_specific.get(rahu_house, [])


def _kaal_sarp_positives() -> List[str]:
    return [
        "Many people with Kaal Sarp Dosha achieve great success, albeit later in life",
        "Extraordinary progress in spiritual practice is possible",
        "Deep awareness and reflection on life's meaning",
        "Remarkable inner strength that emerges after crises",
    ]


def _kaal_sarp_spiritual() -> str:
    return (
        "Kaal Sarp Dosha is considered a result of karmas from past lives. "
        "Its purpose is to purify the soul and reveal the deeper truths of life. "
        "Puja at Trimbakeshwar (Nashik), Ujjain or during Nag Panchami is especially beneficial."
    )


# ── Pitra Dosha ──────────────────────────────────────────────────────────────

def _detect_pitra_dosha(planet_positions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    if "Sun" in planet_positions and "Rahu" in planet_positions:
        sh = planet_positions["Sun"]["house"]
        rh = planet_positions["Rahu"]["house"]
        if sh == rh or abs(sh - rh) in [4, 7]:
            return {
                "present":     True,
                "description": (
                    "The connection between Sun and Rahu in the horoscope indicates Pitra Dosha. "
                    "This dosha is believed to arise from incomplete karmas related to ancestors "
                    "or inadequate respect shown to them. "
                    "It can influence the family across generations."
                ),
                "severity":               "Moderate",
                "sun_house":              sh,
                "rahu_house":             rh,
                "effects":                _pitra_effects(),
                "spiritual_significance": _pitra_spiritual(),
                "identifying_signs":      _pitra_signs(),
            }
    return {"present": False, "description": "", "severity": "None"}


def _pitra_effects() -> List[str]:
    return [
        "Recurring, deeply rooted disputes and chronic tension within the family structure",
        "Sudden, unexplained obstacles and setbacks appearing at critical career junctures",
        "Challenges and delays in conceiving or raising male children",
        "Persistent financial instability with unexpected losses occurring at regular intervals",
        "Delay in finding a suitable marriage partner or recurring marital problems",
        "Frequent and serious illnesses affecting multiple members of the household",
        "A persistent pattern of failure despite hard work, talent and sincere effort",
        "Vivid dreams or visions involving deceased ancestors, demanding attention or resolution",
        "A profound lack of family unity, cooperation and emotional warmth",
        "The same misfortune, addiction or dysfunction repeating across generations",
        "Difficulty completing major life milestones — career, home, marriage — within expected timelines",
        "A sense of carrying an invisible burden or guilt without an obvious cause",
        "Conflict with paternal relatives over ancestral property, customs or responsibilities",
        "Loss of paternal legacy, ancestral land or family business in the native's lifetime",
        "Children in the family showing unexplained health, behavioural or academic difficulties",
        "An inexplicable spiritual unease or feeling of being watched by unseen presences",
        "Recurring financial losses through fraud, misplaced trust or ill-advised investments",
        "The native struggles to establish their own identity, always overshadowed by family legacy",
        "Lack of sustained peace or contentment at home despite material comforts",
        "Karmically driven separations from loved ones, including exile, estrangement or death",
    ]


def _pitra_spiritual() -> str:
    return (
        "Pitra Dosha is not merely a planetary position — it is a karmic matter. "
        "Gratitude toward ancestors, Shraddha rituals and Tarpan ceremonies "
        "can significantly reduce the effects of this dosha. "
        "Offerings made during Pitru Paksha bring peace to ancestral souls "
        "and reduce the dosha's hold on the family."
    )


def _pitra_signs() -> List[str]:
    return [
        "Same problems repeating across multiple generations in the family",
        "Frequent illnesses among male members of the family",
        "Persistent restlessness and conflicts at home",
        "Consequences of ancestors' actions affecting the present generation",
        "Dreams involving deceased ancestors at night",
    ]


# ── Shani Dosha ──────────────────────────────────────────────────────────────

def _detect_shani_dosha(planet_positions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    if "Saturn" not in planet_positions:
        return {"present": False, "description": "", "severity": "None"}
    sh = planet_positions["Saturn"]["house"]
    if sh in [1, 4, 7, 8, 12]:
        dosha_type = "Sade Sati" if sh in [1, 12] else "Dhaiya"
        return {
            "present":     True,
            "description": (
                f"Saturn in House {sh} indicates {dosha_type}. "
                f"Saturn is the planet of karma, discipline and life's lessons. "
                f"Shani Dosha represents a period of tests in life — but with right conduct, "
                f"Saturn makes you immensely strong and mature."
            ),
            "severity":               "High" if sh in [1, 12] else "Moderate",
            "type":                   dosha_type,
            "house":                  sh,
            "effects":                _get_shani_dosha_effects(sh),
            "shani_lessons":          _shani_lessons(),
            "spiritual_significance": _shani_spiritual(),
        }
    return {"present": False, "description": "", "severity": "None"}


def _get_shani_dosha_effects(house: int) -> List[str]:
    effects_map = {
        1: [
            "Chronic fatigue, low stamina and recurring physical ailments, especially in bones and joints",
            "Persistent mental stress, depression or a pervasive sense of melancholy",
            "Financial difficulties, delays in earnings and a slow accumulation of wealth",
            "A serious, reserved personality that others can find cold or unapproachable",
            "Significant drop in self-confidence and a tendency toward self-doubt",
            "Obstacles and delays in new beginnings, career changes or fresh starts",
            "Sense of carrying heavy responsibilities from a young age",
            "Social isolation or difficulty forming warm, genuine friendships",
            "Tendency to attract criticism or obstacles from authoritative figures",
            "Dental problems, skin conditions or disorders related to the nervous system",
            "Fear of failure that causes procrastination and missed opportunities",
            "Hard-won success that comes only after years of sustained effort",
            "Difficulty in expressing emotions, leading to internalised anger or grief",
            "A karmic pattern of starting well but facing setbacks at crucial moments",
            "Recurring legal complications or run-ins with bureaucratic systems",
            "Loss of reputation or public standing during Saturn's peak transit periods",
            "Challenges in early childhood or difficult relationship with the father",
            "Tendency to overwork to the point of physical and mental exhaustion",
            "Slow but eventual mastery in chosen field through sheer discipline and persistence",
            "Spiritual awakening through suffering, leading to profound wisdom in later life",
        ],
        4: [
            "Chronic tension, coldness and long-running disputes within the family",
            "Prolonged legal battles or disagreements over property and real estate",
            "Mother's health deterioration becoming a significant worry and financial burden",
            "Severe obstacles in completing formal education or acquiring academic degrees",
            "Loss or damage related to vehicles, household assets or real estate",
            "A persistent lack of emotional warmth, comfort and peace within the home",
            "Delay in purchasing a home or frequent relocations without settling",
            "Difficult childhood marked by emotional deprivation or parental conflict",
            "Suppressed grief or trauma related to the home environment in early years",
            "Financial strain caused by repeated unexpected home repairs or family emergencies",
            "Strained relationship with the mother, marked by misunderstanding or distance",
            "Land disputes with neighbours, relatives or government bodies",
            "Risk of theft, fire or structural damage to the home or property",
            "Sense of not belonging anywhere — the native feels a stranger even at home",
            "Academic underperformance due to lack of support or instability at home",
            "Challenges in inheriting ancestral property due to family conflicts or legal issues",
            "Emotional insecurity driving unhealthy attachment to possessions or people",
            "Delayed domestic happiness — contentment in home life arrives only in middle age",
            "Difficulty maintaining domestic routines, leading to chaos and disorder",
            "Heart-related health concerns or chronic chest ailments in the native or mother",
        ],
        7: [
            "Significant delay in marriage or repeated failed relationships before settling",
            "Cold, distant or unfulfilling marital relationship lacking warmth and passion",
            "Serious difficulties in business partnerships, including financial betrayal",
            "Frequent disagreements and power struggles with the spouse",
            "Financial losses in business or professional collaborations",
            "Ongoing tension in social relationships, causing isolation and loneliness",
            "Costly and emotionally draining legal disputes, divorces or litigation",
            "Spouse may be significantly older, more serious or burdened with responsibilities",
            "Infidelity or trust issues eroding the foundation of the marriage",
            "Difficulty in romantic expression, emotional intimacy and physical affection",
            "Marriage as a source of karmic lessons rather than immediate happiness",
            "Business partnerships dissolving due to irreconcilable differences",
            "Public reputation affected by marital troubles or controversial partnerships",
            "Excessive criticism between spouses leading to long-term emotional damage",
            "The native may attract a partner who is restrictive, controlling or oppressive",
            "Second marriage possible, carrying its own unique set of lessons",
            "Financial dependency on the spouse creating resentment and imbalance",
            "Karmic debt involving the partner from a past life, requiring resolution",
            "Difficulty maintaining a work-life balance, straining the marital bond",
            "Success in partnerships arrives only after sustained patience and compromise",
        ],
        8: [
            "Elevated risk of serious chronic illnesses, particularly affecting bones and longevity",
            "Sudden, devastating financial losses through misfortune, scams or downturns",
            "High risk of accidents, severe injuries or prolonged hospitalisation",
            "Complex, bitter disputes over inheritance, wills or jointly held property",
            "Tendency toward prolonged, difficult-to-treat illnesses that drain finances",
            "Deep psychological trauma, depression or existential anxiety",
            "Difficulty accessing loans, insurance payouts or financial support from others",
            "Premature aging, early health deterioration or physical weakness in old age",
            "Hidden enemies working persistently to undermine the native's progress",
            "Recurring crises that force complete transformation and rebuilding of life",
            "Fear of death, loss or the unknown creating chronic anxiety",
            "Complications in surgery or prolonged recovery from medical procedures",
            "Legal troubles connected to inheritance, business or financial negligence",
            "Loss of a close family member whose death triggers a period of crisis",
            "Occult or psychic disturbances, negative spiritual experiences",
            "Marital life marked by chronic unhappiness, secrecy and hidden suffering",
            "Reproductive challenges or health complications related to the reproductive system",
            "The native's wealth is built and destroyed in cycles throughout life",
            "Profound spiritual transformation arising from the depths of personal suffering",
            "Research or investigative work facing extreme obstacles and institutional resistance",
        ],
        12: [
            "Persistent and escalating unnecessary expenditures that drain financial reserves",
            "Long-term foreign residence, repeated overseas postings or enforced migration",
            "Profound loneliness, social isolation and a deep sense of spiritual disconnection",
            "Severe sleep disorders, insomnia or nightmares that affect daily functioning",
            "Connection with hospitals, confinement, rehabilitation or correctional facilities",
            "Unexpected acceleration in spiritual practice, meditation or renunciation",
            "Loss of wealth through foreign ventures, hidden liabilities or mismanagement",
            "Psychological disorders, anxiety attacks or a persistent sense of unworthiness",
            "Expenditure on hidden activities or secret relationships creating financial stress",
            "Tendency toward self-undoing through addictions, escapism or poor boundaries",
            "Karmic debts from past lives manifesting as obstacles and self-sabotage",
            "Difficulty in settling abroad despite repeated attempts and sustained effort",
            "Work in hidden or behind-the-scenes roles — research, intelligence or spiritual service",
            "Emotional imprisonment, feeling trapped even in apparently comfortable circumstances",
            "Loss through charity given without discernment or manipulation by false seekers",
            "Spiritual awakening through seclusion, asceticism or periods of enforced solitude",
            "Health issues arising from self-neglect, poor sleep or unhealthy living environments",
            "Recurring financial setbacks that prevent the accumulation of long-term savings",
            "The native may serve in institutions such as hospitals, ashrams or social welfare bodies",
            "Liberation and moksha-oriented energies that point toward detachment from material life",
        ],
    }
    return effects_map.get(house, [])


def _shani_lessons() -> List[str]:
    return [
        "Learning the value of hard work and perseverance",
        "Letting go of ego and embracing humility",
        "Fulfilling responsibilities and duties",
        "Developing patience and long-term thinking",
        "Growing in compassion for others' suffering",
    ]


def _shani_spiritual() -> str:
    return (
        "Saturn is the god of justice — he never acts unjustly. "
        "Shani Dosha represents a karmic trial. Good deeds, charity and service "
        "during this period yield tenfold results. Saturn does not break you — "
        "he builds you. A person who passes through this period emerges "
        "extraordinarily strong and mature."
    )


# ── Chandra Dosha ─────────────────────────────────────────────────────────────

def _detect_chandra_dosha(planet_positions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    if "Moon" not in planet_positions:
        return {"present": False, "description": "", "severity": "None"}
    mh     = planet_positions["Moon"]["house"]
    msign  = planet_positions["Moon"].get("sign", "")
    if mh in [6, 8, 12]:
        return {
            "present":     True,
            "description": (
                f"Moon in House {mh} ({msign}) indicates Chandra Dosha. "
                f"The Moon governs the mind, emotions, mother and the inner world. "
                f"In this position it can cause emotional instability, mental stress "
                f"and difficulties in relationships."
            ),
            "severity":               "Moderate",
            "house":                  mh,
            "moon_sign":              msign,
            "effects":                _chandra_effects(mh),
            "spiritual_significance": _chandra_spiritual(),
            "mind_body_impact":       _chandra_mind_body(),
        }
    return {"present": False, "description": "", "severity": "None"}


def _chandra_effects(house: int) -> List[str]:
    common = [
        "Emotional instability and frequent, unpredictable mood swings",
        "Persistent mental stress, anxiety and a tendency to overthink",
        "Sleep disorders including insomnia, disturbed sleep and vivid unsettling dreams",
        "Emotional entanglements and complications in close personal relationships",
        "Strained, difficult or emotionally charged relationship with the mother",
        "Persistent feelings of low self-worth, inadequacy and emotional insecurity",
        "Hypersensitivity to criticism or perceived rejection from others",
        "Fluctuating mental clarity — brilliant some days, foggy and confused on others",
        "Emotional eating, binge behaviour or using food as comfort",
        "Difficulty setting and maintaining emotional boundaries with others",
        "Tendency to attract emotionally volatile or unstable relationships",
        "Cycles of emotional highs and lows that mirror the Moon's waxing and waning",
        "Deep attachment to the past, nostalgia and difficulty moving forward",
        "Difficulty trusting others, stemming from early emotional wounds",
        "Psychic sensitivity and heightened intuition that can be overwhelming",
        "Water retention, lymphatic or digestive issues linked to emotional stress",
        "Hormonal fluctuations affecting mood, energy and physical well-being",
        "Creative and artistic temperament that fluctuates with emotional state",
    ]
    house_specific = {
        6: [
            "Persistent trouble from enemies, rivals or jealous colleagues",
            "Chronic debt cycles, health problems and workplace conflicts draining mental energy",
        ],
        8: [
            "Intense fear of sudden, unexpected events and catastrophic thinking",
            "Deep psychological trauma or emotional wounds from loss and sudden change",
        ],
        12: [
            "Profound loneliness and a sense of spiritual exile despite being surrounded by people",
            "A powerful pull toward spirituality and mysticism, but a scattered, distracted mind",
        ],
    }
    return common + house_specific.get(house, [])


def _chandra_spiritual() -> str:
    return (
        "Chandra Dosha is a pathway to mental purification. "
        "People afflicted with this dosha have a deep need for meditation, "
        "emotional healing and self-reflection. "
        "Monday fasting, Chandra Yantra worship and "
        "Shiva-Parvati devotion bring stability to the mind."
    )


def _chandra_mind_body() -> List[str]:
    return [
        "Effect of emotional stress on the digestive system",
        "Skin and blood-related issues",
        "Hormonal imbalance",
        "Menstrual cycle difficulties in women",
        "Weakened immune system",
    ]


# ── Summary & Remedies ────────────────────────────────────────────────────────

def _generate_dosha_summary(doshas: Dict[str, Dict[str, Any]]) -> str:
    present = [name for name, data in doshas.items() if data["present"]]
    if not present:
        return (
            "No significant doshas were detected in your horoscope. "
            "This is an extremely auspicious indication. Your chart is filled with "
            "harmony and positive planetary energies. "
            "Continuing with regular worship, charity and a virtuous life will keep "
            "your journey blessed with happiness and prosperity."
        )
    dosha_names = {
        "mangal_dosha":    "Mangal Dosha",
        "kaal_sarp_dosha": "Kaal Sarp Dosha",
        "pitra_dosha":     "Pitra Dosha",
        "shani_dosha":     "Shani Dosha",
        "chandra_dosha":   "Chandra Dosha",
    }
    names = [dosha_names.get(n, n) for n in present]
    return (
        f"The following dosha(s) have been detected in your horoscope: {', '.join(names)}. "
        f"These doshas may influence certain areas of your life, "
        f"but their effects can be significantly reduced through appropriate Vedic remedies, "
        f"faith and positive actions."
    )


def _generate_remedies(doshas: Dict[str, Dict[str, Any]]) -> dict:
    remedies = {}

    if doshas["mangal_dosha"]["present"]:
        remedies["mangal_dosha"] = {
            "summary": "Perform the following remedies to mitigate Mangal Dosha:",
            "mantras": [
                "Om Kraam Kreem Kraum Sah Bhaumaaya Namah (Mangal Mantra — 108 times daily)",
                "Hanuman Chalisa recitation every Tuesday",
                "Om Am Angarakaaya Namah",
            ],
            "puja_rituals": [
                "Visit Hanuman temple on Tuesdays and offer sindoor",
                "Establish and worship Mangal Yantra at home",
                "Special puja at Mangalnath Temple, Ujjain",
                "Observe fast on Tuesdays and eat red-coloured food",
            ],
            "gemstones": [
                "Red Coral (Moonga) — wear appropriate weight per birth chart",
                "Consult an expert astrologer before wearing",
                "Wear in gold ring on the ring finger of the right hand",
            ],
            "donations": [
                "Donate red cloth, red lentils (masoor dal) and jaggery to the needy on Tuesdays",
                "Donate blood on Tuesdays",
                "Offer oil or sindoor at Hanuman temple",
            ],
            "lifestyle": [
                "Practice controlling anger and impulsiveness",
                "Physical exercise and martial arts are beneficial",
                "Match horoscopes with partner before marriage",
            ],
        }

    if doshas["kaal_sarp_dosha"]["present"]:
        remedies["kaal_sarp_dosha"] = {
            "summary": "Perform the following remedies to mitigate Kaal Sarp Dosha:",
            "mantras": [
                "Om Namah Shivaya — chant 108 times daily",
                "Mahamrityunjaya Mantra — especially on Mondays",
                "Rahu Beej Mantra: Om Bhraam Bhreem Bhraum Sah Rahave Namah",
                "Naag Stotra recitation — especially on Nag Panchami",
            ],
            "puja_rituals": [
                "Kaal Sarp Shanti Puja at Trimbakeshwar (Nashik) or Ujjain",
                "Worship of the serpent deity and offer milk on Nag Panchami",
                "Abhishek at Shiva temple",
                "Fast on Panchami tithi and worship Nag Devata",
            ],
            "gemstones": [
                "Hessonite (Gomed) — for Rahu",
                "Cat's Eye (Lahsuniya) — for Ketu",
                "Consultation with an experienced astrologer is mandatory before wearing",
            ],
            "donations": [
                "Donate to snake rescue centres",
                "Donate black sesame seeds on Saturdays",
                "Brahmin feast and dakshina",
                "Donate an image or idol of a serpent",
            ],
            "lifestyle": [
                "Follow truth and ethical conduct in all matters",
                "Practice meditation and pranayama regularly",
                "Distance yourself from negative thoughts and people",
                "Spend maximum time in spiritual practice",
            ],
        }

    if doshas["pitra_dosha"]["present"]:
        remedies["pitra_dosha"] = {
            "summary": "Perform the following remedies to mitigate Pitra Dosha:",
            "mantras": [
                "Om Pitribhyo Namah — chant daily",
                "Gayatri Mantra — 108 times at sunrise",
                "Om Suryaaya Namah — while offering water to the Sun on Sundays",
            ],
            "puja_rituals": [
                "Perform Tarpan and Shraddha rituals during Pitru Paksha",
                "Offer food to Brahmins and cows annually",
                "Pitra Puja at Gaya, Prayagraj or Kashi",
                "Offer Pind Daan on Amavasya (new moon)",
                "Light lamps in the name of ancestors",
            ],
            "gemstones": [
                "Ruby (Manik) — related to the Sun; wear only on astrologer's advice",
            ],
            "donations": [
                "Donate food and clothing to Brahmins and the needy",
                "Feed cows regularly",
                "Support orphanages or old-age homes",
                "Construct a water reservoir or well in ancestors' name",
            ],
            "lifestyle": [
                "Respect and serve elders",
                "Try to live according to the teachings of your ancestors",
                "Make efforts to resolve family conflicts",
                "Remember your ancestors and express gratitude towards them",
            ],
        }

    if doshas["shani_dosha"]["present"]:
        remedies["shani_dosha"] = {
            "summary": "Perform the following remedies to mitigate Shani Dosha:",
            "mantras": [
                "Om Sham Shanaishcharaaya Namah — 108 times every Saturday",
                "Recitation of Shani Stotra",
                "Mahamrityunjaya Mantra — daily",
                "Om Praam Preem Praum Sah Shanaishcharaaya Namah",
            ],
            "puja_rituals": [
                "Visit Shani temple on Saturdays and perform oil abhishek",
                "Worship Shani Yantra",
                "Special remedies on Shani Jayanti",
                "Visit Shani Shingnapur (Maharashtra) or Thirunallar (Tamil Nadu)",
                "Light a lamp with black sesame oil on Saturdays",
            ],
            "gemstones": [
                "Blue Sapphire (Neelam) — extremely powerful; wear only after strict astrological consultation",
                "Amethyst — a gentler alternative",
                "A 3-day trial period is essential before wearing Blue Sapphire",
            ],
            "donations": [
                "Donate black items on Saturdays — sesame seeds, urad dal, iron",
                "Give black clothing to the needy",
                "Donate oil and lamps",
                "Help and support people with disabilities",
            ],
            "lifestyle": [
                "Treat others justly and honestly",
                "Treat workers and servants with respect and dignity",
                "Let go of ego and maintain humility",
                "Maintain regular exercise and dietary discipline",
                "Avoid alcohol and tobacco",
            ],
        }

    if doshas["chandra_dosha"]["present"]:
        remedies["chandra_dosha"] = {
            "summary": "Perform the following remedies to mitigate Chandra Dosha:",
            "mantras": [
                "Om Somaaya Namah — 108 times daily",
                "Om Shraam Shreem Shraum Sah Chandraaya Namah",
                "Shiva Panchakshari Mantra — Om Namah Shivaya",
                "Recite Chandra Stotra every Monday",
            ],
            "puja_rituals": [
                "Visit Shiva temple on Mondays and perform abhishek",
                "Moon darshan and puja on Purnima (full moon)",
                "Establish Chandra Yantra at home",
                "Fast on Mondays and offer milk and sugar",
                "Milk abhishek on Shivalinga",
            ],
            "gemstones": [
                "Pearl (Moti) — the gemstone of the Moon",
                "Moonstone — a gentler alternative",
                "Wear in a silver ring on the little finger of the right hand",
                "Consult an astrologer before wearing",
            ],
            "donations": [
                "Donate white items on Mondays — rice, sugar, milk",
                "Help needy mothers and children",
                "Donate silver items",
                "Donate white clothing",
            ],
            "lifestyle": [
                "Repair and nurture your relationship with your mother",
                "Practice meditation and yoga regularly",
                "Sleep early and get adequate rest at night",
                "Cultivate the habit of expressing your emotions",
                "Spend time near the ocean, rivers or water bodies",
                "Listen to music to reduce mental stress",
            ],
        }

    return remedies
