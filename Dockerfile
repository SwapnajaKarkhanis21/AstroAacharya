FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY backend/requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY backend/ ./backend/
COPY datasets/ ./datasets/
COPY frontend/ ./frontend/
COPY .env .

# Create necessary directories
RUN mkdir -p backend/app/uploads/screenshots \
    backend/app/uploads/documents \
    backend/app/uploads/consultation_payments \
    backend/app/reports_storage/numerology \
    backend/app/reports_storage/astrology

# Expose port
EXPOSE 8000

# Use Gunicorn with Uvicorn workers for production-grade multi-process serving.
# workers = (2 × CPU cores) + 1  →  set via WORKERS env var, default 4
# --timeout 120 gives PDF generation (up to ~8s) plenty of headroom
# --keep-alive 5 reuses HTTP connections from Nginx / load balancer
CMD gunicorn backend.app.main:app \
    --worker-class uvicorn.workers.UvicornWorker \
    --workers ${WORKERS:-4} \
    --bind 0.0.0.0:8000 \
    --timeout 120 \
    --keep-alive 5 \
    --log-level info \
    --access-logfile - \
    --error-logfile -
