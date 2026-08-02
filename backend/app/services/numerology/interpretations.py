"""
Deterministic interpretation engine — rule-based dictionaries, no AI.
All content expanded to multi-paragraph depth matching Hindi/Marathi generators.
"""

# Life path core interpretations (1-9, 11, 22, 33)
LIFE_PATH_DATA = {
    1: {
        "title": "The Leader",
        "personality": (
            "Life Path 1 carries the primal energy of the Sun — initiation, courage, and the drive to forge "
            "your own path where none existed before. You are among the rare souls born to lead rather than follow. "
            "From an early age you likely felt different, restless in crowds, and compelled to chart your own direction. "
            "This is not ego; it is your cosmic design. You possess a magnetic self-confidence that others are naturally drawn to, "
            "and in moments of crisis your decisiveness and clarity shine brightest. "
            "Your challenge is learning that true leadership is rooted in humility and service — the most powerful leaders "
            "elevate others rather than assert dominance. Ego, when untempered, becomes your greatest obstacle. "
            "Practiced self-awareness and daily gratitude transform your raw ambition into inspired vision that uplifts all around you."
        ),
        "career": (
            "Career energy for Life Path 1 is strongest in roles where initiative, independent decision-making, and vision are rewarded. "
            "You are a natural entrepreneur, executive, founder, and pioneer. Structured environments with heavy micromanagement stifle you. "
            "Best fields: entrepreneurship, startups, corporate leadership, politics, military, independent consulting, motivational speaking, "
            "innovation-driven technology, and personal brand building. "
            "Build your personal brand early — your name and reputation become your greatest long-term asset. "
            "Partnerships are productive only when the other person respects your authority and contributes without undermining your vision. "
            "After 30, solo ventures typically outperform corporate careers for Life Path 1. "
            "Your most important lesson: collaboration multiplies your impact far beyond what solo effort alone can achieve."
        ),
        "financial": (
            "You have a natural ability to spot opportunities others miss and the courage to act on them decisively. "
            "Financial growth comes through leadership roles, business ownership, commissions, equity, and royalties. "
            "Your primary risk is overconfidence — impulsive decisions made in the heat of ambition without sufficient research. "
            "Implement a 48-hour rule before any large financial commitment. "
            "Invest in tools, skills, and platforms that compound your personal authority. "
            "Avoid luxury spending driven by ego validation; invest instead in assets that generate passive income. "
            "When money is used as a force for good rather than for status, abundance follows naturally."
        ),
        "relationships": (
            "In love and friendship you are intensely loyal and protective once someone earns your trust. "
            "You need a partner who respects your independence, celebrates your ambitions, and holds their own identity. "
            "Dependent or passive partners frustrate you; equally strong, self-sufficient individuals inspire you. "
            "Your challenge is emotional openness — showing vulnerability without interpreting it as weakness. "
            "Love expressed through action, provision, and protection is genuine, but partners also need verbal affirmation. "
            "Best compatibility: Life Path 2 (balances your fire with depth), 6 (grounds you in warmth), 9 (brings wisdom and perspective). "
            "When you learn to listen as well as lead, your relationships become deeply fulfilling and lasting."
        ),
        "marriage": (
            "Marriage for Life Path 1 works best when built on mutual respect, shared goals, and room for individual growth. "
            "You bring protection, ambition, and unwavering loyalty to the partnership. "
            "Potential challenges: stubbornness, over-prioritising career, emotional unavailability, and controlling tendencies. "
            "Daily rituals of appreciation — verbal acknowledgment, shared meals, undivided attention — keep the bond strong. "
            "Best partner numbers: 2 (emotional balance), 6 (family warmth), 9 (shared humanitarian vision). "
            "Ideal timing: after career foundation is established, typically late twenties to early thirties."
        ),
        "health": (
            "Life Path 1 individuals are generally high-energy and driven, but the same intensity that fuels achievement creates stress risk. "
            "Vulnerable areas: head, eyes, adrenal glands, blood pressure, and cardiovascular system. "
            "Migraine, hypertension, burnout, and sleep disruption are the most common concerns. "
            "Protective habits: daily cardiovascular exercise, morning sun exposure, consistent sleep schedule, weekly digital detox, "
            "and 10 minutes of silent meditation before starting work. "
            "Rest is not weakness — it is strategic recovery that sustains long-term peak performance."
        ),
        "spiritual": (
            "Your spiritual path is one of self-mastery and conscious leadership. The cosmos placed you here to demonstrate that "
            "power and compassion are not opposites but partners. "
            "Solar meditation, Surya Namaskar at dawn, and the mantra 'Om Suryaya Namah' on Sundays activate your solar life force. "
            "Evening humility journaling — three ways others helped you today — dissolves ego accumulation. "
            "As you mature spiritually, leadership transforms from a personal achievement into a sacred service. "
            "Your soul's deepest message: find your own light, then use it to illuminate the world."
        ),
        "strengths": (
            "Innate leadership that inspires without force. Extraordinary courage to stand alone when conviction demands it. "
            "Decisive thinking that cuts through confusion quickly. Original vision that sees possibilities others cannot. "
            "Resilience — you rise after every setback stronger than before. Magnetic charisma that draws collaboration and opportunity. "
            "Initiative and pioneering spirit that opens entirely new doors. "
            "These strengths multiply exponentially when paired with humility, active listening, and genuine collaboration."
        ),
        "weaknesses": (
            "Ego and pride that can alienate allies and create unnecessary opposition. Impatience with slower-moving people and processes. "
            "Stubbornness — difficulty revising a decision once made, even when new evidence suggests it. "
            "Emotional withholding — partners and friends may feel kept at a distance. "
            "Workaholic tendencies that erode health, family time, and inner peace. "
            "Competitive instinct that can turn colleagues into adversaries. "
            "Remedy: daily humility practice, active listening exercises, and scheduled boundaries between work and personal life."
        ),
        "chakra": (
            "Solar Plexus Chakra (Manipura) — located above the navel. "
            "Balanced: strong self-confidence, purposeful leadership, courage, and decisive action. "
            "Imbalanced: ego inflation, rage, need for control, or collapse into self-doubt. "
            "Activation colour: bright yellow — visualise a radiant sun at your navel expanding with each breath. "
            "Activation mantra: RAM — chant 108 times to ignite personal power and clear distortions. "
            "Supportive crystals: Citrine (confidence), Tiger's Eye (grounded courage), Pyrite (manifestation)."
        ),
    },
    2: {
        "title": "The Peacemaker",
        "personality": (
            "Life Path 2 is governed by the Moon — receptive, intuitive, and deeply attuned to the emotional landscape around you. "
            "Where Life Path 1 leads with fire, you lead with empathy and quiet understanding. "
            "You sense what others feel before they articulate it, making you an exceptional listener, mediator, and confidant. "
            "From childhood you likely felt things more intensely than peers and found comfort in one-on-one connections rather than large groups. "
            "Your greatest gift is the ability to hold space for others without judgement. People instinctively trust you with their most vulnerable truths. "
            "Your challenge is self-worth — the tendency to suppress your own needs to keep the peace, and to confuse people-pleasing with genuine kindness. "
            "True peacemaking begins within: learning to honour your own boundaries is what allows you to serve others sustainably."
        ),
        "career": (
            "You excel in roles that require collaboration, emotional intelligence, listening, and human connection. "
            "Best fields: counselling, psychology, teaching, human resources, diplomacy, healthcare, nursing, music, art, "
            "mediation, conflict resolution, social work, and customer relationship management. "
            "You thrive behind the scenes, providing the support that makes others' success possible. "
            "Your reputation is built on trustworthiness — referral networks and word-of-mouth bring your best opportunities. "
            "The lesson: trust your own judgment as much as you trust others'. Indecision costs you more than an imperfect choice."
        ),
        "financial": (
            "Financially you prefer stability over speculation, and partnerships over solo ventures. "
            "Joint ventures, trusted advisors, and collaborative business models suit your temperament. "
            "Your compassion can work against you financially — boundary-less giving to others erodes your own security. "
            "Automate savings before expenses reach you. Seek a financially grounded accountability partner. "
            "Avoid emotional buying — create a 24-hour pause before unplanned purchases. "
            "When you value your own worth financially, prosperity flows consistently."
        ),
        "relationships": (
            "Relationships are the centre of your universe. You are among the most devoted, caring partners in the numerological spectrum. "
            "You need emotional safety, honest communication, and genuine reciprocity. "
            "Your risk is emotional dependency — looking to a partner to complete rather than complement you. "
            "Healthy boundaries are not walls; they are the framework that makes deep love sustainable. "
            "Best compatibility: Life Path 1 (provides direction and strength), 6 (shared devotion), 8 (stability and protection). "
            "Your most important lesson: your feelings matter as much as anyone else's."
        ),
        "marriage": (
            "Marriage is where Life Path 2 most fully expresses its gifts. You create homes filled with warmth, care, and emotional depth. "
            "Potential challenges: suppressing your own needs, over-sacrifice, avoiding necessary conflict, and emotional co-dependency. "
            "Weekly heart-to-heart conversations without phones sustain the bond at its deepest level. "
            "Best partner numbers: 1, 6, 8. Emotional maturity — yours and your partner's — determines success far more than number compatibility."
        ),
        "health": (
            "Your emotional state directly mirrors your physical health. Stress, unresolved conflict, and emotional overload manifest as digestive issues, "
            "hormonal imbalances, sleep disturbances, and immune suppression. "
            "Vulnerable areas: digestive system, nervous system, hormonal balance, and lymphatic health. "
            "Protective habits: daily meditation, time near water, journaling emotions before sleep, music therapy, and setting clear daily boundaries. "
            "After absorbing others' energy, cleanse with a salt bath or time in nature to restore your own field."
        ),
        "spiritual": (
            "Your spiritual path unfolds through love, forgiveness, and learning to receive as gracefully as you give. "
            "Moon meditation on Mondays, the mantra 'Om Chandraya Namah' chanted 108 times, and journaling three daily gratitudes align your lunar energy. "
            "Forgiveness meditation — releasing those who have hurt you — is your single most powerful spiritual practice. "
            "Your soul's message: love and cooperation are not weakness; they are the highest expression of strength."
        ),
        "strengths": (
            "Exceptional emotional intelligence that reads rooms, people, and undercurrents invisibly. "
            "Deep intuition bordering on the psychic. Patience and tolerance that sustains long-term relationships. "
            "Natural diplomatic skill that finds solutions both sides can accept. "
            "Reliability — when you commit, you follow through with your whole heart. "
            "These gifts are magnified when paired with healthy self-respect and the courage to speak your own needs."
        ),
        "weaknesses": (
            "Over-sensitivity that causes others' moods to dominate your internal state. "
            "Indecision driven by the desire not to disappoint anyone. Emotional dependency on external approval. "
            "Conflict avoidance that allows resentment to accumulate silently. "
            "Over-giving until there is nothing left for yourself. Taking criticism personally rather than constructively. "
            "Remedy: daily affirmations of self-worth, boundary-setting practice, and regular emotional journaling."
        ),
        "chakra": (
            "Sacral Chakra (Svadhisthana) — located just below the navel. "
            "Balanced: emotional flow, healthy relationships, creativity, and intuition. "
            "Imbalanced: emotional volatility, dependency, guilt, and creative blocks. "
            "Activation colour: warm orange — visualise a glowing amber light in the lower abdomen. "
            "Activation mantra: VAM — chant 108 times to release stored emotion and restore creative flow. "
            "Supportive crystals: Moonstone (intuition), Carnelian (emotional vitality), Rose Quartz (self-love)."
        ),
    },
    3: {
        "title": "The Creative Communicator",
        "personality": (
            "Life Path 3 is infused with Jupiterian joy — expansion, expression, and the irresistible urge to share your inner world. "
            "You light up rooms, inspire strangers, and possess a natural magnetism that makes people feel seen and uplifted in your presence. "
            "Words, art, music, performance, and storytelling are your native languages. "
            "Since childhood, ideas and images have flowed through you more abundantly than you can capture. "
            "Your challenge is focus — the same creative overflow that is your greatest gift can scatter into half-finished projects and unfulfilled potential. "
            "Discipline is not the enemy of creativity; it is the container that transforms inspiration into lasting legacy. "
            "When you commit to completing what you begin, your life becomes a masterpiece rather than a collection of beautiful sketches."
        ),
        "career": (
            "You thrive wherever self-expression, communication, and human connection are prized. "
            "Best fields: writing, journalism, content creation, social media, teaching, public speaking, acting, music, "
            "marketing, advertising, event management, graphic design, radio/TV hosting, and PR. "
            "Build a consistent creative output — one completed project builds reputation faster than ten abandoned ideas. "
            "Your voice, whether written or spoken, is your most monetisable asset. Invest in it consistently. "
            "The career lesson: talent without discipline is potential; talent with discipline is legacy."
        ),
        "financial": (
            "Your income is closely tied to your creative output, communication skills, and network. "
            "You can earn through writing, speaking, art, media, education, and digital platforms. "
            "The risk: spending as enthusiastically as you earn on experiences, aesthetics, and social joy. "
            "Automate savings on the first day of every month before discretionary spending begins. "
            "Your financial growth accelerates when creative expression is paired with consistent monetisation strategy."
        ),
        "relationships": (
            "You are a joyful, expressive, and emotionally generous partner. Life with you is rarely dull. "
            "You need a partner who appreciates your creativity, engages in playful banter, and gives you space to shine. "
            "Your challenge: expressing deeper, more difficult emotions beneath the performance of positivity. "
            "Real intimacy requires vulnerability, not just charm. "
            "Best compatibility: Life Path 5 (shared adventure), 6 (love and warmth), 9 (emotional and spiritual depth)."
        ),
        "marriage": (
            "Marriage for Life Path 3 thrives on shared laughter, creative collaboration, and genuine emotional honesty. "
            "Challenges: emotional avoidance behind humour, inconsistency, and difficulty sustaining long-term responsibility. "
            "Create shared rituals — weekly adventures, creative projects together, and honest check-ins without devices. "
            "Best partner numbers: 5, 6, 9. Emotional maturity transforms charm into genuine depth."
        ),
        "health": (
            "Your health mirrors your emotional and creative state. Suppressed expression manifests as throat issues, respiratory conditions, and anxiety. "
            "Vulnerable areas: throat, vocal cords, respiratory system, and nervous system. "
            "Voice care is essential — warm water, rest your voice after intensive expression periods. "
            "Weekly digital-free creative time and regular body movement restore your nervous system. "
            "Your health lesson: what goes unexpressed inside you eventually speaks through your body."
        ),
        "spiritual": (
            "Spiritual growth for Life Path 3 happens through joyful expression and authentic creativity used in service to others. "
            "The mantra 'Om Guruve Namah' on Thursdays with yellow flowers activates knowledge, expansion, and creative abundance. "
            "Gratitude journalling — ten things that brought joy this week, read aloud — is your most powerful daily practice. "
            "Your soul's message: your voice, your art, and your creativity are sacred gifts — use them to elevate the world."
        ),
        "strengths": (
            "Radiant charisma that elevates every room and conversation. Exceptional verbal and written communication. "
            "Infectious optimism that reframes difficulty into opportunity. Artistic vision and aesthetic sensitivity. "
            "Natural networking ability that turns strangers into allies effortlessly. "
            "These gifts grow into enduring impact when paired with discipline, follow-through, and emotional depth."
        ),
        "weaknesses": (
            "Scattered focus that starts many things and finishes few. Impulsive spending driven by the desire for experience. "
            "Using humour or positivity to avoid difficult emotional conversations. "
            "Inconsistency that undermines professional reputation over time. "
            "Oversensitivity to criticism that feels like personal rejection. "
            "Remedy: completion rituals, focus timers, financial accountability partner, and practising emotional honesty."
        ),
        "chakra": (
            "Throat Chakra (Vishuddha) — located at the throat. "
            "Balanced: clear communication, authentic self-expression, inspired creativity, and confident truth-telling. "
            "Imbalanced: speech blocks, self-censorship, over-talking, or dishonesty. "
            "Activation colour: sky blue — visualise a clear blue light at the throat expanding outward with each exhale. "
            "Activation mantra: HAM — chant 108 times to open authentic expression and dissolve communication blocks. "
            "Supportive crystals: Blue Lace Agate (gentle expression), Lapis Lazuli (truth), Aquamarine (clarity)."
        ),
    },
    4: {
        "title": "The Builder",
        "personality": (
            "Life Path 4 is the bedrock of the numerological spectrum — earth energy, discipline, and the sacred practice of building "
            "something that lasts beyond a single lifetime. Where others dream, you construct. "
            "You are the person others turn to in crisis because your steadiness is palpable and your word is binding. "
            "From childhood you likely showed an unusual sense of responsibility, taking tasks seriously and finishing what you started. "
            "Your thinking is concrete, methodical, and rooted in reality rather than fantasy. "
            "This practicality is immensely valuable — the world needs builders as desperately as it needs visionaries. "
            "Your challenge is rigidity. The same commitment to structure that makes you reliable can become resistance to necessary change. "
            "Learning to balance discipline with flexibility is your life's central spiritual practice."
        ),
        "career": (
            "You excel wherever precision, reliability, long-term thinking, and systematic execution are required. "
            "Best fields: engineering, architecture, finance, accounting, law, project management, IT systems, construction, "
            "real estate, government service, data analysis, operations, and defence. "
            "Build expertise methodically — certifications, specialisations, and depth of knowledge are your most bankable assets. "
            "Your career lesson: hard work alone is necessary but not sufficient; strategic direction and openness to innovation accelerate progress."
        ),
        "financial": (
            "You are among the most financially responsible numbers — saving, budgeting, and long-term planning come naturally. "
            "You distrust get-rich-quick schemes and prefer slow, certain accumulation of assets. "
            "Best instruments: real estate, long-term equity investments, government bonds, and systematic investment plans. "
            "Your risk: excessive caution that causes you to miss genuinely good opportunities. "
            "Review your financial plan annually with a trusted advisor to ensure security and growth are both honoured."
        ),
        "relationships": (
            "You love through action — providing security, showing up consistently, and fulfilling commitments without fanfare. "
            "Partners may need to remind you that verbal expression and quality time matter as much as practical support. "
            "You are extraordinarily loyal; once committed you rarely waver. "
            "Your relationship challenge is emotional expression and flexibility when your partner's needs conflict with your plans. "
            "Best compatibility: Life Path 2 (emotional balance), 6 (mutual family devotion), 7 (intellectual and spiritual depth), 8 (shared ambition)."
        ),
        "marriage": (
            "Marriage for Life Path 4 is a lifelong covenant taken deeply seriously. "
            "You build a home that is genuinely safe, stable, and structured around shared values. "
            "Challenges: emotional unavailability, workaholism, rigidity about routines, and resistance to change when the relationship needs to evolve. "
            "Weekly device-free dinners and monthly relationship reviews keep the foundation strong and growing. "
            "Best partner numbers: 2, 6, 8. Mutual respect and shared commitment to building something lasting sustain the bond."
        ),
        "health": (
            "Your robust constitution and high pain tolerance can mask health issues until they become serious — do not ignore warning signs. "
            "Vulnerable areas: skeletal system (bones, spine, knees, joints), teeth, and stress-induced cardiovascular strain. "
            "Over-work is your primary health threat. Structured rest is not optional — build it into your schedule as a non-negotiable appointment. "
            "Weekly yoga (hip openers, spinal twists), daily 20-minute barefoot grounding walks, and consistent sleep rituals protect your foundation."
        ),
        "spiritual": (
            "Spirituality for Life Path 4 is expressed through disciplined practice and earthly service rather than mystical experience. "
            "Karma yoga — doing the right thing consistently without seeking reward — is your natural spiritual path. "
            "The mantra 'Om Shanaischaraya Namah' on Saturdays, combined with one concrete community service act, aligns your Saturn energy powerfully. "
            "Your soul's message: build strong foundations — but remain open to growth, for even the mightiest structures must accommodate the living."
        ),
        "strengths": (
            "Extraordinary discipline that sustains progress when others quit. Unmatched reliability — your word is your bond. "
            "Systematic thinking that turns complex problems into manageable sequences. "
            "Loyalty so deep it rarely wavers even under pressure. Practical wisdom that cuts through abstraction. "
            "These gifts create enduring value when paired with emotional openness and willingness to adapt."
        ),
        "weaknesses": (
            "Rigidity — resistance to changing plans even when circumstances clearly demand it. "
            "Workaholism that sacrifices health, relationships, and inner peace on the altar of productivity. "
            "Emotional unavailability that leaves partners feeling lonely within the relationship. "
            "Excessive caution that costs more in missed opportunity than any risk would have. "
            "Remedy: weekly spontaneous activity, emotion journaling, flexibility yoga, and scheduled leisure that is non-negotiable."
        ),
        "chakra": (
            "Root Chakra (Muladhara) — located at the base of the spine. "
            "Balanced: groundedness, physical security, strong will, and material stability. "
            "Imbalanced: fear, rigidity, hoarding, or inability to adapt. "
            "Activation colour: deep red — visualise a glowing red light at the base of the spine rooting downward into the earth. "
            "Activation mantra: LAM — chant 108 times to deepen earth connection and dissolve fear-based rigidity. "
            "Supportive crystals: Red Jasper (grounding), Black Tourmaline (protection), Smoky Quartz (stability)."
        ),
    },
    5: {
        "title": "The Freedom Seeker",
        "personality": (
            "Life Path 5 is Mercury's child — quicksilver intelligence, insatiable curiosity, and an almost physical need for freedom, movement, "
            "and new experience. You were not designed for repetitive routines or confining structures; your soul learns through immersion in life itself. "
            "Travel, diverse relationships, cultural exploration, and constant intellectual stimulation are not luxuries for you — they are necessities. "
            "You adapt faster than any other Life Path, finding opportunity where others see disruption. "
            "Your challenge is depth. The same restlessness that makes you endlessly interesting can prevent you from developing mastery, "
            "sustaining commitment, or finishing what you start. "
            "True freedom is not the absence of commitment — it is the ability to choose consciously. "
            "Your most profound growth comes when you discover that going deep into one thing feels more liberating than skimming across everything."
        ),
        "career": (
            "You need variety, movement, and autonomy. Careers with strict repetition and rigid protocols drain you quickly. "
            "Best fields: journalism, travel, sales, marketing, digital content, PR, hospitality, trading, event management, "
            "social media influence, import-export, airline industry, tour guiding, entrepreneurship, and innovation consulting. "
            "Your adaptability is your most valuable career asset — leverage it in fast-moving industries. "
            "Career lesson: commit to mastery in one area for 12 months before moving on. Depth builds reputation; width alone does not."
        ),
        "financial": (
            "Multiple income streams suit your nature perfectly — freelance, commission, royalties, and entrepreneurial income align with your energy. "
            "Your risk: spending enthusiastically on experience, travel, and excitement without building financial reserves. "
            "Build an emergency fund covering six months of expenses before any discretionary adventure spending. "
            "Automate a fixed savings percentage every month without exception — freedom later requires discipline now."
        ),
        "relationships": (
            "You are a fascinating, energising partner who ensures life never stagnates. "
            "You need a partner who is self-sufficient, trusting, and genuinely excited by life rather than threatened by your independence. "
            "Your deepest fear in relationships is that commitment equals loss of self. "
            "The revelation: the right relationship expands rather than contracts your freedom. "
            "Best compatibility: Life Path 3 (joy and creativity), 7 (intellectual depth), 1 (mutual respect for independence)."
        ),
        "marriage": (
            "Marriage works for Life Path 5 when both partners honour individual freedom within a foundation of deep trust and transparency. "
            "Create shared adventures every three months — new destinations, new skills, new experiences together. "
            "Challenges: commitment anxiety, restlessness, emotional avoidance, and moving too quickly before sufficient depth is built. "
            "Best partner numbers: 3, 7, 1. Shared curiosity and mutual trust create the only marriage environment where you can truly thrive."
        ),
        "health": (
            "Your high-voltage nervous system is both your greatest asset and your greatest vulnerability. "
            "Vulnerable areas: nervous system, respiratory system, adrenal glands, and addiction tendencies. "
            "Common issues: anxiety, insomnia, adrenal fatigue, and impulsive choices that create physical consequences. "
            "Daily pranayama (Anulom-Vilom and Bhastrika), 9 PM digital shutdown, magnesium supplementation, and grounding walks protect your system. "
            "Your health lesson: speed is your gift, but stillness is your medicine."
        ),
        "spiritual": (
            "You find the divine through direct experience rather than doctrine — travel, nature, diverse cultures, and conscious adventure are your temples. "
            "The mantra 'Om Budhaya Namah' on Wednesdays during pranayama activates clarity, communication, and purposeful freedom. "
            "Mindfulness in motion — bringing full awareness to even ordinary daily movement — transforms restlessness into sacred presence. "
            "Your soul's message: life is a sacred adventure. Every experience carries a lesson — travel with consciousness, not just curiosity."
        ),
        "strengths": (
            "Extraordinary adaptability that turns disruption into opportunity. Brilliant wit and versatility across domains. "
            "Magnetic charisma that opens doors in every culture and context. "
            "Courage to embrace the unknown where others retreat to safety. "
            "Speed of learning — new concepts, skills, and environments absorbed rapidly. "
            "These gifts create lasting impact when paired with discipline, ethical boundaries, and purposeful direction."
        ),
        "weaknesses": (
            "Impulsiveness — acting before thinking, spending before planning, committing before understanding. "
            "Commitment avoidance in relationships and projects. Addiction-prone tendencies when restlessness goes unmanaged. "
            "Financial recklessness driven by desire for immediate experience. "
            "Scattered energy across too many directions simultaneously. "
            "Remedy: 12-month mastery commitment in one field, ethical boundary agreements, and daily grounding practice."
        ),
        "chakra": (
            "Throat Chakra (Vishuddha) and Solar Plexus (Manipura) — the dynamic balance between expression and personal power. "
            "Activation colours: sky blue and bright yellow — alternate focus based on daily need. "
            "Activation mantras: HAM (throat) and RAM (solar plexus) — alternate chanting 108 times each on different days. "
            "Supportive crystals: Blue Kyanite (clear communication), Citrine (grounded confidence), Labradorite (transformation)."
        ),
    },
    6: {
        "title": "The Nurturer",
        "personality": (
            "Life Path 6 carries the vibration of Venus — love, beauty, responsibility, and the sacred art of tending to others. "
            "You are among the most naturally giving souls in the numerological spectrum, instinctively moving toward whoever needs care, healing, or harmony. "
            "Your home, whether a physical space or a circle of people, is your kingdom — you work tirelessly to make it beautiful, safe, and loving. "
            "You possess an aesthetic sensitivity that elevates everything you touch, from interior spaces to interpersonal dynamics. "
            "Your challenge is the shadow of your greatest gift: over-giving without receiving, taking responsibility for others' lives that are not yours to carry, "
            "and confusing love with self-sacrifice. "
            "You were not born to be exhausted in service of others — you were born to model what it looks like when love includes healthy boundaries."
        ),
        "career": (
            "You are most fulfilled in careers where your care directly improves someone's life. "
            "Best fields: medicine, nursing, counselling, psychology, teaching, early childhood education, social work, "
            "interior design, hospitality, hotel management, HR, healing arts, NGO leadership, and arts therapy. "
            "Your natural empathy creates deep client loyalty — people return to you because they genuinely feel cared for, not just served. "
            "Career lesson: price your services fairly. Under-charging communicates under-valuing, which attracts clients who take rather than appreciate."
        ),
        "financial": (
            "You prioritise family security and long-term stability in financial decisions. "
            "Your risk is emotional over-spending — giving money to others out of guilt or compassion beyond your capacity. "
            "Establish a monthly 'generosity budget' — a defined amount for helping others that does not compromise your own security. "
            "Real estate, family-focused investments, and stable savings instruments suit your financial temperament perfectly."
        ),
        "relationships": (
            "You are among the most devoted and nurturing partners in any relationship. "
            "Love for you is expressed through acts of service, creating beautiful environments, and steadfast emotional presence. "
            "Your challenge: controlling tendencies that emerge from excessive caring — wanting to protect others from consequences of their own choices. "
            "Healthy love respects others' autonomy even when you can see a better path. "
            "Best compatibility: Life Path 2 (emotional harmony), 3 (shared joy and creativity), 9 (compassion and wisdom), 1 (protection and direction)."
        ),
        "marriage": (
            "Marriage is Life Path 6's most natural and fulfilling arena. You build homes that become sanctuaries. "
            "Challenges: martyrdom, excessive control, losing yourself in the relationship's demands, and unrealistic expectations. "
            "Designate one day per week as a self-care day — this recharge is not selfish; it is the source of your sustainable giving. "
            "Best partner numbers: 2, 3, 9. Mutual devotion and shared family values create the deepest bonds."
        ),
        "health": (
            "Your emotional state directly impacts your physical wellbeing, particularly your heart and hormonal systems. "
            "Vulnerable areas: heart, chest, lungs, reproductive system, and adrenal fatigue from over-giving. "
            "Emotional exhaustion, anxiety, and weight fluctuation are the most common health challenges. "
            "Weekly self-care rituals — music, bath, nature, creative expression — are not indulgences; they are essential maintenance. "
            "Prioritising yourself is the prerequisite for sustainably caring for others."
        ),
        "spiritual": (
            "Your spiritual path unfolds through unconditional love that includes — rather than excludes — yourself. "
            "Heart chakra meditation with green or pink light, the mantra 'Om Shukraya Namah' on Fridays with rose incense, "
            "and a daily gratitude practice focused on your own worth align your Venus energy powerfully. "
            "Your soul's message: love others with all your heart, but never forget that you are worthy of that same love."
        ),
        "strengths": (
            "Extraordinary compassion that makes people feel genuinely seen and valued. Deep and unwavering loyalty. "
            "Natural healing energy present simply in your company. Aesthetic sensibility that beautifies every environment you inhabit. "
            "Responsibility and follow-through in service to those you love. "
            "These qualities create lasting healing in the world when paired with healthy boundaries and consistent self-care."
        ),
        "weaknesses": (
            "Martyrdom — sacrificing your own needs until resentment builds. Controlling behaviour disguised as care. "
            "Difficulty saying no without guilt. Taking responsibility for others' emotions and choices. "
            "Worry and anxiety about loved ones that consumes your peace. "
            "Remedy: weekly self-care day, boundary practice, and regular reminders that your wellbeing matters equally."
        ),
        "chakra": (
            "Heart Chakra (Anahata) — located at the centre of the chest. "
            "Balanced: unconditional love, healthy boundaries, compassionate action, and emotional resilience. "
            "Imbalanced: martyrdom, possessiveness, jealousy, or emotional collapse. "
            "Activation colour: emerald green and soft pink — visualise warm light radiating from the heart outward in all directions. "
            "Activation mantra: YAM — chant 108 times to open the heart to giving and receiving equally. "
            "Supportive crystals: Rose Quartz (self-love), Green Aventurine (heart healing), Rhodonite (emotional balance)."
        ),
    },
    7: {
        "title": "The Mystic Seeker",
        "personality": (
            "Life Path 7 walks between the visible and invisible worlds. You are a natural philosopher, analyst, and spiritual seeker "
            "who measures truth not by consensus but by inner verification. "
            "Where others accept surface explanations, you dig to the root. Where others seek company, you often seek solitude — "
            "not from antisocial impulse but because silence is where your deepest wisdom speaks. "
            "You possess a natural intelligence that is difficult to categorise: part analytical, part intuitive, wholly original. "
            "People sense a quiet depth and refinement about you even before you speak. "
            "Your challenge is emotional intimacy and trust. Your analytical mind dissects motives and inconsistencies automatically, "
            "which can make you slow to open your inner world to others. "
            "The lesson: vulnerability is not a logical weakness; it is the bridge between your profound inner world and genuine human connection."
        ),
        "career": (
            "You thrive in environments that reward specialised expertise, independent thinking, and deep research. "
            "Best fields: research, science, data science, philosophy, psychology, theology, writing, technology, analytics, "
            "investigative journalism, spiritual teaching, medicine (especially diagnostics), and niche consulting. "
            "Develop mastery in one area rather than general competence across many — depth is your greatest professional currency. "
            "Career lesson: communicate your findings accessibly. Brilliant insight locked in technical language never reaches its full impact."
        ),
        "financial": (
            "Money is rarely your primary motivation, which means financial structures must be automated rather than requiring daily attention. "
            "Income comes through expertise, intellectual property, consulting fees, publishing, and specialised advisory roles. "
            "Your risk: neglecting financial planning because it feels unspiritual or beneath your focus. "
            "Engage a trusted financial advisor whose integrity you can verify. Set and forget automated investment systems. "
            "Your knowledge is your greatest asset — monetise it through courses, books, consulting, and speaking."
        ),
        "relationships": (
            "You are selective to the point of rarity in close relationships, but when you choose someone, the bond is profound. "
            "You need a partner who respects your solitude, engages your mind intellectually and spiritually, and does not demand constant social interaction. "
            "Your challenge: sharing your internal world rather than living entirely within it. "
            "Emotional openness is not a threat to your independence — it is the pathway to the connection your soul quietly craves. "
            "Best compatibility: Life Path 4 (mutual respect for depth and commitment), 5 (intellectual stimulation), 9 (shared spiritual orientation)."
        ),
        "marriage": (
            "Marriage for Life Path 7 requires a partner who is genuinely curious, emotionally intelligent, and comfortable with your need for solitude. "
            "Regular intellectual conversations — discussing books, ideas, and beliefs — sustain the bond at its deepest level. "
            "Challenges: emotional withdrawal, over-analysis of the relationship, and difficulty expressing affection spontaneously. "
            "Best partner numbers: 4, 5, 9. Shared intellectual and spiritual values create the strongest foundation."
        ),
        "health": (
            "Mental and neurological health are your primary wellness priorities. "
            "Vulnerable areas: nervous system, immune system, mental health (anxiety, overthinking), and sleep quality. "
            "Daily 20-30 minute meditation before dawn, weekly digital detox, time in nature, and intellectual stimulation through reading sustain your wellbeing. "
            "Isolation beyond your natural introversion threshold depletes rather than restores — maintain at least a few genuine deep connections."
        ),
        "spiritual": (
            "Spirituality is not a practice you add to life — it is the lens through which you experience everything. "
            "Scripture study, silent meditation, third-eye practices, and solitary time in nature are your primary forms of worship. "
            "The mantra 'Om Ketave Namah' or silent 'So Hum' breathing practice at dawn deepens your inner perception. "
            "Your soul's message: the answers you seek outwardly are already present within — go inward with courage and patience."
        ),
        "strengths": (
            "Penetrating analytical intelligence that uncovers what is hidden. Deep intuition honed by genuine spiritual practice. "
            "Intellectual integrity — you will not claim to know what you do not. Refined aesthetic and perceptive awareness. "
            "Wisdom that emerges from genuine contemplation rather than borrowed opinion. "
            "These gifts change the world when they are communicated accessibly rather than held in private."
        ),
        "weaknesses": (
            "Emotional distance that can make intimate connections feel one-sided. Excessive scepticism that blocks trust. "
            "Social isolation beyond healthy introversion. Difficulty receiving love and care from others. "
            "Analysis paralysis — thinking so thoroughly that action is perpetually delayed. "
            "Remedy: scheduled emotional sharing practice, weekly social connection, and action commitments before analysis is complete."
        ),
        "chakra": (
            "Third Eye Chakra (Ajna) — located between the eyebrows. "
            "Balanced: clear intuition, wisdom, spiritual insight, and ability to see beyond surface appearances. "
            "Imbalanced: overthinking, paranoia, psychic overwhelm, or disconnection from reality. "
            "Activation colour: deep indigo — visualise a luminous indigo light at the forehead expanding with each breath. "
            "Activation mantra: OM — the primordial sound — chant 108 times to open inner perception and dissolve mental confusion. "
            "Supportive crystals: Amethyst (intuition), Lapis Lazuli (wisdom), Fluorite (clarity)."
        ),
    },
    8: {
        "title": "The Power Manifestor",
        "personality": (
            "Life Path 8 channels Saturn's energy — authority, karma, material mastery, and the profound responsibility that comes with power. "
            "You were built for the material plane: business, finance, leadership, and the creation of lasting institutional structures. "
            "Your ambition is not superficial; it is a soul-level drive to understand and master how the physical world actually operates. "
            "You are results-oriented, resilient, and capable of rebuilding from setbacks that would crush others. "
            "The universe consistently tests your ethical integrity — how you use power determines whether karma rewards or corrects. "
            "Your greatest challenge is balancing material ambition with inner wealth: compassion, humility, and the recognition that "
            "true authority is earned through service rather than seized through dominance."
        ),
        "career": (
            "You are built for positions of influence, financial strategy, and large-scale operations. "
            "Best fields: business ownership, banking, investment, corporate law, real estate, executive leadership, "
            "wealth management, government administration, and large-scale project execution. "
            "Build your personal empire with ethical foundations — shortcuts that compromise integrity eventually generate proportionally larger setbacks. "
            "After 30, independent ventures typically generate greater wealth and satisfaction than corporate employment. "
            "Career lesson: power used in service of others multiplies; power used purely for personal gain eventually diminishes."
        ),
        "financial": (
            "You have the greatest wealth-building potential of any Life Path number when paired with ethical discipline and patient strategy. "
            "Real estate, equity ownership, business building, and strategic investment are your natural instruments. "
            "Your risk: the pressure to appear successful leading to over-leveraging or cutting ethical corners. "
            "Wealth built with integrity compounds permanently; wealth built through shortcuts triggers karmic correction. "
            "Donate consistently — not as charity but as energetic circulation that keeps your abundance flowing."
        ),
        "relationships": (
            "You are intensely loyal and protective of those who have earned your trust. "
            "Power dynamics in relationships need constant conscious monitoring — your natural authority can inadvertently dominate. "
            "Partners need to feel respected as equals, not managed as resources. "
            "Your emotional challenge: showing vulnerability without interpreting it as a loss of power. "
            "Best compatibility: Life Path 2 (emotional balance), 4 (shared discipline), 6 (warmth and family stability)."
        ),
        "marriage": (
            "Marriage for Life Path 8 requires a partner of genuine inner strength who neither submits to nor competes with your authority. "
            "Work-life balance is your most critical marriage skill — the habit of bringing full presence home, not just the remnants of energy after ambition is fed. "
            "Challenges: over-prioritising career, emotional control, and difficulty expressing vulnerability. "
            "Best partner numbers: 2, 4, 6. Shared values around integrity and building something lasting sustain the deepest bonds."
        ),
        "health": (
            "Your drive and stress tolerance are high, but cardiovascular and adrenal health need consistent attention. "
            "Vulnerable areas: circulatory system, heart, bones, adrenal glands, and blood pressure. "
            "The relentless pursuit of achievement without adequate recovery creates the conditions for serious burnout. "
            "Regular cardiovascular exercise, structured rest, and annual comprehensive medical check-ups are non-negotiable health investments."
        ),
        "spiritual": (
            "Your spiritual path is Karma Yoga — the discipline of right action, ethical power, and generous service without attachment to outcome. "
            "Saturday charity (donating 8 items or feeding 8 people), the mantra 'Om Shanaischaraya Namah', and regular ethical business reviews align your Saturn energy. "
            "Your soul's greatest lesson: real power is not what you accumulate — it is what you contribute."
        ),
        "strengths": (
            "Exceptional executive capacity and strategic vision. Extraordinary resilience that rebuilds faster than others can tear down. "
            "Natural financial intelligence and the ability to operate at scale. Leadership authority that earns genuine respect. "
            "Determination that sustains effort through prolonged adversity. "
            "These qualities become transformational when paired with ethical commitment and compassionate application."
        ),
        "weaknesses": (
            "Controlling behaviour that reduces partners and colleagues to instruments. "
            "Materialism that confuses net worth with self-worth. "
            "Workaholism that treats everything outside career as secondary. "
            "Ethical shortcuts under pressure that create massive karmic consequences. "
            "Remedy: daily humility practice, regular charitable giving, scheduled personal time, and a trusted ethical accountability partner."
        ),
        "chakra": (
            "Root Chakra (Muladhara) and Solar Plexus Chakra (Manipura) — the dual foundation of material mastery and personal power. "
            "Activation colours: deep red (root stability) and bright yellow (personal power) — use alternately or in sequence. "
            "Activation mantras: LAM (grounding) and RAM (power) — 108 times each on alternating days. "
            "Supportive crystals: Obsidian (karmic protection), Pyrite (ethical manifestation), Garnet (regenerative power)."
        ),
    },
    9: {
        "title": "The Humanitarian",
        "personality": (
            "Life Path 9 is the completion number — carrying the accumulated wisdom of all previous paths and the cosmic mandate to "
            "give it back to the world in service, art, and compassion. "
            "You feel the world's pain and beauty with equal intensity, and this sensitivity shapes a soul of remarkable depth and generosity. "
            "From early life, injustice, suffering, and the unanswered questions of human existence have held your attention in ways others cannot easily understand. "
            "You are drawn to causes larger than personal gain, and your most fulfilling work always touches something universal. "
            "Your greatest challenge is release — of people, circumstances, identities, and outcomes that have completed their purpose in your life. "
            "Attachment to what is already finished creates the emotional congestion that dims your light. "
            "Your soul's deepest lesson: completion is not loss — it is the necessary clearing that makes space for transformation."
        ),
        "career": (
            "Your most fulfilling work serves others in meaningful, wide-reaching ways. "
            "Best fields: NGO leadership, humanitarian work, teaching, healing arts, counselling, visual and performing arts, "
            "spiritual guidance, writing, philanthropy, global advocacy, and social innovation. "
            "You are not primarily motivated by financial reward — meaningful impact sustains your motivation far longer than any salary can. "
            "Career lesson: establish financial boundaries for your service — giving without sustainable compensation leads to depletion that ultimately serves no one."
        ),
        "financial": (
            "Money comes through generous service when you maintain wise boundaries about what you give away. "
            "The flow of abundance in your life is directly proportional to how freely you release what is no longer yours. "
            "Your risk: giving beyond your means, undercharging for your wisdom, and making financially self-destructive decisions out of guilt or compassion. "
            "Establish a firm monthly ceiling for charitable giving beyond which you do not go without replenishing first."
        ),
        "relationships": (
            "You love deeply and forgive readily — sometimes too readily. Releasing people who have genuinely completed their role in your life "
            "is not betrayal; it is spiritual wisdom. "
            "Your challenge: not absorbing others' pain as your personal responsibility to solve. "
            "You can hold space for suffering without trying to eliminate it from others' paths — some experiences are theirs to walk. "
            "Best compatibility: Life Path 3 (shared creativity and optimism), 6 (mutual compassion), 9 (shared humanitarian vision)."
        ),
        "marriage": (
            "Marriage for Life Path 9 thrives when both partners share an orientation toward service, compassion, and spiritual growth. "
            "Your most common challenge: over-giving to everyone else at the expense of the relationship itself. "
            "Treat your partner as one of your most important causes — schedule quality time as you would a humanitarian commitment. "
            "Best partner numbers: 3, 6, 9. Forgiveness is the currency that keeps your bond solvent."
        ),
        "health": (
            "Emotional absorption — taking on others' pain, unresolved grief, and prolonged letting-go struggles — directly suppresses your immune function. "
            "Vulnerable areas: immune system, lymphatic health, adrenal fatigue, and emotional overwhelm. "
            "Regular emotional detox practices — forgiveness meditation, journalling cycles, physical movement, and seasonal fasting — are essential maintenance. "
            "Your health lesson: boundaries are not walls — they are the membrane that keeps your healing energy renewable."
        ),
        "spiritual": (
            "You are among the most naturally spiritual of all Life Paths. Forgiveness, selfless service, and the conscious completion of cycles are your sacraments. "
            "Tuesday Hanuman devotion, the mantra 'Om Ham Hanumate Namah', forgiveness fire rituals (mentally releasing each person who caused hurt), "
            "and regular charity giving sustain your soul's highest vibration. "
            "Your soul's message: you came to finish cycles, forgive completely, and demonstrate that compassion is the greatest power in existence."
        ),
        "strengths": (
            "Profound compassion that responds to human suffering with wisdom rather than reactive emotion. "
            "Artistic sensitivity that expresses universal truths through personal experience. "
            "Extraordinary generosity and the rare capacity for genuine forgiveness. "
            "Wisdom that comes from lived experience rather than theoretical knowledge. "
            "These qualities become a force for lasting change when paired with healthy boundaries and financial sustainability."
        ),
        "weaknesses": (
            "Difficulty releasing people, identities, and situations that have completed their purpose. "
            "Emotional overwhelm from absorbing too much of the world's pain. "
            "Financial generosity beyond sustainable capacity. Moodiness when deeply affected by injustice or loss. "
            "Remedy: regular forgiveness practice, emotional detox rituals, firm charitable boundaries, and regular solo retreats for inner restoration."
        ),
        "chakra": (
            "Crown Chakra (Sahasrara) — located at the top of the skull. "
            "Balanced: cosmic connection, universal compassion, spiritual wisdom, and the ability to hold space without being consumed. "
            "Imbalanced: disconnection from daily reality, emotional overwhelm, spiritual bypassing of practical responsibilities. "
            "Activation colour: violet and pure white — visualise divine light descending through the crown with each inhale. "
            "Activation mantra: OM or silent awareness — sustain present-moment consciousness as the practice itself. "
            "Supportive crystals: Amethyst (spiritual connection), Selenite (divine clarity), Clear Quartz (universal amplification)."
        ),
    },
    11: {
        "title": "The Master Intuitive",
        "personality": (
            "Master Number 11 is the channel between the human and the divine — heightened sensitivity, visionary perception, "
            "and the power to inspire entire generations without ever trying to. "
            "You receive information through channels others cannot access: profound gut feelings, vivid dreams, symbolic awareness, "
            "and an almost psychic reading of people and situations. "
            "This gift is inseparable from your burden: the same sensitivity that makes you extraordinary makes daily life feel overwhelmingly loud, "
            "confusing, and draining if you do not learn to manage your energetic boundaries consciously. "
            "Your life will oscillate between heights of inspired clarity and depths of anxious paralysis — the mastery is in learning to ground "
            "your extraordinary perception in practical, disciplined daily action. "
            "You are not here to be spiritual alone; you are here to bring the spiritual into tangible, usable form."
        ),
        "career": (
            "Your gifts are most powerfully expressed in roles that inspire, uplift, and illuminate the path for others. "
            "Best fields: spiritual teaching, counselling, healing, psychology, innovation leadership, public inspiration, writing, "
            "transformational coaching, art, music, and visionary entrepreneurship. "
            "Align career with genuine purpose — work done purely for financial gain exhausts your energy faster than any other motivation. "
            "Career lesson: ground your inspiration in structured delivery. Vision without systems never reaches the people it was meant to serve."
        ),
        "financial": (
            "Abundance comes when your work is genuinely aligned with your purpose rather than calculated for maximum financial return. "
            "Develop practical financial systems that manage themselves — automation, trusted advisors, and clear budgets protect your abundance "
            "from your tendency to give it away or dismiss its importance. "
            "Your wealth is ultimately generated by the scale of inspiration and positive change your work creates."
        ),
        "relationships": (
            "Your relationships are intense, spiritually charged, and transformative for both people involved. "
            "You need a partner who is emotionally grounded, genuinely secure, and not threatened by your depth. "
            "Highly sensitive people and spiritually immature partners tend to trigger rather than support you. "
            "Your challenge: being fully present in the relationship rather than always existing in the visionary realm of possibility. "
            "Best compatibility: Life Path 2 (emotional grounding), 6 (warmth and stability), 9 (shared spiritual mission)."
        ),
        "marriage": (
            "Marriage requires a partner who deeply respects your sensitivity and provides the practical stability that allows your gifts to flourish. "
            "Challenges: anxiety that destabilises the home, sensitivity to energetic disharmony, and difficulty fully inhabiting the ordinary. "
            "Best partner numbers: 2, 6, 9. Unconditional acceptance of your sensitivity is the foundation everything else is built upon."
        ),
        "health": (
            "Your nervous system is exquisitely calibrated — capable of extraordinary perception, and equally vulnerable to sensory overload. "
            "Vulnerable areas: nervous system, adrenal glands, sleep quality, and mental health (anxiety). "
            "Daily 20-minute deep meditation, regular time in nature away from crowds, digital minimalism, and silver jewellery or moonstone crystals "
            "help maintain your energetic equilibrium. Avoid highly stimulating environments after 7 PM consistently."
        ),
        "spiritual": (
            "You are living a spiritual life whether you acknowledge it or not — the question is whether it is intentional. "
            "Daily meditation with 'Om Namah Shivaya' or 'So Hum' breath practice, regular solitude in nature, and journalling your intuitive downloads "
            "keep your channel clear and grounded. "
            "Your soul's message: you were sent here as a reminder that the invisible world is more real than the visible — live from that knowing."
        ),
        "strengths": (
            "Prophetic intuition that perceives what is invisible to ordinary perception. "
            "Natural inspiration that elevates the people around you without effort. Spiritual intelligence that synthesises across disciplines. "
            "Capacity to channel genuinely original insight that changes how people see reality. "
            "These gifts reshape culture when grounded in daily structure, disciplined delivery, and genuine self-care."
        ),
        "weaknesses": (
            "Anxiety and nervous overwhelm that can paralise rather than inspire. Unrealistic idealism that frustrates practical progress. "
            "Difficulty functioning in environments that feel energetically toxic. "
            "Tendency to give away energy and insight without replenishing personal reserves. "
            "Remedy: daily grounding practice, structured routines, energetic boundary techniques, and regular solo restoration time."
        ),
        "chakra": (
            "Third Eye Chakra (Ajna) and Crown Chakra (Sahasrara) — the master channel between perception and cosmic consciousness. "
            "Activation colours: indigo and violet — alternate based on need for clarity (indigo) or connection (violet). "
            "Activation mantras: OM (third eye) and AUM (crown) — chant 108 times in succession. "
            "Supportive crystals: Selenite (divine clarity), Moonstone (intuitive alignment), Labradorite (energetic protection)."
        ),
    },
    22: {
        "title": "The Master Builder",
        "personality": (
            "Master Number 22 is the most powerful builder in the numerological spectrum — combining the intuitive vision of 11 "
            "with the practical mastery of 4 to create institutions, systems, and structures that serve humanity across generations. "
            "You carry a blueprint in your soul for something larger than personal achievement. "
            "Your ambitions are not self-serving — at your best, they are genuinely oriented toward leaving the world better than you found it. "
            "The pressure you carry is immense: the gap between your vision and current reality creates a constant internal tension "
            "that can manifest as anxiety, perfectionism, or a relentless driven quality that rarely lets you rest. "
            "Your challenge is delegating, resting, and accepting that not every part of the vision needs to be carried alone."
        ),
        "career": (
            "You are suited to building at scale — organisations, movements, systems, and projects with genuine civilisational impact. "
            "Best fields: large-scale project management, international organisations, infrastructure development, strategic leadership, "
            "institutional building, global entrepreneurship, policy design, and visionary architecture. "
            "Delegate aggressively — your genius is in strategy and design, not in executing every detail personally. "
            "Career lesson: rest is not the absence of productivity — it is the condition that sustains it over decades."
        ),
        "financial": (
            "Your wealth potential is among the highest of any Life Path when aligned with ethical mission and disciplined systems. "
            "Capital, equity, and institutional ownership suit your scale of operation. "
            "Risks: over-leverage driven by urgency to realise the vision, and ethical shortcuts under pressure. "
            "Quarterly financial reviews, transparent governance, and trusted ethical advisors protect your long-term legacy."
        ),
        "relationships": (
            "Partners must genuinely understand the scale and seriousness of your mission to feel connected rather than secondary. "
            "Your challenge: being fully emotionally present in the relationship rather than perpetually occupied by what still needs building. "
            "Schedule relationship time with the same discipline you apply to strategic objectives. "
            "Best compatibility: Life Path 4 (mutual discipline), 8 (shared ambition and responsibility)."
        ),
        "marriage": (
            "Marriage for Life Path 22 requires a partner who is genuinely strong, independent, and inspired by your mission. "
            "The relationship must feel like a co-creation, not a support structure for one person's ambitions. "
            "Best partner numbers: 4, 8. Shared vision and practical devotion to building something together sustain the deepest bonds."
        ),
        "health": (
            "The weight of large-scale responsibility is the primary health threat for Life Path 22. "
            "Vulnerable areas: cardiovascular system, adrenal glands, joints under sustained overwork pressure, and mental health. "
            "Mandatory weekly restoration practices, annual retreats, and a strict digital sunset are not luxuries — they protect the vessel "
            "that carries one of the most consequential life missions in this spectrum."
        ),
        "spiritual": (
            "Your spiritual path is the vision board given flesh — the alchemical transformation of inspired intention into material reality. "
            "Vision mapping with ethical review, delegation as an act of trust, and resting between major projects as sacred practice sustain your alignment. "
            "Your soul's message: build your greatest creation with both hands — one holding the vision, one firmly on the earth."
        ),
        "strengths": (
            "Visionary thinking combined with practical execution capacity — the rarest combination in any human endeavour. "
            "Extraordinary organisational intelligence that creates lasting systems. Inspiring leadership at civilisational scale. "
            "Discipline and determination that sustains long-term impact. "
            "These gifts reshape history when wielded with humility, ethical clarity, and collaborative spirit."
        ),
        "weaknesses": (
            "Perfectionism and an impossibly high personal standard that creates constant internal pressure. "
            "Difficulty delegating — believing only you can execute the vision correctly. "
            "Burnout from carrying too much alone without adequate support or rest. "
            "Ethical drift under pressure when the scale of the mission justifies cutting corners in your mind. "
            "Remedy: systematic delegation, mandatory quarterly retreats, ethical accountability partner, and daily perspective practice."
        ),
        "chakra": (
            "Full chakra alignment — from Root (material foundation) to Crown (cosmic vision) operating in integrated sequence. "
            "The Master Builder requires all energy centres functioning coherently rather than any single one dominating. "
            "Activation practice: sequential chakra meditation from root to crown each morning — 5 breaths per chakra. "
            "Supportive crystals: Emerald (ethical vision), Gold (material manifestation), Selenite (divine alignment)."
        ),
    },
    33: {
        "title": "The Master Teacher",
        "personality": (
            "Master Number 33 is the highest vibrational master number — the embodiment of compassionate teaching, healing through love, "
            "and the courage to be a living demonstration of what it means to serve selflessly. "
            "You were born to heal, teach, and uplift — not through personal authority but through genuine unconditional love. "
            "Your presence itself is often felt as calming, reassuring, and uplifting before you speak a word. "
            "The challenge of 33 is that the same enormous capacity for love that is your greatest gift can become your greatest depletion risk. "
            "You must learn that the most powerful teacher is first and always a devoted student of their own healing. "
            "You cannot sustainably pour from an empty vessel — self-care is not indulgence for a 33; it is your sacred discipline."
        ),
        "career": (
            "Your greatest fulfillment comes through work that directly transforms people's lives. "
            "Best fields: healing arts, spiritual direction, teaching, counselling, compassionate leadership, NGO work, "
            "writing that heals, and any role where your presence genuinely elevates others. "
            "Authentic teaching — sharing what you have actually lived and healed — is infinitely more powerful than expertise alone. "
            "Career lesson: establish sustainable structures around your service or the depletion will eventually silence the very voice that was meant to heal."
        ),
        "financial": (
            "Prosperity flows through authentic service and genuine teaching freely given from a full rather than empty vessel. "
            "Your risk: giving so abundantly that financial sustainability is neglected, creating a cycle of depletion followed by unavailability. "
            "Charge fairly for your gifts — financial health allows you to serve more people, not fewer. "
            "Establish clear financial boundaries as an act of spiritual maturity."
        ),
        "relationships": (
            "Relationships for Life Path 33 are healing experiences — for both people, when conscious. "
            "Your challenge: not confusing deep love with the obligation to fix, rescue, or transform your partner. "
            "Healthy love respects the other person's right to their own journey, including the painful parts. "
            "Best compatibility: partners of genuine spiritual depth and emotional maturity who understand that love includes boundaries."
        ),
        "marriage": (
            "Marriage at its highest is a spiritual partnership where both people are committed to mutual healing and growth. "
            "Your challenges: self-neglect, boundary dissolution, and attempting to heal your partner's wounds rather than walking alongside them. "
            "Quarterly solo retreats replenish the depth that sustains your capacity to love fully. "
            "Best partner numbers: those with genuine spiritual orientation and the emotional security to love a healer without becoming dependent."
        ),
        "health": (
            "Emotional exhaustion from over-giving is the primary health risk for Life Path 33. "
            "Vulnerable areas: heart, nervous system, adrenal glands, and immune function suppressed by chronic emotional over-extension. "
            "Mandatory self-healing practices — heart chakra meditation, quarterly retreats, regular creative expression, and strict energetic boundaries — "
            "are as essential as any professional commitment."
        ),
        "spiritual": (
            "Your entire life is a spiritual practice. Every interaction is an opportunity to teach through presence, not words. "
            "Heart chakra meditation with 'Om Mani Padme Hum', regular seva (selfless service), and quarterly retreat periods sustain your alignment. "
            "Self-healing is not separate from your mission — it is the prerequisite for everything else. "
            "Your soul's message: you came to demonstrate that love in action — not love as an abstract ideal — is the most transformational force in existence."
        ),
        "strengths": (
            "Boundless compassion that meets others exactly where they are without judgement. "
            "Healing presence that transforms environments and people simply by being fully there. "
            "Inspired teaching that transmits understanding through lived experience. "
            "Capacity to love unconditionally while maintaining the dignity of genuine boundaries. "
            "These qualities create lasting change in the world when sustained through consistent self-care and wise boundary practice."
        ),
        "weaknesses": (
            "Martyrdom — giving everything and secretly resenting not being refilled. "
            "Boundary dissolution that leaves you depleted and eventually unavailable. "
            "Attempting to rescue others from experiences that are theirs to complete. "
            "Self-neglect rationalised as spiritual service. "
            "Remedy: quarterly retreats, daily self-healing practice, and the recognition that boundaries are the highest form of compassion."
        ),
        "chakra": (
            "Heart Chakra (Anahata) to Crown Chakra (Sahasrara) — the ascending path of love from personal to universal. "
            "Activation colour: emerald green (personal love) transitioning to violet (universal compassion) — visualise in sequence. "
            "Activation mantra: YAM (heart) then OM (crown) — 108 times each in ascending order. "
            "Supportive crystals: Rose Quartz (self-love), Green Tourmaline (healing), Selenite (divine grace)."
        ),
    },
}

NUMBER_REMEDIES = {
    1: ["Chant Om Suryaya Namah 108 times at sunrise on Sundays facing east — activates solar life force and leadership energy.",
        "Wear gold or copper jewellery; expose it to morning sunlight for 10 minutes on Sundays with a clear intention.",
        "Mirror affirmation each morning: 'I am worthy, capable, and born to lead.' Practise humility by helping someone after every success.",
        "Donate educational materials, food, or clothing to a child in need every Sunday — generosity opens abundance circuits.",
        "Build a 60-minute morning routine (exercise, nutrition, intention-setting) and maintain it for 40 consecutive days."],
    2: ["Offer water mixed with milk to the Moon on Monday nights, chanting Om Chandraya Namah 21 times — balances emotion and mind.",
        "Wear a pearl or moonstone set in silver on the left little finger, purified in milk before wearing.",
        "Journal three emotions nightly before sleep: what felt good, what was hard, and what you choose to release.",
        "Spend 30 minutes near water weekly — river, lake, or ocean — to restore emotional equilibrium.",
        "Practise active listening daily: give one person your full attention without offering advice — this is your most powerful relational medicine."],
    3: ["Chant the Gayatri Mantra 108 times on Thursdays wearing yellow — awakens knowledge, communication, and creative abundance.",
        "Spend 15 minutes daily on any creative act: writing, drawing, singing, or poetry — expression is your spiritual practice.",
        "Practise public speaking regularly, even in small settings — your voice is your most monetisable instrument.",
        "Donate educational materials to children in need — the gift of knowledge is the highest form of generosity for Life Path 3.",
        "Complete one creative project fully before beginning the next — this single habit transforms talent into legacy."],
    4: ["Perform one concrete community service act every Saturday, chanting Om Shanaischaraya Namah 108 times — clears karmic blocks.",
        "Place living green plants at your workspace; water and speak to them daily — grounds your energy symbolically and literally.",
        "Build a disciplined 60-minute morning routine (exercise, nutrition, intention) and maintain it for 40 consecutive days.",
        "Practise hip-opener and spinal-twist yoga three times weekly to develop the physical and symbolic flexibility your life requires.",
        "Walk barefoot on earth 20 minutes daily — 'earthing' reduces stress, improves sleep, and connects your root chakra to Earth's energy.",
        "Monthly: do one completely unplanned activity — this gently expands your comfort zone without forcing disruptive change."],
    5: ["Chant Om Budhaya Namah 108 times on Wednesdays — activates Mercury's clarity, communication, and purposeful freedom.",
        "Practise Anulom-Vilom and Bhastrika pranayama daily — these breath practices calm your restless nervous system and sharpen focus.",
        "Adopt one new conscious experience each month — new place, skill, or cuisine — channelling curiosity purposefully.",
        "Wear green or blue; emerald or green aventurine stabilises your high-frequency energy field.",
        "Commit to mastery in one chosen field for 12 months before pivoting — depth builds the reputation that sustains freedom."],
    6: ["Place fragrant flowers (especially roses) at home and chant Om Shukraya Namah 108 times every Friday — amplifies love and harmony.",
        "Keep Rose Quartz crystal in your bedroom or prayer space to heal the heart chakra and attract loving energy.",
        "Practise saying 'no' at least once per week to something that violates your boundaries — self-care is not selfishness.",
        "Heart chakra meditation: visualise green or pink light expanding from your heart outward; offer forgiveness to one person during this practice.",
        "Designate one day per week as a self-care day — music, rest, beauty, and gentle movement — this is your primary recharge ritual."],
    7: ["Meditate 20-30 minutes daily before dawn, focusing on breath or silently chanting OM — dawn hours are your most potent window.",
        "Practise one weekly full digital detox — no phone, TV, or social media — spend the day with a spiritual text or in nature.",
        "Place Amethyst or Lapis Lazuli crystals at your meditation space to activate the third eye chakra.",
        "Take regular solitary time in nature — mountains, forests, or riverbanks — nature is your deepest and most reliable teacher.",
        "Journal your thoughts, dreams, and intuitive impressions daily — your inner voice carries extraordinary wisdom that deserves documentation."],
    8: ["Donate 8 items or feed 8 people every Saturday, chanting Om Shanaischaraya Namah 108 times — ethical giving appeases Saturn and opens abundance.",
        "Wear Blue Sapphire only after consulting a qualified astrologer — when correctly aligned it brings discipline and material breakthrough.",
        "Maintain monthly financial discipline reviews: budget, expense tracking, ethical business audit, and long-term investment confirmation.",
        "Define clear work-life boundaries and honour them as strictly as any professional commitment — rest is strategic, not optional.",
        "Practise Karma Yoga: serve without expectation of return — power used in compassionate service multiplies rather than depletes."],
    9: ["Recite the Hanuman Chalisa every Tuesday and chant Om Ham Hanumate Namah — strength, service, and selflessness are activated.",
        "Practise forgiveness meditation regularly: mentally release each person who has caused pain with the phrase 'I forgive and I am free.'",
        "Donate unused clothing, objects, and resources to those in need — releasing the past physically liberates your soul energetically.",
        "Connect with an NGO, orphanage, elderly care facility, or community service organisation — seva is your soul's truest nourishment.",
        "Wear red and consider Red Coral gemstone for energy, courage, and the activation of your humanitarian mission."],
    11: ["Meditate 20+ minutes daily with Om Namah Shivaya or So Hum breath — daily practice is essential to balance your extraordinary sensitivity.",
        "Spend regular time in quiet natural settings; systematically reduce digital noise from your daily environment.",
        "Avoid highly stimulating social situations after evening hours — protect your energy field as your most valuable asset.",
        "Journal your spiritual experiences, intuitive impressions, and symbolic dreams — your inner channel is genuinely prophetic.",
        "Wear silver jewellery; moonstone or amethyst crystals transform raw sensitivity into structured spiritual energy."],
    22: ["Break large visions into small weekly milestones; schedule mandatory rest periods between major project phases.",
        "Practise deliberate delegation — trusting others to execute the details is wisdom, not weakness.",
        "Conduct quarterly ethical reviews of all projects and relationships — ensure all activity aligns with your original mission.",
        "Maintain daily meditation and pranayama to preserve mental clarity under the immense pressure you habitually carry.",
        "Wear gold or emerald; these gemstones support large-scale building, legacy creation, and ethical long-term success."],
    33: ["Practise heart chakra meditation daily, visualising green or pink light expanding from your heart, with Om Mani Padme Hum chant.",
        "Heal yourself first, then serve others — a depleted teacher cannot transmit healing; self-care is your highest professional obligation.",
        "Take quarterly solo retreats — solitude, reflection, reconnection with your deepest purpose, and genuine soul restoration.",
        "Wear Ruby or Pink Tourmaline to strengthen compassion, self-love, and healing energy.",
        "Establish clear energetic and professional boundaries — you came to be love's example, not its martyred servant."],
}

DESTINY_SNIPPETS = {
    1: ("Your name vibrates with the energy of leadership, new beginnings, and independent authority. "
        "You were born to initiate — to start movements, organisations, or ideas that others then follow. "
        "Career peaks in fields requiring decisive leadership, innovation, and entrepreneurial vision. "
        "Build your personal brand early — your name and reputation become your greatest long-term asset."),
    2: ("Your name carries the vibration of diplomacy, partnership, and emotional intelligence. "
        "You are here to unite, mediate, and create harmony wherever discord exists. "
        "Counselling, teaching, healthcare, and human relations are your natural domains of excellence. "
        "Collaboration consistently produces greater results for you than solo effort."),
    3: ("Your name radiates creative expression, joy, and the power to inspire through communication. "
        "You were born to share your inner world — through words, art, music, or storytelling — in ways that uplift others. "
        "Writing, media, teaching, and public speaking are where your destiny most clearly calls. "
        "Your voice, used consistently, is your most transformative gift."),
    4: ("Your name builds stable, lasting foundations wherever it is brought. "
        "You were born to construct — systems, structures, and institutions that stand the test of time. "
        "Engineering, finance, administration, and project mastery are your natural arenas. "
        "Certifications, specialised expertise, and disciplined consistency accelerate your destiny."),
    5: ("Your name seeks freedom, versatile experience, and the ability to communicate across all boundaries. "
        "You thrive in dynamic, fast-moving fields where adaptability and multi-cultural connection matter most. "
        "Marketing, sales, travel, media, and entrepreneurship align with your energetic signature. "
        "Change is not your enemy — it is your native element."),
    6: ("Your name nurtures, beautifies, and brings responsibility wherever it is spoken. "
        "Healthcare, education, counselling, hospitality, and the arts are your destiny domains. "
        "Your clients and students become like family; your reputation spreads through genuine care. "
        "Price your services fairly — your gift deserves to be compensated at the level it genuinely serves."),
    7: ("Your name seeks wisdom, analytical depth, and mastery of hidden knowledge. "
        "Research, science, psychology, spirituality, and specialised consulting are aligned with your calling. "
        "Develop deep expertise in one domain rather than general fluency across many. "
        "Your knowledge itself is your primary currency — invest in deepening it relentlessly."),
    8: ("Your name manifests power, wealth, and the karmic responsibility of ethical authority. "
        "Business, banking, corporate leadership, and large-scale project execution are your natural territory. "
        "Use power ethically and generously — this is the secret that sustains your material success permanently. "
        "After 30, independent ventures typically produce greater wealth and satisfaction than employment."),
    9: ("Your name completes cycles, radiates compassion, and carries the wisdom of universal service. "
        "Teaching, healing, humanitarian work, and global causes provide the deepest career satisfaction. "
        "You have the rare capacity to touch many lives meaningfully — sustainable service structures protect this gift. "
        "Your most fulfilling success will always be measured in lives changed, not assets accumulated."),
    11: ("Your name carries the Master Intuitive frequency — heightened sensitivity, visionary perception, and the ability to inspire at scale. "
         "Spiritual guidance, counselling, healing, and transformational leadership are your highest callings. "
         "Ground your inspiration in disciplined delivery or the vision never reaches the people it was meant to serve."),
    22: ("Your name vibrates at the Master Builder frequency — the capacity to manifest human-scale visions into material reality. "
         "Large organisations, international projects, and institutional leadership are aligned with your life's work. "
         "Rest and delegation are not optional luxuries — they are the infrastructure that sustains your legacy-scale mission."),
    33: ("Your name carries the Master Teacher vibration — healing through love, teaching through compassionate presence, and serving through selfless devotion. "
         "Spiritual guidance, healing arts, and compassionate service are your deepest vocational expressions. "
         "Heal yourself first with the same devotion you bring to others — a full vessel serves infinitely more than an empty one."),
}

SOUL_SNIPPETS = {
    1: ("Your soul craves originality, leadership, and the freedom to chart your own path without permission or precedent. "
        "When no one is watching, your heart dreams of building something entirely your own. "
        "Honour this by creating consistently — even in small ways — from your own authentic vision."),
    2: ("Your soul craves genuine love, deep peace, and emotional union that feels safe and reciprocal. "
        "You long for real connection — not surface interaction but the profound meeting of two inner worlds. "
        "Honour this by choosing relationships where your sensitivity is treasured rather than exploited."),
    3: ("Your soul craves joyful expression, beauty, and the freedom to create without apology. "
        "When you are making something — writing, singing, speaking, painting — your soul is most fully alive. "
        "Honour this by committing to a regular creative practice regardless of its commercial outcome."),
    4: ("Your soul craves security, order, and the deep satisfaction of building something that outlasts the effort. "
        "You feel most at peace when your environment is organised and your commitments are honoured. "
        "Honour this by building one solid foundation at a time rather than scattered effort across many directions."),
    5: ("Your soul craves freedom, variety, and the continuous expansion that comes from genuine new experience. "
        "Routine without variety is a kind of death for your spirit. "
        "Honour this by choosing careers, relationships, and lifestyles that include genuine space for exploration."),
    6: ("Your soul craves love in action — nurturing, creating beauty, and experiencing the deep satisfaction of making someone's life better. "
        "Service is your language of love. "
        "Honour this by giving generously — and with equal generosity to yourself."),
    7: ("Your soul craves truth, solitude, and the inner life that reveals what surface reality conceals. "
        "Silence is not emptiness for you — it is where the deepest knowing lives. "
        "Honour this by protecting daily solitude as a non-negotiable condition of your wellbeing."),
    8: ("Your soul craves influence, achievement, and the mastery of material reality through disciplined effort. "
        "Power used ethically is genuinely your calling — not an ego indulgence. "
        "Honour this by building with both ambition and integrity simultaneously, never sacrificing one for the other."),
    9: ("Your soul craves to heal, inspire, and serve something larger than personal gain. "
        "Universal themes — justice, compassion, creativity, and forgiveness — resonate at the deepest level of your being. "
        "Honour this by finding your specific form of service and committing to it with sustainable boundaries."),
}

PERSONALITY_SNIPPETS = {
    1: ("Others perceive you as confident, bold, self-reliant, and someone who naturally takes charge of any situation. "
        "You radiate authority even in casual settings, and people often turn to you first when a decision needs to be made. "
        "At your best, you inspire and elevate the people around you through your fearless example."),
    2: ("Others perceive you as gentle, genuinely caring, cooperative, and deeply trustworthy. "
        "People feel safe bringing their difficulties to you because they sense — correctly — that you will listen without judgement. "
        "At your best, you create harmony and connection that binds communities together."),
    3: ("Others perceive you as vibrant, charming, witty, and endlessly entertaining. "
        "You light up rooms and leave people feeling energised and more optimistic simply from spending time with you. "
        "At your best, your creativity and communication inspire others to express their own authentic voice."),
    4: ("Others perceive you as reliable, serious, thorough, and the kind of person who can be trusted completely with something that matters. "
        "When people need something done properly and permanently, they call on you. "
        "At your best, you are the foundation that gives everyone around you the stability to grow."),
    5: ("Others perceive you as dynamic, versatile, quick-witted, and unpredictably interesting. "
        "You bring excitement and fresh perspective to any situation, and people find you genuinely difficult to categorise or forget. "
        "At your best, your adaptability and courage inspire others to embrace change rather than fear it."),
    6: ("Others perceive you as caring, responsible, warmly present, and the kind of person who makes every space feel more like home. "
        "People seek your company when they need to feel genuinely cared for and understood. "
        "At your best, your nurturing presence creates healing and harmony wherever you are."),
    7: ("Others perceive you as mysterious, profoundly intelligent, and quietly observant in a way that sees through surface appearances. "
        "People sense an inner depth that they may not fully understand but instinctively respect. "
        "At your best, your wisdom illuminates questions others don't even know to ask."),
    8: ("Others perceive you as powerful, ambitious, commanding, and someone capable of making things happen at scale. "
        "Your presence in a room is immediately felt, and people either gravitate toward your authority or are challenged by it. "
        "At your best, your power becomes a force for genuine positive change in the lives it touches."),
    9: ("Others perceive you as wise, generous, idealistic, and carrying a sense of universal compassion that few possess. "
        "People feel uplifted in your presence — as though their struggles have larger meaning when seen through your eyes. "
        "At your best, you embody the possibility that one person's love can genuinely change the world."),
}

MISSING_NUMBER_REMEDIES = {
    1: "Missing 1 calls for developing self-confidence and independent decision-making. Lead in small daily choices. Affirm: 'I am worthy to direct my own life.'",
    2: "Missing 2 requires cultivating patience, genuine cooperation, and emotional diplomacy. Practise listening fully without offering solutions.",
    3: "Missing 3 invites creative expression and joyful communication. Sing, write, speak affirmations aloud daily to activate this energy.",
    4: "Missing 4 asks for structure — daily routines, organised spaces, and tracked finances. Grounding creates the stability your chart seeks.",
    5: "Missing 5 welcomes healthy change, conscious travel, and adaptive thinking. New experiences in small doses restore balance.",
    6: "Missing 6 emphasises home harmony, family healing, and beauty. Nurture your living space and your closest relationships deliberately.",
    7: "Missing 7 points toward spiritual study and regular solitude. Daily meditation and sacred reading awaken your inner wisdom.",
    8: "Missing 8 highlights financial discipline and ethical power. Track income and expenses and practise fair, boundaried leadership.",
    9: "Missing 9 teaches compassionate release and completion. Volunteer, practise forgiveness, and consciously close unfinished emotional cycles.",
}


def _get_data(number: int) -> dict:
    """Resolve life path data with fallback reduction."""
    if number in LIFE_PATH_DATA:
        return LIFE_PATH_DATA[number]
    reduced = number
    while reduced > 9:
        reduced = sum(int(d) for d in str(reduced))
    return LIFE_PATH_DATA.get(reduced, LIFE_PATH_DATA[9])


def get_life_path_interpretation(number: int) -> dict:
    return _get_data(number)


def get_full_interpretation(numerology: dict) -> dict:
    """Complete interpretation package for report."""
    lp = numerology["life_path"]
    life = get_life_path_interpretation(lp)
    destiny_n = numerology["destiny"]
    soul_n = numerology["soul"]
    pers_n = numerology["personality"]

    return {
        "life_path": life,
        "destiny_insight": DESTINY_SNIPPETS.get(
            destiny_n, DESTINY_SNIPPETS.get(destiny_n if destiny_n <= 9 else 9, "")
        ),
        "soul_insight": SOUL_SNIPPETS.get(soul_n, SOUL_SNIPPETS.get(min(soul_n, 9), "")),
        "personality_insight": PERSONALITY_SNIPPETS.get(
            pers_n, PERSONALITY_SNIPPETS.get(min(pers_n, 9), "")
        ),
        "lucky_days": numerology.get("lucky_days", []),
        "lucky_colors": numerology.get("lucky_colors", []),
        "lucky_numbers": numerology.get("lucky_numbers", []),
    }


def get_remedies(life_path: int, missing_numbers: list = None) -> list:
    """Combined remedies from life path and missing Lo Shu digits."""
    remedies = list(NUMBER_REMEDIES.get(life_path, NUMBER_REMEDIES[9]))
    if missing_numbers:
        for n in missing_numbers[:3]:
            if n in MISSING_NUMBER_REMEDIES:
                remedies.append(MISSING_NUMBER_REMEDIES[n])
    return remedies


def get_final_spiritual_message(life_path: int, full_name: str) -> str:
    """Closing blessing — expanded deterministic template."""
    data = _get_data(life_path)
    return (
        f"Beloved {full_name}, your Life Path {life_path} — {data['title']} — is not an accident. "
        f"The cosmos encoded your exact soul frequency into the moment of your birth with deliberate purpose. "
        f"You carry the gifts of {data.get('strengths', 'wisdom, courage, and compassion')}, and the invitation to transform "
        f"{data.get('weaknesses', 'your challenges')} into fuel for your highest expression. "
        f"Your spiritual path — {data.get('spiritual', 'aligned action and inner wisdom')} — is the compass that never deceives. "
        f"Walk it with consistency, humility, and the unshakeable faith that every step forward, however small, is heard and answered. "
        f"The universe does not support the comfortable — it supports the courageous. "
        f"May your days ahead be filled with clarity of purpose, depth of love, abundance earned through authentic service, "
        f"and the quiet inner peace that only comes from living true to your soul. "
        f"You are seen. You are guided. You are exactly where you are meant to be. "
        f"— Astro Aacharya ✦"
    )


def get_destiny_interpretation(number: int) -> dict:
    try:
        data = LIFE_PATH_DATA.get(number, LIFE_PATH_DATA.get(number if number <= 9 else 9, {}))
    except Exception:
        data = {}
    return {
        "summary": DESTINY_SNIPPETS.get(number, ""),
        "strengths": (data.get("strengths") if isinstance(data.get("strengths"), (list, tuple)) else [data.get("strengths")]) if data else [],
        "weaknesses": (data.get("weaknesses") if isinstance(data.get("weaknesses"), (list, tuple)) else [data.get("weaknesses")]) if data else [],
        "business_advice": data.get("career", ""),
        "opportunities": data.get("strengths", []),
    }


def get_soul_interpretation(number: int) -> dict:
    return {
        "summary": SOUL_SNIPPETS.get(number, ""),
        "relationship_needs": ["Emotional security", "Mutual respect"] if number else [],
        "ideal_partner": "Someone who balances your core needs",
        "spiritual_path": f"Practice centred on {SOUL_SNIPPETS.get(number, '')[:80]}",
    }


def get_personality_interpretation(number: int) -> dict:
    return {
        "summary": PERSONALITY_SNIPPETS.get(number, ""),
        "strengths": [PERSONALITY_SNIPPETS.get(number, "")],
        "weaknesses": [],
        "entrepreneurial_traits": ["initiative", "networking"] if number in (1, 3, 5, 8) else [],
        "compatibility": [],
    }


def get_maturity_interpretation(number: int) -> dict:
    data = _get_data(number)
    return {
        "summary": (f"As you mature into your Life Path {number} energy — {data.get('title', '')} — "
                    f"your gifts of {data.get('strengths', 'wisdom and clarity')} deepen. "
                    f"The lessons around {data.get('weaknesses', 'balance')} become less frequent as mastery grows. "
                    f"After 35 your maturity number activates fully, bringing the harvest of every seed planted in your earlier years."),
        "advice": NUMBER_REMEDIES.get(number, []),
    }


def get_personal_year_interpretation(year_number: int) -> dict:
    return {
        "year_number": year_number,
        "theme": f"Personal Year {year_number}",
        "advice": f"Focus on {('stability and patience' if year_number in (2, 4, 8) else 'growth, new beginnings, and bold forward movement')}",
        "luck": "Building" if year_number in (1, 3, 5) else "Consolidating",
        "focus_areas": ["career", "relationships"] if year_number else [],
    }


def get_loshu_interpretation(grid: dict) -> str:
    if not grid:
        return "Lo Shu analysis unavailable"
    missing = [str(k) for k, v in grid.items() if v == 0]
    if missing:
        return (f"Missing numbers {', '.join(missing)} in your Lo Shu Grid indicate areas of soul development this lifetime. "
                f"These absences are not deficiencies — they are the specific lessons your soul chose to master. "
                f"Targeted remedies for these numbers accelerate your growth and restore energetic balance.")
    return ("Your Lo Shu Grid is fully populated — a rare and auspicious configuration. "
            "You carry the complete vibrational spectrum within your birth date, giving you access to all nine energy frequencies. "
            "The deeper work is in harmonising the numbers rather than activating absent ones.")
