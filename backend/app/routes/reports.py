"""Report API routes — create, status, preview, download."""

from fastapi import APIRouter, Depends, Header, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from sqlalchemy.orm import Session

from backend.app.auth import decode_token
from backend.app.database import get_db
from backend.app.models.report import Report
from backend.app.models.user import User
from backend.app.schemas.report import ReportCreate, ReportResponse, ReportStatusResponse
from backend.app.services.report_service import build_report_payload, create_user_and_report

router = APIRouter()

_ROOT = Path(__file__).resolve().parents[3]
_REPORTS_DIR = _ROOT / "backend" / "reports"

SUPPORTED_LANGUAGES = {
    "en": {"name": "English", "native": "English"},
    "hi": {"name": "Hindi", "native": "हिन्दी"},
    "mr": {"name": "Marathi", "native": "मराठी"},
}

REPORT_TYPE_LABELS = {
    "combined": "Combined Numerology + Astrology Report",
    "numerology": "Numerology Report",
    "astrology": "Astrology Report",
}


@router.get("/languages")
def list_languages():
    """Return supported report languages."""
    return [
        {
            "code": code,
            "name": info["name"],
            "native": info["native"],
        }
        for code, info in SUPPORTED_LANGUAGES.items()
    ]


@router.get("/my")
def my_reports(authorization: str = Header(None), db: Session = Depends(get_db)):
    """Return all reports belonging to the authenticated user."""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Not authenticated")
    payload = decode_token(authorization.split(" ", 1)[1])
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    user_id = payload.get("user_id") or payload.get("sub")
    reports = (
        db.query(Report)
        .filter(Report.user_id == user_id)
        .order_by(Report.id.desc())
        .all()
    )
    return [
        {
            "id": r.id,
            "report_code": r.report_code,
            "report_type": r.report_type or "combined",
            "status": r.status,
            "language": r.language or "en",
            "pdf_path": r.pdf_path,
            "created_at": r.created_at.isoformat() if r.created_at else None,
        }
        for r in reports
    ]


@router.post("/create", response_model=ReportResponse)
def create_report(data: ReportCreate, db: Session = Depends(get_db)):
    """Register user and create pending report."""
    rtype = data.report_type if data.report_type in ("combined", "numerology", "astrology") else "combined"
    try:
        user, report = create_user_and_report(db, data.model_dump())
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    label = REPORT_TYPE_LABELS.get(rtype, "Premium Report")
    return ReportResponse(
        id=report.id,
        report_code=report.report_code,
        status=report.status,
        report_type=report.report_type,
        pdf_path=None,
        message=f"{label} registered. Your code is {report.report_code}. Complete payment to proceed.",
    )


@router.get("/{report_id}", response_model=ReportResponse)
def get_report(report_id: int, db: Session = Depends(get_db)):
    """Return report metadata by numeric report ID."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return ReportResponse(
        id=report.id,
        report_code=report.report_code,
        status=report.status,
        report_type=report.report_type or "combined",
        pdf_path=report.pdf_path,
        message="Report retrieved successfully.",
    )


@router.get("/{report_id}/download")
def download_report_by_id(report_id: int, db: Session = Depends(get_db)):
    """Download report PDF using numeric report ID."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    if report.status != "ready" or not report.pdf_path:
        raise HTTPException(status_code=400, detail="Report not ready yet")

    filename = report.pdf_path.split("/")[-1]
    filepath = _REPORTS_DIR / filename
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="PDF file missing")

    user = db.query(User).filter(User.id == report.user_id).first()
    safe_name = user.full_name.replace(' ', '_') if user else "Report"
    return FileResponse(
        path=str(filepath),
        filename=f"AstroAacharya_{safe_name}.pdf",
        media_type="application/pdf",
    )


@router.get("/status/{report_code}", response_model=ReportStatusResponse)
def get_report_status(report_code: str, db: Session = Depends(get_db)):
    """Check report generation status."""
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    user = db.query(User).filter(User.id == report.user_id).first()

    messages = {
        "pending_payment": "Awaiting payment. Please complete UPI payment and upload screenshot.",
        "payment_submitted": "Payment received. Admin verification in progress.",
        "approved": "Payment approved. Report generation starting soon.",
        "generating": "Your premium PDF is being crafted. Please wait while it is generated.",
        "ready": "Your report is ready for download!",
        "rejected": "Payment could not be verified. Please contact support.",
    }

    pdf_url = report.pdf_path if report.status == "ready" else None
    return ReportStatusResponse(
        report_code=report.report_code,
        status=report.status,
        report_type=report.report_type or "combined",
        language=report.language or "en",
        full_name=user.full_name if user else "",
        pdf_url=pdf_url,
        created_at=report.created_at,
        message=messages.get(report.status, "Processing"),
    )


@router.get("/download/{report_code}")
def download_report(report_code: str, db: Session = Depends(get_db)):
    """Download PDF when ready."""
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    if report.status != "ready" or not report.pdf_path:
        raise HTTPException(status_code=400, detail="Report not ready yet")

    filename = report.pdf_path.split("/")[-1]
    filepath = _REPORTS_DIR / filename
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="PDF file missing")

    user = db.query(User).filter(User.id == report.user_id).first()
    safe_name = user.full_name.replace(' ', '_') if user else "Report"
    return FileResponse(
        path=str(filepath),
        filename=f"AstroAacharya_{safe_name}.pdf",
        media_type="application/pdf",
    )


@router.get("/preview/{report_code}")
def preview_report_data(report_code: str, db: Session = Depends(get_db)):
    """Preview numerology data (for testing / admin)."""
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    user = db.query(User).filter(User.id == report.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return build_report_payload(
        user.full_name,
        user.date_of_birth,
        user.birth_time,
        user.birth_place,
    )
