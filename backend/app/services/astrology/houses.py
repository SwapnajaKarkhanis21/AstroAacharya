"""
English house data — significations and analysis in English.
"""
from typing import Dict, Any, List


_HOUSE_SIGNIFICATIONS = {
    1:  "Self, personality, physical appearance, health, lagna",
    2:  "Wealth, family, speech, accumulated assets, food",
    3:  "Communication, siblings, courage, short travels, writing",
    4:  "Home, mother, property, vehicles, education, mental peace",
    5:  "Children, creativity, romance, speculation, intelligence",
    6:  "Disease, enemies, debts, service, obstacles, competition",
    7:  "Partnership, marriage, business, foreign travel, relationships",
    8:  "Longevity, inheritance, sudden gains, occult, transformation",
    9:  "Fortune, higher education, spirituality, father, dharma",
    10: "Career, fame, authority, government, achievements, social status",
    11: "Gains, social network, elder siblings, fulfilment, friends",
    12: "Losses, expenses, foreign lands, liberation, isolation, hospital",
}

_HOUSE_DETAILED: Dict[int, List[str]] = {
    1: [
        "The First House is the mirror of your entire existence",
        "Represents your physical body, personality and outward appearance",
        "The rising sign at birth — the Lagna — falls in this house",
        "Determines how you navigate and move through life",
        "Physical health, vitality and overall life force are seen here",
        "Childhood experiences and the influence of your earliest years",
        "Self-confidence and the beliefs you hold about yourself",
        "Health indicators for the head, brain and face",
        "The capacity to make independent decisions and stand on your own",
        "Your world view and overall perspective on life",
        "Social identity and the image others hold of you",
        "Destiny and the overall direction of your life path",
        "Longevity and the strength of your physical constitution",
        "Natural leadership qualities and the instinct to take initiative",
        "Your unique identity and what makes you distinctly yourself",
        "Innate talents and natural skills you were born with",
        "Mental resilience and the strength to face adversity",
        "Self-respect, self-worth and awareness of your own value",
        "The starting point of karma and your primary life purpose",
        "The strengths and limitations of your overall personality",
    ],
    2: [
        "The Second House governs wealth, assets and financial security",
        "Represents family, lineage and ancestral traditions",
        "Speech, communication style and linguistic abilities",
        "Food habits, diet and relationship with nourishment",
        "Accumulated wealth, savings and financial reserves",
        "Health indicators for the eyes, face and mouth area",
        "Early education and family values instilled in childhood",
        "Memory, personal history and emotional inventory",
        "Relationships with close relatives and extended family",
        "Negotiation skills and the ability to communicate in business",
        "Health of the teeth, throat and neck region",
        "Jewellery, valuables and moveable personal assets",
        "Financial stability and long-term economic security",
        "Ancestral property and inherited family wealth",
        "Business acumen and sources of income",
        "Awareness of your own worth and self-esteem",
        "Personal values, ethics and moral principles",
        "Promises made to others and the ability to honour commitments",
        "Family support systems and emotional foundations",
        "Appetite for financial risk and capacity for investment",
    ],
    3: [
        "The Third House governs communication, courage and close bonds",
        "Relationship with siblings, especially younger ones",
        "Writing, journalism, blogging and creative expression through words",
        "Short trips, local travel and nearby excursions",
        "Neighbours and connections with people in the immediate environment",
        "Health of the hands, shoulders, lungs and respiratory system",
        "Mental agility, curiosity and the desire to learn new things",
        "Internet, social media and digital communication",
        "Business acumen, entrepreneurial skills and commercial instinct",
        "Primary and secondary education",
        "Art, music and creative forms of self-expression",
        "Courage, boldness and the desire to explore new paths",
        "Mental fortitude and the strength to face challenges",
        "Contracts, documents and written transactions",
        "Training, skill-building and professional development",
        "Oratory, public speaking and the art of persuasion",
        "A spirit of helpfulness and service in daily life",
        "Skill development and career advancement",
        "Friends, acquaintances and your social circle",
        "Spiritual courage and the drive for inner exploration",
    ],
    4: [
        "The Fourth House governs home, family and emotional roots",
        "Represents the mother and all aspects of maternal love",
        "Immovable property, land, farmland and real estate",
        "Childhood, the home environment and family upbringing",
        "Vehicles, modes of transport and related transactions",
        "Mental peace, inner happiness and emotional security",
        "Health of the chest, heart and digestive system",
        "Patriotism, connection to the motherland and native culture",
        "Water bodies, wells, farmland and natural resources",
        "Conditions of later life and retirement",
        "Academic life and experiences during the student years",
        "Spiritual contentment and deep inner satisfaction",
        "Family heritage and traditional values passed down through generations",
        "Stability and peace found toward the end of life",
        "Home construction, renovation and interior decoration",
        "The mother's health and the quality of your bond with her",
        "Emotional stability and tranquillity of the mind",
        "Public reputation and social acceptance",
        "Relocation, migration and settling in a new place",
        "Hidden knowledge and the source of inner strength",
    ],
    5: [
        "The Fifth House governs creativity, love and intelligence",
        "Represents children and all aspects of parenthood",
        "Romance, love affairs and intimate romantic relationships",
        "Creativity, art, performance and artistic self-expression",
        "Speculation, investment and the outcomes of risk-taking",
        "High intelligence, logical thinking and academic progress",
        "Entertainment, sports, competition and the pursuit of joy",
        "Merit accumulated in past lives and spiritual heritage",
        "Joy and knowledge gained through spiritual practice",
        "Health of the stomach, digestive system and heart",
        "Students, disciples and those whom you guide or mentor",
        "Mantras, tantric practices and spiritual disciplines",
        "Government support, political opportunities and royal favour",
        "First love, romantic beginnings and youthful romantic experiences",
        "Research, new ideas and innovative discoveries",
        "Theatre, film, literature and cultural pursuits",
        "Lucky opportunities and unexpected success",
        "Spiritual faith and religious conviction",
        "Children's education and their future prospects",
        "The courage to present your talents before the world",
    ],
    6: [
        "The Sixth House governs challenges, service and health",
        "Physical illness, immune strength and medical treatment",
        "Enemies, adversaries and hidden opponents",
        "Debts, legal disputes and financial liabilities",
        "Employment, service, daily work and personal routines",
        "Employees, subordinates and workplace colleagues",
        "Animals, pets and relationship with smaller living beings",
        "Hygiene, dietary discipline and lifestyle habits",
        "Competition, examinations and successfully overcoming challenges",
        "Health of the stomach, intestines and digestive system",
        "Work done in a spirit of service and sense of duty",
        "Professional competition and marketplace challenges",
        "Insurance, legal protection and financial safeguards",
        "Maternal uncles and relationships with mother's brothers",
        "Decisions related to diet and nutritional choices",
        "Managing mental stress, fatigue and life's hardships",
        "Social service, volunteer work and charitable giving",
        "Strict discipline in spiritual practice",
        "Learning from adversity and difficult life circumstances",
        "Endurance, patience and the strength to emerge from crises",
    ],
    7: [
        "The Seventh House governs partnership, marriage and public life",
        "Spouse, marriage and long-term romantic relationships",
        "Business partnerships, contracts and joint ventures",
        "Foreign travel, emigration and international dealings",
        "Public life, social recognition and popularity",
        "Open enemies, rivals and legal opponents",
        "Health of the kidneys, bladder and reproductive system",
        "Trade, commerce and entrepreneurship",
        "Harmony, compromise and diplomacy with others",
        "The social and financial standing of the life partner",
        "The possibility of a second marriage or new partnership",
        "Public relations, mass communication and media",
        "Contracts, documents and legal transactions",
        "A sense of social justice and ethical awareness",
        "Happiness and prosperity derived from married life",
        "Mutual trust and honesty within a partnership",
        "Relationship with the spouse's family",
        "Stability and companionship found in the later stages of life",
        "Social contracts and political alliances",
        "Public reputation and social influence",
    ],
    8: [
        "The Eighth House governs transformation, mystery and spiritual depth",
        "Longevity, lifespan and matters relating to death",
        "Inheritance, others' wealth and sudden financial gains",
        "Occult sciences, mysticism and spiritual powers",
        "The spouse's wealth and financial position",
        "Surgery, illness and sudden physical changes",
        "The reproductive system, sexual life and hidden organs",
        "Life after death, reincarnation and spiritual transformation",
        "Research, deep study and esoteric knowledge",
        "Psychology, the subconscious mind and emotional depth",
        "Financial crises, bankruptcy and sudden losses",
        "Insurance, pension and income dependent on others",
        "Accidents, danger and life-threatening situations",
        "Hidden enemies, conspiracies and invisible opposition",
        "Resurrection and renewal following major life crises",
        "Encounters with magic, supernatural forces and paranormal phenomena",
        "Mining, underground resources and deep hidden matters",
        "Relationship with in-laws and the spouse's family",
        "Deep emotions, intense experiences and inner psychological power",
        "Spiritual awakening and the ascent of the soul",
    ],
    9: [
        "The Ninth House governs fortune, religion and higher knowledge",
        "Father, guru and spiritual mentors and guides",
        "Higher education, postgraduate studies and research",
        "Long journeys, pilgrimages and experiences abroad",
        "Religion, faith, spirituality and philosophy",
        "Luck, fortune and auspicious opportunities in life",
        "Law, justice and ethical values",
        "Publishing, editing and the dissemination of knowledge",
        "Health of the thighs, hips and nervous system",
        "The guru-disciple tradition and the inheritance of wisdom",
        "Foreign languages, cultures and international relations",
        "The father's blessings and the merit of ancestors",
        "Religious institutions, temples and spiritual places",
        "Books, scriptures and the wealth of knowledge",
        "Adherence to ethical dharma and social values",
        "Distant relatives, paternal aunts and uncles",
        "Intuition, prophetic vision and spiritual insight",
        "The journey of seeking the meaning of life",
        "Philanthropy, charitable giving and social responsibility",
        "The soul's highest purpose and life mission",
    ],
    10: [
        "The Tenth House governs karma, success and social standing",
        "Profession, employment, career and professional advancement",
        "Social prestige, honour and one's place in public consciousness",
        "Government, administration and relationships with authorities",
        "One of the parents — typically the father in Vedic tradition",
        "Public life, politics and leadership",
        "Health of the knees, joints and bones",
        "Awards, recognition and professional honours",
        "Entrepreneurship, trade and building one's own enterprise",
        "Fame at national or international level",
        "Superiors, bosses and authoritative figures in one's life",
        "Professional ethics and honesty in one's work",
        "Public service and work done for the benefit of society",
        "Brand, identity and professional image",
        "Key milestones in a career and moments of great achievement",
        "Experience, expertise and professional growth over time",
        "The workplace environment and organisational culture",
        "Long-term professional goals and their fulfilment",
        "The capacity to create positive change in society",
        "Legacy and achievements that endure beyond one's lifetime",
    ],
    11: [
        "The Eleventh House governs gains, friendships and the fulfilment of desires",
        "Financial gains, new income streams and material prosperity",
        "Friends, social circles and colleagues",
        "Elder siblings and relationships with them",
        "Fulfilment of wishes, realisation of dreams and achievement of goals",
        "Social organisations, groups and community initiatives",
        "Technical knowledge, the internet and modern technology",
        "Humanitarian values, equality and social justice",
        "Health of the calves, ankles and circulatory system",
        "Business profits, commercial growth and success",
        "Political connections and friendships with influential people",
        "Online networks, social media and digital communities",
        "Old friends, childhood bonds and long-lasting friendships",
        "Benefits from abroad and international opportunities",
        "Returns from investment and unexpected financial windfalls",
        "Contribution to society and a role in social transformation",
        "Clubs, associations and professional organisations",
        "Future plans and long-term aspirations",
        "The fulfilment of one's highest dreams and life ambitions",
        "Kindred spirits and connection with like-minded individuals",
    ],
    12: [
        "The Twelfth House governs liberation, solitude and spiritual freedom",
        "Financial expenditure, losses and unnecessary outgoings",
        "Foreign lands, long-distance travel and living abroad",
        "Connection with hospitals, prisons or places of confinement",
        "The subconscious mind, dreams and contact with invisible realms",
        "Spiritual practice, meditation and mystical experiences",
        "Solitude, silence and the desire to withdraw from the world",
        "Health of the feet, soles and the immune system",
        "Hidden enemies, conspiracies and harm done behind one's back",
        "Intimate life, pleasures of the bedroom and private affairs",
        "Charity, altruism and selfless service to others",
        "Addiction, escapism and the tendency to avoid reality",
        "Residence in a prison, ashram or hospital",
        "Accumulated karma from past lives and karmic debts",
        "Gains and benefits derived from foreign countries",
        "Nocturnal life, night-time activities and late-night waking",
        "Detachment from the material world and the search for the self",
        "Solitude and inner peace in the final stages of life",
        "Surrender, dissolution of the ego and submission to divine will",
        "Preparation for the next life and the path of spiritual ascension",
    ],
}

_SIGNS_EN = ["Aries","Taurus","Gemini","Cancer","Leo","Virgo",
             "Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"]

_SIGN_RULERS = {
    "Aries":"Mars","Taurus":"Venus","Gemini":"Mercury","Cancer":"Moon",
    "Leo":"Sun","Virgo":"Mercury","Libra":"Venus","Scorpio":"Mars",
    "Sagittarius":"Jupiter","Capricorn":"Saturn","Aquarius":"Saturn","Pisces":"Jupiter",
}


def calculate_houses(birth_date: str, birth_time: str,
                      latitude: float, longitude: float) -> Dict[str, Any]:
    """
    Calculate 12 houses using equal-house system from the correctly computed
    Vedic Lagna (VedicChart engine — Lahiri ayanamsha).
    """
    try:
        from backend.app.services.astrology.vedic_engine import VedicChart
        chart = VedicChart(birth_date, birth_time,
                           latitude or 20.59, longitude or 78.96)
        raw_houses = chart.houses

        houses: Dict[str, Dict[str, Any]] = {}
        for key, h in raw_houses.items():
            n        = h["number"]
            sign_en  = h["sign"]
            ruler_en = h["ruler"]
            degree   = h["degree"]
            houses[key] = {
                "number":        n,
                "sign":          sign_en,
                "degree":        degree,
                "ruler":         ruler_en,
                "signification": _HOUSE_SIGNIFICATIONS.get(n, ""),
                "details":       _HOUSE_DETAILED.get(n, []),
            }

        return {
            "houses":               houses,
            "house_analysis":       _analyze_houses(houses),
            "house_significations": _get_house_significations(),
        }
    except Exception as e:
        return {"houses": {}, "house_analysis": {}, "house_significations": {}, "error": str(e)}


def _analyze_houses(houses: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    analysis = {}
    for key, h in houses.items():
        n      = h["number"]
        sign   = h["sign"]
        ruler  = h["ruler"]
        signif = h["signification"]
        details = h.get("details", [])
        analysis[key] = {
            "summary": (
                f"House {n} in {sign} (ruled by {ruler}) "
                f"influences {signif}."
            ),
            "details": details,
        }
    return analysis


def _get_house_significations() -> Dict[str, Dict[str, Any]]:
    return {
        f"House_{n}": {
            "name":          f"House {n}",
            "signification": _HOUSE_SIGNIFICATIONS.get(n, ""),
            "details":       _HOUSE_DETAILED.get(n, []),
        }
        for n in range(1, 13)
    }


def _get_house_ruler(sign: str) -> str:
    return _SIGN_RULERS.get(sign, "Unknown")


def _get_house_signification(house_num: int) -> str:
    return _HOUSE_SIGNIFICATIONS.get(house_num, "")
