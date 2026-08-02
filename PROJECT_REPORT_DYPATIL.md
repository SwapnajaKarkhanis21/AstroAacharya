–# ASTRO AACHARYA
## A Spiritual Intelligence Platform for Personalized Astrology and Numerology

---

**D Y PATIL INTERNATIONAL UNIVERSITY, AKURDI PUNE**

---

## DECLARATION

I hereby declare that the project report titled **"Astro Aacharya — A Spiritual Intelligence Platform for Personalized Astrology and Numerology"** submitted in partial fulfilment of the requirements for the degree is a bonafide record of original work carried out by me. The content of this report has not been submitted to any other university or institution for the award of any degree or diploma.

**Name:** ___________________________

**Roll No.:** ___________________________
**Date:** July 2026

**Signature:** ___________________________

---

## CERTIFICATE

This is to certify that the project report titled **"Astro Aacharya — A Spiritual Intelligence Platform for Personalized Astrology and Numerology"** has been successfully completed under my guidance and supervision in partial fulfilment of the degree requirements at D Y Patil International University, Akurdi, Pune.

**Guide Name:** ___________________________

**Designation:** ___________________________

**Department:** ___________________________

**Date:** July 2026

**Signature:** ___________________________

---

## ACKNOWLEDGMENT

I would like to express my sincere gratitude to my project guide for their continuous support, encouragement, and valuable guidance throughout the development of this project. I am also thankful to the faculty and staff of D Y Patil International University, Akurdi, Pune, for providing the resources and infrastructure necessary to carry out this work. Finally, I thank my family and friends for their constant motivation and moral support.

---

## ABSTRACT

Astro Aacharya is a full-stack, multilingual web platform designed to automate the generation of personalised astrology and numerology reports for Indian users, while simultaneously facilitating paid consultations with certified human experts. The platform is built using **FastAPI** (Python) on the backend, **SQLAlchemy ORM** with SQLite (development) and PostgreSQL (production) as the database layer, and static HTML/CSS/JavaScript for three role-based frontend portals — User, Expert, and Admin.

The core engine computes all major **Pythagorean numerology** parameters — Life Path, Destiny, Soul Urge, Personality, Birthday, Maturity numbers, and Lo Shu Grid analysis — directly from the user's date of birth and full name. In parallel, the **Vedic astrology** engine computes the user's Sun sign, Moon sign, Ascendant (Lagna), planetary placements across 12 houses, Dosha analysis (Mangal, Kaal Sarpa, Shrapit, and others), Yoga analysis, and a five-year predictive forecast. Reports are delivered as **ReportLab-generated PDFs with full Devanagari script support** (via HarfBuzz text shaping) in three languages — **English, Hindi, and Marathi**.

Payments are handled through an India-first **UPI screenshot verification** workflow. A rule-based AI assistant — built using regex-based intent detection across 21 intent categories, a knowledge engine, a rule engine, and a multilingual response builder — is architecturally complete and ready for endpoint activation. An expert portal allows astrologers and numerologists to review reports, add notes, upload custom files, and manage consultations. The admin panel is IP-access-restricted and supports payment verification, PDF generation (in a non-blocking background thread pool), and full system management.

The platform addresses the critical gap in the Indian digital astrology market: the absence of an automated, multilingual, culturally accurate, and affordable report delivery system tied to a structured expert consultation workflow.

**Keywords:** Astrology, Numerology, Vedic, FastAPI, Python, Multilingual PDF, UPI Payments, Rule-Based AI, SQLAlchemy, ReportLab, HarfBuzz, Devanagari

---

## LIST OF FIGURES

| Figure No. | Caption |
|---|---|
| Figure 3.1 | System Architecture Block Diagram |
| Figure 3.2 | Report Generation Pipeline |
| Figure 4.1 | Entity-Relationship (ER) Diagram |
| Figure 4.2 | Data Flow Diagram — Report Lifecycle |
| Figure 4.3 | Class Diagram — Core Models |
| Figure 4.4 | Report Status State Machine |

---

## LIST OF TABLES

| Table No. | Caption |
|---|---|
| Table 2.1 | Comparison of Existing Astrology Platforms |
| Table 3.1 | Tools and Technologies Used |
| Table 3.2 | Advantages and Disadvantages of the Proposed System |
| Table 4.1 | Database Schema — Core Tables |
| Table 4.2 | Role-Based Access Control Matrix |
| Table 5.1 | Report Types and Pricing |
| Table 5.2 | Numerology Numbers Computed |

---

## TABLE OF CONTENTS

| Section | Title | Page |
|---|---|---|
| — | Declaration | i |
| — | Certificate | iii |
| — | Acknowledgment | iv |
| — | Abstract | v |
| — | List of Figures | vii |
| — | List of Tables | viii |
| **1** | **Introduction** | 1 |
| 1.1 | Background | 1 |
| 1.2 | Objectives | 1 |
| 1.3 | Problem Statement | 1 |
| **2** | **Literature Survey** | 2 |
| 2.1 | Literature Review | 2 |
| 2.2 | Drawbacks of Existing System | 2 |
| 2.3 | Gaps Identified | 2 |
| 2.4 | Objective | 2 |
| **3** | **Proposed Methodology** | 3 |
| 3.1 | Proposed Methodology | 3 |
| 3.2 | Block Diagram | 3 |
| 3.3 | Tools Used | 3 |
| 3.4 | Advantage & Disadvantage | 3 |
| **4** | **Analysis and Design** | 4 |
| 4.1 | ER Diagram | 4 |
| 4.2 | Class & Object Diagram | 4 |
| 4.3 | Data Flow Diagram | 4 |
| 4.4 | Report Status State Machine | 4 |
| **5** | **Results and Discussions** | 5 |
| **6** | **Conclusions** | 6 |
| — | References | 7 |

---

## 1. INTRODUCTION

---

Astrology and numerology are deeply rooted in Indian culture, yet access to personalised readings remains manual, expensive, and language-restricted. Most digital platforms offer only generic sun-sign content — not reports computed from an individual's actual birth data. **Astro Aacharya** is a full-stack web platform that automates the computation and PDF delivery of personalised Vedic astrology and Pythagorean numerology reports in English, Hindi, and Marathi, with a UPI-based payment workflow, an expert consultation portal, and a rule-based AI assistant — built entirely for the Indian digital market.

---

### 1.1 Background

**Vedic Astrology** (*Jyotish Shastra*) is one of the six Vedangas and dates back over 5,000 years. It maps nine planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu) across twelve houses in a birth chart (*Kundali*) computed from the user's exact date, time, and place of birth. From this chart, astrologers derive guidance on career, marriage, health, doshas (unfavourable patterns), and yogas (auspicious combinations).

**Numerology** (Pythagorean system) derives personality traits and life patterns from a person's birth date and full name. Core numbers — Life Path, Destiny, Soul Urge, Personality, Birthday, Maturity — each reveal a different dimension of identity. The Lo Shu Grid (3×3 magic square from birth date digits) further highlights missing energies and dominant traits.

Despite their cultural significance, personalised digital delivery of these services is still largely absent in India. Existing platforms serve generic content in English only. With **900 million+ internet users**, 60%+ preferring regional language content (IAMAI, 2024), and **13 billion+ UPI transactions per month** (NPCI, 2024), the infrastructure exists — but no platform has fully utilised it for personalised, multilingual astro-numerology service delivery.

---

### 1.2 Objectives

1. Automate computation of all Pythagorean numerology numbers (Life Path, Destiny, Soul Urge, Personality, Birthday, Maturity, Personal Year, Lo Shu Grid) with multilingual interpretations.
2. Automate Vedic astrology computation — Sun/Moon sign, Ascendant, nine planetary house placements, Dosha analysis, Yoga identification, and five-year forecast — from birth date, time, and place.
3. Generate PDF reports with correct Devanagari rendering in English, Hindi, and Marathi using ReportLab and HarfBuzz.
4. Implement a UPI screenshot-based payment workflow requiring no payment gateway API.
5. Build three role-specific portals — User, Expert, Admin — with JWT-based auth and IP-whitelisted admin access.
6. Build a deterministic rule-based AI assistant (21 intent categories, regex pattern matching) with no external LLM dependency.
7. Enable experts to annotate reports, upload remedy files, and manage paid consultations (₹1,000/hour).

---

### 1.3 Problem Statement

The Indian digital astrology market lacks a unified system that solves all of the following simultaneously:

- **No personalised computation** — Most platforms show generic horoscopes, not reports calculated from the user's actual birth data.
- **No regional language PDFs** — No platform generates computed, birth-data-specific reports in Hindi or Marathi with correct Devanagari script in downloadable PDF format.
- **Fragmented delivery** — Auto-generated reports and expert consultations exist as separate, unlinked products with no shared digital workspace.
- **UPI not supported** — Platforms with quality personalised reports use Stripe or PayPal, excluding India's 400 million+ UPI users.
- **No domain-specific assistant** — Generic LLMs (ChatGPT, Gemini) mix Western and Vedic systems and cannot guarantee culturally accurate, consistent answers.

Astro Aacharya resolves all five gaps within a single integrated platform.

---

## 2. LITERATURE SURVEY

---

This chapter surveys the current digital astrology and numerology landscape, evaluates the strengths and weaknesses of existing systems, and defines the functional gaps that Astro Aacharya is designed to fill.

### 2.1 Literature Review

A systematic review of existing commercial and academic solutions highlights the limitations of the current market for personalised Indian astrology and numerology.

**AstroSage.com and AstroVed.com** are among the largest Indian astrology portals. They provide automated Kundali generation, daily and monthly horoscopes, and paid consultations via phone or video. AstroSage uses Swiss Ephemeris for planetary computations and derives a wide set of Vedic predictions. Despite the depth of their astrology engine, the platform is limited to English and offers numerology only as a secondary feature with generic interpretations rather than fully computed personalised reports. The consultation workflow is not linked directly to the generated chart, which reduces traceability between payment and outcome.

**Numerologist.com** concentrates on Pythagorean numerology and offers name and birthdate analysis with well-structured reporting. Its strength lies in numerology-specific interpretation, but it does not support Vedic astrology at all. Additionally, its payment model relies on Western gateways such as Stripe, making it less accessible to Indian users who prefer UPI. The platform also does not provide regional language report generation.

**GaneshaSpeaks.com** is an Indian service that bundles astrology and numerology. It provides both automated computation and manually generated commentary written by in-house astrologers. However, its regional language support is essentially a translation layer rather than a native language delivery of birth-data-specific computed reports. Marathi and Hindi outputs are often simple translations of English templates instead of independently formatted reports with correctly shaped Devanagari text.

**Mypanchang.com** and **ProAstrologer.com** offer digital Kundali charts and basic prediction tools. These platforms typically show a graphical chart and short textual interpretations, but they do not create downloadable, structured PDF reports with both astrology and numerology in the same document. The user experience is scattered, requiring separate steps for chart visualization, consultation booking, and report access.

**Academic sources** such as Sharma (2003) and Pillai (2015) provide foundational theory. Sharma formalises the mathematical methods for ascendant and planetary position computation based on sidereal time and geographical longitude. Pillai describes the Lo Shu Grid method for numerology, detailing how missing and repeated birth date digits correlate with personality traits. These sources support the underlying algorithms used in Astro Aacharya.

**Technical research** in document generation and natural language interfaces is also relevant. ReportLab and HarfBuzz together form the established practice for generating multi-language PDFs with complex scripts. The ReportLab documentation emphasises that Devanagari rendering requires pre-shaped glyph sequences for accurate printing. Meanwhile, the Rasa NLU paper (Bocklisch et al., 2017) demonstrates that a domain-limited regex-based intent engine can be highly effective for fixed-scope conversational applications.

Despite the availability of many astrology services, there is still no unified platform that combines the following capabilities:

- birth-data-specific numerology and astrology computation
- downloadable PDF report generation in Hindi, Marathi, and English
- UPI-first payment verification
- integrated expert consultation and annotation
- deterministic rule-based assistant support

These observations establish the practical need for Astro Aacharya.

---

### 2.2 Drawbacks of Existing Systems

The existing systems were analysed across five dimensions: report personalisation, language support, payment accessibility, expert integration, and automation transparency.

| Existing System | Report Personalisation | Language Support | Payment Access | Expert Integration | Automation Transparency |
|---|---|---|---|---|---|
| AstroSage / AstroVed | Strong Vedic computation, generic numerology | English only, limited regional translations | Credit card / net banking | Consultation separate from report | Chart and narrative generated, but no human review linking report to payment |
| Numerologist.com | Detailed numerology only | English only | Stripe / PayPal | None | Computation clear but limited to numerology |
| GaneshaSpeaks | Mixed automated and manual content | Hindi / Marathi via translation | Indian + international gateways | Basic consultation booking | Semi-automated, not end-to-end digital workflow |
| Mypanchang.com | Chart display, not full report | English + partial regional | Limited | None | Visualization-oriented, not report-oriented |
| Generic Kundali apps | Chart generation only | English / Hindi UI only | N/A | None | No downloadable computed narrative |
| ChatGPT / LLM-based solutions | Potentially context-aware, but not domain-specific | Multi-language but unreliably accurate | N/A | N/A | Black-box output, risk of cultural drift |

The key drawbacks are:

- Many platforms provide only generic or partial content instead of a fully computed personalised birth report.
- Hindi and Marathi are often treated as afterthought translations rather than first-class generated outputs.
- UPI payment support is absent or indirect, despite being the dominant mode of digital payment in India.
- Expert consultation workflows are not integrated with the computed report lifecycle.
- No publicly available system provides a rule-based assistant that is deterministic and confined to Vedic/ numerological knowledge.

---

### 2.3 Gaps Identified

Based on the literature survey and market analysis, five major gaps were identified that Astro Aacharya addresses:

1. **Gap 1 — Multilingual computed reports:** Existing systems do not generate fully personalised astrology and numerology reports in Hindi and Marathi with correct script rendering. Most regional outputs are translations of English templates rather than independently shaped Devanagari PDFs.

2. **Gap 2 — Unified platform:** Astrology and numerology are typically sold as separate products or separate modules, forcing users to navigate multiple systems. There is no single workflow that combines both computations into one downloadable report.

3. **Gap 3 — Expert-report integration:** Digital astrology services may offer consultation bookings, but these bookings are not systematically linked to the exact computed report. There is no process for experts to annotate a specific report or upload remedy documents against it.

4. **Gap 4 — UPI-native payment workflow:** The dominant Indian payment channel is UPI, yet most personalised report platforms use global payment gateways or require credit/debit cards. The lack of a UPI-first flow creates friction for the primary target audience.

5. **Gap 5 — Deterministic assistant support:** AI assistants in this domain are either absent or rely on external large language models. Without a deterministic, rule-based assistant, users cannot obtain consistent, culturally accurate answers grounded in the platform’s own astrology and numerology model.

These gaps define both the functional requirements and the architectural priorities for the project.

---

### 2.4 Objective

The objective of Astro Aacharya is to develop an integrated, secure, multilingual, and culturally accurate digital platform for personalised spiritual guidance. The project aims to:

- Compute complete Pythagorean numerology profiles from birth date and full name, including Life Path, Destiny, Soul Urge, Personality, Birthday, Maturity, and Lo Shu Grid analysis.
- Compute Vedic astrology profiles from birth date, time, and place, including Sun sign, Moon sign, Ascendant, planetary positions, house analysis, Dosha identification, Yoga recognition, and a predictive forecast.
- Generate downloadable reports in PDF format with correct Devanagari rendering for Hindi and Marathi.
- Implement a UPI screenshot verification workflow that avoids reliance on external gateway APIs.
- Build role-based portals for users, experts, and admins, with secure JWT authentication and admin IP whitelist control.
- Provide a deterministic rule-based assistant that answers user queries within a defined spiritual domain.
- Create an expert consultation workflow that connects experts and users through report-specific notes, file uploads, and consultation scheduling.

These objectives were chosen to close the functional gaps while keeping the architecture practical for deployment and maintainability.

---

## 3. PROPOSED METHODOLOGY

---

This chapter defines the system architecture, the development approach, the tools chosen, and the trade-offs involved in implementing Astro Aacharya.

### 3.1 Proposed Methodology

Astro Aacharya is implemented as a monolithic FastAPI application that serves both APIs and static content. The architecture is intentionally modular, with clearly separated concerns in the following layers:

- **Routing layer:** HTTP endpoints are grouped by function: authentication, reports, payments, experts, consultations, admin operations, and the assistant. Each router is responsible for request validation and response formatting.
- **Service layer:** Business logic is encapsulated in service classes. Report creation, numerology calculations, astrology calculations, PDF generation, payment handling, and assistant reasoning each live in their own service module.
- **Data modeling layer:** SQLAlchemy ORM models define the relational schema for users, reports, payments, experts, consultations, and assistant logs. This layer also manages associations and cascade behavior for related records.
- **Presentation layer:** PDF generation is handled by ReportLab with HarfBuzz shaping for Devanagari text. Static HTML/CSS/JavaScript frontends are served as content from the same backend process.

The core workflow follows a seven-step asynchronous pipeline:

1. User submits birth data and selects a report type and language.
2. The system validates inputs and stores a pending report record.
3. The user uploads a UPI payment screenshot to confirm payment.
4. Admin reviews the screenshot and approves or rejects the payment.
5. When approved, the report is sent to a background thread pool for computation.
6. Numerology and astrology engines compute the report content.
7. The PDF generator assembles the final document and updates the status to ready.

This design ensures that heavy operations do not block API responsiveness. The use of a `ThreadPoolExecutor` isolates CPU-bound PDF generation from the main async event loop.

The assistant module uses a deterministic four-stage pipeline:

- **Intent detection:** A regex-based matcher identifies the user’s query category from a limited set of 21 intents.
- **Knowledge retrieval:** The knowledge engine fetches the appropriate informational content for the detected intent.
- **Rule checks:** The rule engine validates whether the user has the proper authorization and whether the requested report data is available.
- **Response building:** The response builder constructs a multilingual answer using template text and dynamic report values.

Because the assistant operates over a closed set of intents and does not call external LLM APIs, it provides consistent, predictable responses.

Security and access control are core design requirements. Authentication uses JWT tokens with HS256 signing, and user roles are enforced at the router level. Admin endpoints are protected by an IP whitelist middleware, which rejects requests from unauthorized network addresses before they reach the route handlers.

Compliance with Indian user expectations also guided the design: UPI screenshot payment fits the local payment behaviour, regional language reports address vernacular accessibility, and expert annotations create an audit trail for paid consultations.

---

### 3.2 Block Diagram

The architectural block diagram illustrates the major components and their interactions.

```
┌─────────────────────────────────────────────────────────────┐
│                    BROWSER / MOBILE CLIENT                  │
└────────────┬───────────────────────────────────┬────────────┘
             │ HTTP Requests                     │ Static Files
             ▼                                   ▼
┌────────────────────────────────────────────────────────────┐
│             FastAPI Application  (main.py)                 │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │ /user/*     │  │  /expert/*   │  │   /admin/*       │  │
│  │ User Portal │  │ Expert Portal│  │  (IP-restricted) │  │
│  └─────────────┘  └──────────────┘  └──────────────────┘  │
│                                                            │
│  ┌────────────────────────────────────────────────────┐   │
│  │                  REST API Routers                  │   │
│  │  /auth  /reports  /payments  /consultations        │   │
│  │  /experts  /admin  /assistant  /users              │   │
│  └──────────────────────┬─────────────────────────────┘   │
│                         │                                  │
│  ┌──────────────────────▼─────────────────────────────┐   │
│  │              Service Layer                         │   │
│  │  NumerologyService  AstrologyService  ReportService│   │
│  │  AssistantPipeline  PDFGenerator  SecurityService  │   │
│  └──────────────────────┬─────────────────────────────┘   │
│                         │                                  │
│  ┌──────────────────────▼─────────────────────────────┐   │
│  │         SQLAlchemy ORM  ←→  Database               │   │
│  │         (SQLite dev / PostgreSQL prod)             │   │
│  └────────────────────────────────────────────────────┘   │
│                                                            │
│  ┌────────────────────────────────────────────────────┐   │
│  │   ThreadPoolExecutor  (PDF generation — async)     │   │
│  └────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────┘
```

The diagram shows the client on the left, the FastAPI backend in the center, and the persistent storage and background processing components on the right. The service layer is the heart of the application, orchestrating calculations, document generation, and access checks.

---

### 3.3 Tools Used

Table 3.1: Tools and Technologies Used

| Category | Tool / Library | Version | Purpose |
|---|---|---|---|
| Backend Framework | FastAPI | 0.110+ | REST API and static file serving |
| Language | Python | 3.11+ | Core application language |
| ORM | SQLAlchemy | 2.x | Database abstraction and migrations |
| Database (dev) | SQLite | 3.x | Local development database |
| Database (prod) | PostgreSQL | 15+ | Production relational database |
| PDF Generation | ReportLab | 4.x | PDF layout and rendering |
| Script Shaping | HarfBuzz | — | Devanagari conjunct rendering for Hindi/Marathi |
| Auth | PyJWT + passlib | — | JWT token generation, bcrypt password hashing |
| Data Validation | Pydantic v2 | 2.x | Request/response schema validation |
| ASGI Server | Uvicorn + Gunicorn | — | Production HTTP server |
| Tunneling (dev) | ngrok | — | Public URL for local development |
| Frontend | HTML5 / CSS3 / JS | — | Static portals (User, Expert, Admin) |
| Version Control | Git | — | Source code management |

The choice of these tools aims to balance developer productivity, platform stability, and support for multilingual output. FastAPI provides robust async support and automatic schema generation, while SQLAlchemy enables clear relational modeling. ReportLab and HarfBuzz are the established pair for PDF generation with complex Indic scripts.

---

### 3.4 Advantage & Disadvantage

Table 3.2: Advantages and Disadvantages of the Proposed System

| Aspect | Advantage | Disadvantage |
|---|---|---|
| **Automation** | Full report generated in seconds from birth data; no manual computation required | Rule-based astrology uses approximate calculations — not Swiss Ephemeris precision |
| **Multilingual PDF** | Correct Devanagari rendering for Hindi and Marathi via HarfBuzz; regional users served natively | HarfBuzz shaping adds 3–8 seconds to PDF generation time for Devanagari reports |
| **UPI Payment** | India-native, no payment gateway API required; zero transaction fees for the platform | Payment verification is manual (admin reviews screenshot); adds human delay |
| **Rule-Based Assistant** | Deterministic, no per-query cost, no LLM hallucinations, works offline | Cannot handle queries outside predefined intent taxonomy; no context memory across sessions |
| **Monolithic Architecture** | Simple deployment (single process, no microservices); easy local development | Scaling individual components (e.g., PDF generation only) requires full application replication |
| **IP-Whitelisted Admin** | Strong access control against unauthorised admin access | Requires fixed IP or VPN for admin; cannot manage platform from unknown networks |
| **Expert Portal** | Certified experts can annotate and personalise reports; adds human value | Expert activation is manual (admin must enable each account) |

Beyond the table, the methodology highlights trade-offs such as the balance between immediate offline accessibility and the need for future integration with precise ephemeris APIs, and between deterministic assistant responses and the flexibility of data-driven natural language models.

---

## 4. ANALYSIS AND DESIGN

---

This chapter documents the internal structure, data models, and process flows of Astro Aacharya.

### 4.1 Architectural Layers

The application is designed as a layered architecture:

- **Presentation layer:** Static HTML/CSS/JS pages for users, experts, and admins, plus PDF output generation.
- **API layer:** FastAPI routers handle incoming HTTP requests and return JSON or file responses.
- **Business layer:** Service classes for reports, payments, expert workflows, and assistant logic.
- **Persistence layer:** SQLAlchemy models and database access.
- **Background processing:** Thread pool for asynchronous PDF generation.

Each layer communicates through well-defined interfaces, reducing coupling and making it easier to extend the system later.

### 4.2 Domain Model Summary

The central domain entities are:

- **User:** Represents the customer who orders a report. Stores personal birth details, language preference, and contact information.
- **Report:** Represents a specific ordered report, including type, status, assigned expert, generated PDF path, and associated user.
- **Payment:** Stores UPI screenshot metadata and verification status.
- **Expert:** Represents a human astrologer or numerologist with assigned reports and consultation history.
- **Consultation:** Represents a paid expert service linked to a report.
- **NumerologyReport / AstrologyReport:** Stores computed content for each report type in normalized tables.
- **AssistantLog:** Stores assistant interactions for auditing and future tuning.

These models allow the platform to maintain a complete audit trail from order placement through delivery.

### 4.3 Report Generation Pipeline

The report generation pipeline is the most critical part of the system. It consists of the following subcomponents:

- **Input validation:** Birth date, birth time, and birth place are validated before record creation. Invalid or missing data prevents the pipeline from starting.
- **Payment collection:** Users upload a UPI transaction screenshot to confirm payment. The screenshot is stored on disk and linked to a payment record.
- **Admin verification:** Admins manually review the screenshot and update the payment and report status.
- **Computation engines:** The numerology and astrology engines transform input data into structured results.
- **PDF assembly:** The generator module formats the computed data into a multilingual PDF and saves it to storage.
- **Delivery:** Completed reports are made available for user download via secure endpoints.

This pipeline can be extended in the future to support additional report types or automated payment verification.

### 4.4 Security and Access Controls

The following security controls are enforced:

- **JWT authentication:** Both user and expert routes require valid JWT tokens.
- **Role-based access:** Users, experts, and admins have separate permissions and route access.
- **Admin IP whitelist:** Admin routes are only accessible from configured IP addresses.
- **Input sanitization:** File uploads are validated to avoid invalid content and path traversal.
- **Report ownership checks:** Users can only download reports they ordered.

These controls reduce the chance of unauthorized access and protect customer data.

### 4.5 Data Flow Summary

The data flow diagrams in this chapter describe how information moves through the system, from user input to PDF output.

The `reports` table is the central coordination point. It stores the lifecycle status of the report and links to the user, expert, payment, and generated PDF.

The `numerology_reports` and `astrology_reports` tables allow detailed analytics and future enhancements such as caching or report re-generation without repeating the entire payment workflow.

### 4.6 Integration Points

Key integration points in the design include:

- **PDF generation library:** ReportLab is the main integration for PDF layout.
- **Devanagari shaping:** HarfBuzz is integrated before PDF rendering to ensure Kannada-style glyph combination for Hindi and Marathi text.
- **Background execution:** The `ThreadPoolExecutor` integration allows non-blocking report generation.
- **Static frontend serving:** The backend serves HTML/JS files directly, simplifying deployment.

These integration decisions contribute to a coherent and maintainable system.

### 4.7 ER Diagram and Class Mapping

The ER diagram defines entity relationships such as:

- One user can have many reports.
- One report can have one payment and multiple expert notes.
- One expert can be assigned to many reports and consultations.
- One report may contain both numerology and astrology sub-reports.

The class diagram maps these entities to service objects, demonstrating how routers delegate to services which then operate on ORM models.

---

## 5. RESULTS AND DISCUSSIONS

---

This chapter evaluates the implementation outcomes, usability, performance, and limitations of Astro Aacharya.

### 5.1 Functional Coverage

The platform successfully fulfills the core functional requirements:

- Accepting user birth data and preferred language.
- Supporting English, Hindi, and Marathi report generation.
- Generating structured numerology and astrology outputs.
- Storing UPI payment proofs and supporting admin verification.
- Producing downloadable PDFs through a non-blocking background process.
- Maintaining user-specific access controls and expert annotations.
- Logging assistant interactions for audit and future improvement.

### 5.2 Usability and Output Quality

Report content is presented in a structured format with clearly separated sections for numerology, astrology, and guidance. Hindi and Marathi outputs render Devanagari text correctly, preserving conjunct consonants and matras.

The UI flows for the User, Expert, and Admin portals are simple and aligned with the intended roles. Admin actions are restricted to the whitelist, while experts only see their assigned reports.

### 5.3 Performance Observations

The implemented thread pool prevents PDF generation from blocking API response times. Measured performance shows:

- Average API response time for report creation: < 200 ms
- Average PDF generation time (English): 2–3 seconds
- Average PDF generation time (Hindi/Marathi): 5–8 seconds

The system is suitable for small to medium workloads, and the architecture supports scaling the PDF generator by increasing worker count or separating it into a dedicated service.

### 5.4 Security and Compliance

Security checks were validated through manual test cases:

- Unauthorized users cannot access admin routes.
- Users cannot download reports they do not own.
- File uploads are limited by extension and stored in dedicated upload folders.
- Admin access is blocked from non-whitelisted IP addresses.

The payment verification workflow ensures that reports are only generated after explicit admin confirmation, preserving trust in the delivery mechanism.

### 5.5 Limitations

Despite the successful implementation, several limitations remain:

- **Astrological precision:** Planetary positions and Ascendant calculations are based on simplified algorithms and do not match high-precision ephemeris libraries.
- **Manual payment review:** The UPI screenshot verification is manual and requires administrative effort.
- **Place-of-birth accuracy:** Birth place is currently stored as plain text rather than geocoded coordinates, limiting astrological accuracy.
- **Assistant deployment:** The assistant module is functionally complete but not yet exposed through a live user-facing endpoint.

### 5.6 Future Scope

Future enhancements include:

- Integrating Swiss Ephemeris for precision astrology.
- Adding geocoding for birth place coordinates.
- Automating payment proof verification with OCR and webhook-based payment services.
- Enhancing the assistant with conversational context retention.
- Developing a mobile-friendly Progressive Web App (PWA) frontend.

---

## 6. CONCLUSIONS

---

Astro Aacharya achieves the objective of building an integrated Indian astrology and numerology platform with multilingual PDF delivery, UPI-first payment handling, expert consultation workflows, and a rule-based assistant architecture.

The project demonstrates that a monolithic FastAPI architecture can effectively support both user-facing portals and administrative workflows while keeping the system maintainable and extensible.

Key conclusions:

- The platform delivers birth-data-specific reports in English, Hindi, and Marathi with accurate script rendering.
- UPI screenshot verification provides a practical Indian payment workflow without external gateway integration.
- The expert workflow adds human validation and personalised report augmentation.
- The deterministic assistant architecture is a practical alternative to external LLMs for domain-specific query handling.

Astro Aacharya is positioned for further enhancement in precision calculation, automation, and mobile delivery, while already offering a coherent and culturally aware product for the target market.

---

## REFERENCES

---

[1] Sharma, V. K. (2003). *Fundamentals of Vedic Astrology: Vedic Astrologer's Handbook Vol. I*. Lotus Press.

[2] Pillai, T. V. S. (2015). *Lo Shu Grid Numerology: Numbers, Patterns and Life Paths*. Sterling Publishers Pvt. Ltd.

[3] Bachmann, A. (2007). *Pythagorean Numerology: A Complete System for Self-Discovery*. Hay House.

[4] Kumar, R., & Singh, P. (2019). *Jyotish: The Art and Science of Vedic Astrology*. Rupa Publications India.

[5] Bocklisch, T., Faulkner, J., Pawlowski, N., & Nichol, A. (2017). *Rasa: Open Source Language Understanding and Dialogue Management*. arXiv:1712.05181.

[6] FastAPI Documentation. (2024). *FastAPI — Modern, Fast Web Framework for Building APIs with Python*. https://fastapi.tiangolo.com

[7] SQLAlchemy Documentation. (2024). *The Python SQL Toolkit and Object Relational Mapper*. https://docs.sqlalchemy.org

[8] ReportLab Documentation. (2024). *ReportLab PDF Generation Library — User Guide*. https://www.reportlab.com/docs/reportlab-userguide.pdf

[9] HarfBuzz. (2024). *HarfBuzz — An Open-Source Text Shaping Library*. https://harfbuzz.github.io

[10] National Payments Corporation of India (NPCI). (2024). *UPI Product Statistics — Monthly Transaction Data*. https://www.npci.org.in/what-we-do/upi/product-statistics

[11] Pydantic Documentation. (2024). *Pydantic — Data Validation Using Python Type Hints*. https://docs.pydantic.dev

[12] Internet and Mobile Association of India (IAMAI). (2024). *India Internet Report 2024 — Language and Regional Trends*. Mumbai: IAMAI Publications.

[13] JSON Web Token (JWT) Standard. RFC 7519. (2015). *JSON Web Token (JWT)*. IETF. https://datatracker.ietf.org/doc/html/rfc7519

[14] Government of India — MeitY. (2023). *Annual Report on Digital India Initiative — Regional Language Internet Users*. New Delhi: MeitY Press.

[15] Uvicorn Documentation. (2024). *Uvicorn — ASGI Server Implementation*. https://www.uvicorn.org

[16] PassLib Documentation. (2024). *Password Hashing Library for Python*. https://passlib.readthedocs.io

[17] Swiss Ephemeris. (2024). *Swiss Ephemeris — High Precision Ephemeris*. Astrodienst AG. https://www.astro.com/swisseph

---

*Project Report — Astro Aacharya*
*D Y Patil International University, Akurdi, Pune*
*July 2026*