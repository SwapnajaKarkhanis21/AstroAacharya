"""Payment routes — UPI info and screenshot upload."""

import shutil
from datetime import datetime
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.app.config import settings
from backend.app.database import get_db
from backend.app.models.payment import Payment
from backend.app.models.report import Report
from backend.app.schemas.payment import PaymentUploadResponse

router = APIRouter()

# Absolute path — works regardless of CWD
_ROOT = Path(__file__).resolve().parents[3]
_UPLOADS_DIR = _ROOT / "uploads" / "payments"

REPORT_TYPE_LABELS = {
    "combined": "Combined Numerology + Astrology Report",
    "numerology": "Numerology Report",
    "astrology": "Astrology Report",
}

REPORT_TYPE_AMOUNTS = {
    "combined": settings.payment_amount,
    "numerology": settings.payment_amount_numerology,
    "astrology": settings.payment_amount_astrology,
}


@router.get("/info")
def payment_info():
    """UPI payment details for frontend — base info."""
    return {
        "upi_id": settings.upi_id,
        "amount": settings.payment_amount,
        "amount_numerology": settings.payment_amount_numerology,
        "amount_astrology": settings.payment_amount_astrology,
        "currency": "INR",
        "note": "Astro Aacharya Premium Report",
    }


@router.get("/info/{report_code}")
def payment_info_for_report(report_code: str, db: Session = Depends(get_db)):
    """Return payment amount specific to a report's type."""
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    rtype = report.report_type or "combined"
    amount = REPORT_TYPE_AMOUNTS.get(rtype, settings.payment_amount)
    return {
        "upi_id": settings.upi_id,
        "amount": amount,
        "report_type": rtype,
        "report_type_label": REPORT_TYPE_LABELS.get(rtype, "Premium Report"),
        "currency": "INR",
        "note": f"Astro Aacharya — {REPORT_TYPE_LABELS.get(rtype, 'Premium Report')}",
    }


@router.post("/upload", response_model=PaymentUploadResponse)
async def upload_payment_screenshot(
    report_code: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """Upload UPI payment screenshot."""
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    allowed = {".png", ".jpg", ".jpeg", ".webp", ".pdf"}
    ext = Path(file.filename or "img.png").suffix.lower()
    if ext not in allowed:
        raise HTTPException(status_code=400, detail="Invalid file type")

    _UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    safe_name = f"{report.report_code}_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}{ext}"
    dest = _UPLOADS_DIR / safe_name

    with dest.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    rtype = report.report_type or "combined"
    amount = REPORT_TYPE_AMOUNTS.get(rtype, settings.payment_amount)

    payment = Payment(
        user_id=report.user_id,
        report_id=report.id,
        screenshot_path=f"/uploads/payments/{safe_name}",
        amount=amount,
        status="pending",
    )
    db.add(payment)
    report.status = "payment_submitted"
    db.commit()

    return PaymentUploadResponse(
        success=True,
        message="Payment screenshot uploaded. Admin will verify shortly.",
        payment_status="pending",
        report_code=report.report_code,
    )
