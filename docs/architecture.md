# Astro Aacharya - Architecture Documentation

## Overview

Astro Aacharya is a production-grade spiritual intelligence platform built with a microservices-inspired architecture. The platform provides numerology and astrology reports, multilingual support, expert consultations, and an intelligent assistant.

## System Architecture

### Technology Stack

**Backend:**
- FastAPI (Python 3.12+)
- SQLAlchemy ORM
- PostgreSQL Database
- Alembic (Migrations)
- Pydantic (Validation)
- JWT Authentication
- ReportLab (PDF Generation)

**Frontend:**
- HTML5
- CSS3
- JavaScript (Vanilla)

**Infrastructure:**
- Docker
- Docker Compose
- PostgreSQL

### Architecture Principles

1. **Separation of Concerns**: Numerology and Astrology are completely separate systems
2. **Modularity**: Each component is independent and can be developed/maintained separately
3. **Scalability**: Architecture supports horizontal scaling
4. **Security**: JWT authentication, input validation, SQL injection protection
5. **Localization**: English-only report generation
6. **Maintainability**: Clean code structure, comprehensive documentation

## Project Structure

```
astro_aacharya/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application entry point
│   │   ├── config.py               # Configuration management
│   │   ├── database.py             # Database connection and session
│   │   ├── security.py             # Security utilities (JWT, hashing)
│   │   ├── models/                 # SQLAlchemy models
│   │   ├── schemas/                # Pydantic schemas
│   │   ├── routes/                 # API route handlers
│   │   ├── services/               # Business logic
│   │   │   ├── numerology/         # Numerology calculations
│   │   │   ├── astrology/          # Astrology calculations
│   │   │   ├── reports/            # Report generation
│   │   │   ├── pdf/                # PDF generation
│   │   │   ├── assistant/          # Intelligent assistant
│   │   │   ├── payments/           # Payment processing
│   │   │   └── consultations/      # Consultation management
│   │   ├── uploads/                # File uploads
│   │   └── reports_storage/        # Generated reports
│   └── requirements.txt
├── frontend/
│   ├── user/                       # User portal
│   ├── admin/                      # Admin portal
│   ├── expert/                     # Expert portal
│   ├── css/                        # Stylesheets
│   ├── js/                         # JavaScript
│   └── assets/                     # Images, icons, fonts
├── datasets/                       # Multilingual datasets
│   ├── english/
│   ├── marathi/
│   ├── hindi/
│   ├── gujarati/
│   ├── tamil/
│   ├── telugu/
│   ├── kannada/
│   └── bengali/
├── docs/                           # Documentation
├── .env                            # Environment variables
├── Dockerfile                      # Docker configuration
├── docker-compose.yml              # Docker Compose configuration
└── README.md                       # Project documentation
```

## Core Components

### 1. Authentication & Authorization

**JWT-based Authentication:**
- Token generation with configurable expiration
- Password hashing using bcrypt
- Role-based access control (User, Expert, Admin)
- Token validation middleware

**Security Features:**
- SQL injection protection (SQLAlchemy ORM)
- XSS protection (input validation)
- CSRF protection (token-based)
- Rate limiting (configurable)
- Secure file uploads

### 2. Numerology System

**Independent Calculation Engine:**
- Life Path Number
- Destiny Number
- Soul Number
- Personality Number
- Birthday Number
- Maturity Number
- Personal Year Number
- Karmic Debt Numbers
- Lo Shu Grid

**Report Generation:**
- 38-section comprehensive report
- Dataset-driven content
- Multilingual support
- PDF export

### 3. Astrology System

**Independent Calculation Engine:**
- Zodiac Sign Analysis
- Ascendant Calculation
- Moon Sign Calculation
- Planet Positions
- House Analysis
- Yoga Detection
- Dosha Detection
- Predictions

**Report Generation:**
- 23-section comprehensive report
- Dataset-driven content
- Multilingual support
- PDF export

### 4. PDF Generation System

**Features:**
- Premium cover pages
- Purple + Gold theme
- Unicode support (Devanagari, Gujarati, Tamil, Telugu, Kannada, Bengali)
- Complex script rendering
- Tables and charts
- Page numbers, headers, footers
- Branding

### 5. Localization System

Astro Aacharya now generates premium reports in English only. The previous multilingual localization subsystem has been removed.

### 6. Intelligent Assistant

**Custom AI System (No External APIs):**
- Intent Detection
- Knowledge Engine
- Rule Engine
- Response Builder
- Conversation Memory

**Capabilities:**
- Numerology Q&A
- Astrology Q&A
- Remedies guidance
- App support
- Multilingual responses

### 7. Payment System

**UPI Integration:**
- QR code generation
- Screenshot upload
- Manual verification
- Payment tracking

### 8. Consultation System

**Booking Management:**
- Expert availability
- Time slot management
- Booking validation
- Status tracking
- Expert notes

## Database Design

### Tables

1. **users** - User accounts and profiles
2. **admins** - Administrator accounts
3. **experts** - Expert accounts
4. **reports** - Report metadata
5. **numerology_reports** - Numerology report data
6. **astrology_reports** - Astrology report data
7. **payments** - Payment records
8. **consultations** - Consultation bookings
9. **remedies** - Expert remedies
9. **assistant_logs** - Assistant conversation logs
10. **report_downloads** - Download tracking

### Relationships

- Users → Reports (One-to-Many)
- Users → Payments (One-to-Many)
- Users → Consultations (One-to-Many)
- Experts → Consultations (One-to-Many)
- Reports → Numerology/Astrology Reports (One-to-One)
- Consultations → Remedies (One-to-Many)

## API Design

### RESTful Endpoints

**Authentication:**
- POST /api/auth/register
- POST /api/auth/login
- POST /api/auth/logout

**Users:**
- GET /api/users/profile
- PUT /api/users/profile
- GET /api/users/reports

**Reports:**
- POST /api/reports/numerology
- POST /api/reports/astrology
- GET /api/reports/{id}
- GET /api/reports/{id}/download

**Payments:**
- POST /api/payments/upload
- GET /api/payments/qr
- GET /api/payments/status

**Consultations:**
- POST /api/consultations/book
- GET /api/consultations/slots
- PUT /api/consultations/{id}/status

**Assistant:**
- POST /api/assistant/query
- GET /api/assistant/history

**Admin:**
- GET /api/admin/analytics
- GET /api/admin/payments/pending
- PUT /api/admin/payments/{id}/verify

## Deployment Architecture

### Development Environment
- SQLite database
- Local file storage
- Debug mode enabled

### Production Environment
- PostgreSQL database
- Docker containers
- Volume mounts for persistence
- Health checks
- Auto-restart policies

### Scalability Considerations

1. **Horizontal Scaling**: Stateless API design allows multiple instances
2. **Database Scaling**: PostgreSQL supports read replicas
3. **File Storage**: Can migrate to S3 or similar
4. **Caching**: Redis can be added for session management
5. **Load Balancing**: Nginx or similar can be added

## Security Architecture

### Authentication Flow
1. User registers/logs in
2. Server validates credentials
3. Server generates JWT token
4. Client includes token in requests
5. Server validates token on each request

### Data Protection
- Passwords hashed with bcrypt
- Sensitive data encrypted at rest
- HTTPS in production
- Secure file upload validation
- SQL injection prevention

### Access Control
- Role-based permissions
- Route-level authorization
- Resource ownership checks
- Admin-only endpoints

## Monitoring & Logging

### Logging Levels
- INFO: General operations
- WARNING: Non-critical issues
- ERROR: Errors requiring attention
- DEBUG: Detailed debugging info

### Log Categories
- API requests
- Database operations
- Report generation
- Payment processing
- Assistant interactions
- Error tracking

## Performance Optimization

### Database
- Indexed columns
- Query optimization
- Connection pooling
- Lazy loading

### Caching
- Static file caching
- Report data caching
- Assistant memory caching

### Async Operations
- PDF generation (async)
- Report building (async)
- Email notifications (async)

## Maintenance & Updates

### Database Migrations
- Alembic for version control
- Automatic migration on startup
- Rollback support

### Backup Strategy
- Database backups
- Report storage backups
- Configuration backups
- Dataset backups

## Future Enhancements

1. **Real-time Notifications**: WebSocket support
2. **Mobile App**: React Native or Flutter
3. **Advanced Analytics**: Business intelligence
4. **AI Integration**: Enhanced assistant capabilities
5. **Payment Gateway**: Multiple payment options
6. **Video Consultations**: Integration with video platforms
7. **Social Sharing**: Report sharing features
8. **Subscription Model**: Recurring payments

## Conclusion

The Astro Aacharya platform is built with a focus on modularity, scalability, and maintainability. The architecture supports the complete separation of numerology and astrology systems while providing a unified user experience. The platform is production-ready and designed for commercial deployment.
