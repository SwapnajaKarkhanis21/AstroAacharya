# ASTRO AACHARYA
### A Spiritual Intelligence Platform for Personalized Astrology and Numerology
**D Y Patil International University, Akurdi, Pune — July 2026**

---

## SLIDE 1 — Introduction (Objective & Problem Statement)

**Background:**
- Vedic Astrology & Pythagorean Numerology are deeply rooted in Indian culture
- No platform delivers personalised, multilingual, computed reports digitally
- 900M+ internet users | 60%+ prefer regional language | 13B+ UPI transactions/month

**Objectives:**
- Automate Numerology — Life Path, Destiny, Soul Urge, Personality, Birthday, Maturity, Lo Shu Grid
- Automate Vedic Astrology — Sun/Moon sign, Ascendant, 9 planets, Doshas, Yogas, 5-yr forecast
- Generate PDFs in English, Hindi, Marathi with correct Devanagari rendering
- UPI screenshot-based payment — no gateway API needed
- 3 role-based portals: User, Expert, Admin (JWT auth + IP whitelist)
- Deterministic rule-based AI assistant — 21 intents, no LLM dependency

**Problem Statement:**

| # | Gap |
|---|---|
| 1 | No personalised computation — generic horoscopes, not birth-data-specific |
| 2 | No regional language PDFs — no Hindi/Marathi with correct Devanagari |
| 3 | Fragmented delivery — reports and consultations unlinked |
| 4 | UPI not supported — excludes 400M+ Indian users |
| 5 | No domain-specific assistant — LLMs are inconsistent and culturally inaccurate |

---

## SLIDE 2 — Literature Survey

**Existing Systems:**

| Platform | Personalised | Language | UPI | Expert Integration |
|---|---|---|---|---|
| AstroSage / AstroVed | Strong Vedic, weak numerology | English only | ❌ | Consultation unlinked to report |
| Numerologist.com | Numerology only | English only | ❌ | None |
| GaneshaSpeaks | Mixed auto + manual | Hindi/Marathi via translation | Partial | Basic booking |
| Mypanchang.com | Chart display only | English + partial | ❌ | None |
| ChatGPT / LLMs | Context-aware, not domain-specific | Unreliable | N/A | N/A |
| **Astro Aacharya** | **✅ Fully computed from birth data** | **✅ EN/HI/MR native PDFs** | **✅ UPI-first** | **✅ Report-linked** |

**Drawbacks of Existing Systems:**
- Generic content — not computed from actual birth data
- Regional language = translated English, not native Devanagari PDF
- No unified astrology + numerology in one report
- Consultation bookings not linked to computed report
- No deterministic, offline, domain-specific assistant

---

## SLIDE 3 — Proposed Methodology

**Architecture:** Monolithic FastAPI app — serves REST API + static portals from single process

```
Browser/Mobile → FastAPI (main.py)
  ├── /user/*  /expert/*  /admin/* (IP-restricted)
  ├── REST API: /auth /reports /payments /consultations /experts /assistant
  ├── Service Layer: NumerologyService · AstrologyService · PDFGenerator · AssistantPipeline
  ├── SQLAlchemy ORM ←→ SQLite (dev) / PostgreSQL (prod)
  └── ThreadPoolExecutor (async PDF generation)
```

**Report Pipeline (7 Steps):**
1. User submits birth data → report created (`pending_payment`)
2. User pays via UPI → uploads screenshot (`payment_submitted`)
3. Admin verifies screenshot → (`approved`)
4. Admin triggers PDF → background thread pool (`generating`)
5. Numerology + Astrology engines compute all parameters
6. ReportLab + HarfBuzz generate multilingual PDF → (`ready`)
7. User downloads via report code

**Tools Used:**

| Tool | Purpose |
|---|---|
| FastAPI 0.110+ | REST API + static serving |
| Python 3.11+ | Core language |
| SQLAlchemy 2.x | ORM |
| SQLite / PostgreSQL | Dev / Prod database |
| ReportLab 4.x | PDF generation |
| HarfBuzz | Devanagari script shaping |
| PyJWT + passlib | JWT auth + bcrypt hashing |
| Pydantic v2 | Input/output validation |
| Uvicorn + Gunicorn | ASGI production server |

---

## SLIDE 4 — Analysis and Design

**Database Schema (Core Tables):**

| Table | Key Columns |
|---|---|
| `users` | id, full_name, email, DOB, birth_time, birth_place, language |
| `reports` | id, report_code, type, status, pdf_path, language, expert_id |
| `numerology_reports` | life_path, destiny, soul_urge, personality, loshu_grid, lucky data |
| `astrology_reports` | sun_sign, moon_sign, ascendant, planets (JSON), houses (JSON), doshas, yogas |
| `payments` | screenshot_path, amount, status, upi_reference |
| `consultations` | user_id, expert_id, report_id, mode, fee, status |

**Report Status State Machine:**
`pending_payment` → `payment_submitted` → `approved` → `generating` → `ready`
*(rejected / error paths at each stage)*

**Role-Based Access Control:**

| Action | User | Expert | Admin |
|---|---|---|---|
| Order report / upload payment | ✅ | ❌ | ❌ |
| Download own report | ✅ | ❌ | ❌ |
| View assigned reports / add notes | ❌ | ✅ | ✅ |
| Accept/decline consultation | ❌ | ✅ | ❌ |
| Verify payments / generate PDF | ❌ | ❌ | ✅ |
| Manage expert accounts | ❌ | ❌ | ✅ |

**Security:** JWT (HS256) · Admin IP whitelist middleware · bcrypt passwords · Pydantic validation · File extension checks

---

## SLIDE 5 — Result and Discussions

**Functional Coverage:**

| Feature | Status |
|---|---|
| Numerology — 8 numbers, Lo Shu Grid, lucky data | ✅ Complete |
| Astrology — 9 planets, 12 houses, 8 doshas, yogas, 5-yr forecast | ✅ Complete |
| PDF in English / Hindi / Marathi (Devanagari) | ✅ Complete |
| UPI payment + screenshot + admin verification | ✅ Complete |
| Expert portal — notes, uploads, consultations, earnings | ✅ Complete |
| Admin panel — IP-restricted, async PDF, lifecycle management | ✅ Complete |
| AI Assistant — 21 intents, 5 components, interaction logging | ✅ Built |
| Assistant live HTTP endpoints | ⚠️ Pending |

**Performance:**

| Metric | Value |
|---|---|
| API response time | < 200 ms |
| PDF generation (English) | 2–3 seconds |
| PDF generation (Hindi/Marathi) | 5–8 seconds |
| Background PDF workers | 4 (ThreadPoolExecutor) |
| Pricing | Numerology ₹99 · Astrology ₹99 · Combined ₹149 |

**Limitations:**
- Astrology uses rule-based approximations — not Swiss Ephemeris precision
- UPI verification is manual — admin reviews each screenshot
- Birth place stored as text — no geocoding to lat/lng
- Assistant UI endpoints not yet wired
- Web-only — no mobile app or PWA

---

## SLIDE 6 — Conclusions

**Key Achievements:**
- ✅ Delivers birth-data-specific reports in English, Hindi, Marathi with accurate Devanagari rendering
- ✅ UPI screenshot workflow functional — no external gateway required
- ✅ Expert portal provides certified human annotation and consultation management
- ✅ Deterministic assistant — zero cost, offline, no LLM hallucinations
- ✅ Single monolithic FastAPI deployment supports full portal + API stack

**Future Work:**
- 🔭 Integrate **Swiss Ephemeris (PySwissEph)** for precise planetary computation
- 💳 Automate payments via **Razorpay / Cashfree webhook APIs**
- 🗺️ Add **Geocoding API** for birth place → latitude/longitude
- 🤖 Activate assistant HTTP endpoints + session-level context memory
- 📱 Build **Progressive Web App (PWA)** for mobile users
- 🌐 Expand languages — Gujarati, Tamil, Telugu, Kannada, Bengali

> *Astro Aacharya demonstrates that a rule-based, computationally deterministic approach can deliver high-quality, culturally appropriate spiritual intelligence at scale — without reliance on LLMs or expensive third-party APIs.*

---

## SLIDE 7 — References

1. Sharma, V. K. (2003). *Fundamentals of Vedic Astrology*. Lotus Press.
2. Pillai, T. V. S. (2015). *Lo Shu Grid Numerology*. Sterling Publishers.
3. Bachmann, A. (2007). *Pythagorean Numerology*. Hay House.
4. Kumar, R., & Singh, P. (2019). *Jyotish: The Art and Science of Vedic Astrology*. Rupa Publications.
5. Bocklisch et al. (2017). *Rasa: Open Source Language Understanding and Dialogue Management*. arXiv:1712.05181.
6. FastAPI Documentation — https://fastapi.tiangolo.com
7. SQLAlchemy Documentation — https://docs.sqlalchemy.org
8. ReportLab User Guide — https://www.reportlab.com/docs/reportlab-userguide.pdf
9. HarfBuzz — https://harfbuzz.github.io
10. NPCI UPI Statistics (2024) — https://www.npci.org.in
11. Pydantic Documentation — https://docs.pydantic.dev
12. IAMAI India Internet Report 2024
13. JWT RFC 7519 — https://datatracker.ietf.org/doc/html/rfc7519
14. MeitY Digital India Annual Report (2023)
15. Uvicorn — https://www.uvicorn.org
16. PassLib Documentation — https://passlib.readthedocs.io
17. Swiss Ephemeris — https://www.astro.com/swisseph

---

*Astro Aacharya — D Y Patil International University, Akurdi, Pune — July 2026*
