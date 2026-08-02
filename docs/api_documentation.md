# Astro Aacharya - API Documentation

## Base URL

```
Development: http://localhost:8000
Production: https://api.astroaacharya.com
```

## Authentication

All protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <token>
```

## Endpoints

### Authentication

#### Register User
```http
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword",
  "name": "John Doe",
  "phone": "+919876543210"
}
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "token": "jwt_token_here"
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}
```

**Response:**
```json
{
  "token": "jwt_token_here",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe",
    "role": "user"
  }
}
```

#### Expert Login
```http
POST /api/auth/expert-login
Content-Type: application/json

{
  "email": "expert@example.com",
  "password": "securepassword"
}
```

#### Admin Login
```http
POST /api/auth/admin-login
Content-Type: application/json

{
  "email": "admin@example.com",
  "password": "adminpassword"
}
```

### Users

#### Get Profile
```http
GET /api/users/profile
Authorization: Bearer <token>
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "phone": "+919876543210",
  "preferred_language": "en",
  "birth_date": null,
  "birth_time": null,
  "birth_place": null
}
```

#### Update Profile
```http
PUT /api/users/profile
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "John Doe",
  "phone": "+919876543210",
  "preferred_language": "hi"
}
```

#### Update Birth Details
```http
PUT /api/users/birth-details
Authorization: Bearer <token>
Content-Type: application/json

{
  "birth_date": "1990-01-15",
  "birth_time": "10:30",
  "birth_place": "Mumbai",
  "latitude": 19.0760,
  "longitude": 72.8777
}
```

### Reports

#### Generate Numerology Report
```http
POST /api/reports/numerology
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "John Doe",
  "birth_date": "1990-01-15",
  "language": "en"
}
```

**Response:**
```json
{
  "report_id": 1,
  "status": "completed",
  "pdf_path": "/reports_storage/numerology/report_1_en.pdf",
  "report_data": {
    "cover_page": {...},
    "life_path_analysis": {...},
    "destiny_analysis": {...},
    ...
  }
}
```

#### Generate Astrology Report
```http
POST /api/reports/astrology
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "John Doe",
  "birth_date": "1990-01-15",
  "birth_time": "10:30",
  "birth_place": "Mumbai",
  "latitude": 19.0760,
  "longitude": 72.8777,
  "language": "en"
}
```

#### Get Report
```http
GET /api/reports/{report_id}
Authorization: Bearer <token>
```

#### Download Report PDF
```http
GET /api/reports/{report_id}/download
Authorization: Bearer <token>
```

#### Regenerate Report in Different Language
```http
POST /api/reports/{report_id}/regenerate
Authorization: Bearer <token>
Content-Type: application/json

{
  "language": "hi"
}
```

#### Get User Reports
```http
GET /api/reports?report_type=numerology
Authorization: Bearer <token>
```

### Payments

#### Get Payment QR Code
```http
GET /api/payments/qr?report_type=numerology
Authorization: Bearer <token>
```

**Response:**
```json
{
  "qr_code": "base64_encoded_qr_image",
  "payment_info": {
    "upi_id": "astroaacharya@upi",
    "amount": 99,
    "currency": "INR"
  }
}
```

#### Upload Payment Screenshot
```http
POST /api/payments/upload
Authorization: Bearer <token>
Content-Type: multipart/form-data

file: <screenshot_image>
report_type: numerology
```

**Response:**
```json
{
  "payment_id": 1,
  "filename": "payment_1_20240115_103000_abc123.jpg",
  "filepath": "/uploads/screenshots/payment_1_20240115_103000_abc123.jpg",
  "status": "uploaded"
}
```

#### Get Payment Status
```http
GET /api/payments/{payment_id}
Authorization: Bearer <token>
```

#### Get User Payments
```http
GET /api/payments
Authorization: Bearer <token>
```

### Consultations

#### Get Available Experts
```http
GET /api/consultations/experts
Authorization: Bearer <token>
```

#### Get Available Time Slots
```http
GET /api/consultations/slots?expert_id=1&date=2024-01-20
Authorization: Bearer <token>
```

**Response:**
```json
{
  "slots": [
    {"time": "09:00", "available": true},
    {"time": "09:30", "available": true},
    {"time": "10:00", "available": false},
    ...
  ]
}
```

#### Book Consultation
```http
POST /api/consultations/book
Authorization: Bearer <token>
Content-Type: application/json

{
  "expert_id": 1,
  "preferred_date": "2024-01-20",
  "preferred_time": "09:30",
  "notes": "Need guidance on career"
}
```

**Response:**
```json
{
  "consultation_id": 1,
  "status": "pending",
  "scheduled_date": "2024-01-20",
  "scheduled_time": "09:30",
  "message": "Consultation booked successfully"
}
```

#### Get User Consultations
```http
GET /api/consultations
Authorization: Bearer <token>
```

#### Cancel Consultation
```http
POST /api/consultations/{consultation_id}/cancel
Authorization: Bearer <token>
```

### Assistant

#### Query Assistant
```http
POST /api/assistant/query
Authorization: Bearer <token>
Content-Type: application/json

{
  "query": "What is my life path number?",
  "language": "en"
}
```

**Response:**
```json
{
  "response": "Your life path number is calculated from your birth date...",
  "intent": "numerology_life_path",
  "confidence": 0.9
}
```

#### Get Conversation History
```http
GET /api/assistant/history?limit=10
Authorization: Bearer <token>
```

### Expert Routes

#### Get Expert Consultations
```http
GET /api/experts/consultations
Authorization: Bearer <token>
```

#### Update Consultation Status
```http
PUT /api/experts/consultations/{consultation_id}/status
Authorization: Bearer <token>
Content-Type: application/json

{
  "status": "confirmed",
  "notes": "Confirmed the booking"
}
```

#### Add Expert Note
```http
POST /api/experts/consultations/{consultation_id}/notes
Authorization: Bearer <token>
Content-Type: application/json

{
  "note": "User needs career guidance",
  "note_type": "general"
}
```

#### Get Expert Profile
```http
GET /api/experts/profile
Authorization: Bearer <token>
```

### Admin Routes

#### Get Dashboard Analytics
```http
GET /api/admin/analytics
Authorization: Bearer <token>
```

**Response:**
```json
{
  "total_users": 150,
  "total_reports": 300,
  "total_consultations": 50,
  "total_revenue": 15000,
  "pending_payments": 10,
  "active_consultations": 5
}
```

#### Get All Users
```http
GET /api/admin/users?page=1&limit=50
Authorization: Bearer <token>
```

#### Get All Experts
```http
GET /api/admin/experts
Authorization: Bearer <token>
```

#### Get Pending Payments
```http
GET /api/admin/payments/pending
Authorization: Bearer <token>
```

#### Verify Payment
```http
PUT /api/admin/payments/{payment_id}/verify
Authorization: Bearer <token>
Content-Type: application/json

{
  "verified": true,
  "notes": "Payment verified successfully"
}
```

#### Get All Reports
```http
GET /api/admin/reports?page=1&limit=50
Authorization: Bearer <token>
```

#### Manage Experts
```http
POST /api/admin/experts
Authorization: Bearer <token>
Content-Type: application/json

{
  "email": "expert@example.com",
  "password": "securepassword",
  "name": "Expert Name",
  "specialization": "Numerology",
  "phone": "+919876543210"
}
```

#### Update Expert Status
```http
PUT /api/admin/experts/{expert_id}/status
Authorization: Bearer <token>
Content-Type: application/json

{
  "is_active": true
}
```

### Localization

The translation/localization API endpoints have been removed. Astro Aacharya now generates premium reports in English only.


## Error Responses

All endpoints may return error responses:

```json
{
  "error": "Error message",
  "detail": "Detailed error information"
}
```

### Common Error Codes

- **400**: Bad Request - Invalid input
- **401**: Unauthorized - Invalid or missing token
- **403**: Forbidden - Insufficient permissions
- **404**: Not Found - Resource not found
- **422**: Unprocessable Entity - Validation error
- **500**: Internal Server Error - Server error

## Rate Limiting

API requests are rate limited to prevent abuse:
- 100 requests per minute per IP
- 1000 requests per hour per user

## Pagination

List endpoints support pagination:
```
?page=1&limit=50
```

Default: page=1, limit=50
Maximum limit: 100

## Webhooks

Future support for webhooks:
- Report generation completed
- Payment verified
- Consultation scheduled
- Consultation completed

## SDKs

Future SDK support:
- Python SDK
- JavaScript SDK
- Mobile SDKs
