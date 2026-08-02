"""
Enrich complete report payload — every field expressed in full detail.
Supports English (en), Hindi (hi), and Marathi (mr) languages.
"""

from backend.app.services.content.detailed_fields import (
    expand_life_path_data,
    expand_life_path_field,
    expand_loshu_digit,
    expand_remedy,
    get_sacred_remedies_detailed,
)


# ── Language-aware snippet loaders ────────────────────────────────────────────

def _load_snippets(lang: str):
    """Return (DESTINY_SNIPPETS, SOUL_SNIPPETS, PERSONALITY_SNIPPETS, _get_data) for lang."""
    if lang == "mr":
        from backend.app.services.numerology.interpretations_mr import (
            DESTINY_SNIPPETS, SOUL_SNIPPETS, PERSONALITY_SNIPPETS, _get_data,
        )
        return DESTINY_SNIPPETS, SOUL_SNIPPETS, PERSONALITY_SNIPPETS, _get_data
    if lang == "hi":
        try:
            from backend.app.services.numerology.interpretations_hi import (
                DESTINY_SNIPPETS, SOUL_SNIPPETS, PERSONALITY_SNIPPETS, _get_data,
            )
            return DESTINY_SNIPPETS, SOUL_SNIPPETS, PERSONALITY_SNIPPETS, _get_data
        except (ImportError, AttributeError):
            pass
    from backend.app.services.numerology.interpretations import (
        DESTINY_SNIPPETS, SOUL_SNIPPETS, PERSONALITY_SNIPPETS, _get_data,
    )
    return DESTINY_SNIPPETS, SOUL_SNIPPETS, PERSONALITY_SNIPPETS, _get_data


# ── Marathi string templates ──────────────────────────────────────────────────

_MR_NUMBER_NAMES = {
    1: "नेता", 2: "शांतिदूत", 3: "निर्माता", 4: "निर्माणकर्ता", 5: "अन्वेषक",
    6: "पालनकर्ता", 7: "रहस्यवादी", 8: "प्रकटकर्ता", 9: "मानवतावादी",
    11: "मास्टर अंतर्ज्ञानी", 22: "मास्टर निर्माणकर्ता", 33: "मास्टर शिक्षक",
}

_MR_YEAR_DOMAIN_INTRO = {
    "career": "या वर्षाचे व्यावसायिक क्षितिज खालील तपशीलाने उलगडते:",
    "financial": "या वर्षाचे आर्थिक वातावरण खालील मार्गदर्शनानुसार जगावे:",
    "relationships": "हृदय आणि नात्यांच्या विषयात या वर्षी या कंपनांची सोबत आहे:",
    "health": "शरीर आणि ऊर्जेच्या आरोग्यासाठी या वर्षी हे मार्गदर्शन उपयुक्त आहे:",
    "spiritual": "आत्म्याच्या उत्क्रांतीसाठी या वर्षी या साधना सखोल आहेत:",
    "opportunities": "या वर्षी उघडणारी दारे या संधींशी जुळतात:",
    "challenges": "या वर्षी येणारे परीक्षण या नमुन्यांतून दिसते:",
    "remedies": "या वर्षासाठी पवित्र सुधारणा उपाय खालीलप्रमाणे आहेत:",
}

_MR_MONTH_FIELD_LABELS = {
    "career": "व्यावसायिक जीवन", "financial": "आर्थिक बाबी",
    "relationships": "प्रेम आणि कुटुंब", "health": "शरीर आणि जीवनशक्ती",
    "spiritual": "आंतरिक मार्ग",
}

_HI_NUMBER_NAMES = {
    1: "नेता", 2: "शांतिदूत", 3: "निर्माता", 4: "निर्माणकर्ता", 5: "अन्वेषक",
    6: "पालनकर्ता", 7: "रहस्यवादी", 8: "प्रकटकर्ता", 9: "मानवतावादी",
    11: "मास्टर अंतर्ज्ञानी", 22: "मास्टर निर्माता", 33: "मास्टर शिक्षक",
}

_HI_YEAR_DOMAIN_INTRO = {
    "career": "इस वर्ष का व्यावसायिक क्षितिज:",
    "financial": "इस वर्ष का आर्थिक मार्गदर्शन:",
    "relationships": "इस वर्ष हृदय और संबंधों के विषय में:",
    "health": "शरीर और ऊर्जा के स्वास्थ्य के लिए इस वर्ष:",
    "spiritual": "आत्मा की उन्नति के लिए इस वर्ष:",
    "opportunities": "इस वर्ष खुलने वाले अवसर:",
    "challenges": "इस वर्ष आने वाली परीक्षाएँ:",
    "remedies": "इस वर्ष के पवित्र उपाय:",
}

_HI_NUMBER_ROLE_DETAIL = {
    "destiny": (
        "नियति (अभिव्यक्ति) संख्या आपके नाम का कंपन अनुबंध प्रकट करती है — "
        "आप किन प्रतिभाओं, सार्वजनिक पहचान और जीवनकार्य के माध्यम से क्या साध्य करने आए हैं। "
        "यह संसार के रंगमंच पर आपकी भूमिका स्पष्ट करती है। "
    ),
    "soul": (
        "आत्मिक आवेग संख्या आपकी निजी इच्छाएँ प्रकट करती है — "
        "जब कोई नहीं देख रहा और बाहरी अपेक्षाएँ नहीं हैं तब आपका हृदय क्या चाहता है। "
        "यह आपके गहरे प्रामाणिक स्व की आवाज़ है। "
    ),
    "personality": (
        "व्यक्तित्व संख्या आपका बाहरी मुखौटा दिखाती है — "
        "अजनबी, सहकर्मी और नए परिचित आपको गहराई से जानने से पहले कैसे देखते हैं। "
        "यह वह ऊर्जा है जो आप दुनिया में प्रक्षेपित करते हैं। "
    ),
    "birthday": (
        "जन्मदिन संख्या आपके जन्मदिन का विशेष उपहार है — "
        "विशिष्ट प्रतिभाएँ और क्षमताएँ जो आपके पूरे जीवन में सक्रिय और उपलब्ध हैं। "
        "यह आपकी समग्र अंकज्योतिष प्रोफाइल में एक अनूठा रंग जोड़ती है। "
    ),
    "maturity": (
        "परिपक्वता संख्या 35–40 वर्ष की आयु के बाद के विकसित व्यक्तित्व का अनुमान लगाती है — "
        "जो ज्ञान और गुण आपके सभी जीवन अनुभवों को एकीकृत करने पर उभरते हैं। "
        "यह बताती है कि आप अपनी गहरी क्षमता पूरी करते हुए कौन बन रहे हैं। "
    ),
}

_HI_LOSHU_OVERVIEW_SUFFIX = (
    " लो शु ग्रिड में प्रत्येक अंक 1–9 एक जीवन पाठ दर्शाता है। "
    "गणना शक्ति दिखाती है; अनुपस्थिति विकास क्षेत्र दिखाती है; पुनरावृत्ति प्रभुत्व परीक्षण दिखाती है।"
)

_HI_COSMIC_SUFFIX = (
    " यह प्रोफाइल अंकज्योतिष का पूरक है — महत्वपूर्ण जीवन निर्णयों के लिए दोनों प्रणालियाँ उपयोग करें। "
    "उदय ऊर्जा बताती है कि आप नई परिस्थितियों से कैसे संपर्क करते हैं; "
    "सूर्य राशि आपका मूल स्वभाव; चंद्र आर्केटाइप आपका भावनात्मक सत्य।"
)


def _expand_year_domain_field_hi(domain: str, personal_year: int, year: int, overview: str) -> str:
    from backend.app.services.numerology.calculator import reduce_number
    n = personal_year if personal_year in {11, 22, 33} else reduce_number(personal_year, False)
    return f"{overview}"


def _expand_number_role_hi(role: str, number: int, base_snippet) -> str:
    from backend.app.services.numerology.calculator import reduce_number
    n = number if number in {11, 22, 33} else reduce_number(number, False)
    intro = _HI_NUMBER_ROLE_DETAIL.get(role, "")
    role_hi = {
        "destiny": "नियति", "soul": "आत्मिक आवेग", "personality": "व्यक्तित्व",
        "birthday": "जन्मदिन", "maturity": "परिपक्वता",
    }.get(role, role)
    if isinstance(base_snippet, dict):
        snippet_text = base_snippet.get("core_essence", "") or base_snippet.get("title", "")
    else:
        snippet_text = str(base_snippet) if base_snippet else ""
    return f"{intro}{role_hi} संख्या {n}: {snippet_text}"


def _expand_remedy_hi(remedy, life_path: int) -> str:
    remedy_str = str(remedy) if not isinstance(remedy, str) else remedy
    return (
        f"{remedy_str} "
        "इस उपाय को कम से कम 40 दिन लगातार करें ताकि इसका पूर्ण प्रभाव अनुभव हो सके, "
        "अधिकतम ऊर्जा अवशोषण के लिए अपने भाग्यशाली दिनों में से किसी एक से शुरुआत करना आदर्श है।"
    )


def _expand_lucky_numbers_hi(numbers: list, life_path: int) -> str:
    return (
        f"आपकी भाग्यशाली संख्याएँ {', '.join(str(n) for n in numbers)} "
        f"जीवन पथ {life_path} के साथ प्रतिध्वनित होती हैं। "
        "महत्वपूर्ण तारीखों, समय-निर्धारण और मंत्र जप के लिए इनका उपयोग करें।"
    )


def _expand_lucky_colors_hi(colors: list, life_path: int) -> str:
    return (
        f"भाग्यशाली रंग {', '.join(colors)} आपके जीवन पथ {life_path} की ऊर्जा से मेल खाते हैं। "
        "साक्षात्कार, समारोह और आध्यात्मिक साधना जैसे महत्वपूर्ण दिनों पर इन्हें पहनें।"
    )


def _expand_lucky_days_hi(days: list, life_path: int) -> str:
    return (
        f"भाग्यशाली दिन — {', '.join(days)} — आपके जीवन पथ {life_path} के अनुरूप ग्रहीय समर्थन लेकर आते हैं। "
        "जब संभव हो, महत्वपूर्ण आयोजन, नई शुरुआत और उपाय इन दिनों करें।"
    )


_MR_NUMBER_ROLE_DETAIL = {
    "destiny": (
        "नियती (अभिव्यक्ति) संख्या तुमच्या नावाचा कंपन करार उघड करते — "
        "तुम्ही कोणत्या प्रतिभा, सार्वजनिक ओळख आणि जीवनकार्याद्वारे काय साध्य करण्यासाठी आलात ते सांगते. "
        "ती जगाच्या रंगमंचावर तुम्ही कोणती भूमिका निभावायची आहे ते स्पष्ट करते. "
    ),
    "soul": (
        "आत्मा आकांक्षा संख्या तुमच्या खाजगी इच्छा उघड करते — "
        "जेव्हा कोणी पाहत नाही आणि बाहेरच्या अपेक्षा नसतात तेव्हा तुमचे हृदय काय इच्छिते. "
        "ती तुमच्या सखोल सत्याचा आवाज आहे. "
    ),
    "personality": (
        "व्यक्तित्व संख्या तुमचा बाह्य मुखवटा दाखवते — "
        "अनोळखी, सहकारी आणि नव्या ओळखींना खोलवर जाणण्यापूर्वी तुम्ही कसे दिसता. "
        "ती तुम्ही जगात प्रक्षेपित करत असलेली ऊर्जा आहे. "
    ),
    "birthday": (
        "जन्मदिन संख्या तुमच्या जन्मदिनाची विशेष देणगी आहे — "
        "विशिष्ट प्रतिभा आणि क्षमता जे तुमच्या संपूर्ण आयुष्यभर सक्रिय आणि उपलब्ध असतात. "
        "ती तुमच्या एकूण अंकशास्त्र प्रोफाइलमध्ये एक अनोखा रंग जोडते. "
    ),
    "maturity": (
        "परिपक्वता संख्या वयाच्या ३५-४० नंतरच्या तुमच्या विकसित व्यक्तिमत्त्वाचे भाकीत करते — "
        "जे शहाणपण आणि गुण तुम्ही तुमच्या सर्व जीवन अनुभव एकत्रित करता तेव्हा उदयास येतात. "
        "ती तुम्ही तुमच्या सखोल क्षमता पूर्ण करताना कोण बनत आहात ते सांगते. "
    ),
}


def _expand_lucky_numbers_mr(numbers: list, life_path: int) -> str:
    return (
        f"तुमच्या भाग्यवान संख्या {', '.join(str(n) for n in numbers)} "
        f"जीवन पथ {life_path} शी प्रतिध्वनित होतात. "
        "महत्त्वाच्या तारखा, वेळापत्रक आणि मंत्र जपांसाठी त्यांचा वापर करा. "
        "सजग हेतूने निवडल्यास त्या अनुकूल कंपनांना समर्थन देतात."
    )


def _expand_lucky_colors_mr(colors: list, life_path: int) -> str:
    return (
        f"भाग्यवान रंग {', '.join(colors)} तुमच्या जीवन पथ {life_path} च्या ऊर्जेशी जुळतात. "
        "मुलाखती, समारंभ आणि आध्यात्मिक साधनांसारख्या महत्त्वाच्या दिवशी ते परिधान करा. "
        "सकारात्मक ऊर्जा समर्थनासाठी घर आणि कार्यस्थळी त्यांचा वापर करा."
    )


def _expand_lucky_days_mr(days: list, life_path: int) -> str:
    return (
        f"भाग्यवान दिवस — {', '.join(days)} — तुमच्या जीवन पथ {life_path} शी जुळलेले ग्रहीय समर्थन घेऊन येतात. "
        "शक्य असेल तेव्हा महत्त्वाच्या घटना, नवी सुरुवात आणि उपाय या दिवशी करा."
    )


def _expand_year_domain_field_mr(domain: str, personal_year: int, year: int, overview: str) -> str:
    from backend.app.services.numerology.calculator import reduce_number
    n = personal_year if personal_year in {11, 22, 33} else reduce_number(personal_year, False)
    theme = _MR_NUMBER_NAMES.get(n, "साधक")
    domain_mr = {
        "career": "करिअर", "financial": "वित्त", "relationships": "संबंध",
        "health": "आरोग्य", "spiritual": "आध्यात्मिक", "opportunities": "संधी",
        "challenges": "आव्हाने", "remedies": "उपाय",
        "year_overview": "वर्ष विहंगावलोकन", "key_advice": "मुख्य सल्ला",
        "universal_influence": "सार्वत्रिक प्रभाव", "life_path_compatibility": "जीवन पथ सुसंगतता",
    }.get(domain, domain)
    return (
        f"{year} मध्ये, वैयक्तिक वर्ष {n} ({theme} ऊर्जा) तुमच्या {domain_mr} वर गहन प्रभाव टाकते. "
        f"{overview}"
    )


def _expand_month_domain_field_mr(field: str, personal_month: int, month_name: str, year: int, base: str) -> str:
    from backend.app.services.numerology.calculator import reduce_number
    n = personal_month if personal_month in {11, 22, 33} else reduce_number(personal_month, False)
    label = _MR_MONTH_FIELD_LABELS.get(field, field)
    return (
        f"{month_name} {year} मध्ये, वैयक्तिक महिना {n} तुमच्या {label} ला विशिष्ट ऊर्जेने रंगवतो. "
        f"{base}"
    )


def _expand_remedy_mr(remedy, life_path: int) -> str:
    remedy_str = str(remedy) if not isinstance(remedy, str) else remedy
    return (
        f"{remedy_str} "
        "हा उपाय किमान ४० दिवस सातत्याने करा जेणेकरून त्याचा पूर्ण प्रभाव अनुभवता येईल, "
        "जास्तीत जास्त ऊर्जा शोषणासाठी आपल्या भाग्यशाली दिवसांपैकी एकापासून सुरुवात करणे आदर्श आहे."
    )


def _expand_number_role_mr(role: str, number: int, base_snippet) -> str:
    from backend.app.services.numerology.calculator import reduce_number
    n = number if number in {11, 22, 33} else reduce_number(number, False)
    intro = _MR_NUMBER_ROLE_DETAIL.get(role, "")
    role_mr = {
        "destiny": "नियती", "soul": "आत्मा", "personality": "व्यक्तित्व",
        "birthday": "जन्मदिन", "maturity": "परिपक्वता",
    }.get(role, role)
    # base_snippet may be a dict (from MR interpretations) or string
    if isinstance(base_snippet, dict):
        snippet_text = base_snippet.get("overview", "") or base_snippet.get("title", "")
    else:
        snippet_text = str(base_snippet) if base_snippet else ""
    return f"{intro}{role_mr} संख्या {n}: {snippet_text}"


# ── LO SHU in Marathi ─────────────────────────────────────────────────────────

_MR_LOSHU_OVERVIEW_SUFFIX = (
    " लो शु ग्रीडमधील प्रत्येक अंक १-९ एक जीवन धडा दर्शवतो. "
    "मोजणी शक्ती दर्शवते; अनुपस्थिती वाढीची क्षेत्रे दाखवते; पुनरावृत्ती प्रभुत्व परीक्षणे दाखवते."
)

_MR_COSMIC_SUFFIX = (
    " हे प्रोफाइल अंकशास्त्राला पूरक आहे — मोठ्या जीवन निर्णयांसाठी दोन्ही प्रणाली वापरा. "
    "उदयोन्मुख ऊर्जा नवीन परिस्थितींशी कसे संपर्क करता ते दर्शवते; "
    "सूर्य राशी तुमचे मूळ स्वभाव; चंद्र आर्केटाइप तुमचे भावनिक सत्य."
)


# ── Main enrich function ──────────────────────────────────────────────────────

def enrich_report_payload(payload: dict, lang: str = "en") -> dict:
    """Apply detailed expansions to all fields in report data."""
    is_mr = (lang == "mr")
    is_hi = (lang == "hi")

    DESTINY_SNIPPETS, SOUL_SNIPPETS, PERSONALITY_SNIPPETS, _get_data = _load_snippets(lang)

    num = payload["numerology"]
    lp = num["life_path"]

    # Life path interpretation — all subfields detailed
    interp = payload["interpretation"]
    life = _get_data(lp)

    if is_mr:
        interp["life_path"] = life  # already Marathi from interpretations_mr
    elif is_hi:
        interp["life_path"] = life  # already Hindi from interpretations_hi
    else:
        interp["life_path"] = expand_life_path_data(lp, life)

    destiny_n = num["destiny"]
    soul_n = num["soul"]
    pers_n = num["personality"]

    if is_mr:
        interp["destiny_insight"] = _expand_number_role_mr(
            "destiny", destiny_n,
            DESTINY_SNIPPETS.get(destiny_n, DESTINY_SNIPPETS.get(_reduce(destiny_n), {})),
        )
        interp["soul_insight"] = _expand_number_role_mr(
            "soul", soul_n,
            SOUL_SNIPPETS.get(soul_n, SOUL_SNIPPETS.get(_reduce(soul_n), {})),
        )
        interp["personality_insight"] = _expand_number_role_mr(
            "personality", pers_n,
            PERSONALITY_SNIPPETS.get(pers_n, PERSONALITY_SNIPPETS.get(_reduce(pers_n), {})),
        )
        interp["lucky_numbers_detail"] = _expand_lucky_numbers_mr(num.get("lucky_numbers", []), lp)
        interp["lucky_colors_detail"] = _expand_lucky_colors_mr(num.get("lucky_colors", []), lp)
        interp["lucky_days_detail"] = _expand_lucky_days_mr(num.get("lucky_days", []), lp)
    elif is_hi:
        interp["destiny_insight"] = _expand_number_role_hi(
            "destiny", destiny_n,
            DESTINY_SNIPPETS.get(destiny_n, DESTINY_SNIPPETS.get(_reduce(destiny_n), {})),
        )
        interp["soul_insight"] = _expand_number_role_hi(
            "soul", soul_n,
            SOUL_SNIPPETS.get(soul_n, SOUL_SNIPPETS.get(_reduce(soul_n), {})),
        )
        interp["personality_insight"] = _expand_number_role_hi(
            "personality", pers_n,
            PERSONALITY_SNIPPETS.get(pers_n, PERSONALITY_SNIPPETS.get(_reduce(pers_n), {})),
        )
        interp["lucky_numbers_detail"] = _expand_lucky_numbers_hi(num.get("lucky_numbers", []), lp)
        interp["lucky_colors_detail"] = _expand_lucky_colors_hi(num.get("lucky_colors", []), lp)
        interp["lucky_days_detail"] = _expand_lucky_days_hi(num.get("lucky_days", []), lp)
    else:
        from backend.app.services.content.detailed_fields import (
            expand_lucky_numbers, expand_lucky_colors, expand_lucky_days, expand_number_role,
        )
        interp["destiny_insight"] = expand_number_role(
            "destiny", destiny_n,
            DESTINY_SNIPPETS.get(destiny_n, DESTINY_SNIPPETS.get(_reduce(destiny_n), "")),
        )
        interp["soul_insight"] = expand_number_role(
            "soul", soul_n,
            SOUL_SNIPPETS.get(soul_n, SOUL_SNIPPETS.get(_reduce(soul_n), "")),
        )
        interp["personality_insight"] = expand_number_role(
            "personality", pers_n,
            PERSONALITY_SNIPPETS.get(pers_n, PERSONALITY_SNIPPETS.get(_reduce(pers_n), "")),
        )
        interp["lucky_numbers_detail"] = expand_lucky_numbers(num.get("lucky_numbers", []), lp)
        interp["lucky_colors_detail"] = expand_lucky_colors(num.get("lucky_colors", []), lp)
        interp["lucky_days_detail"] = expand_lucky_days(num.get("lucky_days", []), lp)

    # Core number analyses
    core = payload.get("core_analyses", {})
    for key in ("destiny", "soul", "personality", "birthday", "maturity"):
        if key in core and "summary" in core[key]:
            n = core[key]["number"]
            if is_mr:
                core[key]["summary"] = _expand_number_role_mr(key, n, core[key]["summary"])
            elif is_hi:
                core[key]["summary"] = _expand_number_role_hi(key, n, core[key]["summary"])
            else:
                from backend.app.services.content.detailed_fields import expand_number_role
                role = "birthday" if key == "birthday" else key
                core[key]["summary"] = expand_number_role(role, n, core[key]["summary"])
    if "life_path" in core:
        if is_mr:
            core["life_path"]["full"] = life  # Marathi life path data
        elif is_hi:
            core["life_path"]["full"] = life  # Hindi life path data
        else:
            core["life_path"]["full"] = expand_life_path_data(lp, life)

    # Lo Shu detailed
    ld = payload.get("loshu_detailed", {})
    grid = payload["loshu"]["grid"]
    ld["digit_analysis"] = {
        str(d): expand_loshu_digit(d, grid[d]) for d in range(1, 10)
    }
    if is_mr:
        # For Marathi, the analysis is already set in Marathi by detailed_analysis_mr.get_loshu_detailed()
        # Re-apply from the Marathi source to guarantee no English text slips through
        from backend.app.services.numerology.detailed_analysis_mr import (
            MISSING_NUMBER_DEEP as _MR_MISSING,
            REPEATED_NUMBER_DEEP as _MR_REPEATED,
        )
        for item in ld.get("missing_analysis", []):
            n = item["number"]
            mr_val = _MR_MISSING.get(n)
            if mr_val:
                # If the value is a dict, build a Marathi text summary from its fields
                if isinstance(mr_val, dict):
                    parts = []
                    if mr_val.get("title"):
                        parts.append(mr_val["title"])
                    if mr_val.get("meaning"):
                        parts.append(mr_val["meaning"].strip())
                    if mr_val.get("common_challenges"):
                        parts.append("सामान्य आव्हाने:\n" + mr_val["common_challenges"].strip())
                    if mr_val.get("life_lesson"):
                        parts.append(mr_val["life_lesson"].strip())
                    if mr_val.get("healing_practices"):
                        parts.append("उपचार पद्धती:\n" + mr_val["healing_practices"].strip())
                    if mr_val.get("affirmation"):
                        parts.append("प्रतिज्ञा:\n" + mr_val["affirmation"].strip())
                    item["analysis"] = "\n\n".join(parts)
                else:
                    item["analysis"] = str(mr_val)
        for item in ld.get("repeated_analysis", []):
            n = item["number"]
            mr_val = _MR_REPEATED.get(n)
            if mr_val:
                if isinstance(mr_val, dict):
                    parts = []
                    if mr_val.get("title"):
                        parts.append(mr_val["title"])
                    if mr_val.get("meaning"):
                        parts.append(mr_val["meaning"].strip())
                    if mr_val.get("gifts"):
                        parts.append("देणग्या:" + mr_val["gifts"].strip())
                    if mr_val.get("shadow_side"):
                        parts.append("छाया पैलू:" + mr_val["shadow_side"].strip())
                    if mr_val.get("soul_lesson"):
                        parts.append(mr_val["soul_lesson"].strip())
                    if mr_val.get("affirmation"):
                        parts.append(mr_val["affirmation"].strip())
                    item["analysis"] = "\n".join(parts)
                else:
                    item["analysis"] = str(mr_val)
    elif is_hi:
        # For Hindi, use Hindi missing/repeated analyses from detailed_analysis_hi
        from backend.app.services.numerology.detailed_analysis_hi import (
            MISSING_NUMBER_DEEP as _HI_MISSING,
            REPEATED_NUMBER_DEEP as _HI_REPEATED,
        )
        for item in ld.get("missing_analysis", []):
            n = item["number"]
            item["analysis"] = _HI_MISSING.get(n, item.get("analysis", ""))
        for item in ld.get("repeated_analysis", []):
            n = item["number"]
            item["analysis"] = _HI_REPEATED.get(n, item.get("analysis", ""))
    else:
        # English — expand with detailed English Lo Shu digit descriptions
        for item in ld.get("missing_analysis", []):
            n = item["number"]
            item["analysis"] = expand_loshu_digit(n, 0)
        for item in ld.get("repeated_analysis", []):
            n = item["number"]
            item["analysis"] = expand_loshu_digit(n, item["count"])

    if ld.get("overview"):
        if is_mr:
            ld["overview"] += _MR_LOSHU_OVERVIEW_SUFFIX
        elif is_hi:
            ld["overview"] += _HI_LOSHU_OVERVIEW_SUFFIX
        else:
            ld["overview"] += (
                " Each digit 1–9 in the Lo Shu matrix represents a life lesson. "
                "Counts show strength; absences show growth areas; repeats show mastery tests."
            )

    # Astro report fields
    astro = payload.get("astro_report", {})
    if astro.get("cosmic_summary"):
        if is_mr:
            astro["cosmic_summary"] += _MR_COSMIC_SUFFIX
        elif is_hi:
            astro["cosmic_summary"] += _HI_COSMIC_SUFFIX
        else:
            astro["cosmic_summary"] += (
                " This profile complements numerology — use both systems for major life decisions. "
                "Rising energy describes how you approach new situations; sun sign your core nature; "
                "moon archetype your emotional truth."
            )

    # Remedies
    detailed_remedies = get_sacred_remedies_detailed(lp)
    if is_hi:
        # For Hindi, use the Hindi remedies from interpretations_hi directly
        # (avoid English SACRED_REMEDIES_DETAILED which is English-only)
        payload["remedies"] = [_expand_remedy_hi(r, lp) for r in payload.get("remedies", [])]
    elif detailed_remedies:
        existing = payload.get("remedies", [])
        if is_mr:
            payload["remedies"] = detailed_remedies + [
                _expand_remedy_mr(r, lp) for r in existing
                if not any(str(r)[:40] in str(dr) for dr in detailed_remedies)
            ]
        else:
            payload["remedies"] = detailed_remedies + [
                expand_remedy(r, lp) for r in existing
                if not any(str(r)[:40] in str(dr) for dr in detailed_remedies)
            ]
    else:
        if is_mr:
            payload["remedies"] = [_expand_remedy_mr(r, lp) for r in payload.get("remedies", [])]
        elif is_hi:
            payload["remedies"] = [_expand_remedy_hi(r, lp) for r in payload.get("remedies", [])]
        else:
            payload["remedies"] = [expand_remedy(r, lp) for r in payload.get("remedies", [])]

    if is_mr:
        payload["remedies_detailed_intro"] = (
            f"खालील पवित्र उपाय जीवन पथ {lp} साठी तंतोतंत कॅलिब्रेट केले आहेत. "
            "प्रत्येक साधना तुमच्या विशिष्ट अंकशास्त्रीय शक्ती, सावली नमुने "
            "आणि कार्मिक वाढीच्या क्षेत्रांना संबोधित करण्यासाठी निवडली आहे. "
            "जास्तीत जास्त परिणामासाठी श्रद्धा, सातत्य आणि शुद्ध हेतूने प्रत्येक उपाय करा. "
            "किमान ४० सलग दिवस करा. हे उपाय तुमच्या नियती मार्गाला समर्थन देतात."
        )
    elif is_hi:
        payload["remedies_detailed_intro"] = (
            f"निम्नलिखित पवित्र उपाय जीवन पथ {lp} के लिए सटीक रूप से निर्धारित किए गए हैं। "
            "प्रत्येक साधना आपकी विशिष्ट अंकज्योतिषीय शक्तियों, छाया पैटर्न "
            "और कार्मिक विकास क्षेत्रों को संबोधित करने के लिए चुनी गई है। "
            "अधिकतम प्रभाव के लिए श्रद्धा, निरंतरता और शुद्ध इरादे से प्रत्येक उपाय करें। "
            "कम से कम 40 लगातार दिनों तक करें। ये उपाय आपके नियति मार्ग को समर्थन देते हैं।"
        )
    else:
        payload["remedies_detailed_intro"] = (
            f"The following sacred remedies are precisely calibrated for Life Path {lp}. "
            f"Each practice has been selected to address your specific numerological strengths, "
            f"shadow patterns, and karmic growth areas. "
            "Perform each remedy with faith, consistency, and pure intention for maximum effect. "
            "Begin on your lucky day and practice for a minimum of 40 consecutive days. "
            "These remedies support your destiny path — they do not replace professional "
            "medical, legal, or financial advice. Consult qualified professionals for those needs."
        )

    # Yearly predictions
    for pred in payload.get("yearly_predictions", []):
        py = pred["personal_year_number"]
        year = pred["year"]

        for field in ("career", "financial", "relationships", "health", "spiritual",
                      "opportunities", "challenges", "remedies", "year_overview",
                      "key_advice", "universal_influence", "life_path_compatibility"):
            if pred.get(field):
                if is_mr:
                    pred[field] = _expand_year_domain_field_mr(field, py, year, pred[field])
                elif is_hi:
                    # For Hindi, just keep the original Hindi text — no English prefix
                    pass
                else:
                    from backend.app.services.content.detailed_fields import expand_year_domain_field
                    if field in ("year_overview", "key_advice", "universal_influence", "life_path_compatibility"):
                        pred[field] = expand_year_domain_field(
                            "spiritual" if field == "life_path_compatibility" else field,
                            py, year, pred[field],
                        )
                    else:
                        pred[field] = expand_year_domain_field(field, py, year, pred[field])

        # Domain analysis detailed blocks
        dad = pred.get("domain_analysis_detailed", {})
        for domain, block in dad.items():
            if isinstance(block, dict) and block.get("overview"):
                if is_mr:
                    block["overview"] = _expand_year_domain_field_mr(domain, py, year, block["overview"])
                    block["full_analysis"] = block["overview"]
                elif is_hi:
                    # Keep Hindi content as-is
                    block["full_analysis"] = block["overview"]
                else:
                    from backend.app.services.content.detailed_fields import expand_year_domain_field
                    block["overview"] = expand_year_domain_field(
                        domain if domain in YEAR_DOMAIN_FIELDS else "career",
                        py, year, block["overview"],
                    )
                    block["full_analysis"] = (
                        f"{block['overview']} "
                        f"<b>Best periods:</b> {block.get('best_periods', '')} "
                        f"<b>Favored:</b> {block.get('sectors_favored', '')} "
                        f"<b>Caution:</b> {block.get('caution', '')}"
                    )
                if not is_mr and not is_hi:
                    block["key_actions_expanded"] = [
                        f"{act} — Execute mindfully during Personal Year {py} in {year}."
                        for act in block.get("key_actions", [])
                    ]

        # Monthly guide
        for mg in pred.get("monthly_guide_detailed", []):
            mname = mg["month"]
            pm = mg["personal_month_number"]
            for fld in ("career", "financial", "relationships", "health", "spiritual"):
                if mg.get(fld):
                    if is_mr:
                        mg[fld] = _expand_month_domain_field_mr(fld, pm, mname, year, mg[fld])
                    elif is_hi:
                        pass  # keep Hindi text as-is
                    else:
                        from backend.app.services.content.detailed_fields import expand_month_domain_field
                        mg[fld] = expand_month_domain_field(fld, pm, mname, year, mg[fld])
            if mg.get("overview"):
                raw = mg["overview"].replace("<b>", "").replace("</b>", "").replace("<i>", "").replace("</i>", "")[:200]
                if is_mr:
                    mg["overview"] = _expand_month_domain_field_mr("spiritual", pm, mname, year, raw)
                elif is_hi:
                    pass  # keep Hindi text as-is
                else:
                    from backend.app.services.content.detailed_fields import expand_month_domain_field
                    mg["overview"] = expand_month_domain_field("spiritual", pm, mname, year, raw)
            if mg.get("opportunities"):
                if is_mr:
                    mg["opportunities"] = _expand_year_domain_field_mr("opportunities", pm, year, mg["opportunities"])
                elif is_hi:
                    pass  # keep Hindi text as-is
                else:
                    from backend.app.services.content.detailed_fields import expand_year_domain_field
                    mg["opportunities"] = expand_year_domain_field("opportunities", pm, year, mg["opportunities"])
            if mg.get("challenges"):
                if is_mr:
                    mg["challenges"] = _expand_year_domain_field_mr("challenges", pm, year, mg["challenges"])
                elif is_hi:
                    pass  # keep Hindi text as-is
                else:
                    from backend.app.services.content.detailed_fields import expand_year_domain_field
                    mg["challenges"] = expand_year_domain_field("challenges", pm, year, mg["challenges"])
            if not is_mr and not is_hi:
                for wk in mg.get("weekly_guide", []):
                    wk["focus"] = (
                        f"{wk.get('focus', '')} "
                        f"Align actions with Personal Month {pm} — small consistent steps outperform sporadic effort."
                    )

    # User profile narrative
    u = payload["user"]
    if is_mr:
        payload["user"]["profile_narrative"] = (
            f"{u['full_name']}, {u['date_of_birth']} रोजी {u['birth_time']} वाजता "
            f"{u['birth_place']} येथे जन्मले, "
            "नाव आणि जन्मतारखेत एनकोड केलेली एक अनोखी वैश्विक स्वाक्षरी घेऊन येतात. "
            "हा अहवाल पायथागोरियन अंकशास्त्र, लो शु ग्रीड विश्लेषण, "
            "ज्योतिष-शैली जन्म प्रोफाइलिंग आणि पाच वर्षाच्या वैयक्तिक वर्ष अंदाजाद्वारे "
            "ती स्वाक्षरी उलगडतो."
        )
    elif is_hi:
        payload["user"]["profile_narrative"] = (
            f"{u['full_name']}, {u['date_of_birth']} को {u['birth_time']} बजे "
            f"{u['birth_place']} में जन्मे, "
            "नाम और जन्मतिथि में एन्कोड की गई एक अनूठी ब्रह्मांडीय हस्ताक्षर लेकर आए हैं। "
            "यह रिपोर्ट पाइथागोरियन अंकज्योतिष, लो शु ग्रिड विश्लेषण, "
            "ज्योतिष-शैली जन्म प्रोफाइलिंग और पाँच वर्षीय व्यक्तिगत वर्ष पूर्वानुमान के माध्यम से "
            "उस हस्ताक्षर को उजागर करती है।"
        )
    else:
        payload["user"]["profile_narrative"] = (
            f"{u['full_name']}, born on {u['date_of_birth']} at {u['birth_time']} in {u['birth_place']}, "
            f"carries a unique cosmic signature encoded in name and birth date. "
            f"This report decodes that signature through Pythagorean numerology, Lo Shu grid analysis, "
            f"astrology-style birth profiling, and five-year Personal Year forecasts — "
            f"every field below is interpreted in full detail for practical spiritual guidance."
        )

    if payload.get("spiritual_message"):
        if is_mr:
            payload["spiritual_message"] += (
                " शिस्त आणि भक्तीने आपला मार्ग चाला. "
                "कृती वैश्विक लयीशी जुळवण्यासाठी प्रत्येक वैयक्तिक वर्षी आणि वाढदिवसाला हा अहवाल पुन्हा वाचा."
            )
        elif is_hi:
            payload["spiritual_message"] += (
                " शिस्त और भक्ति के साथ अपना मार्ग चलें। "
                "कृति को ब्रह्मांडीय लय के साथ संरेखित करने के लिए प्रत्येक व्यक्तिगत वर्ष और जन्मदिन पर इस रिपोर्ट को पुनः पढ़ें।"
            )
        else:
            payload["spiritual_message"] += (
                " Walk your path with discipline and devotion. "
                "Revisit this report each Personal Year and birthday to align actions with cosmic rhythm."
            )

    payload["interpretation"] = interp
    payload["core_analyses"] = core
    payload["loshu_detailed"] = ld
    payload["astro_report"] = astro
    return payload


YEAR_DOMAIN_FIELDS = {
    "career", "financial", "relationships", "health", "spiritual",
    "opportunities", "challenges", "remedies",
}


def _reduce(n):
    from backend.app.services.numerology.calculator import reduce_number
    return reduce_number(n, False) if n > 9 else n
