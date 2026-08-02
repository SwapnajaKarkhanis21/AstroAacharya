"""
Year-wise prediction engine — detailed Personal Year forecasts.
Includes quarterly breakdown, monthly highlights, and multi-paragraph domain analysis.
"""

from datetime import datetime

from backend.app.services.numerology.calculator import (
    calculate_personal_year,
    calculate_universal_year,
    reduce_number,
)

MONTH_NAMES = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]

# Expanded personal year base themes
PERSONAL_YEAR_THEMES = {
    1: {
        "theme": "New Beginnings & Leadership",
        "overview": (
            "This is your year to plant seeds that will grow for the next nine-year cycle. "
            "The universe supports bold initiatives, new identities, and leadership roles. "
            "What you begin now sets the tone until your next Personal Year 1. Act with clarity and courage."
        ),
        "career": (
            "Career energy favors entrepreneurship, promotions, and starting fresh projects. "
            "Apply for leadership roles, launch businesses, or rebrand professionally. "
            "Avoid waiting for permission — initiate. Colleagues recognize your initiative between March and September."
        ),
        "financial": (
            "Financial focus: seed investments, new income streams, and strategic risk with research. "
            "First half may require capital outlay; returns build toward year-end. "
            "Avoid impulsive luxury spending; invest in tools and skills that compound."
        ),
        "relationships": (
            "Relationships reset or accelerate. Singles often meet significant connections in spring. "
            "Existing partnerships need renewed honesty about individual goals. "
            "Balance independence with intimacy — partners must respect your growth."
        ),
        "health": (
            "High vitality with stress risk from overwork. Prioritize cardiovascular health, headaches prevention, "
            "and morning exercise. Solar energy practices and Sunday rest restore balance."
        ),
        "spiritual": (
            "Spiritual theme: new intentions and solar meditation. Set annual sankalp at New Year or birthday. "
            "Mantras for confidence and humility balance ego growth."
        ),
        "opportunities": "Leadership roles, solo ventures, rebranding, relocation for career, public recognition.",
        "challenges": "Impatience, ego conflicts, starting too many projects, isolation from pride.",
        "remedies": "Sunday Surya gratitude, gold/copper wear, dawn routine, humility journaling.",
        "energy_score": 85,
        "lucky_months": [1, 3, 7, 10],
        "caution_months": [5, 12],
    },
    2: {
        "theme": "Patience, Partnership & Harmony",
        "overview": (
            "A year of cooperation, emotional depth, and slower but steadier progress. "
            "Partnerships — business and romantic — define success. Forcing speed creates blocks; patience wins."
        ),
        "career": (
            "Collaborative projects excel. Team roles, diplomacy, and support positions bring rewards. "
            "Avoid major solo launches; refine existing work. Networking and referrals open doors Q2–Q4."
        ),
        "financial": (
            "Steady growth through joint ventures and trusted advisors. Delay large speculative bets. "
            "Savings and emotional spending awareness matter — budget for family needs."
        ),
        "relationships": (
            "Deepening bonds, marriage prospects, reconciliation possible. Sensitivity is heightened — "
            "communicate feelings gently. Co-dependency patterns need healthy boundaries."
        ),
        "health": (
            "Emotional health affects physical body. Hydration, moon baths, digestive care, and sleep near water help. "
            "Anxiety managed through breath and therapy-style journaling."
        ),
        "spiritual": (
            "Moon meditation, relationship healing rituals, pearl/moonstone energy, Monday devotion."
        ),
        "opportunities": "Partnerships, marriage, creative duets, healing professions, diplomatic wins.",
        "challenges": "Delays, indecision, over-sensitivity, emotional dependency.",
        "remedies": "Monday moon rituals, pearl energy, patience practice, boundary setting.",
        "energy_score": 70,
        "lucky_months": [2, 6, 9, 11],
        "caution_months": [4, 8],
    },
    3: {
        "theme": "Creativity, Joy & Expression",
        "overview": (
            "Expression year — creativity, social expansion, and joyful communication peak. "
            "Share your voice publicly; visibility brings opportunity and romance."
        ),
        "career": (
            "Media, arts, marketing, teaching, and public speaking flourish. "
            "Launch creative portfolios, YouTube/writing projects, or social campaigns. "
            "Q2 and Q4 are strongest for publicity."
        ),
        "financial": (
            "Income through creative channels and networking. Celebrations and social spending tempt — budget joyfully but wisely. "
            "Multiple small income streams possible."
        ),
        "relationships": (
            "Magnetic social charm, romance, joyful connections. Guard against superficial bonds; "
            "seek depth beneath charisma. Friendships expand significantly."
        ),
        "health": (
            "Throat, respiratory, and nervous system care. Moderate indulgence; laughter and creative play are medicine."
        ),
        "spiritual": (
            "Chanting, artistic sadhana, yellow/violet altar, Thursday Guru energy."
        ),
        "opportunities": "Performances, publications, social media growth, romantic meetings, artistic awards.",
        "challenges": "Scattered focus, gossip, overspending, mood swings.",
        "remedies": "Thursday creativity rituals, affirmations, yellow flowers, focus timers.",
        "energy_score": 88,
        "lucky_months": [3, 5, 8, 12],
        "caution_months": [7, 10],
    },
    4: {
        "theme": "Hard Work, Foundation & Discipline",
        "overview": (
            "Foundation year — discipline, systems, and tangible results through effort. "
            "Less glamour, more substance. What you build now lasts years."
        ),
        "career": (
            "Certifications, promotions through merit, organizational roles, real estate, IT systems. "
            "Long hours rewarded if consistent. Q1 planning, Q3–Q4 execution peaks."
        ),
        "financial": (
            "Savings, property consideration, debt reduction, practical budgeting. "
            "Avoid get-rich-quick schemes; slow wealth is lasting wealth."
        ),
        "relationships": (
            "Stability over excitement. Commitment deepens through reliability. "
            "Show love through actions — repairs, planning, practical support."
        ),
        "health": (
            "Bones, joints, back, stress from overwork. Structured exercise and early sleep essential."
        ),
        "spiritual": (
            "Root chakra grounding, Saturday discipline, nature walks, organized puja space."
        ),
        "opportunities": "Property, degrees, job security, business systems, government processes.",
        "challenges": "Feeling stuck, rigidity, overwork burnout.",
        "remedies": "Saturday Shani discipline, green plants, time-blocking, flexibility yoga.",
        "energy_score": 65,
        "lucky_months": [4, 8, 10],
        "caution_months": [2, 6],
    },
    5: {
        "theme": "Change, Freedom & Adventure",
        "overview": (
            "Dynamic change year — travel, pivots, marketing breakthroughs, and freedom themes. "
            "Resist clinging to comfort zones; adaptability is your superpower."
        ),
        "career": (
            "Travel roles, sales, PR, journalism, tech pivots, remote work. "
            "Marketing wins mid-year; unexpected opportunities through networking."
        ),
        "financial": (
            "Variable income — diversify streams. Avoid gambling and impulsive investments. "
            "Cash flow management critical."
        ),
        "relationships": (
            "Excitement, honesty required. Long-distance or multicultural connections possible. "
            "Restlessness tests commitment — communicate needs openly."
        ),
        "health": (
            "Nervous system, addiction tendencies, sleep irregularity. Ground with routine anchors and pranayama."
        ),
        "spiritual": (
            "Breathwork, pilgrimage, Mercury Wednesday mantras, mindful freedom."
        ),
        "opportunities": "Travel, relocation, new markets, viral content, adventurous romance.",
        "challenges": "Restlessness, impulsive exits, scattered priorities.",
        "remedies": "Wednesday mantra, grounding foods, travel with intention, digital limits.",
        "energy_score": 80,
        "lucky_months": [5, 6, 9, 11],
        "caution_months": [1, 4],
    },
    6: {
        "theme": "Home, Family & Responsibility",
        "overview": (
            "Heart-centered year — family, marriage, home, beauty, and service dominate. "
            "Responsibility increases; fulfillment through nurturing and harmony."
        ),
        "career": (
            "Healthcare, teaching, design, hospitality, counseling prosper. "
            "Community leadership and client relationships deepen."
        ),
        "financial": (
            "Home investments, family expenses, wedding costs possible. Plan major purchases carefully. "
            "Income through trusted relationships."
        ),
        "relationships": (
            "Marriage, engagement, family reconciliation themes. Domestic bliss when boundaries healthy. "
            "Avoid controlling loved ones."
        ),
        "health": (
            "Heart, hormones, stress from over-giving. Self-care Sundays mandatory."
        ),
        "spiritual": (
            "Seva, home altar, rose incense, Friday Venus prayers, family gratitude meals."
        ),
        "opportunities": "Marriage, home purchase, community honor, artistic home projects.",
        "challenges": "Family drama, perfectionism, martyrdom.",
        "remedies": "Friday Venus rituals, rose quartz, delegate chores, self-care contracts.",
        "energy_score": 82,
        "lucky_months": [2, 6, 7, 12],
        "caution_months": [3, 9],
    },
    7: {
        "theme": "Introspection, Wisdom & Spiritual Depth",
        "overview": (
            "Inner year — research, spirituality, solitude, and specialization. "
            "External noise decreases; inner voice strengthens. Quality over quantity."
        ),
        "career": (
            "Study, research, tech depth, writing, spiritual teaching. "
            "Less visibility but more expertise. Degrees and certifications favored."
        ),
        "financial": (
            "Conservative approach. Invest in courses, books, tools of mastery. "
            "Avoid flashy spending; build intellectual capital."
        ),
        "relationships": (
            "Soul-searching may slow romance. Deep bonds only; superficial ties fade. "
            "Sacred partnerships intensify."
        ),
        "health": (
            "Mental health, immunity, digital fatigue. Solitude, nature, and meditation restore."
        ),
        "spiritual": (
            "Retreats, scripture, third-eye meditation, dawn silence, guru diksha themes."
        ),
        "opportunities": "Research breakthroughs, spiritual initiation, publishing, tech specialization.",
        "challenges": "Loneliness, over-analysis, trust barriers.",
        "remedies": "Dawn meditation, digital detox weekends, nature solitude, violet light.",
        "energy_score": 75,
        "lucky_months": [1, 7, 9, 11],
        "caution_months": [5, 8],
    },
    8: {
        "theme": "Power, Karma & Material Mastery",
        "overview": (
            "Manifestation year — authority, business scale, legal matters, and karmic accounting. "
            "Ethics determine whether power elevates or challenges you."
        ),
        "career": (
            "Executive rise, business expansion, legal victories, board roles. "
            "Q3 often peak for promotions and deals."
        ),
        "financial": (
            "Wealth accumulation possible — bonuses, investments, property. "
            "Karmic debts may surface; resolve with integrity."
        ),
        "relationships": (
            "Power dynamics tested. Partner must respect ambition. "
            "Balance work dominance with romantic presence."
        ),
        "health": (
            "Stress, heart, circulation, burnout risk. Delegate and schedule recovery."
        ),
        "spiritual": (
            "Karma yoga, Saturday charity, ethical vows, Saturn alignment."
        ),
        "opportunities": "Promotions, business scale, inheritance themes, legal wins.",
        "challenges": "Control issues, legal karma, workaholism.",
        "remedies": "Saturday charity, ethical business audit, delegation, rest retreats.",
        "energy_score": 90,
        "lucky_months": [4, 8, 10, 12],
        "caution_months": [2, 6],
    },
    9: {
        "theme": "Completion, Release & Humanitarian Service",
        "overview": (
            "Completion year — endings clear space for next cycle. Forgiveness, donation, and service "
            "are spiritual priorities. Do not cling to expired chapters."
        ),
        "career": (
            "Career transitions, closures, philanthropic projects, artistic culmination. "
            "Finish projects before starting new ones post-year."
        ),
        "financial": (
            "Debt clearance, estate matters, charitable giving. Complete financial loose ends."
        ),
        "relationships": (
            "Forgiveness, soul completions, compassionate release. "
            "Some relationships transform or end with love."
        ),
        "health": (
            "Emotional cleansing affects body. Detox diets, therapy, grief processing helpful."
        ),
        "spiritual": (
            "Forgiveness fire ritual, humanitarian seva, Tuesday Hanuman, letting-go meditation."
        ),
        "opportunities": "Global service, artistic legacy, teaching wisdom, healing others.",
        "challenges": "Grief, resistance to change, emotional overwhelm.",
        "remedies": "Donate old items, forgiveness letters, Tuesday devotion, release ceremony.",
        "energy_score": 78,
        "lucky_months": [3, 9, 11],
        "caution_months": [1, 7],
    },
}

QUARTER_THEMES = {
    1: "Q{q}: Launch phase — initiate key projects and assert leadership.",
    2: "Q{q}: Partnership phase — collaborate, negotiate, deepen bonds.",
    3: "Q{q}: Expression phase — market yourself, create, socialize strategically.",
    4: "Q{q}: Foundation phase — organize, budget, build systems.",
    5: "Q{q}: Change phase — travel, pivot, explore new opportunities.",
    6: "Q{q}: Family phase — home, marriage, domestic priorities.",
    7: "Q{q}: Reflection phase — study, meditate, research deeply.",
    8: "Q{q}: Power phase — push career peaks, handle finances boldly.",
    9: "Q{q}: Completion phase — close cycles, forgive, release clutter.",
}

UNIVERSAL_YEAR_NOTES = {
    1: "Universal Year 1 globally favors innovation, elections of new leaders, and startup culture.",
    2: "Universal Year 2 emphasizes diplomacy, peace talks, and emotional collective healing.",
    3: "Universal Year 3 boosts media, arts, entertainment, and social connection worldwide.",
    4: "Universal Year 4 focuses infrastructure, labor, systems, and economic restructuring.",
    5: "Universal Year 5 accelerates travel, technology shifts, and freedom movements.",
    6: "Universal Year 6 highlights family policy, health care, and community responsibility.",
    7: "Universal Year 7 deepens spiritual seeking and scientific research breakthroughs.",
    8: "Universal Year 8 intensifies business power, markets, and karmic accountability.",
    9: "Universal Year 9 brings global completions, humanitarian crises, and environmental themes.",
}


def _life_path_compat_note(personal_year: int, life_path: int) -> str:
    lp = life_path if life_path <= 9 else reduce_number(life_path, False)
    diff = abs(personal_year - lp)
    if diff <= 1:
        return (
            "Excellent alignment — your Personal Year harmonizes powerfully with your Life Path. "
            "Actions feel natural; support appears when you step forward with authenticity."
        )
    if diff <= 3:
        return (
            "Moderate alignment — growth comes through adaptation. Stay flexible and avoid forcing outcomes. "
            "Meditation and remedies strengthen coherence between personal year and life path."
        )
    return (
        "Growth / mastery year — friction between Personal Year and Life Path builds resilience. "
        "Challenges are spiritual training; persevere with remedies and patience."
    )


def _quarterly_forecasts(personal_year: int, year: int) -> list:
    """Four quarterly forecast paragraphs."""
    base = PERSONAL_YEAR_THEMES.get(personal_year, PERSONAL_YEAR_THEMES[9])
    quarters = []
    for q in range(1, 5):
        q_py = reduce_number(personal_year + q, False)
        template = QUARTER_THEMES.get(q_py, QUARTER_THEMES[personal_year])
        quarters.append({
            "quarter": f"Q{q} {year}",
            "personal_quarter_number": q_py,
            "forecast": template.format(q=q) + " " + (
                f"Focus: {base['theme'].split('&')[0].strip()} energy expressed through "
                f"{'career and initiative' if q == 1 else 'relationships and finances' if q == 2 else 'communication and growth' if q == 3 else 'completion and planning'}."
            ),
        })
    return quarters


def _monthly_highlights(personal_year: int, year: int) -> dict:
    """Personal month analysis for all 12 months."""
    months = []
    for m in range(1, 13):
        pm = reduce_number(personal_year + m, False)
        theme = PERSONAL_YEAR_THEMES.get(pm, PERSONAL_YEAR_THEMES[9])
        energy = theme["energy_score"] + ((m % 3) - 1) * 3  # slight variation
        energy = max(50, min(95, energy))
        months.append({
            "month": MONTH_NAMES[m - 1],
            "month_number": m,
            "personal_month_number": pm,
            "theme": theme["theme"],
            "energy_score": energy,
            "tip": f"Personal Month {pm}: {theme['opportunities'][:80]}...",
        })
    sorted_m = sorted(months, key=lambda x: x["energy_score"], reverse=True)
    return {
        "all_months": months,
        "best_months": [sorted_m[0]["month"], sorted_m[1]["month"], sorted_m[2]["month"]],
        "caution_months": [sorted_m[-1]["month"], sorted_m[-2]["month"]],
    }


def generate_year_prediction(date_of_birth, year: int, life_path: int) -> dict:
    """Single year — full detailed forecast package."""
    from backend.app.services.predictions.yearly_domain_details import (
        build_domain_analysis_detailed,
        build_monthly_guide_detailed,
    )

    py = calculate_personal_year(date_of_birth, year)
    uy = calculate_universal_year(year)
    base = PERSONAL_YEAR_THEMES.get(py, PERSONAL_YEAR_THEMES[9])

    return {
        "year": year,
        "personal_year_number": py,
        "universal_year_number": uy,
        "theme": base["theme"],
        "year_overview": base["overview"],
        "career": base["career"],
        "financial": base["financial"],
        "relationships": base["relationships"],
        "health": base["health"],
        "spiritual": base["spiritual"],
        "opportunities": base["opportunities"],
        "challenges": base["challenges"],
        "remedies": base["remedies"],
        "energy_score": base["energy_score"],
        "lucky_months": [MONTH_NAMES[m - 1] for m in base.get("lucky_months", [3, 6, 9])],
        "caution_months": [MONTH_NAMES[m - 1] for m in base.get("caution_months", [12])],
        "quarterly_forecasts": _quarterly_forecasts(py, year),
        "monthly_highlights": _monthly_highlights(py, year),
        "universal_influence": UNIVERSAL_YEAR_NOTES.get(uy, UNIVERSAL_YEAR_NOTES[9]),
        "life_path_compatibility": _life_path_compat_note(py, life_path),
        "key_advice": (
            f"In {year}, Personal Year {py} asks you to embody '{base['theme']}'. "
            f"Align actions with this vibration and combine with Universal Year {uy} themes "
            f"for maximum harmony. Best months: {', '.join(MONTH_NAMES[m-1] for m in base.get('lucky_months', [3,6,9]))}."
        ),
        "domain_analysis_detailed": build_domain_analysis_detailed(py, year, uy, life_path),
        "monthly_guide_detailed": build_monthly_guide_detailed(py, year, life_path),
    }


def generate_yearly_predictions(
    date_of_birth,
    life_path: int,
    start_year: int = None,
    years_ahead: int = 4,
) -> list:
    """
    Generate year-wise predictions: start_year through start_year + years_ahead.
    Default 5 years (e.g. 2026, 2027, 2028, 2029, 2030).
    """
    if start_year is None:
        start_year = datetime.now().year

    predictions = [
        generate_year_prediction(date_of_birth, start_year + i, life_path)
        for i in range(years_ahead + 1)
    ]
    return predictions


def generate_yearly_summary_table(predictions: list) -> list:
    """At-a-glance table rows for PDF overview page."""
    return [
        {
            "year": p["year"],
            "personal_year": p["personal_year_number"],
            "universal_year": p["universal_year_number"],
            "theme": p["theme"],
            "energy": f"{p['energy_score']}%",
        }
        for p in predictions
    ]
