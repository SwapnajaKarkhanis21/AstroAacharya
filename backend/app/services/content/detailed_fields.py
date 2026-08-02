"""
Exhaustive field-level content — every report field expressed in full detail.
Deterministic templates keyed by numerology number and field name.
All life path fields (personality, career, financial, relationships, marriage,
health, spiritual, strengths, weaknesses, chakra) have per-number paragraphs.
Sacred remedies are fully expanded per life path.
"""

from backend.app.services.numerology.calculator import reduce_number

# ─── Helpers ──────────────────────────────────────────────────────────────────

def _lp(n: int) -> int:
    return n if n in {11, 22, 33} else reduce_number(n, False)


_NUMBER_NAMES = {
    1: "Leader", 2: "Peacemaker", 3: "Creator", 4: "Builder", 5: "Explorer",
    6: "Nurturer", 7: "Mystic", 8: "Manifestor", 9: "Humanitarian",
    11: "Master Intuitive", 22: "Master Builder", 33: "Master Teacher",
}

# ─── LIFE PATH FIELD DETAIL ────────────────────────────────────────────────────
# Every field × every number (1-9, 11, 22, 33) has a unique multi-sentence paragraph.

LIFE_PATH_FIELD_DETAIL = {}

# ── personality ────────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["personality"] = {
    1: (
        "Your personality is forged in fire and light — independent, direct, and naturally authoritative. "
        "You do not wait for permission to begin; you create the path others later walk. "
        "People experience you as confident, sometimes intense, and always purposeful. "
        "You dislike dependency and feel restless when others control your timeline. "
        "Emotionally you process quickly and prefer action over prolonged analysis. "
        "Your shadow appears when ego confuses leadership with domination — humility keeps your magnetism noble. "
        "At your best you are the spark that ignites entire movements; at your worst, the lone wolf who alienates allies. "
        "Cultivate the art of listening and your leadership becomes legendary."
    ),
    2: (
        "Your personality flows like water — gentle, receptive, and deeply intuitive. "
        "You sense moods in a room before words are spoken and often absorb others' feelings as your own. "
        "Diplomacy is your gift; you can calm storms with patience and tact where others escalate. "
        "You may appear shy initially but possess quiet strength that partners and teams rely upon. "
        "Decision-making takes time because you weigh emotional impact on everyone involved. "
        "Your growth edge is building self-confidence so sensitivity becomes wisdom, not overwhelm. "
        "When you trust your intuition fully, you become an irreplaceable bridge between opposing forces. "
        "Boundaries transform your empathy from a burden into a superpower."
    ),
    3: (
        "Your personality sparkles — witty, expressive, optimistic, and socially alive. "
        "Conversation is your art form; you uplift groups with humor and creative flair. "
        "You need beauty, color, and joy in daily life or mood dips follow quickly. "
        "Others see you as charismatic; you see yourself as a storyteller of lived experience. "
        "Scattered attention is your challenge when too many passions compete for your focus. "
        "When focused, your personality becomes a beacon that inspires entire communities. "
        "Your laughter is medicine; your words plant seeds of possibility in others' minds. "
        "Channel your social energy into one meaningful creative project and watch it flourish."
    ),
    4: (
        "Your personality is rock-solid — practical, honest, disciplined, and deeply trustworthy. "
        "You speak less than you do; your reliability is your reputation and your greatest currency. "
        "Structure comforts you; chaos triggers anxiety until a clear plan emerges. "
        "You value tradition, duty, and tangible results over empty promises and grand gestures. "
        "Others depend on you in crisis because you do not panic easily and think in solutions. "
        "Flexibility must be cultivated or rigidity can harden into stubbornness that blocks growth. "
        "Your word is your bond — people know that when you commit, it is done. "
        "Embrace occasional spontaneity; it refreshes your spirit without dismantling your foundations."
    ),
    5: (
        "Your personality is electric — curious, versatile, adventurous, and quick-witted. "
        "Routine suffocates you; variety feeds your soul and keeps your mind sharp. "
        "You adapt faster than most and thrive in change that others fear or resist. "
        "Communication is bold, sometimes blunt, always engaging and memorable. "
        "Restlessness can masquerade as boredom when depth is actually what is needed. "
        "Grounding practices help channel your genius without burning bridges or relationships. "
        "Your ability to read a room and pivot instantly is a rare gift in any field. "
        "Commit to depth in at least one area of life — mastery multiplies your freedom."
    ),
    6: (
        "Your personality radiates warmth — nurturing, responsible, aesthetic, and fiercely protective. "
        "You notice what others need before they ask and often fix problems silently and selflessly. "
        "Home, family, and harmony matter more to you than public applause or personal glory. "
        "You carry standards of beauty and ethics that elevate every environment you inhabit. "
        "Over-giving can exhaust you when boundaries are weak and others take your care for granted. "
        "True strength is saying no while still loving fully and without resentment. "
        "Your presence makes spaces feel safe; people open up to you naturally and deeply. "
        "Honor your own needs with the same devotion you give to others."
    ),
    7: (
        "Your personality is enigmatic — thoughtful, refined, analytical, and spiritually inclined. "
        "Small talk tires you; depth is your oxygen and intellectual honesty your standard. "
        "You observe patterns others miss and question surface explanations with precision. "
        "Privacy is sacred; trust is earned slowly, kept forever, and never given lightly. "
        "You may seem distant but feel profoundly inside — your inner world is vast and rich. "
        "Balance solitude with chosen intimacy to avoid the trap of isolation and loneliness. "
        "Your mind is a precision instrument; pair it with heart and you become truly wise. "
        "Share your insights — the world needs your depth more than you realize."
    ),
    8: (
        "Your personality commands respect — ambitious, strategic, resilient, and naturally authoritative. "
        "You think in outcomes and legacy, not temporary wins or short-term comfort. "
        "Material mastery interests you when aligned with a larger purpose and ethical mission. "
        "Others feel your presence in negotiations, boardrooms, and crises — you stabilize situations. "
        "Power must be wielded ethically or karma returns lessons with compounding interest. "
        "Vulnerability with trusted allies humanizes your strength and deepens loyalty. "
        "You are built for large stages; your challenge is ensuring the stage serves humanity. "
        "Rest and play are not weaknesses — they are the fuel that sustains your empire."
    ),
    9: (
        "Your personality is expansive — compassionate, idealistic, artistic, and wise beyond your years. "
        "You feel humanity's joy and pain as if personal, which makes you both gifted and sensitive. "
        "Forgiveness comes naturally to you though healthy boundaries are still required for wellbeing. "
        "Creativity and service intertwine in how you express love and contribute to the world. "
        "Mood cycles reflect collective energy you absorb — protect your field with daily clearing. "
        "Release what is complete so new destiny can arrive without the weight of the past. "
        "Your wisdom is hard-won; share it generously but selectively with those ready to receive. "
        "You are a completion energy — endings in your life always precede magnificent new beginnings."
    ),
    11: (
        "Master 11 personality — visionary, inspirational, electrically sensitive, and spiritually awake. "
        "You receive insights as flashes of knowing; your nervous system needs consistent protection and care. "
        "Others feel healed and uplifted in your presence when you are grounded and centered. "
        "Idealism is high; disappointment follows when people or systems fail your elevated standards. "
        "Daily meditation is not optional — it is essential maintenance for your sensitive circuitry. "
        "You are a light-bearer when ego steps aside and service becomes your primary motivation. "
        "Your intuition is prophetic; learn to trust it before logic catches up. "
        "Ground your visions in practical steps or they remain beautiful dreams unrealized."
    ),
    22: (
        "Master 22 personality — practical visionary, builder of large dreams, intensely responsible. "
        "You see cathedrals where others see bricks, and systems where others see chaos. "
        "Pressure is constant; delegation is a spiritual lesson you must master to survive. "
        "You combine intuition with systems thinking in a way that is rare among all souls. "
        "Failure fear can delay magnificent projects — trust divine timing and take the first step. "
        "Your personality shapes organizations, communities, and sometimes nations when aligned with dharma. "
        "Rest is not retreat — it is the recharge that makes your building sustainable. "
        "Choose collaborators who share your ethics; your work is too important for misaligned partners."
    ),
    33: (
        "Master 33 personality — teacher-healer, unconditional love in human form, profoundly compassionate. "
        "You uplift others instinctively and often forget yourself entirely in the act of service. "
        "Emotional boundaries prevent martyrdom burnout that can derail your sacred mission. "
        "Your voice carries soothing authority; people confess their deepest truths to you easily. "
        "Self-care is sacred duty, not selfishness — you cannot pour from an empty vessel. "
        "You embody divine love when rested, whole, and operating from a place of inner fullness. "
        "Your presence alone shifts the energy of a room toward healing and possibility. "
        "Teach by example first; your lived wisdom is more powerful than any lecture."
    ),
}

# ── career ─────────────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["career"] = {
    1: (
        "Career destiny points toward leadership, entrepreneurship, and pioneering roles. "
        "You are meant to initiate — new companies, departments, movements, or methods that did not exist before. "
        "Employment works when autonomy is real; micromanagement destroys your motivation and output. "
        "Industries: business, politics, military, athletics, innovation, consulting, and executive leadership. "
        "Promotions favor those who volunteer first for difficult missions and deliver without excuses. "
        "Build personal brand early; your name and reputation become your greatest long-term asset. "
        "Solo ventures often outperform corporate careers for Number 1 souls after age 30. "
        "Mentor others generously — teaching amplifies your own mastery and builds loyal networks."
    ),
    2: (
        "Career flourishes in partnership, support, and harmonizing teams where your sensitivity is valued. "
        "Solo spotlight drains you; collaborative wins energize you and bring out your best work. "
        "Excellent in counseling, HR, diplomacy, mediation, healing arts, customer care, and teaching. "
        "Your patience resolves conflicts others escalate — this skill is worth more than any degree. "
        "Avoid aggressive sales cultures and high-pressure environments; choose cooperative workplaces. "
        "Referral networks and word-of-mouth multiply your income and opportunities over time. "
        "Behind-the-scenes roles often lead to the most meaningful impact for your soul type. "
        "Seek workplaces where emotional intelligence is recognized and rewarded."
    ),
    3: (
        "Career paths shine in communication, media, arts, marketing, entertainment, and education. "
        "Your voice — written, spoken, or performed — is your primary professional currency. "
        "Freelance and portfolio careers often outperform rigid corporate boxes for your creative nature. "
        "Social visibility accelerates opportunity; share your work consistently and authentically. "
        "Finish projects to build reputation; scattered output dilutes your brand and credibility. "
        "Teaching, training, and coaching roles satisfy your joy gene and create lasting impact. "
        "Content creation, public speaking, and brand storytelling are natural extensions of your gifts. "
        "Collaborate with detail-oriented partners who complement your big-picture creative vision."
    ),
    4: (
        "Career success builds through discipline, certifications, and mastery of systems over time. "
        "Engineering, law, finance, operations, IT, and real estate suit your nature well. "
        "Employers value your reliability above all; promote yourself by becoming truly indispensable. "
        "Long-term employment with a clear growth path often beats risky new ventures. "
        "Document processes and create systems — your organizational legacy may outlast your tenure. "
        "Work-life structure prevents burnout from over-responsibility and perfectionist tendencies. "
        "Project management, quality assurance, and compliance roles align with your precision. "
        "Build financial security step by step; your patience in career mirrors your patience in life."
    ),
    5: (
        "Career thrives on movement — travel, sales, PR, journalism, hospitality, trading, and tech pivots. "
        "Multiple income streams fit your nature far better than a single rigid job description. "
        "Marketing, languages, and adaptability are your most powerful competitive advantages. "
        "Remote and hybrid work models often suit your freedom needs and productivity rhythms. "
        "Boredom triggers job changes; choose roles with genuine growth potential over escape routes. "
        "Ethical boundaries in fast-money fields protect your karma and long-term reputation. "
        "Your ability to read trends early and pivot quickly is a rare and valuable professional skill. "
        "Build one area of deep expertise alongside your versatility — depth plus breadth is unstoppable."
    ),
    6: (
        "Career aligns with service, beauty, healing, education, and home-related industries. "
        "Interior design, healthcare, counseling, hospitality, childcare, and arts therapy call to you. "
        "Clients become family; your reputation spreads through word of mouth and genuine care. "
        "Workplace must feel harmonious and values-aligned or your productivity and health suffer. "
        "Leadership through care, not fear, is your natural management style and greatest strength. "
        "Creative home businesses, wellness practices, and community services often succeed beautifully. "
        "Your aesthetic sense adds value in any field — never underestimate the power of beauty. "
        "Charge fairly for your services; undervaluing yourself teaches others to do the same."
    ),
    7: (
        "Career deepens through research, analysis, spirituality, science, and specialized expertise. "
        "Generalist roles frustrate you; mastery paths fulfill your need for depth and meaning. "
        "Writing, coding, academia, investigative work, metaphysics, and quality control fit your nature. "
        "Visibility is optional for you; credibility and expertise are absolutely essential. "
        "Sabbaticals and dedicated study years advance your long-term trajectory significantly. "
        "Protect your intellectual property, solitude, and the right to work independently. "
        "Consulting and advisory roles allow you to contribute depth without constant social exposure. "
        "Your research and analysis can solve problems that have stumped others for years."
    ),
    8: (
        "Career climbs toward executive power, finance, law, real estate, and large-scale business. "
        "You are built to manage resources, people, and risk at a scale others find overwhelming. "
        "Bonuses, equity, and ownership stakes matter more to you than base salary alone. "
        "Ethical deals compound over decades; shortcuts and compromises implode eventually. "
        "Boardrooms, high-stakes negotiations, and crisis management are your natural habitats. "
        "Mentor under seasoned leaders before building your solo empire — wisdom accelerates success. "
        "Your financial acumen combined with strategic vision creates generational wealth when applied ethically. "
        "Build a team that complements your strengths; no empire is built by one person alone."
    ),
    9: (
        "Career completes cycles in philanthropy, arts, healing, teaching, and global humanitarian causes. "
        "NGO work, film, music, hospice care, counseling, and environmental advocacy resonate deeply. "
        "You may change industries multiple times as your soul evolves and expands its mission. "
        "Legacy and meaning trump pure salary after midlife — purpose becomes your primary currency. "
        "Finishing projects and cycles blesses the opening of magnificent new chapters. "
        "International, multicultural, and cross-disciplinary roles often appear in your path. "
        "Your wisdom accumulated across many experiences makes you an exceptional teacher and guide. "
        "Serve without martyrdom — sustainable service requires a well-resourced server."
    ),
    11: (
        "Master 11 career: spiritual teaching, inspirational speaking, intuitive counseling, and innovation with mission. "
        "Avoid purely material roles devoid of meaning — your soul will rebel and your health will suffer. "
        "Nervous system sensitivity limits sustainable workload — pace yourself and build in recovery time. "
        "Roles in healing arts, motivational leadership, creative direction, and visionary consulting align. "
        "Your ability to inspire others is your greatest professional gift — use it consciously. "
        "Collaborate with grounded partners who can execute your visions in practical reality."
    ),
    22: (
        "Master 22 career: large organizations, infrastructure, global projects, and executive architecture of systems. "
        "You build institutions, platforms, and structures that others inhabit and benefit from for generations. "
        "Urban planning, international development, large-scale entrepreneurship, and policy leadership call you. "
        "Delegate relentlessly — your vision is too large for one person to execute alone. "
        "Align only with ethical missions worthy of your extraordinary capacity for impact. "
        "Rest between major projects; your body and mind need recovery to sustain master-level output."
    ),
    33: (
        "Master 33 career: healing centers, teaching institutions, compassionate leadership, and therapeutic arts at scale. "
        "Income follows authentic service — chasing status or money alone leads to burnout and misalignment. "
        "Roles in spiritual education, trauma healing, community building, and conscious media resonate. "
        "Your teaching transforms lives; ensure your message reaches those who need it most. "
        "Build sustainable income structures so your service work can continue long-term. "
        "Protect your energy fiercely — your capacity to heal others depends on your own wholeness."
    ),
}

# ── financial ──────────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["financial"] = {
    1: (
        "Your financial life mirrors your leadership nature — bold moves, calculated risks, and self-made wealth. "
        "You earn best when you own your work: equity, royalties, commissions, and entrepreneurial income suit you. "
        "Impulsive spending on status symbols is your shadow pattern — pause 48 hours before luxury purchases. "
        "Invest in tools, skills, and assets that compound your earning power over time. "
        "Build an emergency fund of 6 months before taking entrepreneurial leaps. "
        "Avoid lending large sums to friends or family — it strains relationships and rarely returns. "
        "Your peak earning years often arrive after 30 when leadership credibility is established. "
        "Automate savings on the 1st of each month before discretionary spending begins."
    ),
    2: (
        "Your financial energy flows through cooperation, shared resources, and trusted partnerships. "
        "Joint ventures, co-investments, and referral-based income suit your collaborative nature. "
        "Emotional spending is your primary financial shadow — shop with a list, not with feelings. "
        "Savings grow steadily when automated; you are not naturally aggressive with money. "
        "Avoid co-signing loans or financial entanglements with emotionally unstable people. "
        "Financial security gives you the emotional peace you deeply need — prioritize it. "
        "Consult a trusted advisor before major investments; your intuition is good but benefits from data. "
        "Generosity is beautiful; ensure it does not leave you financially vulnerable."
    ),
    3: (
        "Your financial life is creative and variable — income flows through expression, networking, and opportunity. "
        "Multiple income streams suit you better than one salary; diversify early and consistently. "
        "Social spending and celebration costs can drain accounts — budget for joy deliberately. "
        "Invoice promptly and follow up on payments; your creative nature may avoid financial admin. "
        "Invest in your creative tools, platform, and visibility — these generate compounding returns. "
        "Avoid get-rich-quick schemes that promise shortcuts; your wealth builds through authentic expression. "
        "Financial discipline is your growth edge — pair your creativity with a structured money system. "
        "A financial accountability partner or advisor helps translate creative income into lasting wealth."
    ),
    4: (
        "Your financial nature is methodical, patient, and ultimately very successful through discipline. "
        "You build wealth brick by brick — savings accounts, property, pension plans, and steady investments. "
        "Avoid get-rich-quick schemes entirely; they violate your core values and rarely end well. "
        "Budget spreadsheets, expense tracking, and monthly reviews are your natural financial tools. "
        "Property and real estate often feature prominently in your wealth-building journey. "
        "Debt reduction is a priority — you sleep better with zero liabilities than high-risk assets. "
        "Your financial legacy may include family wealth, business systems, or institutional endowments. "
        "Review insurance, wills, and estate planning early — your practical nature appreciates preparedness."
    ),
    5: (
        "Your financial life is dynamic, variable, and requires active management to avoid feast-famine cycles. "
        "Multiple income streams are not just preferred — they are essential for your financial stability. "
        "Impulsive purchases and gambling tendencies are your primary financial risks to manage. "
        "Keep a robust emergency fund because your income can fluctuate with market and opportunity shifts. "
        "Travel and experience investments often yield more life satisfaction than material accumulation. "
        "Diversify investments across sectors; your adaptability extends to financial portfolio management. "
        "Avoid high-risk speculation when emotionally restless — decisions made in boredom cost dearly. "
        "Automate savings and investments so your freedom-seeking nature does not spend before saving."
    ),
    6: (
        "Your financial energy is tied to home, family, and the quality of your relationships. "
        "Income flows through service, care, and trusted client relationships built over time. "
        "Home investments — property, renovation, and family assets — often yield strong returns. "
        "Over-giving financially to family members can deplete your reserves; set loving limits. "
        "Beauty and aesthetic investments in your environment support your productivity and wellbeing. "
        "Wedding, family, and home expenses may be significant — plan and save proactively. "
        "Your financial security directly impacts your emotional health — treat it as self-care. "
        "Charge what you are worth; your services carry genuine healing value that deserves fair compensation."
    ),
    7: (
        "Your financial approach is conservative, research-driven, and focused on intellectual capital. "
        "Invest in education, specialized training, and tools of mastery — these yield the highest returns. "
        "Avoid flashy spending and status purchases; they conflict with your authentic values. "
        "Review subscriptions and recurring expenses quarterly — you may be paying for things unused. "
        "Niche expertise commands premium pricing; develop and protect your specialized knowledge. "
        "Financial speculation without thorough research is against your nature and rarely ends well. "
        "Passive income through intellectual property — books, courses, patents — suits your profile. "
        "Build a financial cushion that supports periods of study, retreat, and creative incubation."
    ),
    8: (
        "Your financial potential is among the highest of all life paths when ethics guide your decisions. "
        "Wealth accumulation through business ownership, executive compensation, and strategic investment is natural. "
        "Karmic financial lessons appear when shortcuts, exploitation, or dishonesty enter your dealings. "
        "Bonuses, equity stakes, profit-sharing, and ownership structures maximize your earning potential. "
        "Charitable giving is not just spiritual practice — it activates the karmic cycle of abundance. "
        "Avoid financial dominance in relationships; money should unite, not control. "
        "Estate planning, trusts, and generational wealth structures align with your legacy orientation. "
        "Your financial mastery, when ethically applied, can fund causes that change the world."
    ),
    9: (
        "Your financial relationship is complex — money flows in when you serve, and stagnates when you hoard. "
        "Generosity activates your abundance cycle; giving with wisdom rather than guilt is the key. "
        "Debt clearance and financial completion are important themes, especially at cycle endings. "
        "Charitable giving, tithing, and community investment are spiritually and financially aligned for you. "
        "Avoid clinging to expired income sources; releasing them opens space for aligned abundance. "
        "International income, royalties, and legacy-based earnings often feature in your financial story. "
        "Financial boundaries with family and friends prevent your compassion from becoming financial depletion. "
        "Build a financial legacy that reflects your humanitarian values and outlasts your lifetime."
    ),
    11: (
        "Master 11 financial life: abundance flows through aligned purpose, not aggressive money-chasing. "
        "Income arrives through inspiration, healing, and teaching when you trust your unique gifts. "
        "Anxiety about money can block your flow — spiritual practices restore financial confidence. "
        "Avoid financial decisions made from fear; your intuition knows the difference between risk and opportunity. "
        "Multiple income streams from creative and spiritual work provide both freedom and stability. "
        "Invest in your platform, visibility, and healing tools — these are your primary income generators."
    ),
    22: (
        "Master 22 financial life: massive wealth potential when aligned with dharma and ethical systems. "
        "Large-scale projects, institutional funding, and equity in transformative ventures suit your scale. "
        "Financial discipline must match your vision — delegate financial management to trusted experts. "
        "Avoid financial shortcuts that compromise the integrity of your large-scale mission. "
        "Your financial legacy can fund institutions, scholarships, and community infrastructure. "
        "Rest and recovery investments — retreats, health, and support systems — protect your earning capacity."
    ),
    33: (
        "Master 33 financial life: prosperity follows selfless service and authentic teaching without compromise. "
        "Income through healing, education, and compassionate leadership grows steadily with reputation. "
        "Avoid undercharging for your services — your healing work has profound and measurable value. "
        "Financial sustainability enables you to serve more people over a longer period of time. "
        "Donations, grants, and community support often supplement income for Master 33 souls. "
        "Build financial reserves that allow you to say no to misaligned work and yes to your calling."
    ),
}

# ── relationships ──────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["relationships"] = {
    1: (
        "In relationships you are loyal, passionate, and deeply committed once you choose a partner. "
        "You need a partner who respects your independence and does not attempt to control your direction. "
        "Admiration and respect are your primary love languages — criticism without appreciation wounds deeply. "
        "You can be dominant in partnerships; conscious effort to share decision-making strengthens bonds. "
        "Friendships are selective but fierce — you invest deeply in those who earn your trust. "
        "Romantic partners must match your ambition or at least celebrate it without resentment. "
        "Vulnerability is your growth edge in love — letting others see your uncertainty deepens intimacy. "
        "Best compatibility: Life Paths 2, 6, and 9 who balance your fire with depth and warmth."
    ),
    2: (
        "Relationships are the center of your universe — you thrive in deep, committed, loving bonds. "
        "You are the most devoted partner in numerology, giving generously and feeling everything intensely. "
        "Your love language is quality time and words of affirmation — you need to feel truly seen. "
        "Co-dependency is your shadow pattern; healthy love requires two whole people, not two halves. "
        "You sense relationship dynamics before they are spoken — trust this intuition as guidance. "
        "Conflict avoidance can allow resentments to build; gentle honesty preserves long-term harmony. "
        "Friendships are deep and lasting; you are the confidant everyone turns to in crisis. "
        "Best compatibility: Life Paths 1, 6, and 8 who provide the security and strength you cherish."
    ),
    3: (
        "Relationships for you are joyful, expressive, and filled with laughter, creativity, and adventure. "
        "You need a partner who appreciates your social nature and does not try to dim your light. "
        "Playfulness and shared humor are the glue that holds your relationships together over time. "
        "Depth beneath the charm is what you seek — surface connections leave you feeling empty. "
        "Your social calendar is full; ensure your primary relationship gets dedicated quality time. "
        "Jealousy from partners can arise from your natural magnetism — clear communication prevents misunderstanding. "
        "Friendships are abundant and joyful; you are the one who brings the group together. "
        "Best compatibility: Life Paths 5, 6, and 9 who match your warmth and creative spirit."
    ),
    4: (
        "In relationships you are steadfast, loyal, and show love through consistent action and reliability. "
        "You are not the most verbally expressive partner but your actions speak volumes of devotion. "
        "Security and stability are what you offer and what you need in return from a partner. "
        "Emotional expressiveness is your growth edge — your partner needs to hear your feelings, not just see them. "
        "You take commitments seriously; once you give your word in love, you honor it completely. "
        "Routine and shared rituals — Sunday dinners, annual trips — are the foundation of your love life. "
        "Friendships are few but deeply loyal; you are the one people call when they need real help. "
        "Best compatibility: Life Paths 2, 8, and 6 who value your reliability and match your depth."
    ),
    5: (
        "Relationships for you require freedom, honesty, and genuine excitement to remain fulfilling. "
        "You need a partner who trusts you completely and does not attempt to cage your adventurous spirit. "
        "Variety and novelty keep your romantic energy alive — routine without growth leads to restlessness. "
        "Commitment is possible and beautiful for you when it is chosen freely, not imposed by obligation. "
        "Honesty is non-negotiable in your relationships — deception of any kind is an immediate dealbreaker. "
        "Your social magnetism attracts many; discernment about who deserves your depth is essential. "
        "Friendships are wide and varied; you connect easily but deep bonds require consistent investment. "
        "Best compatibility: Life Paths 3, 7, and 1 who respect your freedom and match your energy."
    ),
    6: (
        "Relationships are your sacred calling — you love deeply, protect fiercely, and nurture endlessly. "
        "You are the partner who remembers anniversaries, creates beautiful spaces, and anticipates needs. "
        "Your love language is acts of service and physical touch — you show love by doing and being present. "
        "Over-giving and martyrdom are your relationship shadows; receiving love gracefully is your practice. "
        "You may attract partners who need healing; ensure the relationship is reciprocal, not one-directional. "
        "Family relationships are central to your identity — boundaries with family of origin protect your partnership. "
        "Friendships are warm, loyal, and often lifelong; you are the heart of your social circle. "
        "Best compatibility: Life Paths 2, 3, and 9 who appreciate your devotion and return it fully."
    ),
    7: (
        "Relationships for you are sacred, selective, and built on intellectual and spiritual connection. "
        "You need a partner who respects your solitude and engages your mind as well as your heart. "
        "Trust is built slowly and carefully; once broken, it is very difficult to fully restore. "
        "Emotional expression does not come naturally — your partner needs patience and gentle encouragement. "
        "Spiritual compatibility matters more to you than social status or physical attraction alone. "
        "You may prefer fewer, deeper friendships over large social networks — quality over quantity always. "
        "Alone time is not rejection — it is how you recharge and return to relationships renewed. "
        "Best compatibility: Life Paths 5, 4, and 9 who honor your depth and give you space to breathe."
    ),
    8: (
        "In relationships you are intensely loyal, protective, and deeply invested in your partner's success. "
        "Power dynamics must be consciously balanced — your natural authority can overwhelm sensitive partners. "
        "You show love through provision, protection, and creating security for those you care about. "
        "Workaholism is your primary relationship threat — schedule quality time with the same discipline as work. "
        "Your partner must respect your ambition and ideally share or support your professional vision. "
        "Vulnerability and emotional openness are your growth edges — they deepen love beyond surface loyalty. "
        "Friendships are strategic and loyal; you invest in people who share your values and vision. "
        "Best compatibility: Life Paths 2, 4, and 6 who provide emotional depth and grounding stability."
    ),
    9: (
        "Relationships for you are soulful, compassionate, and often carry a sense of karmic completion. "
        "You love universally and deeply, sometimes struggling to maintain healthy personal boundaries. "
        "Forgiveness is your superpower in love — you can release and renew where others hold grudges. "
        "You may attract partners who need healing; ensure the relationship serves both souls equally. "
        "Romantic idealism can lead to disappointment when partners cannot match your vision of love. "
        "Completion themes appear in your relationships — some bonds are meant to teach and then release. "
        "Friendships span cultures, backgrounds, and belief systems — your circle is beautifully diverse. "
        "Best compatibility: Life Paths 3, 6, and 9 who share your depth, compassion, and spiritual orientation."
    ),
    11: (
        "Master 11 relationships: intense, spiritual, and transformative bonds that change both souls. "
        "You need a grounded partner who can anchor your visionary energy without dimming your light. "
        "Sensitivity in relationships is extreme — protect your energy field with clear loving boundaries. "
        "Spiritual compatibility is non-negotiable; shallow connections drain your sensitive system. "
        "Your presence heals partners; ensure healing flows both ways in the relationship. "
        "Patience with yourself in love — your high standards are beautiful but must allow for human imperfection."
    ),
    22: (
        "Master 22 relationships: you need a partner who understands your mission and supports your scale. "
        "Relationships thrive when both partners share a vision larger than personal comfort. "
        "Your intensity and responsibility load can overwhelm partners — communicate needs and limits clearly. "
        "Quality time must be protected from the demands of your large-scale work and ambitions. "
        "Loyalty and shared ethics are the foundation of your most enduring bonds. "
        "Choose a partner who is your equal in depth, not just your supporter in the background."
    ),
    33: (
        "Master 33 relationships: unconditional love expressed with healthy boundaries and mutual respect. "
        "You give love freely and deeply; receiving it gracefully is your most important practice. "
        "Partners must honor your calling and not compete with your service to the wider world. "
        "Emotional martyrdom is your greatest relationship risk — love yourself as you love others. "
        "Sacred partnerships with spiritually aware souls bring your deepest fulfillment. "
        "Your love transforms those around you; ensure transformation is welcomed, not imposed."
    ),
}

# ── marriage ───────────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["marriage"] = {
    1: (
        "Marriage for Life Path 1 is a partnership of equals where both individuals retain their identity. "
        "You need a spouse who celebrates your ambitions rather than competing with or resenting them. "
        "Best spouse numbers: 2 (provides emotional depth you lack), 6 (nurtures your home life), 9 (matches your vision). "
        "Marriage timing: late 20s to early 30s often works best after career foundation is established. "
        "Avoid marrying out of social pressure — your independence requires a freely chosen commitment. "
        "Shared goals and mutual respect are the pillars of your most successful marriages. "
        "Practice daily appreciation rituals — your partner needs verbal acknowledgment of their value. "
        "Marriage thrives when both partners have meaningful individual pursuits alongside shared life."
    ),
    2: (
        "Marriage is your deepest fulfillment — you are built for committed, devoted, long-term union. "
        "You are the most naturally marriage-oriented of all life paths, seeking your other half. "
        "Best spouse numbers: 1 (provides direction and strength), 6 (shares your devotion), 8 (offers security). "
        "Marriage timing: mid-20s to early 30s when emotional maturity supports healthy bonding. "
        "Avoid rushing into marriage from fear of loneliness — choose from wholeness, not need. "
        "Communication about emotional needs prevents the silent resentments that erode your bonds. "
        "Create rituals of connection — weekly date nights, morning check-ins, anniversary celebrations. "
        "Your marriage becomes a sanctuary when both partners prioritize emotional safety and honesty."
    ),
    3: (
        "Marriage for Life Path 3 is a joyful adventure — laughter, creativity, and shared experiences. "
        "You need a spouse who is your best friend, creative collaborator, and enthusiastic life partner. "
        "Best spouse numbers: 5 (shares your love of adventure), 6 (provides warmth and stability), 9 (matches depth). "
        "Marriage timing: late 20s works well; early marriages may feel restrictive before self-expression matures. "
        "Avoid marrying someone who tries to quiet your voice or limit your social expression. "
        "Keep romance alive through novelty — new experiences, creative projects, and playful surprises. "
        "Financial planning together prevents the spending patterns that can strain your union. "
        "Your marriage shines brightest when both partners support each other's creative dreams fully."
    ),
    4: (
        "Marriage for Life Path 4 is a sacred commitment built on loyalty, shared values, and practical love. "
        "You take vows seriously and expect the same level of commitment from your spouse. "
        "Best spouse numbers: 2 (emotional depth balances your practicality), 8 (shares ambition), 6 (home harmony). "
        "Marriage timing: late 20s to early 30s after financial and career stability is established. "
        "Avoid marrying someone who is financially irresponsible or emotionally chaotic. "
        "Show affection verbally and physically — your partner needs more than practical demonstrations of love. "
        "Build shared financial goals and home ownership plans — these strengthen your marital bond. "
        "Your marriage is a fortress of reliability; ensure it also has warmth, laughter, and spontaneity."
    ),
    5: (
        "Marriage for Life Path 5 requires freedom, trust, and a partner who is genuinely your equal. "
        "You need a spouse who is secure enough to give you space without feeling threatened by it. "
        "Best spouse numbers: 3 (joyful and free-spirited), 7 (intellectual depth and independence), 1 (mutual respect). "
        "Marriage timing: late 20s to early 30s after enough life experience to choose consciously. "
        "Avoid marrying out of excitement alone — ensure shared values underpin the attraction. "
        "Travel together, explore new experiences, and keep the relationship dynamic and evolving. "
        "Honest communication about needs for freedom prevents misunderstandings and jealousy. "
        "Your marriage thrives when both partners are growing individually and celebrating each other's evolution."
    ),
    6: (
        "Marriage is your sacred vocation — you are the most devoted and family-oriented of all life paths. "
        "You create a home that is a haven of beauty, warmth, and unconditional love for your family. "
        "Best spouse numbers: 2 (emotional resonance), 3 (joy and creativity), 9 (shared compassion and depth). "
        "Marriage timing: mid-20s to early 30s when your nurturing gifts are ready to be shared. "
        "Avoid marrying someone who does not value home, family, and the beauty of domestic life. "
        "Set boundaries with extended family to protect the sanctity of your primary partnership. "
        "Practice receiving love as gracefully as you give it — your spouse needs to feel needed too. "
        "Your marriage becomes a model of love for your children and community when both partners are whole."
    ),
    7: (
        "Marriage for Life Path 7 is a sacred intellectual and spiritual union above all else. "
        "You need a spouse who engages your mind, respects your solitude, and shares your spiritual values. "
        "Best spouse numbers: 5 (freedom and depth), 4 (stability and patience), 9 (spiritual resonance). "
        "Marriage timing: late 20s to mid-30s after sufficient self-knowledge and spiritual development. "
        "Avoid marrying someone who needs constant social stimulation or emotional reassurance. "
        "Create shared rituals of silence, study, and spiritual practice that deepen your bond. "
        "Communicate your need for alone time clearly — it is not rejection, it is self-care. "
        "Your marriage deepens into a profound spiritual partnership when both souls are committed to growth."
    ),
    8: (
        "Marriage for Life Path 8 is a powerful alliance of two strong individuals with shared vision. "
        "You need a spouse who respects your authority while maintaining their own strength and identity. "
        "Best spouse numbers: 2 (emotional intelligence), 4 (shared discipline), 6 (warmth and home harmony). "
        "Marriage timing: late 20s to early 30s after career foundation provides the security you need. "
        "Avoid marrying someone who is intimidated by your success or who competes with your ambitions. "
        "Schedule protected family time with the same discipline you apply to business commitments. "
        "Financial transparency and shared wealth-building goals strengthen your marital foundation. "
        "Your marriage becomes a dynasty of love and legacy when power is shared with humility."
    ),
    9: (
        "Marriage for Life Path 9 is a soulful, compassionate union with deep karmic significance. "
        "You need a spouse who understands your humanitarian nature and does not feel neglected by your service. "
        "Best spouse numbers: 3 (joy and creativity), 6 (shared devotion), 9 (mutual understanding of completion). "
        "Marriage timing: late 20s to early 30s; some 9s marry later after completing significant life cycles. "
        "Avoid marrying someone who cannot handle your emotional depth or your need to serve the world. "
        "Forgiveness practices within marriage keep your bond clear of accumulated resentments. "
        "Create shared service projects — volunteering together deepens your connection and shared purpose. "
        "Your marriage is most beautiful when it becomes a vehicle for both partners' highest service."
    ),
    11: (
        "Master 11 marriage: a sacred spiritual partnership that elevates both souls toward their highest purpose. "
        "Your spouse must be spiritually aware, emotionally grounded, and deeply respectful of your sensitivity. "
        "Best spouse numbers: 2, 6, and 9 who provide the emotional depth and stability you need. "
        "Avoid marrying someone who dismisses your intuition or spiritual experiences as impractical. "
        "Create a home environment that supports meditation, creativity, and spiritual practice. "
        "Your marriage is a healing sanctuary when both partners commit to conscious, intentional love."
    ),
    22: (
        "Master 22 marriage: a partnership of vision, shared mission, and mutual respect for each other's scale. "
        "Your spouse must understand that your work is a calling, not just a career, and support it fully. "
        "Best spouse numbers: 4, 8, and 6 who provide grounding, loyalty, and practical partnership. "
        "Protect marriage from the consuming demands of your large-scale projects and responsibilities. "
        "Regular retreats together — away from work and obligations — renew your bond and intimacy. "
        "Your marriage models conscious partnership for your community when both partners are honored."
    ),
    33: (
        "Master 33 marriage: a divine union of two souls committed to love, healing, and conscious service. "
        "Your spouse must be spiritually mature, emotionally secure, and capable of receiving your deep love. "
        "Best spouse numbers: 6, 9, and 2 who share your devotion and match your depth of feeling. "
        "Avoid martyrdom in marriage — your spouse needs a partner, not a saint who sacrifices everything. "
        "Create sacred rituals of connection — prayer together, service projects, and conscious communication. "
        "Your marriage is a living teaching of unconditional love when both partners are whole and present."
    ),
}

# ── health ─────────────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["health"] = {
    1: (
        "Your vitality is naturally high but stress from overwork and ego battles depletes it rapidly. "
        "Primary vulnerabilities: headaches, high blood pressure, eye strain, and adrenal fatigue. "
        "Cardiovascular exercise 4–5 times weekly is essential — your body needs to burn excess fire energy. "
        "Morning routines anchor your health: sunrise walks, cold water, and 10 minutes of silence. "
        "Avoid skipping meals when driven by work momentum — blood sugar crashes affect your decisions. "
        "Sleep 7–8 hours non-negotiably; your leadership capacity depends on full cognitive restoration. "
        "Anger and frustration held in the body manifest as tension headaches and jaw clenching. "
        "Quarterly health checkups for blood pressure and cholesterol keep your engine running optimally."
    ),
    2: (
        "Your health is deeply connected to your emotional state — stress in relationships manifests physically. "
        "Primary vulnerabilities: digestive issues, water retention, anxiety, and nervous system sensitivity. "
        "Hydration is your most powerful daily health practice — drink warm water throughout the day. "
        "Moon cycle awareness supports your health rhythms; rest more during new moon phases. "
        "Avoid absorbing others' emotional energy without clearing practices — it accumulates in your body. "
        "Gentle movement — yoga, swimming, and walking near water — suits your sensitive constitution. "
        "Therapy or journaling prevents emotional suppression from becoming physical symptoms. "
        "Sleep near open windows or with white noise; your nervous system needs peaceful rest environments."
    ),
    3: (
        "Your health is vibrant when you are expressing creatively and socially engaged with life. "
        "Primary vulnerabilities: throat, respiratory system, nervous exhaustion, and overindulgence. "
        "Voice care is essential — warm water with honey, steam inhalation, and avoiding shouting. "
        "Laughter is literally medicine for your constitution — prioritize joy as a health practice. "
        "Scattered energy leads to immune dips; focused creative work paradoxically improves your health. "
        "Moderate alcohol, sugar, and stimulants — your system amplifies both their benefits and harms. "
        "Dance, singing, and expressive movement are your most natural and effective exercise forms. "
        "Regular sleep schedules prevent the mood swings that accompany your natural energy variability."
    ),
    4: (
        "Your health is generally robust but suffers when overwork and rigidity create chronic tension. "
        "Primary vulnerabilities: back pain, joint stiffness, stress-related digestive issues, and insomnia. "
        "Structured exercise routines — strength training, hiking, and yoga — suit your disciplined nature. "
        "Ergonomic workspace setup prevents the back and neck issues common to your work-intensive lifestyle. "
        "Sleep by 10:30 PM consistently; your body follows circadian rhythms more strictly than other numbers. "
        "Flexibility training is both physical and metaphorical medicine for your constitution. "
        "Avoid suppressing emotions through overwork — unprocessed feelings become physical symptoms. "
        "Annual comprehensive health checkups align with your practical, preventive approach to wellbeing."
    ),
    5: (
        "Your health is dynamic and requires variety to stay engaged — monotonous routines fail you. "
        "Primary vulnerabilities: nervous system dysregulation, addiction tendencies, and sleep irregularity. "
        "Pranayama and breathwork are your most powerful health tools — practice daily for 10 minutes. "
        "Grounding foods — root vegetables, whole grains, and warm cooked meals — anchor your restless energy. "
        "Limit screen time after 9 PM; your nervous system needs digital silence to restore properly. "
        "Magnesium supplementation supports your nervous system and improves sleep quality significantly. "
        "Varied exercise — different activities each week — keeps you motivated and physically balanced. "
        "Avoid using substances to manage restlessness; address the root cause through movement and purpose."
    ),
    6: (
        "Your health is directly linked to the harmony of your home and relationship environment. "
        "Primary vulnerabilities: heart, hormonal balance, stress from over-giving, and reproductive health. "
        "Self-care Sundays are non-negotiable — your body needs dedicated restoration time each week. "
        "Heart-opening yoga, chest stretches, and deep breathing support your primary energy center. "
        "Rose tea, warm baths, and gentle massage are healing practices perfectly suited to your nature. "
        "Emotional release — crying, journaling, and therapy — prevents heart-held grief from manifesting physically. "
        "Balance sugar intake carefully; your constitution is sensitive to blood sugar fluctuations. "
        "Annual gynecological or hormonal health checks are particularly important for your life path."
    ),
    7: (
        "Your health is profoundly affected by mental and spiritual states — inner peace is your medicine. "
        "Primary vulnerabilities: mental fatigue, immune system sensitivity, digital overstimulation, and insomnia. "
        "Daily meditation — even 15 minutes — is the single most powerful health practice for your constitution. "
        "Nature immersion weekly resets your nervous system and immune function significantly. "
        "Limit news and social media consumption; your sensitive mind absorbs collective anxiety easily. "
        "Sleep hygiene is critical — dark room, consistent bedtime, and no screens 90 minutes before sleep. "
        "Therapy or spiritual counseling prevents the analytical mind from turning inward destructively. "
        "Immune-supporting practices — vitamin D, zinc, and adaptogenic herbs — suit your constitution well."
    ),
    8: (
        "Your health is strong but vulnerable to the consequences of sustained high-pressure performance. "
        "Primary vulnerabilities: cardiovascular stress, blood pressure, burnout, and bone density over time. "
        "Delegation is a health practice — carrying too much responsibility literally strains your heart. "
        "Strength training and competitive sports suit your powerful physical constitution. "
        "Saturday charity and service work reduces Saturn-related health pressures in your chart. "
        "Massage, sauna, and recovery practices are not luxuries — they are performance maintenance. "
        "Annual cardiac and blood pressure monitoring is essential given your stress load and ambition. "
        "Rest is not weakness — it is the strategic recovery that sustains your long-term power."
    ),
    9: (
        "Your health is deeply connected to your emotional processing and the completion of life cycles. "
        "Primary vulnerabilities: immune system, emotional absorption, grief-related illness, and fatigue. "
        "Emotional detox practices — journaling, therapy, and forgiveness rituals — are your primary medicine. "
        "Light fasting, green juices, and plant-based meals support your natural detoxification cycles. "
        "Grief that is not processed becomes physical illness for your sensitive constitution. "
        "Humanitarian service paradoxically improves your health — giving activates your healing energy. "
        "Protect your immune system during periods of intense emotional work or global crises. "
        "Annual full-body detox protocols align with your completion-oriented nature and support renewal."
    ),
    11: (
        "Master 11 health: your nervous system is your most precious and most vulnerable asset. "
        "Primary vulnerabilities: anxiety, nervous exhaustion, sensory overwhelm, and adrenal depletion. "
        "Daily meditation, nature walks, and digital detox periods are essential maintenance, not optional. "
        "Avoid overstimulating environments — crowds, loud spaces, and conflict drain your system rapidly. "
        "Adaptogenic herbs, magnesium, and B-vitamins support your high-frequency nervous system. "
        "Sleep is sacred — protect 8 hours as the foundation of your intuitive and healing capacity."
    ),
    22: (
        "Master 22 health: the weight of your vision and responsibility creates unique health pressures. "
        "Primary vulnerabilities: stress-related conditions, burnout, and musculoskeletal tension from overwork. "
        "Delegation, boundaries, and regular retreats are your most important health interventions. "
        "Physical exercise — particularly outdoor activities — grounds your intense mental energy. "
        "Annual comprehensive health assessments keep your high-performance body running optimally. "
        "Rest is not retreat from your mission — it is the fuel that makes your mission sustainable."
    ),
    33: (
        "Master 33 health: your body absorbs the emotional and spiritual energy of those you serve. "
        "Primary vulnerabilities: emotional exhaustion, heart-related conditions, and immune depletion from over-giving. "
        "Energy clearing practices — salt baths, smudging, and grounding — are daily necessities. "
        "Heart chakra care through chest-opening yoga, breathwork, and emotional release is essential. "
        "Quarterly retreats for complete restoration prevent the burnout that derails your sacred mission. "
        "Nourish yourself first — your capacity to heal others depends entirely on your own wholeness."
    ),
}

# ── spiritual ──────────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["spiritual"] = {
    1: (
        "Your spiritual path is one of conscious leadership — embodying divine will through courageous action. "
        "Solar energy is your primary spiritual fuel; sunrise meditation and sun gazing at dawn activate your path. "
        "Mantra: Om Suryaya Namah — chant 108 times on Sundays for confidence, clarity, and ego purification. "
        "Your dharma is to lead with humility — the greatest spiritual test for Number 1 is surrendering ego to service. "
        "Journaling on pride and gratitude daily transforms your shadow into your greatest teaching. "
        "Pilgrimage to solar temples or mountain peaks aligns your energy with your spiritual archetype. "
        "Spiritual practice must be active — walking meditation, karma yoga, and service leadership suit you. "
        "Your soul lesson: true power comes from within, not from external authority or recognition."
    ),
    2: (
        "Your spiritual path is one of sacred receptivity — learning to receive divine love as freely as you give it. "
        "Moon energy is your primary spiritual fuel; Monday moon rituals and moonlit walks deepen your practice. "
        "Mantra: Om Chandraya Namah — chant on Mondays for emotional healing, intuition, and inner peace. "
        "Your dharma is to be a bridge between souls — the healer, mediator, and compassionate witness. "
        "Water-based spiritual practices — bathing in rivers, ocean meditation, and rain rituals — resonate deeply. "
        "Pearl or moonstone worn on the left hand amplifies your intuitive and healing capacities. "
        "Forgiveness meditation is your most powerful spiritual practice — release others and yourself daily. "
        "Your soul lesson: your sensitivity is a divine gift, not a weakness requiring apology."
    ),
    3: (
        "Your spiritual path is one of joyful expression — creativity as devotion and beauty as prayer. "
        "Jupiter energy is your primary spiritual fuel; Thursday practices and yellow altar work activate your path. "
        "Mantra: Om Gurave Namah — chant on Thursdays for wisdom, expansion, and creative abundance. "
        "Your dharma is to uplift humanity through art, words, and the contagious energy of authentic joy. "
        "Singing, chanting, and devotional music are your most natural and powerful spiritual practices. "
        "Yellow flowers, turmeric offerings, and creative altar work align with your spiritual archetype. "
        "Gratitude journaling transforms your natural optimism into a spiritual discipline of abundance. "
        "Your soul lesson: your joy is not frivolous — it is your most sacred offering to the world."
    ),
    4: (
        "Your spiritual path is one of sacred discipline — building the inner temple through consistent practice. "
        "Earth energy is your primary spiritual fuel; Saturday practices and grounding rituals anchor your path. "
        "Mantra: Om Shanaishcharaya Namah — chant on Saturdays for discipline, karma clearing, and stability. "
        "Your dharma is to demonstrate that spiritual life is built through daily practice, not dramatic revelation. "
        "Organized puja space, structured meditation schedules, and ritual consistency are your spiritual strengths. "
        "Nature walks, gardening, and working with earth elements deepen your connection to the divine. "
        "Service through practical help — building, organizing, and supporting community structures — is your karma yoga. "
        "Your soul lesson: the sacred is found in the ordinary when approached with full presence and devotion."
    ),
    5: (
        "Your spiritual path is one of conscious freedom — experiencing the divine through the full spectrum of life. "
        "Mercury energy is your primary spiritual fuel; Wednesday practices and breathwork activate your path. "
        "Mantra: Om Budhaya Namah — chant on Wednesdays for clarity, communication, and mindful freedom. "
        "Your dharma is to demonstrate that spiritual awakening can happen through experience, not only renunciation. "
        "Pilgrimage, travel to sacred sites, and multicultural spiritual exploration resonate with your nature. "
        "Breathwork, pranayama, and mindfulness in motion are your most effective spiritual practices. "
        "Digital fasting periods — one day per week offline — restore your spiritual sensitivity. "
        "Your soul lesson: true freedom is not the absence of commitment but the presence of conscious choice."
    ),
    6: (
        "Your spiritual path is one of sacred service — loving the divine through loving those in your care. "
        "Venus energy is your primary spiritual fuel; Friday practices and heart-centered rituals activate your path. "
        "Mantra: Om Shukraya Namah — chant on Fridays for love, beauty, harmony, and healing relationships. "
        "Your dharma is to create sanctuaries of love — in your home, your work, and your community. "
        "Seva at temples, hospitals, or community kitchens is your most natural and powerful karma yoga. "
        "Rose quartz, pink and green altar cloths, and rose incense align with your spiritual archetype. "
        "Family gratitude meals, blessing rituals, and home puja create the sacred domestic life you crave. "
        "Your soul lesson: loving yourself is not separate from loving God — it is the same sacred act."
    ),
    7: (
        "Your spiritual path is one of sacred inquiry — seeking the divine through wisdom, silence, and inner knowing. "
        "Neptune and Ketu energy are your primary spiritual fuels; dawn silence and third-eye practices activate your path. "
        "Mantra: Om Ketave Namah — chant at dawn for spiritual insight, liberation, and inner vision. "
        "Your dharma is to be a keeper of sacred knowledge and a guide for those seeking deeper truth. "
        "Meditation retreats, scripture study, and time in nature are your most essential spiritual practices. "
        "Indigo and violet altar work, amethyst crystals, and incense of frankincense align with your archetype. "
        "Spiritual journaling — recording dreams, insights, and synchronicities — is your sacred text. "
        "Your soul lesson: the answers you seek outside are already present within — turn inward with trust."
    ),
    8: (
        "Your spiritual path is one of karma yoga — mastering the material world as a spiritual discipline. "
        "Saturn energy is your primary spiritual fuel; Saturday practices and ethical discipline activate your path. "
        "Mantra: Om Shanaishcharaya Namah — chant on Saturdays for karma clearing, discipline, and right action. "
        "Your dharma is to demonstrate that wealth and power can be vehicles for divine service and justice. "
        "Charitable giving — especially on Saturdays — is your most powerful spiritual and karmic practice. "
        "Donating 8 items, feeding 8 people, or performing 8 acts of service on Saturdays clears Saturn karma. "
        "Ethical business vows and integrity audits are your spiritual practices in the material realm. "
        "Your soul lesson: true power is the ability to uplift others — everything else is temporary."
    ),
    9: (
        "Your spiritual path is one of universal compassion — embodying divine love through forgiveness and service. "
        "Mars and Ketu energy are your primary spiritual fuels; Tuesday practices and release rituals activate your path. "
        "Mantra: Om Hanumate Namah — chant on Tuesdays for strength, devotion, and the courage to serve. "
        "Your dharma is to complete karmic cycles with grace and open the way for collective healing. "
        "Forgiveness fire rituals — writing what you release and burning it safely — are your most powerful practice. "
        "Donating old possessions, volunteering, and humanitarian service activate your highest spiritual frequency. "
        "Universal love meditation — sending compassion to all beings — is your natural and most effective sadhana. "
        "Your soul lesson: every ending you embrace with grace becomes a doorway to your highest destiny."
    ),
    11: (
        "Master 11 spiritual path: you are a channel for divine light — your practice is staying clear and open. "
        "Daily meditation of 20+ minutes is not optional — it is the maintenance of your spiritual instrument. "
        "Mantra: Om Namah Shivaya — chant for purification, transformation, and alignment with higher will. "
        "Your dharma is to inspire awakening in others through your own authentic spiritual journey. "
        "Protect your energy field with white light visualization, salt baths, and sacred space creation. "
        "Your soul lesson: you are not here to be perfect — you are here to be a genuine light in the world."
    ),
    22: (
        "Master 22 spiritual path: your sadhana is building sacred structures that serve humanity for generations. "
        "Karma yoga — selfless action in service of a larger vision — is your primary spiritual practice. "
        "Mantra: Om Gam Ganapataye Namah — chant for removing obstacles and blessing large-scale endeavors. "
        "Your dharma is to manifest heaven on earth through disciplined, ethical, visionary action. "
        "Regular retreats balance the intense outward focus of your mission with necessary inner renewal. "
        "Your soul lesson: the greatest temple you can build is a life lived in complete integrity."
    ),
    33: (
        "Master 33 spiritual path: you are a living embodiment of divine love — your life is your teaching. "
        "Heart chakra meditation, devotional singing, and compassionate service are your primary practices. "
        "Mantra: Om Mani Padme Hum — chant for universal compassion, healing, and the awakening of all beings. "
        "Your dharma is to teach through love — not doctrine, not authority, but the lived example of grace. "
        "Quarterly silent retreats restore the deep well of compassion from which you serve the world. "
        "Your soul lesson: you cannot save everyone — but you can love everyone, and that changes everything."
    ),
}

# ── strengths ──────────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["strengths"] = {
    1: (
        "Natural leadership that inspires others to follow without coercion or manipulation. "
        "Extraordinary courage to begin what others only dream about — you are the initiator. "
        "Resilience under pressure: setbacks fuel your determination rather than diminishing it. "
        "Original thinking that generates solutions others have not considered. "
        "Self-reliance that allows you to function effectively even without external support. "
        "Decisive action: you assess quickly and commit fully, which creates momentum. "
        "Magnetic confidence that opens doors and attracts opportunities and allies. "
        "Amplify these gifts by pairing them with humility, collaboration, and long-term thinking."
    ),
    2: (
        "Extraordinary emotional intelligence that reads people and situations with uncanny accuracy. "
        "Natural diplomacy that resolves conflicts and creates harmony where there was division. "
        "Deep intuition that provides guidance before logic has caught up with the situation. "
        "Patience and persistence in relationships that builds trust over time. "
        "Supportive presence that makes others feel genuinely seen, heard, and valued. "
        "Cooperative spirit that elevates team performance and creates loyal partnerships. "
"Sensitivity to beauty, music, and subtle energies that enrich your creative expression. "
        "Amplify these gifts by building self-confidence and learning to lead when the moment calls."
    ),
    3: (
        "Exceptional communication gifts — written, spoken, and performed — that move and inspire. "
        "Natural optimism that lifts the energy of every room and relationship you enter. "
        "Creative imagination that generates original ideas, stories, and artistic expressions. "
        "Social magnetism that builds networks, friendships, and opportunities effortlessly. "
        "Humor and wit that disarm tension and create connection across differences. "
        "Enthusiasm that is genuinely contagious and motivates others to believe in possibilities. "
        "Aesthetic sensitivity that brings beauty and joy into everything you create. "
        "Amplify these gifts by developing focus, follow-through, and financial discipline."
    ),
    4: (
        "Exceptional reliability and follow-through that makes you the most trusted person in any team. "
        "Systematic thinking that creates order, efficiency, and lasting results from chaos. "
        "Patience and persistence that allows you to complete what others abandon. "
        "Practical wisdom that translates vision into actionable, achievable steps. "
        "Loyalty and integrity that make your word the most valuable currency in your relationships. "
        "Attention to detail that catches errors before they become costly problems. "
        "Endurance under pressure that allows you to outlast challenges that defeat others. "
        "Amplify these gifts by cultivating flexibility, emotional expression, and creative risk-taking."
    ),
    5: (
        "Extraordinary adaptability that allows you to thrive in change that paralyzes others. "
        "Quick intelligence that grasps new concepts, languages, and systems rapidly. "
        "Versatility across multiple domains that makes you valuable in diverse contexts. "
        "Courage to take calculated risks that open doors to extraordinary opportunities. "
        "Communication skills that are bold, engaging, and persuasive across cultures. "
        "Resourcefulness in crisis — you find solutions when conventional approaches fail. "
        "Freedom-loving spirit that inspires others to break limiting patterns and explore. "
        "Amplify these gifts by developing depth, commitment, and grounding practices."
    ),
    6: (
        "Profound nurturing capacity that creates safety, healing, and belonging for those in your care. "
        "Aesthetic mastery that brings beauty, harmony, and elegance to every environment. "
        "Responsibility and reliability in service that builds deep trust and lasting reputation. "
        "Healing presence that makes people feel better simply by being near you. "
        "Protective instincts that defend the vulnerable and create safe communities. "
        "Domestic wisdom that transforms houses into homes and groups into families. "
        "Artistic sensitivity that expresses love through beauty in all its forms. "
        "Amplify these gifts by setting boundaries, charging your worth, and receiving love gracefully."
    ),
    7: (
        "Exceptional analytical mind that penetrates surface appearances to find underlying truth. "
        "Spiritual depth and wisdom that provides guidance others cannot access through logic alone. "
        "Research mastery that uncovers insights hidden from less patient investigators. "
        "Precision and perfectionism that produces work of exceptional quality and credibility. "
        "Intuitive knowing that complements your analytical gifts with direct inner guidance. "
        "Ability to concentrate deeply for extended periods — a rare and valuable cognitive gift. "
        "Philosophical perspective that finds meaning in experiences others find merely confusing. "
        "Amplify these gifts by sharing your wisdom, building trust, and engaging with community."
    ),
    8: (
        "Exceptional strategic vision that sees the long game when others are focused on today. "
        "Natural authority that commands respect and creates followership without demanding it. "
        "Financial acumen that identifies value, manages risk, and builds lasting wealth. "
        "Resilience under extreme pressure that allows you to perform when others collapse. "
        "Executive capacity to manage large teams, resources, and complex systems effectively. "
        "Karmic awareness that guides ethical decision-making in high-stakes situations. "
        "Legacy orientation that ensures your work creates value beyond your own lifetime. "
        "Amplify these gifts by cultivating vulnerability, generosity, and compassionate leadership."
    ),
    9: (
        "Universal compassion that embraces all of humanity without judgment or exclusion. "
        "Wisdom accumulated through diverse experiences that provides rare perspective and guidance. "
        "Artistic and creative gifts that express the full spectrum of human emotion and experience. "
        "Forgiveness capacity that heals relationships and releases karmic burdens. "
        "Humanitarian vision that sees solutions to collective problems others have given up on. "
        "Completion energy that brings projects, relationships, and cycles to meaningful resolution. "
        "Spiritual depth that provides comfort and meaning to those in crisis or transition. "
        "Amplify these gifts by maintaining boundaries, finishing what you start, and honoring your own needs."
    ),
    11: (
        "Prophetic intuition that receives guidance before events unfold — trust it completely. "
        "Inspirational presence that awakens possibility in others without effort or agenda. "
        "Spiritual sensitivity that perceives dimensions of reality invisible to most people. "
        "Healing energy that flows through your presence, words, and creative expression. "
        "Visionary capacity that sees solutions and possibilities decades ahead of their time. "
        "Amplify these gifts by grounding them in practical action and protecting your sensitive system."
    ),
    22: (
        "Visionary capacity combined with practical execution ability — the rarest combination in numerology. "
        "Ability to hold and manifest large-scale dreams that transform communities and institutions. "
        "Disciplined persistence that sustains effort across years and decades of complex projects. "
        "Inspirational leadership that attracts talented collaborators to your mission. "
        "Systems thinking that designs structures capable of serving thousands or millions. "
        "Amplify these gifts by delegating, resting, and aligning only with ethically worthy missions."
    ),
    33: (
        "Unconditional love capacity that heals wounds others cannot reach through conventional means. "
        "Teaching gifts that transmit wisdom through presence, story, and lived example. "
        "Compassionate authority that guides without controlling and inspires without demanding. "
        "Healing presence that transforms the energy of spaces, groups, and individuals. "
        "Spiritual wisdom that bridges the human and divine in practical, accessible ways. "
        "Amplify these gifts by healing yourself first and maintaining the boundaries that sustain your service."
    ),
}

# ── weaknesses ─────────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["weaknesses"] = {
    1: (
        "Ego and pride can blind you to valuable input from others — practice active listening daily. "
        "Impatience with slower processes and people creates unnecessary conflict and missed opportunities. "
        "Dominance in relationships and teams can alienate the very people whose support you need. "
        "Difficulty asking for help — you see it as weakness rather than intelligent resource use. "
        "Starting many projects with insufficient follow-through dilutes your impact and reputation. "
        "Loneliness from self-imposed isolation when pride prevents vulnerability and connection. "
        "Remedy: daily humility practice, mentorship relationships, and celebrating others' contributions. "
        "Awareness transforms these shadows into the wisdom that makes your leadership truly great."
    ),
    2: (
        "Over-sensitivity that takes criticism personally and absorbs others' emotions as your own. "
        "Indecision from weighing too many perspectives — paralysis by analysis in important moments. "
        "Co-dependency patterns that confuse love with losing yourself in another person's needs. "
        "Conflict avoidance that allows resentments to build until they erupt disproportionately. "
        "People-pleasing that compromises your authentic needs and values for others' approval. "
        "Difficulty setting boundaries — you say yes when your soul is screaming no. "
        "Remedy: boundary-setting practice, self-worth affirmations, and therapy for emotional patterns. "
        "Awareness transforms these shadows into the wisdom that makes your empathy truly healing."
    ),
    3: (
        "Scattered focus that starts brilliantly but rarely completes — your graveyard of unfinished projects. "
        "Superficiality in relationships when social charm substitutes for genuine depth and vulnerability. "
        "Mood swings tied to external validation — your joy should not depend on others' applause. "
        "Gossip and verbal carelessness that damages relationships and reputation. "
        "Financial irresponsibility from spending on experiences and social events without saving. "
        "Exaggeration and embellishment that erodes trust over time. "
        "Remedy: completion rituals, financial accountability, and depth practices in relationships. "
        "Awareness transforms these shadows into the wisdom that makes your creativity truly impactful."
    ),
    4: (
        "Rigidity and resistance to change that causes you to miss opportunities requiring flexibility. "
        "Stubbornness that turns healthy conviction into immovable positions that damage relationships. "
        "Workaholism that sacrifices health, relationships, and joy on the altar of productivity. "
        "Emotional suppression that stores feelings in the body until they manifest as physical symptoms. "
        "Perfectionism that delays completion and creates unnecessary stress for yourself and others. "
        "Difficulty with spontaneity — your need for control can make life feel smaller than it needs to be. "
        "Remedy: flexibility yoga, spontaneous activities, emotional journaling, and scheduled play. "
        "Awareness transforms these shadows into the wisdom that makes your discipline truly sustainable."
    ),
    5: (
        "Restlessness that mistakes boredom for a signal to escape rather than a call to go deeper. "
        "Impulsive decisions made in excitement that create consequences requiring long recovery. "
        "Inconsistency in commitments that erodes trust with partners, employers, and clients. "
        "Addiction tendencies — substances, screens, or stimulation used to manage inner restlessness. "
        "Scattered priorities that prevent the depth of mastery your intelligence is capable of. "
        "Recklessness in risk-taking that confuses courage with carelessness. "
        "Remedy: grounding practices, commitment to one area of mastery, and breathwork for restlessness. "
        "Awareness transforms these shadows into the wisdom that makes your freedom truly liberating."
    ),
    6: (
        "Martyrdom and over-giving that depletes your reserves and breeds hidden resentment. "
        "Control and perfectionism in relationships — your standards can feel suffocating to others. "
        "Worry and anxiety about loved ones that consumes your energy and peace of mind. "
        "Difficulty receiving help — you prefer to give, which prevents genuine reciprocity. "
        "Attracting dependent relationships because your nurturing nature draws those who need rescuing. "
        "Self-neglect in the name of service — your needs are as valid as everyone else's. "
        "Remedy: self-care contracts, boundary practice, and receiving love as a spiritual discipline. "
        "Awareness transforms these shadows into the wisdom that makes your love truly healing."
    ),
    7: (
        "Isolation and withdrawal that becomes chronic loneliness rather than productive solitude. "
        "Over-analysis that creates paralysis and prevents the action your insights require. "
        "Emotional distance that makes intimate relationships feel unsafe for your partners. "
        "Skepticism and cynicism that closes you off from experiences and people who could enrich you. "
        "Secretiveness that prevents the authentic connection your soul actually craves. "
        "Perfectionism in your work that delays sharing your gifts with the world. "
        "Remedy: scheduled social connection, vulnerability practice, and sharing your work before it is perfect. "
        "Awareness transforms these shadows into the wisdom that makes your depth truly illuminating."
    ),
    8: (
        "Control and dominance that damages relationships and creates resistance in those you lead. "
        "Workaholism that sacrifices health, family, and joy for achievement and accumulation. "
        "Materialism that confuses net worth with self-worth and status with fulfillment. "
        "Ruthlessness in pursuit of goals that creates karmic consequences requiring correction. "
        "Difficulty with vulnerability — your armor of strength prevents genuine intimacy. "
        "Revenge and score-keeping that keeps you locked in cycles of conflict and karma. "
        "Remedy: vulnerability practice, charitable giving, and regular family time as non-negotiable. "
        "Awareness transforms these shadows into the wisdom that makes your power truly noble."
    ),
    9: (
        "Difficulty completing and releasing — holding on to expired relationships, jobs, and identities. "
        "Emotional overwhelm from absorbing collective pain without adequate clearing practices. "
        "Moodiness and emotional volatility that confuses those who love you. "
        "Idealism that leads to disappointment when reality does not match your vision of how things should be. "
        "Martyrdom in service — giving until empty and then resenting those you served. "
        "Difficulty with personal boundaries — your universal love can be exploited by those with less integrity. "
        "Remedy: completion rituals, energy clearing, boundary practice, and self-compassion. "
        "Awareness transforms these shadows into the wisdom that makes your compassion truly transformative."
    ),
    11: (
        "Anxiety and nervous overwhelm from the intensity of your sensitivity and visionary awareness. "
        "Unrealistic idealism that leads to profound disappointment when humans fail your elevated standards. "
        "Difficulty grounding visions in practical reality — inspiration without execution. "
        "Nervous system burnout from absorbing too much environmental and collective energy. "
        "Remedy: daily grounding practices, practical accountability partners, and nervous system care. "
        "Awareness transforms these shadows into the wisdom that makes your vision truly illuminating."
    ),
    22: (
        "Overwhelming pressure from the scale of your vision that can lead to paralysis or burnout. "
        "Difficulty delegating — your standards are so high that trusting others feels risky. "
        "Self-doubt beneath the ambitious exterior that delays magnificent projects unnecessarily. "
        "Remedy: delegation practice, rest protocols, and trusted inner circle for accountability. "
        "Awareness transforms these shadows into the wisdom that makes your building truly lasting."
    ),
    33: (
        "Martyrdom and self-sacrifice that depletes your capacity to serve over the long term. "
        "Emotional overload from absorbing the suffering of those you serve without adequate clearing. "
        "Difficulty maintaining boundaries when your compassion is exploited by those in need. "
        "Remedy: energy clearing rituals, firm loving boundaries, and quarterly retreats for restoration. "
        "Awareness transforms these shadows into the wisdom that makes your love truly sustainable."
    ),
}

# ── chakra ─────────────────────────────────────────────────────────────────────
LIFE_PATH_FIELD_DETAIL["chakra"] = {
    1: (
        "Primary chakra: Solar Plexus (Manipura) — your power center governs confidence, will, and identity. "
        "Activation color: bright yellow — wear it, visualize it, and surround yourself with it. "
        "Activation practice: 10 minutes of yellow light visualization at the navel center each morning. "
        "Mantra for activation: RAM — chant 108 times to ignite personal power and clear ego distortions. "
        "Secondary chakra: Root (Muladhara) — grounds your leadership in physical reality and stability. "
        "Imbalance signs: arrogance, aggression, digestive fire issues, or conversely, low confidence. "
        "Balancing foods: yellow foods — bananas, corn, ginger, turmeric, and chamomile tea. "
        "Crystal allies: citrine for confidence, tiger's eye for grounded courage, pyrite for manifestation."
    ),
    2: (
        "Primary chakra: Sacral (Svadhisthana) — your emotional center governs feeling, creativity, and flow. "
        "Activation color: orange — wear it, visualize it flowing like water through your lower abdomen. "
        "Activation practice: hip-opening yoga poses and water meditation near rivers, lakes, or the ocean. "
        "Mantra for activation: VAM — chant 108 times to open emotional flow and release stored feelings. "
        "Secondary chakra: Heart (Anahata) — your deep capacity for love and empathic connection. "
        "Imbalance signs: emotional numbness, over-sensitivity, reproductive issues, or creative blocks. "
        "Balancing foods: orange foods — carrots, sweet potatoes, oranges, and coconut water. "
        "Crystal allies: moonstone for intuition, carnelian for emotional vitality, rose quartz for self-love."
    ),
    3: (
        "Primary chakra: Throat (Vishuddha) — your expression center governs communication, truth, and creativity. "
        "Activation color: sky blue — wear it, visualize it radiating from your throat outward. "
        "Activation practice: singing, chanting, journaling, and speaking your truth aloud daily. "
        "Mantra for activation: HAM — chant 108 times to open authentic expression and clear communication blocks. "
        "Secondary chakra: Sacral (Svadhisthana) — fuels your creative expression with emotional depth. "
        "Imbalance signs: throat issues, inability to speak truth, creative blocks, or verbal excess. "
        "Balancing foods: blue and purple foods — blueberries, figs, purple grapes, and herbal teas. "
        "Crystal allies: blue lace agate for gentle expression, lapis lazuli for truth, aquamarine for clarity."
    ),
    4: (
        "Primary chakra: Root (Muladhara) — your foundation center governs security, stability, and physical reality. "
        "Activation color: deep red — wear it, visualize it as a glowing red sphere at the base of your spine. "
        "Activation practice: barefoot walking on earth, gardening, and seated grounding meditation. "
        "Mantra for activation: LAM — chant 108 times to deepen your connection to earth and physical security. "
        "Secondary chakra: Solar Plexus (Manipura) — supports your disciplined will and practical power. "
        "Imbalance signs: anxiety, financial insecurity, back pain, or conversely, excessive rigidity. "
        "Balancing foods: red and root foods — beets, red apples, carrots, potatoes, and protein-rich meals. "
        "Crystal allies: red jasper for grounding, black tourmaline for protection, smoky quartz for stability."
    ),
    5: (
        "Primary chakras: Throat (Vishuddha) and Solar Plexus (Manipura) — expression and personal power in dynamic balance. "
        "Activation colors: sky blue and yellow — alternate between them based on whether you need expression or grounding. "
        "Activation practice: pranayama, breathwork, and speaking affirmations of freedom and purpose. "
        "Mantra for activation: HAM (throat) and RAM (solar plexus) — alternate on different days. "
        "Imbalance signs: scattered speech, impulsive actions, nervous system dysregulation, or creative blocks. "
        "Balancing foods: varied and colorful diet — your chakra system thrives on nutritional diversity. "
        "Crystal allies: blue kyanite for communication, citrine for grounded confidence, labradorite for transformation."
    ),
    6: (
        "Primary chakra: Heart (Anahata) — your love center governs compassion, healing, and harmonious relationships. "
        "Activation colors: green and pink — wear them, visualize them radiating from your heart center. "
        "Activation practice: heart-opening yoga, loving-kindness meditation, and acts of conscious service. "
        "Mantra for activation: YAM — chant 108 times to open your heart to both giving and receiving love. "
        "Secondary chakra: Throat (Vishuddha) — supports your ability to express love and set loving boundaries. "
        "Imbalance signs: over-giving, resentment, heart palpitations, or difficulty receiving love. "
        "Balancing foods: green foods — leafy greens, broccoli, green tea, and rose hip tea. "
        "Crystal allies: rose quartz for self-love, green aventurine for heart healing, emerald for abundance."
    ),
    7: (
        "Primary chakra: Third Eye (Ajna) — your wisdom center governs intuition, insight, and spiritual vision. "
        "Activation color: indigo — wear it, visualize it as a deep blue-purple light between your eyebrows. "
        "Activation practice: dawn meditation, trataka (candle gazing), and dream journaling. "
        "Mantra for activation: OM — chant 108 times at dawn to activate your inner vision and spiritual clarity. "
        "Secondary chakra: Crown (Sahasrara) — connects your analytical mind to divine intelligence. "
        "Imbalance signs: overthinking, nightmares, headaches, disconnection from intuition, or spiritual arrogance. "
        "Balancing foods: purple foods — blueberries, purple cabbage, eggplant, and fasting periods. "
        "Crystal allies: amethyst for spiritual clarity, labradorite for intuition, sodalite for truth."
    ),
    8: (
        "Primary chakras: Root (Muladhara) and Solar Plexus (Manipura) — material mastery grounded in physical power. "
        "Activation colors: deep red and gold — wear them in professional settings for maximum authority energy. "
        "Activation practice: power postures, strength training, and karma yoga through charitable service. "
        "Mantra for activation: LAM (root) and RAM (solar plexus) — chant on Saturdays for karmic alignment. "
        "Secondary chakra: Crown (Sahasrara) — ensures your power serves divine purpose, not ego alone. "
        "Imbalance signs: power abuse, financial obsession, physical tension, or conversely, powerlessness. "
        "Balancing foods: protein-rich, grounding foods — lentils, nuts, seeds, and dark leafy greens. "
        "Crystal allies: black obsidian for karmic clearing, garnet for vitality, pyrite for ethical wealth."
    ),
    9: (
        "Primary chakra: Crown (Sahasrara) — your cosmic connection center governs universal consciousness and completion. "
        "Activation color: violet and white — visualize a thousand-petaled lotus opening at the crown of your head. "
        "Activation practice: universal love meditation, forgiveness rituals, and humanitarian service. "
        "Mantra for activation: AUM (the complete sound) — chant 108 times for cosmic alignment and release. "
        "Secondary chakra: Heart (Anahata) — grounds your universal love in personal compassionate action. "
        "Imbalance signs: emotional overwhelm, spiritual bypassing, difficulty completing cycles, or martyrdom. "
        "Balancing foods: light, high-vibration foods — fruits, fasting, herbal teas, and plant-based meals. "
        "Crystal allies: clear quartz for clarity, amethyst for spiritual protection, selenite for divine connection."
    ),
    11: (
        "Primary chakras: Crown (Sahasrara) and Third Eye (Ajna) — master intuitive channel between human and divine. "
        "Activation colors: violet, white, and silver — wear them to amplify your spiritual sensitivity. "
        "Activation practice: daily meditation, energy clearing, and grounding after spiritual experiences. "
        "Mantra for activation: OM NAMAH SHIVAYA — for purification and alignment with highest consciousness. "
        "Imbalance signs: anxiety, nervous system overwhelm, psychic overload, or spiritual disconnection. "
        "Crystal allies: selenite for divine connection, black tourmaline for grounding, amethyst for clarity."
    ),
    22: (
        "Primary chakras: Root (Muladhara) and Crown (Sahasrara) — heaven and earth united in practical manifestation. "
        "Activation colors: deep red and violet — the full spectrum from earth to cosmos. "
        "Activation practice: grounding meditation followed by visionary meditation — earth then sky. "
        "Mantra for activation: OM GAM GANAPATAYE NAMAH — for removing obstacles in large-scale endeavors. "
        "Imbalance signs: disconnection from vision, physical burnout, or inability to manifest dreams. "
        "Crystal allies: black tourmaline for grounding, clear quartz for vision, lapis lazuli for wisdom."
    ),
    33: (
        "Primary chakra: Heart (Anahata) radiating through all chakras — unconditional love as the organizing principle. "
        "Activation colors: emerald green and rose pink — the colors of divine and human love united. "
        "Activation practice: loving-kindness meditation, heart-opening yoga, and devotional service. "
        "Mantra for activation: OM MANI PADME HUM — the jewel of compassion in the lotus of the heart. "
        "Imbalance signs: emotional depletion, martyrdom, heart-related symptoms, or compassion fatigue. "
        "Crystal allies: rose quartz for self-love, emerald for heart healing, rhodonite for compassionate boundaries."
    ),
}

# ─── SACRED REMEDIES — fully expanded per life path ───────────────────────────
# Each life path gets 8+ detailed remedies with instructions, timing, and purpose.

SACRED_REMEDIES_DETAILED = {
    1: [
        "Sunday Surya Namaskar (Sun Salutation): Perform 12 rounds at sunrise facing east. "
        "Chant 'Om Suryaya Namah' with each round. This activates your solar life force, "
        "clears ego distortions, and aligns your leadership energy with divine will. "
        "Continue for 40 consecutive Sundays for maximum transformation.",

        "Gold or Copper Wearing: Wear a gold or copper ring on the ring finger of your right hand. "
        "Copper conducts solar energy and amplifies your natural confidence and authority. "
        "Cleanse the metal monthly under running water and recharge in Sunday morning sunlight.",

        "Humility Journaling: Each evening, write three ways you received help from others today "
        "and three things you are grateful for that you did not create alone. "
        "This practice dissolves the ego patterns that block your highest leadership expression. "
        "Consistency over 90 days creates measurable shifts in your relationships and opportunities.",

        "Dawn Silence Practice: Spend the first 10 minutes after waking in complete silence — "
        "no phone, no news, no conversation. Sit facing east and breathe consciously. "
        "This sacred window programs your entire day with clarity and purposeful intention. "
        "Life Path 1 souls who practice this report significantly better decision-making.",

        "Red Flower Offering: On Sundays, offer red flowers (hibiscus or roses) to the sun "
        "or at a solar deity altar. Speak your intentions aloud as you offer. "
        "Red activates your root and solar plexus chakras simultaneously, grounding your ambitions. "
        "This practice is particularly powerful during Personal Year 1 cycles.",

        "Leadership Mentorship: Actively mentor one person below you in experience or age. "
        "Teaching what you know is the most powerful way to deepen and expand your own mastery. "
        "This karma yoga practice dissolves pride and builds the legacy that outlasts your career. "
        "Commit to one mentee for a minimum of six months.",

        "Solar Fasting: On Sundays, practice a light fast — fruits and water only until sunset. "
        "This purifies your solar plexus chakra and sharpens your mental clarity and willpower. "
        "Break the fast with a gratitude prayer at sunset. Even monthly practice yields results.",

        "Affirmation Practice: Each morning, stand before a mirror and speak aloud: "
        "'I lead with humility and serve with courage. My success uplifts all those around me.' "
        "Repeat 11 times with full conviction. This reprograms subconscious leadership patterns "
        "and aligns your identity with your highest Life Path 1 expression.",
    ],
    2: [
        "Monday Moon Ritual: On Monday evenings, sit near a window where moonlight enters "
        "or outdoors under the open sky. Offer white flowers and water to the moon. "
        "Chant 'Om Chandraya Namah' 108 times. This heals emotional wounds, deepens intuition, "
        "and restores the inner peace that is your natural birthright.",

        "Pearl or Moonstone Wearing: Wear a natural pearl or moonstone set in silver "
        "on the little finger of your right hand. This gemstone amplifies your intuitive gifts "
        "and provides emotional protection in challenging environments. "
        "Cleanse monthly in saltwater and recharge under the full moon.",

        "Water Meditation: Spend 20 minutes weekly near flowing water — a river, stream, or ocean. "
        "Sit quietly and allow the sound of water to dissolve emotional tension from your body. "
        "Visualize all worries and absorbed emotions flowing away with the current. "
        "This practice is essential for your sensitive constitution and emotional health.",

        "Forgiveness Letter Practice: Monthly, write a letter of forgiveness to someone who has "
        "hurt you — you do not need to send it. Write until you feel genuine release. "
        "Then write a letter of forgiveness to yourself for your own perceived failures. "
        "Burn both letters safely as a ritual of completion and emotional liberation.",

        "Boundary Affirmation: Each morning, place your hands on your heart and say: "
        "'My sensitivity is my strength. I give from fullness, not from fear. "
        "I honor my needs as sacred.' Repeat 9 times. This builds the self-worth "
        "that transforms your empathy from a burden into a healing superpower.",

        "White Flower Offering: Place white flowers — jasmine, white roses, or lilies — "
        "in your home on Mondays. Their fragrance and energy support emotional harmony "
        "and invite peaceful, cooperative energy into your living and working spaces. "
        "Replace weekly to maintain the vibrational freshness.",

        "Emotional Journaling: Each evening, write freely for 10 minutes about your feelings "
        "without editing or judgment. This prevents emotional suppression from accumulating "
        "in your body as physical symptoms. Review monthly to identify recurring patterns "
        "that need healing attention or professional support.",

        "Cooperative Service: Volunteer monthly in a team-based service activity — "
        "community kitchen, group cleanup, or collaborative creative project. "
        "This activates your highest Life Path 2 expression and generates powerful positive karma "
        "that returns as supportive relationships and opportunities.",
    ],
    3: [
        "Thursday Creativity Puja: On Thursdays, light a yellow candle and offer yellow flowers "
        "at your altar or workspace. Chant 'Om Gurave Namah' 108 times. "
        "This activates Jupiter's expansive energy, amplifying your creative gifts "
        "and opening doors to recognition, abundance, and joyful expression.",

        "Daily Creative Practice: Dedicate 30 minutes daily to pure creative expression "
        "with no audience and no judgment — writing, drawing, singing, or dancing. "
        "This is your spiritual practice disguised as play. Consistency over 40 days "
        "unlocks creative channels that transform your professional and personal life.",

        "Yellow and Violet Altar: Create a small altar with yellow and violet elements — "
        "candles, flowers, crystals, and meaningful objects. Spend 5 minutes here each morning "
        "setting a creative intention for the day. These colors activate your throat "
        "and crown chakras, supporting authentic expression and inspired communication.",

        "Gratitude Celebration: Each Sunday, write 10 things that brought you joy this week. "
        "Read them aloud with genuine feeling. This practice amplifies your natural optimism "
        "into a spiritual discipline of abundance that attracts more of what you celebrate. "
        "Share one joy with someone you love to multiply the effect.",

        "Voice Activation: Sing or chant for 10 minutes each morning — even in the shower. "
        "Your voice is your primary healing and manifestation tool. Singing activates "
        "your throat chakra, releases emotional tension, and programs your day with joy. "
        "The Gayatri Mantra sung at dawn is particularly powerful for Life Path 3.",

        "Focus Timer Practice: Use a 25-minute focus timer (Pomodoro technique) for creative work. "
        "Complete one creative project fully before beginning the next. "
        "This single practice transforms your scattered genius into a legacy of completed work "
        "that builds your reputation and income over time.",

        "Social Media Sabbath: One day per week, stay completely offline. "
        "Use this day for deep creative work, nature, and in-person connection. "
        "This practice restores the inner creative well that social media consumption depletes. "
        "Life Path 3 souls who practice this report significantly increased creative output.",

        "Laughter Yoga or Comedy: Weekly, engage in something that makes you laugh deeply — "
        "comedy shows, laughter yoga, or playful time with joyful friends. "
        "Laughter is your most powerful immune booster and spiritual medicine. "
        "It also dissolves the creative blocks that arise from taking yourself too seriously.",
    ],
    4: [
        "Saturday Shani Discipline: On Saturdays, perform a structured service activity — "
        "cleaning a public space, organizing a community resource, or helping an elder. "
        "Chant 'Om Shanaishcharaya Namah' 108 times. This aligns you with Saturn's "
        "disciplined energy and clears karmic blocks to your material and professional progress.",

        "Green Plant Workspace: Place living green plants in your workspace and home. "
        "Tend them with care — watering, pruning, and speaking to them. "
        "This practice grounds your energy, purifies your environment, and symbolically "
        "demonstrates your capacity to nurture what you build over time.",

        "Structured Morning Routine: Design and follow a morning routine of exactly 60 minutes "
        "that includes movement, nutrition, and intention-setting. "
        "Write it down and follow it for 40 consecutive days. "
        "This practice is your most powerful remedy — it aligns your disciplined nature "
        "with your highest potential and creates the foundation for everything else.",

        "Flexibility Yoga: Practice yoga specifically focused on hip openers, spinal twists, "
        "and heart openers three times weekly. These poses physically and metaphorically "
        "cultivate the flexibility that is your primary growth edge. "
        "Yin yoga is particularly beneficial for your constitution.",

        "Nature Grounding: Walk barefoot on earth, grass, or sand for 20 minutes weekly. "
        "This practice — called earthing — reduces cortisol, improves sleep, and "
        "reconnects your root chakra to the earth energy that is your primary spiritual fuel. "
        "Combine with conscious breathing for maximum benefit.",

        "Completion Ritual: At the end of each week, review your task list and complete "
        "or consciously close any unfinished items. Write 'COMPLETE' next to each finished task. "
        "This ritual satisfies your deep need for order and creates the psychological "
        "momentum that sustains your long-term productivity and wellbeing.",

        "Iron or Blue Sapphire: Wear an iron ring or blue sapphire (after astrological consultation) "
        "on the middle finger of your right hand on Saturdays. "
        "These materials align with Saturn's energy and support your disciplined path. "
        "Cleanse monthly and recharge under Saturday morning light.",

        "Spontaneity Practice: Once monthly, do something completely unplanned — "
        "a spontaneous trip, an unexpected meal, or a new activity chosen on impulse. "
        "This practice gently expands your comfort zone and prevents the rigidity "
        "that can make your life feel smaller than your soul intended.",
    ],
    5: [
        "Wednesday Mercury Mantra: On Wednesdays, chant 'Om Budhaya Namah' 108 times. "
        "Mercury governs communication, adaptability, and intelligent change — your core gifts. "
        "This practice sharpens your mind, improves communication, and aligns your "
        "freedom-seeking nature with purposeful, ethical direction.",

        "Breathwork Practice: Practice pranayama — specifically alternate nostril breathing "
        "(Nadi Shodhana) — for 10 minutes each morning. "
        "This is your most powerful grounding tool, calming your restless nervous system "
        "and creating the inner stillness from which your best decisions emerge.",

        "Intentional Travel: Plan at least one meaningful journey per year to a place "
        "that challenges and expands you. Before departing, set a clear intention "
        "for what you wish to learn or release. Travel as pilgrimage, not just escape. "
        "Document insights in a travel journal for integration.",

        "Digital Limits: Set a hard stop on all screens by 9 PM daily. "
        "Use the final hour before sleep for reading, journaling, or gentle movement. "
        "Your nervous system requires this digital silence to restore properly. "
        "Life Path 5 souls who practice this report dramatically improved sleep and clarity.",

        "Grounding Foods Protocol: Eat warm, cooked, root-based meals at least once daily — "
        "soups, stews, roasted vegetables, and whole grains. "
        "These foods anchor your airy, restless energy in physical reality "
        "and prevent the nervous system dysregulation that affects your decision-making.",

        "One Mastery Commitment: Choose one skill, practice, or field and commit to "
        "developing genuine mastery over 12 months without abandoning it. "
        "This single practice transforms your versatility from scattered potential "
        "into a powerful, marketable expertise that multiplies your freedom.",

        "Ethical Boundary Vow: Write and sign a personal vow of ethical conduct "
        "in your professional and financial dealings. Review it monthly. "
        "This practice protects your karma in the fast-moving, high-opportunity "
        "environments where your Life Path 5 energy naturally operates.",

        "Pilgrimage Planning: Once per year, visit a sacred site, natural wonder, "
        "or place of historical significance with conscious intention. "
        "Approach it as a spiritual journey, not a tourist experience. "
        "These pilgrimages satisfy your soul's need for meaningful adventure "
        "and generate the insights that guide your next chapter.",
    ],
    6: [
        "Friday Venus Ritual: On Fridays, light a pink or white candle, offer roses, "
        "and chant 'Om Shukraya Namah' 108 times. "
        "Venus governs love, beauty, harmony, and relationships — your sacred domain. "
        "This practice amplifies your natural gifts and attracts loving, harmonious "
        "relationships and beautiful opportunities into your life.",

        "Rose Quartz Practice: Place rose quartz crystals in your bedroom, living room, "
        "and workspace. Hold one in your left hand during meditation and speak: "
        "'I give and receive love freely and fully.' "
        "This crystal activates your heart chakra and dissolves the barriers "
        "to receiving the love you so generously give to others.",

        "Self-Care Contract: Write a weekly self-care contract that includes at least "
        "three activities purely for your own restoration — a bath, a walk, creative time, "
        "or anything that fills your cup. Sign it and honor it as you would any commitment. "
        "This practice is your most important remedy for preventing martyrdom burnout.",

        "Boundary Practice: Each week, identify one situation where you said yes "
        "when you meant no, and practice saying no with love in a similar situation. "
        "Write the boundary you wish to set and rehearse it aloud. "
        "Healthy boundaries are not walls — they are the gates that protect your love.",

        "Home Blessing Ritual: Monthly, clean your home with intention — "
        "burn sage or palo santo, place fresh flowers, and speak blessings in each room. "
        "Your home is your primary energy field; keeping it harmonious and beautiful "
        "directly supports your health, relationships, and creative output.",

        "Family Gratitude Meal: Once weekly, share a meal with family or chosen family "
        "where each person shares one thing they appreciate about another. "
        "This ritual activates your highest Life Path 6 expression and creates "
        "the harmony and connection that is your soul's deepest nourishment.",

        "Seva Practice: Volunteer monthly in a service role that involves direct care — "
        "feeding the hungry, caring for animals, or supporting children or elders. "
        "This karma yoga practice aligns your service energy with divine purpose "
        "and generates powerful positive karma that returns as love and abundance.",

        "Beauty Investment: Invest regularly in beauty — flowers for your home, "
        "quality clothing that makes you feel good, art for your walls, or music. "
        "Beauty is not vanity for Life Path 6 — it is spiritual nourishment "
        "that keeps your heart chakra open and your creative energy flowing.",
    ],
    7: [
        "Dawn Meditation: Rise before sunrise and meditate in complete silence for 20 minutes. "
        "Face east and focus on the space between your eyebrows (third eye center). "
        "This is your most powerful daily practice — it activates your intuitive gifts, "
        "clears mental noise, and connects you to the inner guidance that is your birthright.",

        "Scripture Study: Dedicate 30 minutes daily to reading sacred texts, philosophy, "
        "or wisdom literature from any tradition that resonates with you. "
        "Take notes and reflect on how the teachings apply to your current life. "
        "This practice feeds your soul's hunger for depth and meaning.",

        "Digital Detox Weekend: Once monthly, spend an entire weekend completely offline — "
        "no phone, no computer, no television. Use this time for nature, reading, "
        "meditation, and creative reflection. "
        "This practice is essential for restoring your sensitive nervous system "
        "and reconnecting with your inner wisdom.",

        "Amethyst and Indigo Practice: Place amethyst crystals near your meditation space "
        "and wear indigo or violet clothing during spiritual practices. "
        "These colors and crystals activate your third eye chakra and amplify "
        "your natural gifts of insight, analysis, and spiritual perception.",

        "Dream Journaling: Keep a journal beside your bed and record dreams immediately "
        "upon waking. Review monthly for recurring symbols and themes. "
        "Your dreams are a primary channel of guidance and self-knowledge. "
        "Life Path 7 souls receive significant spiritual information through the dream state.",

        "Nature Solitude: Spend at least two hours weekly alone in nature — "
        "forests, mountains, or near water. No music, no phone, no agenda. "
        "Simply observe, breathe, and allow nature to restore your inner equilibrium. "
        "This practice is as essential as food and sleep for your constitution.",

        "Intellectual Mastery Project: Commit to mastering one area of deep knowledge "
        "over the next 12 months — a language, a spiritual tradition, a scientific field. "
        "This practice satisfies your soul's hunger for depth and builds the expertise "
        "that becomes your most valuable professional and spiritual asset.",

        "Violet Light Visualization: Each evening before sleep, visualize violet light "
        "filling your entire body from crown to feet. Breathe it in deeply. "
        "This practice clears the mental and psychic residue of the day, "
        "protects your sensitive energy field, and prepares you for restorative sleep.",
    ],
    8: [
        "Saturday Shani Charity: Every Saturday, donate to a cause that serves the marginalized — "
        "food, clothing, education, or healthcare. Give 8 items, feed 8 people, "
        "or donate an amount with the digit 8. Chant 'Om Shanaishcharaya Namah' 108 times. "
        "This is your most powerful karmic remedy, clearing Saturn's tests and activating abundance.",

        "Ethical Business Audit: Monthly, review your professional decisions and dealings "
        "for complete ethical integrity. Ask: 'Would I be comfortable if this were public?' "
        "Write a personal code of business ethics and review it quarterly. "
        "Your karma is directly tied to the integrity of your material dealings.",

        "Delegation Practice: Identify three tasks this week that you can delegate "
        "to a capable person. Practice trusting others with meaningful responsibility. "
        "This practice is both a business strategy and a spiritual remedy — "
        "it dissolves the control patterns that limit your scale and damage relationships.",

        "Power Posture and Presence: Each morning, stand in a power posture for 2 minutes — "
        "feet wide, hands on hips, chin level. This activates your natural authority energy "
        "and programs your nervous system for confident, ethical leadership. "
        "Follow with 5 minutes of gratitude for your capacity to create and serve.",

        "Massage and Recovery: Schedule a professional massage or bodywork session "
        "at least twice monthly. Your body carries the weight of your ambitions — "
        "regular physical restoration prevents the burnout that derails high performers. "
        "This is not indulgence; it is performance maintenance.",

        "Family Time Block: Schedule non-negotiable family or close relationship time "
        "of at least 4 hours weekly — protected from work interruptions. "
        "Your relationships are your most important long-term investment. "
        "The people who love you are your greatest source of sustainable power.",

        "Vulnerability Practice: Once weekly, share a genuine fear, uncertainty, "
        "or mistake with a trusted person. This practice dissolves the armor "
        "that prevents deep intimacy and builds the authentic trust "
        "that is the foundation of your most powerful alliances.",

        "Legacy Journaling: Monthly, write about the legacy you wish to leave — "
        "what you want to be remembered for beyond wealth and achievement. "
        "This practice aligns your ambitions with your soul's deepest purpose "
        "and ensures your power serves something greater than your ego.",
    ],
    9: [
        "Tuesday Hanuman Devotion: On Tuesdays, visit a Hanuman temple or create "
        "a home altar with Hanuman's image. Offer red flowers and chant "
        "'Om Hanumate Namah' 108 times. This activates your completion energy, "
        "builds spiritual strength, and supports the courageous service that is your dharma.",

        "Forgiveness Fire Ritual: Monthly, write on paper everything you wish to release — "
        "resentments, regrets, expired relationships, and old identities. "
        "Read each item aloud, say 'I release this with love and gratitude,' "
        "then burn the paper safely. This ritual is your most powerful karmic clearing practice.",

        "Donation of Old Possessions: Quarterly, donate a significant portion of possessions "
        "you no longer use — clothing, books, household items. "
        "As you give each item, say: 'I release this to serve someone who needs it.' "
        "This practice activates your completion energy and creates space for new blessings.",

        "Universal Love Meditation: Daily, spend 10 minutes sending loving-kindness "
        "to all beings — starting with yourself, then loved ones, then strangers, "
        "then those who have hurt you, then all of humanity. "
        "This is your most natural and powerful spiritual practice.",

        "Humanitarian Service: Commit to a regular volunteer role — monthly minimum — "
        "in a cause that serves humanity, animals, or the environment. "
        "This karma yoga practice is not optional for Life Path 9 — "
        "it is the activation of your soul's primary purpose and the source of your deepest joy.",

        "Completion Journaling: At the end of each month, write about what you are completing "
        "and releasing, and what new chapter you are consciously opening. "
        "This practice aligns your personal cycles with your Life Path 9 completion energy "
        "and prevents the accumulation of unfinished emotional and practical business.",

        "Artistic Expression: Dedicate time weekly to artistic creation — "
        "painting, writing, music, or any form that allows you to express "
        "the full depth of your emotional and spiritual experience. "
        "Your art is your healing and your gift to the world simultaneously.",

        "Grief Processing: When loss occurs — of any kind — allow yourself to grieve fully "
        "rather than rushing to acceptance. Journal, cry, seek support, and honor the ending. "
        "Unprocessed grief accumulates in your body and blocks your natural completion energy. "
        "Grief honored becomes wisdom; grief suppressed becomes illness.",
    ],
    11: [
        "Daily Meditation (20+ minutes): This is non-negotiable for Master 11 souls. "
        "Sit in silence, focus on the breath, and allow insights to arise without grasping. "
        "Your nervous system requires this daily recalibration to function at its highest level. "
        "Morning practice before any digital input is most powerful.",

        "Energy Field Protection: Each morning, visualize white light surrounding your entire body "
        "like a luminous egg. Set the intention: 'Only love enters; only love leaves.' "
        "This practice protects your sensitive energy field from absorbing "
        "the emotional and psychic residue of your environment.",

        "Nature Grounding: Walk barefoot on earth or grass for 20 minutes daily when possible. "
        "Your high-frequency energy requires regular grounding to prevent anxiety "
        "and nervous system overwhelm. Nature is your most accessible and powerful medicine.",

        "Intuition Journal: Record every intuitive flash, dream, and synchronicity you notice. "
        "Review monthly to track accuracy and build trust in your inner guidance. "
        "Your intuition is prophetic — documenting it builds the confidence to act on it.",

        "Salt Bath Weekly: Dissolve 2 cups of sea salt in a warm bath and soak for 20 minutes. "
        "Visualize all absorbed energies dissolving into the water. "
        "This practice clears your energy field of accumulated psychic and emotional residue "
        "that your sensitivity naturally collects throughout the week.",

        "Inspirational Teaching: Share your insights, visions, and wisdom regularly — "
        "through writing, speaking, or teaching in any form. "
        "Your light is meant to be shared, not hoarded. "
        "The act of sharing activates more of your Master 11 gifts.",
    ],
    22: [
        "Vision Board with Action Steps: Create a detailed vision board annually "
        "that includes not just images of your goals but specific action steps beneath each. "
        "Review weekly and update quarterly. This practice bridges your visionary gifts "
        "with the practical execution that defines Master 22 mastery.",

        "Delegation Ritual: Weekly, identify three responsibilities you can transfer "
        "to capable team members. Practice trusting others with meaningful work. "
        "Your mission is too large for one person — building a capable team "
        "is your most important spiritual and practical practice.",

        "Quarterly Retreat: Every three months, take 2–3 days completely away from work "
        "for rest, reflection, and renewal. Review your mission, celebrate progress, "
        "and realign with your highest purpose. "
        "This practice sustains the extraordinary output your path requires.",

        "Ethical Mission Review: Monthly, review your projects and partnerships "
        "for complete alignment with your stated values and mission. "
        "Misaligned work drains your Master 22 energy disproportionately. "
        "Realign quickly when drift occurs.",

        "Physical Grounding: Daily physical exercise — particularly outdoor activities "
        "like hiking, swimming, or cycling — grounds your intense mental energy "
        "in physical reality and prevents the burnout that threatens large-scale builders.",

        "Legacy Documentation: Annually, document the impact of your work — "
        "lives touched, systems built, communities served. "
        "This practice connects your daily effort to your long-term legacy "
        "and sustains motivation through the inevitable challenges of large-scale work.",
    ],
    33: [
        "Heart Chakra Meditation: Daily, place both hands on your heart center "
        "and breathe deeply for 10 minutes. Visualize emerald green light expanding "
        "from your heart to fill your entire body and radiate outward. "
        "Chant 'Om Mani Padme Hum' 108 times. This is your primary spiritual maintenance.",

        "Quarterly Silent Retreat: Every three months, spend 2–3 days in complete silence "
        "at a retreat center or in nature. No teaching, no serving, no giving — "
        "only receiving, resting, and restoring. "
        "This practice is essential for preventing the burnout that derails Master 33 souls.",

        "Loving-Kindness Meditation: Daily, spend 15 minutes sending loving-kindness "
        "to yourself first, then to loved ones, then to all beings. "
        "Beginning with yourself is not selfish — it is the foundation "
        "from which your healing capacity flows.",

        "Energy Clearing After Service: After any healing, teaching, or counseling session, "
        "wash your hands with cold water, shake your hands vigorously, "
        "and visualize any absorbed energy returning to the earth for transformation. "
        "This practice prevents the emotional accumulation that depletes your system.",

        "Boundary Affirmation: Daily, speak aloud: 'I serve from love, not from obligation. "
        "My boundaries protect my capacity to give. Saying no to misalignment "
        "is saying yes to my highest service.' Repeat 9 times with conviction.",

        "Devotional Practice: Daily, engage in a devotional practice that fills your heart — "
        "prayer, devotional music, sacred reading, or time in nature. "
        "Your capacity to teach and heal is directly proportional "
        "to the depth of your own devotional life.",
    ],
}

# ─── Lo Shu digit meanings ────────────────────────────────────────────────────

LOSHU_DIGIT_DETAIL = {
    1: (
        "Digit 1 governs communication, confidence, and self-expression. "
        "Presence indicates natural leadership speech and the ability to articulate vision clearly. "
        "Absence asks you to consciously develop your voice, initiative, and self-confidence. "
        "Remedy for absence: speak one bold truth daily; practice public speaking or journaling."
    ),
    2: (
        "Digit 2 governs intuition, cooperation, and emotional intelligence. "
        "Presence deepens sensitivity, empathy, and the ability to read people and situations. "
        "Absence invites the development of patience, partnership skills, and emotional awareness. "
        "Remedy for absence: practice active listening; spend time near water for emotional attunement."
    ),
    3: (
        "Digit 3 governs creativity, joy, and social magnetism. "
        "Presence amplifies artistic talent, optimism, and the ability to uplift others. "
        "Absence requests conscious creative practice and the cultivation of joyful expression. "
        "Remedy for absence: create something daily; sing, draw, or write without judgment."
    ),
    4: (
        "Digit 4 governs discipline, order, and practical results. "
        "Presence builds strong foundations, reliable systems, and lasting material achievements. "
        "Absence needs the development of structure, routine, and follow-through. "
        "Remedy for absence: create one daily routine and honor it for 40 consecutive days."
    ),
    5: (
        "Digit 5 governs freedom, change, and adventure. "
        "Presence fuels versatility, adaptability, and the courage to embrace necessary change. "
        "Absence requires the cultivation of healthy risk-taking, flexibility, and new experiences. "
        "Remedy for absence: try one new experience monthly; take a short trip to an unfamiliar place."
    ),
    6: (
        "Digit 6 governs home, family, and responsibility. "
        "Presence blesses domestic harmony, nurturing relationships, and aesthetic sensitivity. "
        "Absence calls for the strengthening of nurturing habits and family connection. "
        "Remedy for absence: invest in your home environment; practice one act of care for a loved one daily."
    ),
    7: (
        "Digit 7 governs wisdom, spirituality, and analytical depth. "
        "Presence deepens inner life, research capacity, and spiritual perception. "
        "Absence calls for dedicated study, meditation, and the cultivation of inner wisdom. "
        "Remedy for absence: read sacred or philosophical texts daily; meditate for 10 minutes at dawn."
    ),
    8: (
        "Digit 8 governs power, wealth, and karmic accountability. "
        "Presence attracts material lessons, leadership opportunities, and karmic tests of integrity. "
        "Absence teaches ethical earning, financial discipline, and the right use of authority. "
        "Remedy for absence: practice financial tracking; donate regularly to activate abundance karma."
    ),
    9: (
        "Digit 9 governs completion, compassion, and humanitarian service. "
        "Presence magnifies forgiveness capacity, wisdom, and the ability to serve the greater good. "
        "Absence practices the art of release, completion, and compassionate letting go. "
        "Remedy for absence: complete one unfinished project monthly; practice forgiveness meditation."
    ),
}


def expand_loshu_digit(number: int, count: int) -> str:
    base = LOSHU_DIGIT_DETAIL.get(number, "")
    if count == 0:
        return (
            f"Missing {number}: {base} "
            f"This absence is a growth invitation. "
            f"Remedy: visualize the number {number} in golden light daily and wear its corresponding color."
        )
    if count > 1:
        return (
            f"Repeated {number} (x{count}): {base} "
            f"Amplified energy — your gifts in this area are strong, but watch the shadow tendencies."
        )
    return f"Present {number}: {base}"


# ─── Lucky elements ───────────────────────────────────────────────────────────

def expand_lucky_numbers(numbers: list, life_path: int) -> str:
    return (
        f"Your lucky numbers {', '.join(str(n) for n in numbers)} resonate with Life Path {life_path}. "
        "Use them for important dates, scheduling, and mantra counts. "
        "They support favorable vibration when chosen with conscious intention."
    )


def expand_lucky_colors(colors: list, life_path: int) -> str:
    return (
        f"Lucky colors {', '.join(colors)} align with your Life Path {life_path} energy. "
        "Wear them on important days such as interviews, ceremonies, and spiritual practices. "
        "Use them in your home and workspace for positive energy support."
    )


def expand_lucky_days(days: list, life_path: int) -> str:
    return (
        f"Lucky days — {', '.join(days)} — carry planetary support aligned with your Life Path {life_path}. "
        "Schedule important events, new beginnings, and remedies on these days when possible."
    )

# ─── Year / month domain field expansion ──────────────────────────────────────

YEAR_DOMAIN_INTRO = {
    "career": "This year's professional landscape unfolds through the following detailed lens:",
    "financial": "Your financial cosmos this year requires mindful navigation as described below:",
    "relationships": "Heart and partnership themes this year carry these detailed vibrations:",
    "health": "Physical and energetic wellbeing this year benefits from this guidance:",
    "spiritual": "Soul evolution this year deepens through these sacred practices:",
    "opportunities": "Doors opening this year align with these opportunity patterns:",
    "challenges": "Growth edges and tests this year appear through these patterns:",
    "remedies": "Sacred corrective practices for this year include the following in detail:",
}

_FIELD_THEMES = {
    "financial": "wealth habits, investments, income rhythm, and material karma",
    "relationships": "love language, partnership patterns, emotional needs, and social bonds",
    "marriage": "marital timing, spouse compatibility numbers, vows, and long-term union",
    "health": "body vulnerabilities, vitality rhythms, preventive care, and healing",
    "spiritual": "sadhana, mantras, meditation, and dharma alignment",
    "strengths": "natural gifts to amplify consciously",
    "weaknesses": "shadow patterns requiring awareness and remedies",
    "chakra": "energy center activation, colors, and balancing practices",
}


def expand_year_domain_field(domain: str, personal_year: int, year: int, overview: str) -> str:
    n = _lp(personal_year)
    theme = _NUMBER_NAMES.get(n, "Seeker")
    # Keep the output clean and translatable — no complex boilerplate that degrades in translation
    return (
        f"In {year}, Personal Year {n} ({theme} energy) shapes your {domain.replace('_', ' ')} in profound ways. "
        f"{overview}"
    )


def expand_month_domain_field(
    field: str, personal_month: int, month_name: str, year: int, base: str
) -> str:
    n = _lp(personal_month)
    labels = {
        "career": "professional life", "financial": "money matters",
        "relationships": "love and family", "health": "body and vitality",
        "spiritual": "inner path",
    }
    label = labels.get(field, field)
    return (
        f"During {month_name} {year}, Personal Month {n} colors your {label} with specific energy. "
        f"{base}"
    )


def expand_remedy(remedy: str, life_path: int) -> str:
    return (
        f"{remedy} "
        f"Practice this remedy consistently for a minimum of 40 days to experience its full effect, "
        f"ideally beginning on one of your lucky days for maximum energetic absorption."
    )


# ─── Core numbers: Destiny, Soul, Personality, Birthday, Maturity ─────────────

NUMBER_ROLE_DETAIL = {
    "destiny": (
        "The Destiny (Expression) Number reveals your name's vibrational contract — "
        "what you came to accomplish through your talents, public identity, and life's work. "
        "It describes the role you are meant to play on the world stage. "
    ),
    "soul": (
        "The Soul Urge Number exposes your private desires — what your heart craves "
        "when no one is watching and no external expectations apply. "
        "It is the voice of your deepest authentic self. "
    ),
    "personality": (
        "The Personality Number shows your outer mask — how strangers, colleagues, "
        "and new acquaintances perceive you before they know you deeply. "
        "It is the energy you project into the world. "
    ),
    "birthday": (
        "The Birthday Number is a special gift from your birth day — "
        "specific talents and abilities that are active and accessible throughout your entire life. "
        "It adds a unique flavor to your overall numerological profile. "
    ),
    "maturity": (
        "The Maturity Number forecasts your evolved self after ages 35–40 — "
        "the wisdom and qualities that emerge as you integrate all your life experiences. "
        "It describes who you are becoming as you fulfill your deepest potential. "
    ),
}


def expand_number_role(role: str, number: int, base_snippet: str) -> str:
    n = _lp(number)
    intro = NUMBER_ROLE_DETAIL.get(role, "")
    # Use the appropriate detailed field for depth
    if role == "personality":
        deep = expand_life_path_field("personality", n, base_snippet)
    elif role in ("destiny", "maturity"):
        deep = expand_life_path_field("career", n, base_snippet)
    elif role == "soul":
        deep = expand_life_path_field("spiritual", n, base_snippet)
    elif role == "birthday":
        deep = expand_life_path_field("strengths", n, base_snippet)
    else:
        deep = expand_life_path_field("career", n, base_snippet)
    return (
        f"{intro}"
        f"With {role.replace('_', ' ').title()} Number {n}: {base_snippet} "
        f"{deep}"
    )


# ─── Main expansion functions ─────────────────────────────────────────────────

def expand_life_path_field(field: str, number: int, base_text: str) -> str:
    """Return detailed per-number paragraph for a life path field."""
    n = _lp(number)
    if field in LIFE_PATH_FIELD_DETAIL and n in LIFE_PATH_FIELD_DETAIL[field]:
        return LIFE_PATH_FIELD_DETAIL[field][n]
    # Fallback: return base text only — no untranslatable boilerplate
    return base_text


def expand_life_path_data(number: int, data: dict) -> dict:
    """Return life path dict with every field as a detailed paragraph."""
    expanded = dict(data)
    for field in (
        "personality", "career", "financial", "relationships", "marriage",
        "health", "spiritual", "strengths", "weaknesses", "chakra",
    ):
        if field in data:
            expanded[field] = expand_life_path_field(field, number, data[field])
    return expanded


def get_sacred_remedies_detailed(life_path: int) -> list:
    """Return the full list of detailed sacred remedies for a life path."""
    n = _lp(life_path)
    return SACRED_REMEDIES_DETAILED.get(n, SACRED_REMEDIES_DETAILED.get(9, []))
