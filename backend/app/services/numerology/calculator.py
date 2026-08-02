"""
Numerology calculation engine — deterministic, offline logic.
Computes core numbers from name and date of birth.
"""

from datetime import date, datetime

# Pythagorean letter values
LETTER_VALUES = {
    "A": 1, "J": 1, "S": 1,
    "B": 2, "K": 2, "T": 2,
    "C": 3, "L": 3, "U": 3,
    "D": 4, "M": 4, "V": 4,
    "E": 5, "N": 5, "W": 5,
    "F": 6, "O": 6, "X": 6,
    "G": 7, "P": 7, "Y": 7,
    "H": 8, "Q": 8, "Z": 8,
    "I": 9, "R": 9,
}

VOWELS = set("AEIOUY")
MASTER_NUMBERS = {11, 22, 33}

# Lucky colors by life path / number
LUCKY_COLORS_MAP = {
    1: ["Gold", "Orange", "Yellow"],
    2: ["White", "Cream", "Silver"],
    3: ["Purple", "Pink", "Lavender"],
    4: ["Blue", "Grey", "Brown"],
    5: ["Turquoise", "Green", "Light Blue"],
    6: ["Rose", "Pink", "Blue"],
    7: ["Violet", "Purple", "White"],
    8: ["Black", "Dark Blue", "Gold"],
    9: ["Red", "Crimson", "Maroon"],
    11: ["Silver", "White", "Gold"],
    22: ["Indigo", "Gold", "Purple"],
    33: ["Gold", "Purple", "White"],
}

LUCKY_COLORS_MAP_MR = {
    1: ["सोनेरी", "केशरी", "पिवळा"],
    2: ["पांढरा", "मलई", "रुपेरी"],
    3: ["जांभळा", "गुलाबी", "लव्हेंडर"],
    4: ["निळा", "राखाडी", "तपकिरी"],
    5: ["फिरोजी", "हिरवा", "हलका निळा"],
    6: ["गुलाब", "गुलाबी", "निळा"],
    7: ["वायलेट", "जांभळा", "पांढरा"],
    8: ["काळा", "गडद निळा", "सोनेरी"],
    9: ["लाल", "किरमिजी", "मरून"],
    11: ["रुपेरी", "पांढरा", "सोनेरी"],
    22: ["इंडिगो", "सोनेरी", "जांभळा"],
    33: ["सोनेरी", "जांभळा", "पांढरा"],
}

LUCKY_DAYS_MAP = {
    1: ["Sunday", "Monday"],
    2: ["Monday", "Friday"],
    3: ["Thursday", "Friday"],
    4: ["Saturday", "Sunday"],
    5: ["Wednesday", "Friday"],
    6: ["Friday", "Tuesday"],
    7: ["Monday", "Sunday"],
    8: ["Saturday", "Wednesday"],
    9: ["Tuesday", "Thursday"],
    11: ["Monday", "Thursday"],
    22: ["Saturday", "Sunday"],
    33: ["Friday", "Sunday"],
}

LUCKY_DAYS_MAP_MR = {
    1: ["रविवार", "सोमवार"],
    2: ["सोमवार", "शुक्रवार"],
    3: ["गुरुवार", "शुक्रवार"],
    4: ["शनिवार", "रविवार"],
    5: ["बुधवार", "शुक्रवार"],
    6: ["शुक्रवार", "मंगळवार"],
    7: ["सोमवार", "रविवार"],
    8: ["शनिवार", "बुधवार"],
    9: ["मंगळवार", "गुरुवार"],
    11: ["सोमवार", "गुरुवार"],
    22: ["शनिवार", "रविवार"],
    33: ["शुक्रवार", "रविवार"],
}

LUCKY_COLORS_MAP_HI = {
    1: ["सुनहरा", "नारंगी", "पीला"],
    2: ["सफेद", "मलाई", "चांदी"],
    3: ["बैंगनी", "गुलाबी", "हल्का बैंगनी"],
    4: ["नीला", "धूसर", "भूरा"],
    5: ["फ़िरोज़ी", "हरा", "हल्का नीला"],
    6: ["गुलाब", "गुलाबी", "नीला"],
    7: ["जामुनी", "बैंगनी", "सफेद"],
    8: ["काला", "गहरा नीला", "सुनहरा"],
    9: ["लाल", "गहरा लाल", "मैरून"],
    11: ["चांदी", "सफेद", "सुनहरा"],
    22: ["नीलिमा", "सुनहरा", "बैंगनी"],
    33: ["सुनहरा", "बैंगनी", "सफेद"],
}

LUCKY_DAYS_MAP_HI = {
    1: ["रविवार", "सोमवार"],
    2: ["सोमवार", "शुक्रवार"],
    3: ["गुरुवार", "शुक्रवार"],
    4: ["शनिवार", "रविवार"],
    5: ["बुधवार", "शुक्रवार"],
    6: ["शुक्रवार", "मंगलवार"],
    7: ["सोमवार", "रविवार"],
    8: ["शनिवार", "बुधवार"],
    9: ["मंगलवार", "गुरुवार"],
    11: ["सोमवार", "गुरुवार"],
    22: ["शनिवार", "रविवार"],
    33: ["शुक्रवार", "रविवार"],
}


def reduce_number(number: int, preserve_master: bool = True) -> int:
    """Reduce to single digit; preserve 11, 22, 33 when requested."""
    while number > 9:
        if preserve_master and number in MASTER_NUMBERS:
            return number
        number = sum(int(d) for d in str(number))
    return number


def _parse_dob(date_of_birth) -> date:
    """Accept date object or ISO string."""
    if isinstance(date_of_birth, date):
        return date_of_birth
    if isinstance(date_of_birth, datetime):
        return date_of_birth.date()
    s = str(date_of_birth).strip()[:10]
    return datetime.strptime(s, "%Y-%m-%d").date()


def calculate_life_path(date_of_birth) -> int:
    """Life Path from full DOB (day + month + year digits)."""
    dob = _parse_dob(date_of_birth)
    digits = f"{dob.day:02d}{dob.month:02d}{dob.year}"
    total = sum(int(d) for d in digits)
    return reduce_number(total)


def calculate_destiny_number(full_name: str) -> int:
    """Destiny (Expression) from all letters in full name."""
    total = sum(LETTER_VALUES.get(c, 0) for c in full_name.upper() if c.isalpha())
    return reduce_number(total) if total else 1


def calculate_soul_number(full_name: str) -> int:
    """Soul Urge — vowels only."""
    total = sum(
        LETTER_VALUES.get(c, 0)
        for c in full_name.upper()
        if c in VOWELS
    )
    return reduce_number(total) if total else 1


def calculate_personality_number(full_name: str) -> int:
    """Personality — consonants only."""
    total = sum(
        LETTER_VALUES.get(c, 0)
        for c in full_name.upper()
        if c.isalpha() and c not in VOWELS
    )
    return reduce_number(total) if total else 1


def calculate_birthday_number(date_of_birth) -> int:
    """Birthday number from day of birth."""
    dob = _parse_dob(date_of_birth)
    return reduce_number(dob.day)


def calculate_maturity_number(life_path: int, destiny: int) -> int:
    """Maturity = Life Path + Destiny, reduced."""
    return reduce_number(life_path + destiny)


def calculate_personal_year(date_of_birth, year: int) -> int:
    """Personal Year = month + day + universal year digits."""
    dob = _parse_dob(date_of_birth)
    total = dob.month + dob.day + sum(int(d) for d in str(year))
    return reduce_number(total, preserve_master=False)


def calculate_universal_year(year: int) -> int:
    """Universal year vibration."""
    total = sum(int(d) for d in str(year))
    return reduce_number(total, preserve_master=False)


def get_lucky_numbers(life_path: int, birthday: int, destiny: int) -> list:
    """Derive lucky numbers from core profile."""
    base = {life_path, birthday, destiny}
    # Add complementary numbers 1-9 based on life path
    complement = 10 - life_path if life_path < 10 else life_path - 9
    if complement == 10:
        complement = 1
    base.add(complement)
    if life_path in MASTER_NUMBERS:
        base.add(life_path // 11 if life_path > 10 else life_path)
    return sorted(n for n in base if 1 <= n <= 33)[:6]


def get_master_numbers_present(numbers: dict) -> list:
    """List which master numbers appear in profile."""
    found = []
    for key, val in numbers.items():
        if val in MASTER_NUMBERS:
            found.append({"field": key, "value": val})
    return found


def generate_full_numerology(full_name: str, date_of_birth, lang: str = "en") -> dict:
    """Complete numerology profile."""
    life_path = calculate_life_path(date_of_birth)
    destiny = calculate_destiny_number(full_name)
    soul = calculate_soul_number(full_name)
    personality = calculate_personality_number(full_name)
    birthday = calculate_birthday_number(date_of_birth)
    maturity = calculate_maturity_number(life_path, destiny)

    numbers = {
        "life_path": life_path,
        "destiny": destiny,
        "soul": soul,
        "personality": personality,
        "birthday": birthday,
        "maturity": maturity,
    }

    lp_key = life_path if life_path in LUCKY_COLORS_MAP else reduce_number(life_path, False)

    if lang == "mr":
        colors = LUCKY_COLORS_MAP_MR.get(lp_key, LUCKY_COLORS_MAP_MR[9])
        days = LUCKY_DAYS_MAP_MR.get(lp_key, LUCKY_DAYS_MAP_MR[9])
    elif lang == "hi":
        colors = LUCKY_COLORS_MAP_HI.get(lp_key, LUCKY_COLORS_MAP_HI[9])
        days = LUCKY_DAYS_MAP_HI.get(lp_key, LUCKY_DAYS_MAP_HI[9])
    else:
        colors = LUCKY_COLORS_MAP.get(lp_key, LUCKY_COLORS_MAP[9])
        days = LUCKY_DAYS_MAP.get(lp_key, LUCKY_DAYS_MAP[9])

    return {
        **numbers,
        "master_numbers": get_master_numbers_present(numbers),
        "lucky_numbers": get_lucky_numbers(life_path, birthday, destiny),
        "lucky_colors": colors,
        "lucky_days": days,
        "personal_year_current": calculate_personal_year(
            date_of_birth, datetime.now().year
        ),
        "universal_year_current": calculate_universal_year(datetime.now().year),
    }
