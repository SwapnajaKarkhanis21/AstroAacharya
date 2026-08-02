from typing import Dict, Any, List


_PLANET_NATURE = {
    "Sun":     "Soul, vitality, father, authority, self-identity",
    "Moon":    "Mind, emotions, mother, intuition, mental peace",
    "Mars":    "Energy, courage, action, ambition, valour",
    "Mercury": "Communication, intelligence, speech, commerce, education",
    "Jupiter": "Wisdom, expansion, fortune, guru, spirituality",
    "Venus":   "Love, beauty, relationships, art, pleasure",
    "Saturn":  "Discipline, karma, limitations, hard work, justice",
    "Rahu":    "Desires, obsession, materialism, ambition, illusion",
    "Ketu":    "Spirituality, detachment, liberation, intuition, past life",
}

_PLANET_DETAILS: Dict[str, List[str]] = {
    "Sun": [
        "The Sun is the king of the nine planets and the planet of the soul",
        "It represents the individual's true identity, ego and life purpose",
        "It shows the relationship with the father, paternal figures and authority",
        "It influences career, reputation and public life",
        "In health it is associated with the heart, eyes and bones",
        "A strong Sun bestows self-confidence, leadership and independence",
        "An afflicted Sun can bring ego issues, health problems and tension with the father",
        "Sunday is the day of the Sun",
        "Ruby (Manik) is the gemstone of the Sun",
        "Om Suryaya Namah is the mantra of the Sun",
        "The Sun is exalted in Aries and debilitated in Libra",
        "Leo is the Sun's own sign (Mooltrikon)",
        "The Sun's Mahadasha lasts 6 years",
        "Offering water to the rising Sun and practising Surya Namaskar strengthens it",
        "The Sun is the source of light, warmth and life",
        "It is associated with royalty, power and governance",
        "It is the source of inner strength and mental fortitude",
        "Surya Namaskar is the finest physical practice dedicated to the Sun",
        "The Sun's blessings bring light, direction and purpose to life",
        "The Sun's highest expression is to lead with integrity and inspire others",
    ],
    "Moon": [
        "The Moon is the ruler of the mind, emotions and the subconscious",
        "It governs the mother, maternal love and nurturing",
        "It represents emotional health, mental state and the inner world",
        "Memory, imagination and dreams are all connected to the Moon",
        "It is associated with water, oceans, fluids and natural cycles",
        "A strong Moon bestows mental peace, popularity and emotional stability",
        "A weak Moon can cause mental unrest, depression and problems with the mother",
        "Monday is the day of the Moon",
        "Pearl (Moti) is the gemstone of the Moon",
        "Om Somaya Namah is the mantra of the Moon",
        "The Moon is exalted in Taurus and debilitated in Scorpio",
        "Cancer is the Moon's own sign",
        "The Moon's Mahadasha lasts 10 years",
        "The Moon is the fastest-moving planet, changing signs every 2.5 days",
        "Full Moon and New Moon are the times of greatest lunar influence",
        "Moon-related ailments are often mental and emotional in nature",
        "White foods, rice and dairy products are dear to the Moon",
        "Shiva abhishek and Monday fasting strengthen the Moon",
        "The Moon is linked to public sentiment, collective emotion and social bonds",
        "Your Moon sign is the window to your inner emotional world",
    ],
    "Mars": [
        "Mars is the planet of energy, courage, ambition and decisive action",
        "It is associated with brothers, soldiers, competitors and dynamic individuals",
        "It governs physical strength, sports, warfare and defence",
        "It is connected to land, property, vehicles and fire",
        "In health it relates to blood, muscles and haemoglobin",
        "A strong Mars bestows courage, leadership, real estate gains and physical power",
        "An afflicted Mars can bring aggression, accidents, Mangal Dosha and surgery",
        "Tuesday is the day of Mars",
        "Red Coral (Moonga) is the gemstone of Mars",
        "Om Am Angarakaya Namah is the mantra of Mars",
        "Mars is exalted in Capricorn and debilitated in Cancer",
        "Aries and Scorpio are Mars' own signs",
        "Mars' Mahadasha lasts 7 years",
        "Hanuman puja and Tuesday fasting strengthen Mars",
        "Mars' intense energy, when channelled correctly, produces great achievement",
        "Mars gives you the strength to face daily challenges with courage",
        "The military, police, surgeons and athletes are associated with Mars",
        "Mars awakens the warrior within you",
        "Red colour, red lentils and copper are connected to Mars",
        "Mars' highest expression is fearless, ethical and purposeful action",
    ],
    "Mercury": [
        "Mercury is the planet of communication, intelligence, education and commerce",
        "It is the planet of writers, speakers, traders and students",
        "Language, mathematics, logic and analysis are all Mercury's domain",
        "Short journeys, correspondence and messaging are connected to Mercury",
        "In health it governs the skin, nervous system and respiratory tract",
        "A strong Mercury bestows excellent communication, business success and a sharp intellect",
        "An afflicted Mercury can bring speech problems, mental anxiety and business obstacles",
        "Wednesday is the day of Mercury",
        "Emerald (Panna) is the gemstone of Mercury",
        "Om Bum Budhaya Namah is the mantra of Mercury",
        "Mercury is exalted in Virgo and debilitated in Pisces",
        "Gemini and Virgo are Mercury's own signs",
        "Mercury's Mahadasha lasts 17 years",
        "Mercury is a fast-moving planet that stays close to the Sun",
        "Ganesha puja and Wednesday fasting strengthen Mercury",
        "Mercury retrograde brings challenges in communication and contracts",
        "Mercury represents your curiosity, love of learning and communication skills",
        "Green colour, mung dal and green leaves are associated with Mercury",
        "Mercury gives the ability to gather information and transform it into knowledge",
        "Mercury's highest expression is speaking and listening with wisdom",
    ],
    "Jupiter": [
        "Jupiter is the most auspicious of the nine planets",
        "It is the planet of wisdom, expansion, fortune, spirituality and prosperity",
        "It is connected to gurus, teachers, advisors and religious leaders",
        "Higher education, philosophy and dharma are Jupiter's domain",
        "In health it is associated with the liver, fat and bodily expansion",
        "A strong Jupiter bestows knowledge, wealth, good children and spiritual progress",
        "An afflicted Jupiter can bring excessive spending, ego and obstacles in religious matters",
        "Thursday is the day of Jupiter",
        "Yellow Sapphire (Pukhraj) is the gemstone of Jupiter",
        "Om Brim Brihaspathaye Namah is the mantra of Jupiter",
        "Jupiter is exalted in Cancer and debilitated in Capricorn",
        "Sagittarius and Pisces are Jupiter's own signs",
        "Jupiter's Mahadasha lasts 16 years",
        "Jupiter spends approximately one year in each sign",
        "Jupiter's blessings are considered the greatest gift in life",
        "Jupiter is associated with Lord Vishnu, Indra and Dattatreya",
        "Jupiter brings the arrival of true teachers and mentors into your life",
        "Yellow colour, chickpea dal and bananas are connected to Jupiter",
        "A strong Jupiter makes a person ethical, knowledgeable and wise",
        "Jupiter's highest expression is to impart wisdom and uplift others",
    ],
    "Venus": [
        "Venus is the planet of love, beauty, art, luxury and relationships",
        "It governs marriage, the life partner and romantic life",
        "Music, dance, painting and all creative arts are connected to Venus",
        "Material prosperity, luxuries and life's pleasures are associated with Venus",
        "In health it governs the kidneys, skin and reproductive system",
        "A strong Venus bestows beauty, love, artistic talent and material abundance",
        "An afflicted Venus can bring marital difficulties, sexual problems and financial extravagance",
        "Friday is the day of Venus",
        "Diamond (Heera) is the gemstone of Venus",
        "Om Shum Shukraya Namah is the mantra of Venus",
        "Venus is exalted in Pisces and debilitated in Virgo",
        "Taurus and Libra are Venus' own signs",
        "Venus' Mahadasha lasts 20 years",
        "Arts, beauty, fashion and entertainment are Venus-related professions",
        "Goddess Lakshmi has a close association with Venus",
        "White and pink colours, rice and sugar are connected to Venus",
        "Venus retrograde requires review and reflection in relationships",
        "Venus represents your aesthetic sensibility, artistic talent and capacity for love",
        "Venus' blessings bring love, joy and beauty into life",
        "Venus' highest expression is to bring delight to the world through beauty",
    ],
    "Saturn": [
        "Saturn is the planet of karma, discipline, justice, limits and long-term consequences",
        "It is associated with the elderly, labourers, servants and those who work hard",
        "It is the timekeeper — governing time, death and the inevitable fruits of karma",
        "In health it governs the bones, teeth, hair, skin and joints",
        "A strong Saturn bestows long-term success, discipline and spiritual maturity",
        "An afflicted Saturn brings delays, obstacles, hardship and depression",
        "Saturday is the day of Saturn",
        "Blue Sapphire (Neelam) is Saturn's gemstone — wear with great caution",
        "Om Sham Shanaishcharaya Namah is the mantra of Saturn",
        "Saturn is exalted in Libra and debilitated in Aries",
        "Capricorn and Aquarius are Saturn's own signs",
        "Saturn's Mahadasha lasts 19 years",
        "Saturn spends approximately two and a half years in each sign",
        "Sade Sati and Dhaiya are Saturn's major transit periods",
        "Offering oil at a Saturn temple and Saturday fasting please Saturn",
        "Black colour, sesame seeds, urad dal and iron are associated with Saturn",
        "Saturn is an extremely strict but just god — he never acts unjustly",
        "Saturn's trials are harsh, but those who pass through them emerge extraordinary",
        "Service to the needy, charity and humility please Saturn",
        "Saturn's highest expression is accepting karma's rightful outcome and moving forward",
    ],
    "Rahu": [
        "Rahu is a shadow planet associated with desires, ambitions and material attachment",
        "It governs illusion, confusion, sudden change and unexpected events",
        "Foreign lands, foreign cultures and unconventional paths are Rahu's domain",
        "Technology, media, politics and mass influence are connected to Rahu",
        "In health it is linked to poisons, electricity and chemicals",
        "A strong Rahu can bring unexpected success, foreign gains and great ambition",
        "An afflicted Rahu brings illusion, addiction, mental unrest and failure",
        "Wednesday and Saturday are associated with Rahu",
        "Hessonite (Gomed) is Rahu's gemstone",
        "Om Rahave Namah is Rahu's mantra",
        "Rahu's exaltation and debilitation are debated among scholars",
        "Rahu is always retrograde",
        "Rahu's Mahadasha lasts 18 years",
        "Rahu and Ketu are always in exactly opposite signs",
        "Rahu is the planet of opportunity — representing unfulfilled desires from past lives",
        "Dark navy blue and multi-coloured garments are associated with Rahu",
        "The serpent has a special connection with Rahu",
        "Nag Panchami puja and prayers for protection from snake bite pacify Rahu",
        "Rahu gives the power to fulfil grand ambitions but the path is always unexpected",
        "Rahu's highest expression is the union of ambition and wisdom",
    ],
    "Ketu": [
        "Ketu is a shadow planet governing spirituality, detachment and liberation",
        "It is connected to accumulated wisdom, skills and karma from past lives",
        "Mystical sciences, occult knowledge and spiritual practice are Ketu's domain",
        "It symbolises renunciation, sacrifice and detachment from material things",
        "In health it governs the nervous system, feet and skin disorders",
        "A strong Ketu bestows powerful intuition, spiritual gifts and deep wisdom",
        "An afflicted Ketu brings irrational fears, a sense of isolation and health issues",
        "Tuesday and Saturday are associated with Ketu",
        "Cat's Eye (Lahsuniya) is Ketu's gemstone",
        "Om Ketave Namah is Ketu's mantra",
        "Ketu is always retrograde",
        "Ketu's Mahadasha lasts 7 years",
        "Ketu is always in the opposite sign from Rahu — together they cause eclipses",
        "Lord Ganesha and Bhairava are associated with Ketu",
        "Ketu represents your past life experiences and innate talents",
        "Ketu's blessings guide the soul toward spiritual knowledge and liberation",
        "Smoky grey and dark colours are associated with Ketu",
        "Meditation, silence and solitude are the best ways to experience Ketu's energy",
        "Ketu invites you to seek inner peace beyond the noise of the world",
        "Ketu's highest expression is self-realisation transcending the material plane",
    ],
}


def calculate_planet_positions(birth_date: str, birth_time: str,
                               latitude: float, longitude: float) -> Dict[str, Any]:
    """
    Calculate Vedic (sidereal, Lahiri) planet positions using proper
    Jean Meeus astronomical algorithms.
    """
    try:
        from backend.app.services.astrology.vedic_engine import VedicChart
        chart = VedicChart(birth_date, birth_time, latitude or 20.59, longitude or 78.96)
        raw_planets = chart.planets

        planets: Dict[str, Any] = {}
        for pname, pdata in raw_planets.items():
            sign   = pdata["sign"]
            degree = pdata["degree"]
            house  = pdata["house"]
            dign   = pdata["dignity"]
            planets[pname] = {
                "sign":    sign,
                "degree":  degree,
                "house":   house,
                "status":  dign,
                "nature":  _PLANET_NATURE.get(pname, ""),
                "details": _PLANET_DETAILS.get(pname, []),
            }

        return {
            "planets":         planets,
            "dominant_planet": _find_dominant_planet(planets, chart.lagna["sign"]),
            "planet_analysis": _analyze_planet_positions(planets),
        }
    except Exception as e:
        return {"planets": {}, "dominant_planet": "Unknown", "planet_analysis": {}, "error": str(e)}


def _find_dominant_planet(planets: Dict[str, Dict[str, Any]],
                           lagna_sign: str = "") -> str:
    """
    Determine dominant planet by Vedic dignity scoring:
    Exalted=10, Own Sign=8, Benefic=5, Neutral=3, Malefic=2, Debilitated=0.
    Lagna lord gets +3 bonus.
    """
    from backend.app.services.astrology.vedic_engine import SIGN_RULERS
    lagna_lord = SIGN_RULERS.get(lagna_sign, "")

    _dign_score = {
        "Exalted": 10, "Own Sign": 8, "Benefic": 5, "Neutral": 3,
        "Malefic": 2, "Debilitated": 0,
    }
    scores: Dict[str, int] = {}
    for p, data in planets.items():
        base = _dign_score.get(data.get("status", "Neutral"), 3)
        bonus = 3 if p == lagna_lord else 0
        scores[p] = base + bonus

    return max(scores, key=scores.get) if scores else "Jupiter"


def _analyze_planet_positions(planets: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    analysis = {}
    for planet, data in planets.items():
        sign    = data.get("sign", "Unknown")
        status  = data.get("status", "Neutral")
        nature  = data.get("nature", "life")
        details = data.get("details", [])
        if status == "Exalted":
            summary = f"{planet} is exalted in {sign} — exceptionally strong, bestowing the finest results in {nature}."
        elif status == "Own Sign":
            summary = f"{planet} is in its own sign {sign} — powerful and fully expressed in {nature}."
        elif status == "Benefic":
            summary = f"{planet} in {sign} is well-placed and brings positive influences in {nature}."
        elif status == "Debilitated":
            summary = f"{planet} is debilitated in {sign} — weakened; remedies and awareness help in {nature}."
        else:
            summary = f"{planet} in {sign} requires attention and remedies to balance its energy in {nature}."
        analysis[planet] = {"summary": summary, "details": details}
    return analysis
