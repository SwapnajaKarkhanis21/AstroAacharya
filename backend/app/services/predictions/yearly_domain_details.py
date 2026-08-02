"""
Extended domain analysis and monthly guide content per Personal Year / Month (1–9).
All deterministic template-based text.
"""

# ─── Personal Month: detailed domain snippets ───────────────────────────────
PERSONAL_MONTH_DOMAINS = {
    1: {
        "career": (
            "Initiate boldly — pitch ideas, apply for leadership, start projects. "
            "Your visibility rises when you act first. Schedule important meetings early in the month."
        ),
        "financial": (
            "Seed money moves — invest in tools, courses, or business setup. "
            "Avoid lending large sums. Track every rupee spent on growth assets."
        ),
        "relationships": (
            "Assert needs clearly; singles may spark new attraction. "
            "Couples: discuss individual goals without guilt. Independence strengthens bonds when honest."
        ),
        "health": (
            "High energy but headache/stress risk. Morning workouts, hydration, limit caffeine after 4 PM."
        ),
        "spiritual": (
            "Sunday solar meditation, set one bold intention, chant Om Suryaya Namah."
        ),
        "do": ["Start new habits", "Lead meetings", "Update resume/brand", "Exercise at dawn"],
        "avoid": ["Ego arguments", "Overcommitting", "Ignoring team input", "Reckless spending"],
    },
    2: {
        "career": (
            "Collaborate — partnerships, joint proposals, and diplomacy win. "
            "Listen more than you speak in negotiations. Patience with slower approvals."
        ),
        "financial": (
            "Joint accounts, shared investments, or partner-supported purchases favored. "
            "Delay solo speculation. Emotional spending trigger — wait 48 hours before buys."
        ),
        "relationships": (
            "Peak month for romance, reconciliation, and deep talks. "
            "Sensitivity high — use gentle words. Family mediations succeed."
        ),
        "health": (
            "Nervous stomach, water retention — drink warm water, reduce salt, moonlit walks."
        ),
        "spiritual": (
            "Monday moon rituals, pearl energy, forgiveness prayers for harmony."
        ),
        "do": ["Network softly", "Meditate near water", "Journal feelings", "Partner projects"],
        "avoid": ["Forcing deadlines", "Harsh criticism", "Isolation", "Impulsive texts"],
    },
    3: {
        "career": (
            "Express publicly — presentations, content, social posts, creative pitches. "
            "Marketing and communication roles shine. Say yes to visibility opportunities."
        ),
        "financial": (
            "Income via creative side channels. Social events may cost more — budget celebrations. "
            "Freelance invoices: send and follow up."
        ),
        "relationships": (
            "Charm at maximum — social calendar fills. Deepen one connection amid many acquaintances. "
            "Playfulness heals tension."
        ),
        "health": (
            "Throat/voice care — warm water, honey, less shouting. Laughter yoga or singing helps."
        ),
        "spiritual": (
            "Thursday creativity puja, yellow flowers, Gayatri or artistic offering."
        ),
        "do": ["Publish content", "Host gatherings", "Dress vibrantly", "Creative hobbies"],
        "avoid": ["Gossip", "Scattered focus", "Overpromising", "Excess alcohol/sugar"],
    },
    4: {
        "career": (
            "Organize systems, complete paperwork, certifications, and backend work. "
            "Less flash, more substance — bosses notice reliability."
        ),
        "financial": (
            "Budget review, EMI planning, savings transfers. Property/loan paperwork favorable. "
            "No shortcuts on taxes or contracts."
        ),
        "relationships": (
            "Show love through practical help — repairs, planning, budgeting together. "
            "Commitment conversations grounded in facts."
        ),
        "health": (
            "Back/knee care — stretch daily, ergonomic workspace, sleep by 10:30 PM."
        ),
        "spiritual": (
            "Saturday discipline, root chakra grounding, clean altar space."
        ),
        "do": ["File documents", "Deep clean home", "Meal prep", "Strength training"],
        "avoid": ["Rigidity fights", "Skipping rest", "Unsigned contracts", "Procrastination on taxes"],
    },
    5: {
        "career": (
            "Change gears — travel for work, pivot strategy, sales pushes, new markets. "
            "Adapt quickly; unexpected offers may arrive mid-month."
        ),
        "financial": (
            "Variable cash flow — diversify income. Travel/work expenses spike; keep emergency fund. "
            "Avoid gambling and get-rich schemes."
        ),
        "relationships": (
            "Need space and honesty. Short trips together refresh bonds. "
            "Singles: meet people through travel or events."
        ),
        "health": (
            "Nervous system — pranayama, limit screens, magnesium-rich foods, regular meals."
        ),
        "spiritual": (
            "Wednesday Mercury mantra, breathwork before decisions, pilgrimage planning."
        ),
        "do": ["Take calculated risks", "Learn new skill", "Short trip", "Declutter digitally"],
        "avoid": ["Impulsive quitting", "Addiction loops", "Broken promises", "Reckless driving"],
    },
    6: {
        "career": (
            "Service excellence — clients, patients, students appreciate you. "
            "Home office upgrades, design, hospitality, teaching roles favored."
        ),
        "financial": (
            "Home/family expenses — weddings, repairs, gifts. Invest in beauty and comfort wisely. "
            "Family business discussions productive."
        ),
        "relationships": (
            "Marriage, engagement, family reunions peak. Nurture elders and children. "
            "Set boundaries if over-giving exhausts you."
        ),
        "health": (
            "Heart chakra — balance sugar, rose tea, chest-opening yoga, emotional release crying is OK."
        ),
        "spiritual": (
            "Friday Venus prayers, rose incense, seva at home or temple."
        ),
        "do": ["Family dinners", "Decorate space", "Counsel others", "Self-care appointment"],
        "avoid": ["Martyrdom", "Control dramas", "Perfectionism stress", "Ignoring own needs"],
    },
    7: {
        "career": (
            "Research, study, coding, writing, analysis — depth over meetings. "
            "Delay launches; perfect your craft. Mentors appear quietly."
        ),
        "financial": (
            "Conservative month — courses, books, tools OK; luxury pause. "
            "Review subscriptions; cut leaks."
        ),
        "relationships": (
            "Need solitude — communicate need for space to partner. "
            "Soul connections through study groups or retreats."
        ),
        "health": (
            "Mental health priority — therapy, meditation, sleep 7+ hours, limit news."
        ),
        "spiritual": (
            "Dawn silence, third-eye meditation, scripture reading, digital detox weekends."
        ),
        "do": ["Study", "Meditate", "Nature solitude", "Write reflections"],
        "avoid": ["Crowded parties", "Overwork visibility", "Paranoia loops", "Excess screen time"],
    },
    8: {
        "career": (
            "Power moves — ask for raise, close deals, sign contracts, scale business. "
            "Authority figures notice; dress and speak with confidence."
        ),
        "financial": (
            "Wealth peaks possible — bonuses, collections, investments with legal review. "
            "Ethical earning only; karma watches shortcuts."
        ),
        "relationships": (
            "Power dynamics surface — balance ambition with quality time. "
            "Support partner's goals; don't dominate."
        ),
        "health": (
            "Stress/blood pressure — delegate, massage, Saturday charity reduces Shani pressure."
        ),
        "spiritual": (
            "Karma yoga, donate 8 items, Saturn prayers, ethical business vow."
        ),
        "do": ["Negotiate", "Organize finances", "Gym strength", "Legal review documents"],
        "avoid": ["Corruption", "Workaholic neglect of family", "Revenge", "Unsigned deals"],
    },
    9: {
        "career": (
            "Complete projects, handoffs, resignations with grace, philanthropic launches. "
            "Artistic culmination — publish final chapter, exhibit work."
        ),
        "financial": (
            "Clear debts, close accounts, charitable giving for tax/spiritual benefit. "
            "Don't start major new investments until cycle shifts."
        ),
        "relationships": (
            "Forgiveness month — letters, conversations, release toxic ties compassionately."
        ),
        "health": (
            "Detox — fasting light, greens, emotional release, grief processing supported."
        ),
        "spiritual": (
            "Forgiveness fire ritual, donate old clothes, Tuesday Hanuman, letting-go meditation."
        ),
        "do": ["Finish tasks", "Donate", "Forgive", "Travel for closure"],
        "avoid": ["Clinging to expired jobs/relationships", "Bitterness", "Hoarding", "New long contracts"],
    },
}

# ─── Personal Year: extended domain analysis ────────────────────────────────
PY_DOMAIN_ACTIONS = {
    1: {
        "career": ["Launch or rebrand in Q1", "Request leadership or start venture", "Set public goals", "Mentor others"],
        "financial": ["Open growth savings account", "Invest in skills first", "Track business ROI"],
        "relationships": ["Vision conversation with partner", "Expand professional social circles", "Honest ambition talks"],
        "health": ["Cardio 4x weekly", "Sunday rest", "Quarterly BP checks"],
        "spiritual": ["Annual sankalp", "Sunday Surya practice", "Gratitude for leadership lessons"],
    },
    2: {
        "career": ["Joint proposals", "Diplomatic negotiations", "Support role excellence", "Patient follow-ups"],
        "financial": ["Joint ventures", "48-hour rule on emotional buys", "Savings with partner"],
        "relationships": ["Gentle communication", "Family mediation", "Date nights weekly"],
        "health": ["Moon walks", "Hydration", "Digestive care"],
        "spiritual": ["Monday moon rituals", "Pearl energy", "Forgiveness prayers"],
    },
    3: {
        "career": ["Publish content", "Public speaking", "Creative portfolio update", "Social campaigns"],
        "financial": ["Invoice promptly", "Budget celebrations", "Creative income streams"],
        "relationships": ["Social events", "Playful dates", "Deepen one key bond"],
        "health": ["Voice care", "Laughter therapy", "Moderate sugar"],
        "spiritual": ["Thursday creativity puja", "Chanting", "Yellow altar"],
    },
    4: {
        "career": ["Systems documentation", "Certifications", "Backend excellence", "Reliable delivery"],
        "financial": ["Budget spreadsheets", "EMI review", "Property paperwork"],
        "relationships": ["Practical support acts", "Home planning together", "Loyalty shown by actions"],
        "health": ["Stretch routine", "Ergonomic setup", "Early sleep"],
        "spiritual": ["Saturday discipline", "Root grounding", "Organized altar"],
    },
    5: {
        "career": ["Market pivots", "Travel for work", "Sales pushes", "New skill acquisition"],
        "financial": ["Diversify income", "Emergency fund top-up", "No gambling"],
        "relationships": ["Honest space talks", "Travel together", "Adventure dates"],
        "health": ["Pranayama", "Grounding foods", "Screen limits"],
        "spiritual": ["Wednesday mantra", "Breath before decisions", "Pilgrimage plan"],
    },
    6: {
        "career": ["Client service excellence", "Home office upgrade", "Teaching/healing roles", "Design projects"],
        "financial": ["Home budget", "Family investments", "Beauty ROI planning"],
        "relationships": ["Family gatherings", "Marriage planning", "Boundary setting"],
        "health": ["Heart care", "Rose tea", "Self-care Sundays"],
        "spiritual": ["Friday Venus puja", "Seva at home", "Rose incense"],
    },
    7: {
        "career": ["Deep research", "Course completion", "Writing/analysis", "Mentor study"],
        "financial": ["Education investment", "Cut subscriptions", "Conservative spending"],
        "relationships": ["Sacred solitude communication", "Study groups", "Soul friendships"],
        "health": ["Therapy/meditation", "Sleep hygiene", "News limits"],
        "spiritual": ["Dawn meditation", "Scripture study", "Digital detox"],
    },
    8: {
        "career": ["Raise negotiation", "Deal closing", "Executive visibility", "Contract review"],
        "financial": ["Wealth audit", "Ethical investments", "Debt collection"],
        "relationships": ["Power balance talks", "Support partner ambitions", "Quality time blocks"],
        "health": ["Stress delegation", "Massage", "Saturday charity"],
        "spiritual": ["Karma yoga", "Saturn prayers", "Ethical vows"],
    },
    9: {
        "career": ["Project completion", "Graceful exits", "Philanthropic launch", "Artistic culmination"],
        "financial": ["Debt clearance", "Charitable giving", "Account closure"],
        "relationships": ["Forgiveness letters", "Compassionate release", "Soul completion"],
        "health": ["Detox", "Grief processing", "Green diet"],
        "spiritual": ["Forgiveness ritual", "Donate old items", "Letting-go meditation"],
    },
}

PY_SECTORS = {
    1: {"career": "Leadership, startups, management", "financial": "Self-investment, business equity", "relationships": "Independent partners"},
    2: {"career": "Partnerships, diplomacy", "financial": "Joint ventures", "relationships": "Emotional security"},
    3: {"career": "Media, arts, marketing", "financial": "Creative income", "relationships": "Joyful expression"},
    4: {"career": "Systems, engineering, ops", "financial": "Savings, property", "relationships": "Stability"},
    5: {"career": "Travel, sales, PR", "financial": "Multiple streams", "relationships": "Freedom-loving"},
    6: {"career": "Service, design, healing", "financial": "Home/family", "relationships": "Marriage/family"},
    7: {"career": "Research, spirituality", "financial": "Education", "relationships": "Depth"},
    8: {"career": "Business, law, finance", "financial": "Wealth building", "relationships": "Power balance"},
    9: {"career": "NGO, arts, completion", "financial": "Charity, closure", "relationships": "Soul release"},
}


def _year_domain_block(py: int, domain: str, year: int) -> dict:
    """Build extended domain dict for one area."""
    from backend.app.services.predictions.yearly import PERSONAL_YEAR_THEMES

    base = PERSONAL_YEAR_THEMES.get(py, PERSONAL_YEAR_THEMES[9])
    text = base.get("financial" if domain == "financial" else domain, base.get("career", ""))

    py_actions = PY_DOMAIN_ACTIONS.get(py, PY_DOMAIN_ACTIONS[1])
    py_sectors = PY_SECTORS.get(py, PY_SECTORS[1])

    generic_actions = {
        "career": [
            f"Align quarterly OKRs with Personal Year {py} theme",
            f"Review progress every 90 days in {year}",
            "Build one skill that compounds for 5 years",
            "Network with 3 mentors in your field",
        ],
        "financial": [
            "Monthly budget review on 1st of month",
            "Emergency fund = 6 months expenses minimum",
            "Automate savings before spending",
        ],
        "relationships": [
            "Weekly undistracted date or family hour",
            "Express appreciation in writing monthly",
            "Resolve conflicts within 48 hours when possible",
        ],
        "health": [
            "Annual full body checkup",
            "Sleep 7–8 hours as non-negotiable",
            "Walk 30 minutes daily minimum",
        ],
        "spiritual": [
            "Daily 15-minute meditation",
            "Monthly seva or charity",
            "Festival days observed with devotion",
        ],
    }

    key_actions = py_actions.get(domain, generic_actions.get(domain, generic_actions["career"]))
    lucky = base.get("lucky_months", [3, 6, 9])
    caution_m = base.get("caution_months", [12])
    best_periods = (
        f"Peak {domain} windows in {year}: "
        f"{', '.join(MONTH_NAMES[m - 1] for m in lucky)}. "
        f"Build momentum in Q1–Q2; harvest in Q3–Q4."
    )
    sectors = py_sectors.get(domain, f"Personal Year {py} aligned sectors.")
    caution = (
        f"During {', '.join(MONTH_NAMES[m - 1] for m in caution_m)}, "
        f"avoid major {domain} risks. {base.get('challenges', '')[:80]}."
    )

    full = (
        f"<b>Annual Overview ({year}):</b> {text} "
        f"<br/><br/><b>Strategic Focus:</b> {best_periods} "
        f"<br/><b>Favored Areas:</b> {sectors} "
        f"<br/><b>Caution:</b> {caution}"
    )

    return {
        "overview": text,
        "key_actions": key_actions,
        "best_periods": best_periods,
        "sectors_favored": sectors,
        "caution": caution,
        "full_analysis": full,
    }


def build_domain_analysis_detailed(personal_year: int, year: int, universal_year: int, life_path: int) -> dict:
    """Full domain analysis package for one calendar year."""
    from backend.app.services.predictions.yearly import PERSONAL_YEAR_THEMES, _life_path_compat_note

    base = PERSONAL_YEAR_THEMES.get(personal_year, PERSONAL_YEAR_THEMES[9])

    domains = {}
    for key in ("career", "financial", "relationships", "health", "spiritual"):
        domains[key] = _year_domain_block(personal_year, key, year)

    domains["opportunities"] = {
        "overview": base["opportunities"],
        "key_actions": [
            f"Say yes to aligned opportunities in {year} before overthinking",
            "Keep opportunity journal — date, action taken, result",
            "Quarterly review: which doors opened vs closed",
        ],
        "best_periods": f"Peak windows: {', '.join(MONTH_NAMES[m-1] for m in base.get('lucky_months', [3,6,9]))} {year}.",
        "sectors_favored": base["opportunities"],
        "caution": "Not every shiny offer is yours — filter through Life Path purpose.",
        "full_analysis": (
            f"In {year}, opportunities arrive through Personal Year {personal_year} channels. "
            f"{base['opportunities']} Universal Year {universal_year} adds collective support — "
            f"sync personal initiative with global trends. {_life_path_compat_note(personal_year, life_path)}"
        ),
    }

    domains["challenges"] = {
        "overview": base["challenges"],
        "key_actions": [
            "Name your top 3 challenges in January — track monthly",
            "Assign accountability partner for blind spots",
            "When triggered, pause 24 hours before major reactions",
        ],
        "best_periods": f"Exercise extra caution in: {', '.join(MONTH_NAMES[m-1] for m in base.get('caution_months', [12]))}.",
        "sectors_favored": "Challenges are growth portals — not punishments.",
        "caution": base["challenges"],
        "full_analysis": (
            f"Personal Year {personal_year} tests you through: {base['challenges']} "
            f"These are not blocks but training. Master them and you enter the next cycle wiser."
        ),
    }

    domains["remedies"] = {
        "overview": base["remedies"],
        "key_actions": [
            r.strip() for r in base["remedies"].split(",") if r.strip()
        ] or [base["remedies"]],
        "best_periods": "Perform primary remedies on your lucky days weekly.",
        "sectors_favored": "Vedic-numerology aligned practices — consistency beats intensity.",
        "caution": "Remedies require faith and regularity; skipping when convenient reduces effect.",
        "full_analysis": (
            f"Sacred remedies for Personal Year {personal_year} in {year}: {base['remedies']}. "
            f"Combine with Life Path {life_path} practices for integrated healing."
        ),
    }

    return domains


MONTH_NAMES = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]

SEASON_NOTE = {
    1: "New Year reset energy — set monthly intentions on the 1st.",
    2: "Winter introspection in Northern Hemisphere — deepen inner work.",
    3: "Spring emergence — plant external projects.",
    4: "Growth acceleration — execute plans made in Q1.",
    5: "Mid-year course correction — review goals at month start.",
    6: "Summer social peak — balance fun with focus.",
    7: "Creative and emotional high tide — express before analyzing.",
    8: "Harvest preparation — consolidate gains.",
    9: "Autumn reflection — gratitude and release.",
    10: "Transformation portal — bold decisions possible.",
    11: "Year-end approach — complete open loops.",
    12: "Closure and celebration — forgive, donate, rest.",
}


def _weeks_in_month(month_num: int, personal_month: int, year: int) -> list:
    """Four weekly focus blocks per month."""
    pm_data = PERSONAL_MONTH_DOMAINS.get(personal_month, PERSONAL_MONTH_DOMAINS[1])
    focuses = [
        ("Week 1 (Days 1–7)", f"Initiate: {pm_data['do'][0] if pm_data['do'] else 'Set intentions'}"),
        ("Week 2 (Days 8–14)", f"Build: {pm_data['career'][:60]}..."),
        ("Week 3 (Days 15–21)", f"Peak action: Focus on {pm_data['do'][1] if len(pm_data['do']) > 1 else 'main theme'}"),
        ("Week 4 (Days 22–31)", f"Integrate & release: {pm_data['avoid'][0] if pm_data['avoid'] else 'Rest'}"),
    ]
    return [{"week": w, "focus": f} for w, f in focuses]


def _lucky_dates_pattern(month_num: int, personal_month: int) -> str:
    """Deterministic lucky date pattern from month + personal month."""
    base_days = [personal_month, (personal_month + month_num) % 9 or 9, (personal_month * 2) % 28 or 1]
    days = sorted(set(min(d, 28) for d in base_days if d > 0))
    extra = [(personal_month + month_num + i) % 28 or 1 for i in range(3)]
    all_days = sorted(set(days + [d for d in extra if 1 <= d <= 28]))[:5]
    return (
        f"High-resonance dates in this month: {', '.join(str(d) for d in all_days)}. "
        f"Schedule important meetings, payments, or rituals on these days when possible."
    )


def build_monthly_guide_detailed(personal_year: int, year: int, life_path: int) -> list:
    """Twelve months of full detailed guides."""
    from backend.app.services.numerology.calculator import reduce_number
    from backend.app.services.predictions.yearly import PERSONAL_YEAR_THEMES

    guides = []
    for m in range(1, 13):
        pm = reduce_number(personal_year + m, False)
        pm_theme = PERSONAL_YEAR_THEMES.get(pm, PERSONAL_YEAR_THEMES[9])
        pm_dom = PERSONAL_MONTH_DOMAINS.get(pm, PERSONAL_MONTH_DOMAINS[1])
        month_name = MONTH_NAMES[m - 1]

        energy = pm_theme["energy_score"] + ((m % 4) - 2) * 2
        energy = max(52, min(96, energy))

        overview = (
            f"<b>{month_name} {year}</b> carries <b>Personal Month {pm}</b> — "
            f"<i>{pm_theme['theme']}</i>. "
            f"This month sits inside your Personal Year {personal_year} cycle, so its energy "
            f"supports the annual theme while expressing the month's unique vibration. "
            f"{SEASON_NOTE[m]} "
            f"Life Path {life_path} souls should filter decisions through long-term purpose, "
            f"not only monthly excitement."
        )

        guides.append({
            "month": month_name,
            "month_number": m,
            "personal_month_number": pm,
            "personal_year_number": personal_year,
            "theme": pm_theme["theme"],
            "energy_score": energy,
            "overview": overview,
            "career": pm_dom["career"],
            "financial": pm_dom["financial"],
            "relationships": pm_dom["relationships"],
            "health": pm_dom["health"],
            "spiritual": pm_dom["spiritual"],
            "weekly_guide": _weeks_in_month(m, pm, year),
            "lucky_dates": _lucky_dates_pattern(m, pm),
            "do_list": pm_dom["do"],
            "avoid_list": pm_dom["avoid"],
            "opportunities": pm_theme["opportunities"],
            "challenges": pm_theme["challenges"],
            "month_summary": (
                f"Summary: {month_name} rewards those who honor Personal Month {pm} through "
                f"{pm_dom['do'][0].lower() if pm_dom['do'] else 'mindful action'}. "
                f"Energy index {energy}%. "
                f"Prioritize {pm_dom['career'][:50]}..."
            ),
        })

    return guides
