# Astro Aacharya - Database Design Documentation

## Overview

The Astro Aacharya platform uses PostgreSQL as the primary database. The schema is designed to be normalized, scalable, and maintainable with proper relationships, indexes, and constraints.

## Database Schema

### Users Table

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255),
    name VARCHAR(255),
    phone VARCHAR(20),
    preferred_language VARCHAR(10) DEFAULT 'en',
    birth_date DATE,
    birth_time TIME,
    birth_place VARCHAR(255),
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    paid_numerology BOOLEAN DEFAULT FALSE,
    paid_astrology BOOLEAN DEFAULT FALSE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_language ON users(preferred_language);
CREATE INDEX idx_users_created_at ON users(created_at);
```

### Admins Table

```sql
CREATE TABLE admins (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    name VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_admins_email ON admins(email);
```

### Experts Table

```sql
CREATE TABLE experts (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    name VARCHAR(255),
    specialization VARCHAR(100),
    phone VARCHAR(20),
    bio TEXT,
    experience_years INTEGER,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_experts_email ON experts(email);
CREATE INDEX idx_experts_specialization ON experts(specialization);
CREATE INDEX idx_experts_active ON experts(is_active);
```

### Reports Table

```sql
CREATE TABLE reports (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    report_type VARCHAR(20) NOT NULL, -- 'numerology' or 'astrology'
    language VARCHAR(10) DEFAULT 'en',
    status VARCHAR(20) DEFAULT 'pending', -- 'pending', 'completed', 'failed'
    generated_at TIMESTAMP,
    download_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_reports_user_id ON reports(user_id);
CREATE INDEX idx_reports_type ON reports(report_type);
CREATE INDEX idx_reports_status ON reports(status);
CREATE INDEX idx_reports_created_at ON reports(created_at);
```

### Numerology Reports Table

```sql
CREATE TABLE numerology_reports (
    id SERIAL PRIMARY KEY,
    report_id INTEGER REFERENCES reports(id) ON DELETE CASCADE,
    name VARCHAR(255),
    birth_date DATE,
    life_path_number INTEGER,
    destiny_number INTEGER,
    soul_number INTEGER,
    personality_number INTEGER,
    birthday_number INTEGER,
    maturity_number INTEGER,
    report_data JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_numerology_reports_report_id ON numerology_reports(report_id);
CREATE INDEX idx_numerology_reports_life_path ON numerology_reports(life_path_number);
```

### Astrology Reports Table

```sql
CREATE TABLE astrology_reports (
    id SERIAL PRIMARY KEY,
    report_id INTEGER REFERENCES reports(id) ON DELETE CASCADE,
    name VARCHAR(255),
    birth_date DATE,
    birth_time TIME,
    birth_place VARCHAR(255),
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    zodiac_sign VARCHAR(20),
    ascendant VARCHAR(20),
    moon_sign VARCHAR(20),
    report_data JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_astrology_reports_report_id ON astrology_reports(report_id);
CREATE INDEX idx_astrology_reports_zodiac ON astrology_reports(zodiac_sign);
```

### Payments Table

```sql
CREATE TABLE payments (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    report_type VARCHAR(20) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    screenshot_path VARCHAR(500),
    status VARCHAR(20) DEFAULT 'pending', -- 'pending', 'uploaded', 'verified', 'rejected'
    verified_by INTEGER REFERENCES admins(id),
    verified_at TIMESTAMP,
    verification_notes TEXT,
    rejection_reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_payments_user_id ON payments(user_id);
CREATE INDEX idx_payments_status ON payments(status);
CREATE INDEX idx_payments_created_at ON payments(created_at);
```

### Consultations Table

```sql
CREATE TABLE consultations (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    expert_id INTEGER REFERENCES experts(id) ON DELETE CASCADE,
    preferred_date DATE NOT NULL,
    preferred_time TIME NOT NULL,
    scheduled_date DATE,
    scheduled_time TIME,
    status VARCHAR(20) DEFAULT 'pending', -- 'pending', 'confirmed', 'in_progress', 'completed', 'cancelled', 'rejected'
    notes TEXT,
    expert_notes TEXT,
    rejection_reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_consultations_user_id ON consultations(user_id);
CREATE INDEX idx_consultations_expert_id ON consultations(expert_id);
CREATE INDEX idx_consultations_status ON consultations(status);
CREATE INDEX idx_consultations_scheduled ON consultations(scheduled_date, scheduled_time);
```

### Expert Notes Table

```sql
CREATE TABLE expert_notes (
    id SERIAL PRIMARY KEY,
    consultation_id INTEGER REFERENCES consultations(id) ON DELETE CASCADE,
    expert_id INTEGER REFERENCES experts(id) ON DELETE CASCADE,
    note TEXT NOT NULL,
    note_type VARCHAR(50) DEFAULT 'general', -- 'general', 'remedy', 'recommendation'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_expert_notes_consultation_id ON expert_notes(consultation_id);
CREATE INDEX idx_expert_notes_expert_id ON expert_notes(expert_id);
```

### Translations Table

The translations table is no longer used. Astro Aacharya now stores and generates premium reports in English only.

### Assistant Logs Table

```sql
CREATE TABLE assistant_logs (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    query TEXT NOT NULL,
    response TEXT NOT NULL,
    intent VARCHAR(100),
    language VARCHAR(10) DEFAULT 'en',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_assistant_logs_user_id ON assistant_logs(user_id);
CREATE INDEX idx_assistant_logs_intent ON assistant_logs(intent);
CREATE INDEX idx_assistant_logs_created_at ON assistant_logs(created_at);
```

### Report Downloads Table

```sql
CREATE TABLE report_downloads (
    id SERIAL PRIMARY KEY,
    report_id INTEGER REFERENCES reports(id) ON DELETE CASCADE,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    downloaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_report_downloads_report_id ON report_downloads(report_id);
CREATE INDEX idx_report_downloads_user_id ON report_downloads(user_id);
CREATE INDEX idx_report_downloads_downloaded_at ON report_downloads(downloaded_at);
```

## Relationships

### Entity-Relationship Diagram

```
Users (1) ----< (N) Reports
Users (1) ----< (N) Payments
Users (1) ----< (N) Consultations
Users (1) ----< (N) AssistantLogs

Reports (1) ----< (1) NumerologyReports
Reports (1) ----< (1) AstrologyReports
Reports (1) ----< (N) ReportDownloads

Experts (1) ----< (N) Consultations
Experts (1) ----< (N) ExpertNotes

Consultations (1) ----< (N) ExpertNotes

Admins (1) ----< (N) Payments (verified_by)
```

## Data Integrity

### Constraints

1. **Primary Keys**: All tables have auto-incrementing primary keys
2. **Foreign Keys**: All foreign keys have ON DELETE CASCADE for cleanup
3. **Unique Constraints**: Email fields are unique
4. **Check Constraints**: Enum-like fields have implicit constraints
5. **Not Null**: Required fields have NOT NULL constraints

### Indexes

Indexes are created on:
- Foreign key columns for join performance
- Frequently queried columns (status, type, language)
- Date columns for time-based queries
- Email columns for login queries

## Data Types

### Common Data Types

- **SERIAL**: Auto-incrementing integer (primary keys)
- **VARCHAR(n)**: Variable-length strings
- **TEXT**: Large text fields
- **INTEGER**: Whole numbers
- **DECIMAL(m, n)**: Precise decimal numbers
- **BOOLEAN**: True/False values
- **DATE**: Date without time
- **TIME**: Time without date
- **TIMESTAMP**: Date and time
- **JSONB**: Binary JSON for flexible data storage

### JSONB Usage

JSONB is used for:
- Report data (numerology_reports.report_data)
- Report data (astrology_reports.report_data)

This allows flexible storage of complex report structures while maintaining queryability.

## Migration Strategy

### Alembic Migrations

1. **Initial Migration**: Create all tables
2. **Schema Changes**: Use Alembic for all schema modifications
3. **Rollback Support**: All migrations are reversible
4. **Auto-migration**: Database initializes automatically on startup

### Migration Commands

```bash
# Generate migration
alembic revision --autogenerate -m "description"

# Apply migration
alembic upgrade head

# Rollback migration
alembic downgrade -1

# View migration history
alembic history
```

## Backup Strategy

### Database Backup

```bash
# Full backup
pg_dump -U postgres astro_aacharya > backup.sql

# Schema only
pg_dump -U postgres --schema-only astro_aacharya > schema.sql

# Data only
pg_dump -U postgres --data-only astro_aacharya > data.sql
```

### Restore

```bash
psql -U postgres astro_aacharya < backup.sql
```

## Performance Optimization

### Query Optimization

1. **Use EXPLAIN ANALYZE**: Analyze slow queries
2. **Add Indexes**: Based on query patterns
3. **Use JOINs**: Instead of subqueries where appropriate
4. **Limit Results**: Use pagination for large datasets
5. **Cache Queries**: Application-level caching for frequent queries

### Connection Pooling

SQLAlchemy connection pooling is configured:
- Pool size: 5
- Max overflow: 10
- Pool recycle: 3600 seconds

## Security

### Data Protection

1. **Passwords**: Hashed with bcrypt before storage
2. **Sensitive Data**: Consider encryption for future enhancement
3. **SQL Injection**: Prevented by ORM parameterization
4. **Access Control**: Application-level authorization

### Backup Security

1. **Encrypt Backups**: In production environments
2. **Secure Storage**: Store backups in secure location
3. **Access Control**: Limit backup file access
4. **Retention Policy**: Define backup retention period

## Scaling Considerations

### Read Replicas

For high-traffic scenarios:
- Add read replicas for reporting queries
- Use connection routing for read/write splitting
- Implement caching layer (Redis)

### Partitioning

For large datasets:
- Partition reports by date
- Partition assistant_logs by date
- Partition report_downloads by date

### Sharding

For extreme scale:
- Shard by user_id
- Shard by report_id
- Consider multi-tenant architecture

## Monitoring

### Database Metrics

1. **Connection Count**: Monitor active connections
2. **Query Performance**: Track slow queries
3. **Table Sizes**: Monitor table growth
4. **Index Usage**: Check index efficiency
5. **Lock Contention**: Monitor lock waits

### Logging

Database operations are logged:
- Query execution time
- Error messages
- Connection events
- Transaction commits/rollbacks

## Maintenance

### Regular Maintenance

1. **Vacuum**: Regular VACUUM ANALYZE
2. **Reindex**: Rebuild indexes periodically
3. **Statistics**: Update query statistics
4. **Archive**: Archive old data
5. **Clean**: Remove unused data

### Maintenance Commands

```sql
VACUUM ANALYZE;
REINDEX DATABASE astro_aacharya;
ANALYZE;
```

## Conclusion

The database design is optimized for the Astro Aacharya platform's requirements, with proper normalization, indexing, and relationships. The schema supports the complete separation of numerology and astrology systems while providing a unified data model for the application.
