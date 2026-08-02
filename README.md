# Astro Aacharya - Spiritual Intelligence Platform

A production-grade, multilingual spiritual intelligence platform providing numerology and astrology reports, expert consultations, and an intelligent assistant.

## Features

- **Numerology Reports**: Comprehensive 38-section numerology analysis
- **Astrology Reports**: Detailed 23-section astrology analysis
- **Multilingual Support**: 8 languages (English, Hindi, Marathi, Gujarati, Tamil, Telugu, Kannada, Bengali)
- **Premium PDF Reports**: Professional-grade PDF generation with Unicode support
- **Expert Consultations**: Book consultations with expert astrologers
- **Intelligent Assistant**: Custom AI assistant for spiritual guidance
- **Payment System**: UPI-based payment with QR code generation
- **Admin Portal**: Complete admin dashboard for platform management
- **Expert Portal**: Expert dashboard for consultation management

## Technology Stack

### Backend
- **Framework**: FastAPI (Python 3.12+)
- **Database**: PostgreSQL (with SQLite fallback for development)
- **ORM**: SQLAlchemy
- **Authentication**: JWT (JSON Web Tokens)
- **PDF Generation**: ReportLab
- **Validation**: Pydantic

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling
- **JavaScript**: Vanilla JS for interactivity

### Infrastructure
- **Containerization**: Docker
- **Orchestration**: Docker Compose
- **Database**: PostgreSQL 15

## Project Structure

```
astro_aacharya/
├── backend/                 # FastAPI backend application
│   ├── app/
│   │   ├── main.py         # Application entry point
│   │   ├── config.py       # Configuration
│   │   ├── database.py     # Database connection
│   │   ├── security.py     # Security utilities
│   │   ├── models/         # SQLAlchemy models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── routes/         # API routes
│   │   └── services/       # Business logic
│   └── requirements.txt
├── frontend/               # Frontend application
│   ├── user/              # User portal
│   ├── admin/             # Admin portal
│   ├── expert/            # Expert portal
│   ├── css/               # Stylesheets
│   └── js/                # JavaScript
├── datasets/              # Multilingual datasets
├── docs/                  # Documentation
├── .env                   # Environment variables
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose configuration
└── README.md              # This file
```

## Prerequisites

- Python 3.12 or higher
- PostgreSQL 15 (for production)
- Docker and Docker Compose (optional)
- Git

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/astro-aacharya.git
cd astro-aacharya
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
APP_NAME=Astro Aacharya
DEBUG=true
HOST=127.0.0.1
PORT=8000
DATABASE_URL=sqlite:///./astro_aacharya.db
UPI_ID=astroaacharya@upi
PAYMENT_AMOUNT=99
PAYMENT_AMOUNT_NUMEROLOGY=99
PAYMENT_AMOUNT_ASTROLOGY=99
PAYMENT_AMOUNT_COMBINED=149
ADMIN_PASSWORD=astroadmin2026
JWT_SECRET=astro_aacharya_jwt_secret_change_me_in_production
JWT_ALGORITHM=HS256
JWT_EXPIRE_HOURS=12
```

### 5. Initialize Database

```bash
cd backend
python -c "from backend.app.database import init_db; init_db()"
```

## Running the Application

### Development Mode (SQLite)

```bash
cd backend
python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

The application will be available at `http://localhost:8000`

### Production Mode (PostgreSQL with Docker)

```bash
docker-compose up -d
```

The application will be available at `http://localhost:8000`

### Accessing the Application

- **API Documentation**: `http://localhost:8000/docs`
- **User Portal**: `http://localhost:8000/user/`
- **Admin Portal**: `http://localhost:8000/admin/`
- **Expert Portal**: `http://localhost:8000/expert/`

## Default Credentials

### Admin
- Email: `admin@astroaacharya.com`
- Password: `astroadmin2026`

### Expert
- Email: `expert@astroaacharya.com`
- Password: `expertpassword`

## API Documentation

Interactive API documentation is available at `http://localhost:8000/docs` (Swagger UI) and `http://localhost:8000/redoc` (ReDoc).

### Key Endpoints

#### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `POST /api/auth/expert-login` - Expert login
- `POST /api/auth/admin-login` - Admin login

#### Reports
- `POST /api/reports/numerology` - Generate numerology report
- `POST /api/reports/astrology` - Generate astrology report
- `GET /api/reports/{id}` - Get report details
- `GET /api/reports/{id}/download` - Download PDF report

#### Payments
- `GET /api/payments/qr` - Get payment QR code
- `POST /api/payments/upload` - Upload payment screenshot
- `GET /api/payments/{id}` - Get payment status

#### Consultations
- `POST /api/consultations/book` - Book consultation
- `GET /api/consultations/slots` - Get available time slots
- `GET /api/consultations` - Get user consultations

#### Assistant
- `POST /api/assistant/query` - Query intelligent assistant
- `GET /api/assistant/history` - Get conversation history

For complete API documentation, see [docs/api_documentation.md](docs/api_documentation.md)

## Multilingual Support

The platform supports 8 languages:

- English (en)
- Hindi (hi)
- Marathi (mr)
- Gujarati (gu)
- Tamil (ta)
- Telugu (te)
- Kannada (kn)
- Bengali (bn)

### Adding Language Support

To add a new language:

1. Create language directory: `datasets/{language_code}/`
2. Add translation files for numerology, astrology, remedies, etc.
3. Add language code to `backend/app/config.py`
4. Add language-specific fonts to PDF system
5. Test report generation

For detailed localization documentation, see [docs/localization.md](docs/localization.md)

## Dataset Structure

Each language dataset contains:

```
datasets/{language}/
├── numerology/           # Numerology interpretations
├── astrology/            # Astrology interpretations
├── remedies/             # Remedy recommendations
├── predictions/          # Prediction data
└── assistant/           # Assistant knowledge base
```

## Development

### Code Style

The project follows PEP 8 style guidelines. Use black for code formatting:

```bash
pip install black
black backend/
```

### Running Tests

```bash
cd backend
pytest tests/
```

### Database Migrations

```bash
# Generate migration
alembic revision --autogenerate -m "description"

# Apply migration
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## Deployment

### Docker Deployment

1. Build the Docker image:
```bash
docker build -t astro-aacharya .
```

2. Run with Docker Compose:
```bash
docker-compose up -d
```

3. Check logs:
```bash
docker-compose logs -f
```

### Production Configuration

For production deployment:

1. Set `DEBUG=false` in `.env`
2. Use PostgreSQL database
3. Change `JWT_SECRET` to a secure random value
4. Configure proper CORS settings
5. Set up SSL/HTTPS
6. Configure backup strategy
7. Set up monitoring and logging

### Environment Variables

Required environment variables for production:

```env
DEBUG=false
DATABASE_URL=postgresql+psycopg2://user:password@host:5432/database
JWT_SECRET=<secure-random-string>
ADMIN_PASSWORD=<secure-password>
```

## Documentation

Comprehensive documentation is available in the `docs/` directory:

- [Architecture Documentation](docs/architecture.md) - System architecture and design
- [API Documentation](docs/api_documentation.md) - Complete API reference
- [Database Design](docs/database_design.md) - Database schema and relationships
- [Localization](docs/localization.md) - Multilingual support details
- [PDF System](docs/pdf_system.md) - PDF generation system
- [Assistant Engine](docs/assistant_engine.md) - Intelligent assistant documentation

## Troubleshooting

### Database Connection Issues

**Problem**: Cannot connect to PostgreSQL

**Solution**:
- Check PostgreSQL is running
- Verify DATABASE_URL in `.env`
- Check database credentials
- Ensure database exists

### PDF Generation Issues

**Problem**: PDF generation fails

**Solution**:
- Check ReportLab installation
- Verify font files are present
- Check file permissions for reports_storage
- Verify dataset files exist

### Import Errors

**Problem**: Module import errors

**Solution**:
- Ensure virtual environment is activated
- Verify dependencies are installed
- Check PYTHONPATH includes project root
- Run `pip install -r requirements.txt` again

## Security Considerations

### Production Security

1. **Change Default Passwords**: Change admin and expert passwords
2. **Secure JWT Secret**: Use a strong, random JWT secret
3. **Enable HTTPS**: Use SSL/TLS in production
4. **Database Security**: Use strong database passwords
5. **File Uploads**: Validate all file uploads
6. **Rate Limiting**: Implement rate limiting for API
7. **CORS**: Configure CORS properly
8. **Environment Variables**: Never commit `.env` to version control

## Performance Optimization

### Database Optimization

- Use indexes on frequently queried columns
- Implement connection pooling
- Use read replicas for reporting queries
- Regular database maintenance (VACUUM, ANALYZE)

### Caching

- Cache frequently accessed data
- Use Redis for session storage
- Cache API responses where appropriate
- Implement CDN for static assets

### PDF Generation

- Cache generated PDFs
- Use streaming for large files
- Optimize font loading
- Implement background processing

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request

## License

This project is proprietary software. All rights reserved.

## Support

For support and inquiries:
- Email: support@astroaacharya.com
- Website: https://astroaacharya.com

## Acknowledgments

- FastAPI framework
- SQLAlchemy ORM
- ReportLab PDF library
- Noto Fonts for multilingual support
- The open-source community

## Roadmap

### Phase 1 (Current)
- ✅ Core backend services
- ✅ Numerology calculation engine
- ✅ Astrology calculation engine
- ✅ PDF generation system
- ✅ Localization system
- ✅ Intelligent assistant
- ✅ Payment system
- ✅ Consultation system

### Phase 2 (Upcoming)
- 🔄 Frontend user portal
- 🔄 Frontend admin portal
- 🔄 Frontend expert portal
- 🔄 Multilingual datasets
- 🔄 Assistant datasets

### Phase 3 (Future)
- 📋 Mobile applications
- 📋 Video consultations
- 📋 Advanced analytics
- 📋 Subscription model
- 📋 Social sharing features

## Changelog

### Version 1.0.0 (2024)
- Initial release
- Complete numerology system
- Complete astrology system
- Multilingual support
- PDF generation
- Intelligent assistant
- Payment system
- Consultation booking
- Admin and expert portals

---

**Built with ❤️ for spiritual guidance**
