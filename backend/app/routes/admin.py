"""Admin panel API — verify payments, approve reports."""

import asyncio
import logging
import os
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session

from backend.app.config import settings
from backend.app.database import SessionLocal, get_db
from backend.app.models.payment import Payment
from backend.app.models.report import Report
from backend.app.models.user import User
from backend.app.services.report_service import approve_report_and_generate, generate_and_save_pdf

log = logging.getLogger(__name__)

# PDF generation is CPU-bound (ReportLab + HarfBuzz Devanagari shaping).
# We run it in a dedicated thread-pool so it never blocks the Uvicorn event loop.
# Pool size = number of Gunicorn workers (default 4) so each worker can queue
# one PDF job without starving other requests.
_PDF_WORKERS = max(2, int(os.environ.get("WORKERS", 4)))
_PDF_EXECUTOR = ThreadPoolExecutor(max_workers=_PDF_WORKERS, thread_name_prefix="pdf-gen")

router = APIRouter()


def verify_admin(x_admin_password: str = Header(None)):
    if x_admin_password != settings.admin_password:
        raise HTTPException(status_code=401, detail="Invalid admin credentials")


@router.get("/users", dependencies=[Depends(verify_admin)])
def list_users(db: Session = Depends(get_db)):
    users = db.query(User).order_by(User.id.desc()).all()
    return [
        {
            "id": u.id,
            "full_name": u.full_name,
            "email": u.email,
            "phone": u.phone,
            "date_of_birth": str(u.date_of_birth),
            "birth_time": u.birth_time,
            "birth_place": u.birth_place,
            "created_at": u.created_at.isoformat() if u.created_at else None,
        }
        for u in users
    ]


@router.get("/reports", dependencies=[Depends(verify_admin)])
def list_reports(db: Session = Depends(get_db)):
    reports = db.query(Report).order_by(Report.id.desc()).all()
    result = []
    for r in reports:
        user = db.query(User).filter(User.id == r.user_id).first()
        payment = (
            db.query(Payment)
            .filter(Payment.report_id == r.id)
            .order_by(Payment.id.desc())
            .first()
        )
        result.append(
            {
                "id": r.id,
                "report_code": r.report_code,
                "report_type": r.report_type or "combined",
                "status": r.status,
                "pdf_path": r.pdf_path,
                "language": r.language or "en",
                "full_name": user.full_name if user else "",
                "payment_status": payment.status if payment else None,
                "screenshot": payment.screenshot_path if payment else None,
                "created_at": r.created_at.isoformat() if r.created_at else None,
            }
        )
    return result


@router.get("/payments", dependencies=[Depends(verify_admin)])
def list_payments(db: Session = Depends(get_db)):
    payments = db.query(Payment).order_by(Payment.id.desc()).all()
    out = []
    for p in payments:
        report = db.query(Report).filter(Report.id == p.report_id).first()
        user = db.query(User).filter(User.id == p.user_id).first()
        out.append(
            {
                "id": p.id,
                "report_code": report.report_code if report else None,
                "full_name": user.full_name if user else "",
                "amount": p.amount,
                "status": p.status,
                "screenshot_path": p.screenshot_path,
                "created_at": p.created_at.isoformat() if p.created_at else None,
            }
        )
    return out


@router.post("/payments/{payment_id}/verify", dependencies=[Depends(verify_admin)])
def verify_payment(payment_id: int, db: Session = Depends(get_db)):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    payment.status = "verified"
    payment.verified_at = datetime.utcnow()
    report = db.query(Report).filter(Report.id == payment.report_id).first()
    if report:
        report.status = "approved"
    db.commit()
    return {"success": True, "message": "Payment verified"}


@router.post("/payments/{payment_id}/reject", dependencies=[Depends(verify_admin)])
def reject_payment(payment_id: int, db: Session = Depends(get_db), note: str = ""):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    payment.status = "rejected"
    payment.admin_note = note
    report = db.query(Report).filter(Report.id == payment.report_id).first()
    if report:
        report.status = "rejected"
    db.commit()
    return {"success": True, "message": "Payment rejected"}


def _run_pdf_in_background(report_id: int):
    """Worker function that runs in the thread-pool executor."""
    db = SessionLocal()
    try:
        report = db.query(Report).filter(Report.id == report_id).first()
        if not report:
            log.error(f"PDF background: report {report_id} not found")
            return
        user = db.query(User).filter(User.id == report.user_id).first()
        if not user:
            log.error(f"PDF background: user for report {report_id} not found")
            return
        generate_and_save_pdf(db, report, user)
        log.info(f"PDF background: report {report_id} done")
    except Exception as e:
        log.exception(f"PDF background: report {report_id} failed — {e}")
        # Mark report as error state so the admin knows something went wrong
        try:
            report = db.query(Report).filter(Report.id == report_id).first()
            if report:
                report.status = "error"
                db.commit()
        except Exception:
            pass
    finally:
        db.close()


@router.post("/reports/{report_id}/approve", dependencies=[Depends(verify_admin)])
async def approve_and_generate(report_id: int, db: Session = Depends(get_db)):
    """Approve payment and kick off PDF generation in a background thread.

    Returns immediately with status='generating' so the browser doesn't time out.
    The frontend can poll /api/reports/status/<code> to check when it's 'ready'.
    """
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    user = db.query(User).filter(User.id == report.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Verify payment if present
    payment = (
        db.query(Payment)
        .filter(Payment.report_id == report.id)
        .order_by(Payment.id.desc())
        .first()
    )
    if payment and payment.status != "verified":
        payment.status = "verified"
        payment.verified_at = datetime.utcnow()

    report.status = "generating"
    db.commit()

    # Fire-and-forget in the dedicated thread-pool
    loop = asyncio.get_event_loop()
    loop.run_in_executor(_PDF_EXECUTOR, _run_pdf_in_background, report_id)

    return {
        "success": True,
        "message": "PDF generation started. Refresh in a few moments to download.",
        "report_code": report.report_code,
        "status": "generating",
    }


@router.post("/reports/{report_id}/regenerate", dependencies=[Depends(verify_admin)])
async def regenerate_pdf(report_id: int, db: Session = Depends(get_db)):
    """Re-generate PDF for an existing report (background, non-blocking)."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    report.status = "generating"
    db.commit()

    loop = asyncio.get_event_loop()
    loop.run_in_executor(_PDF_EXECUTOR, _run_pdf_in_background, report_id)

    return {
        "success": True,
        "message": "PDF regeneration started in background.",
        "report_code": report.report_code,
        "status": "generating",
    }
