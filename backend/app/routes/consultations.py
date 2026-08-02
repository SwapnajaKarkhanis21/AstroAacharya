"""
Consultation routes — user-initiated expert booking portal.

Flow:
  1. User browses active experts  (GET /api/consultations/experts)
  2. User creates booking request  (POST /api/consultations/book)
  3. User uploads UPI screenshot   (POST /api/consultations/{id}/payment)
  4. Expert accepts / declines     (POST /api/consultations/{id}/respond)
  5. Expert marks completed        (POST /api/consultations/{id}/complete)

Fixed fee: ₹1000 / hour session.
"""

import shutil
from datetime import datetime
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, Depends, File, Form, Header, HTTPException, UploadFile
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.app.auth import decode_token
from backend.app.config import settings
from backend.app.database import get_db
from backend.app.models.consultation import Consultation
from backend.app.models.expert import Expert
from backend.app.models.report import Report
from backend.app.models.user import User

router = APIRouter()

CONSULTATION_FEE = 1000.0  # ₹1000 per 1-hour session

_ROOT = Path(__file__).resolve().parents[3]
_PAY_DIR = _ROOT / "backend" / "app" / "uploads" / "consultation_payments"
_PAY_DIR.mkdir(parents=True, exist_ok=True)


# ── Auth helpers ──────────────────────────────────────────────────────────────

def _user_from_header(authorization: str = Header(None)) -> dict:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Not authenticated")
    payload = decode_token(authorization.split(" ", 1)[1])
    if not payload or payload.get("type") not in ("user", "access"):
        raise HTTPException(status_code=401, detail="Invalid or expired user token")
    return payload


def _expert_from_header(authorization: str = Header(None)) -> dict:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Not authenticated")
    payload = decode_token(authorization.split(" ", 1)[1])
    if not payload or payload.get("type") != "expert":
        raise HTTPException(status_code=401, detail="Invalid or expired expert token")
    return payload


def _admin_check(x_admin_password: str = Header(None)):
    if x_admin_password != settings.admin_password:
        raise HTTPException(status_code=401, detail="Invalid admin credentials")


# ── Schemas ───────────────────────────────────────────────────────────────────

class BookingRequest(BaseModel):
    expert_id: int
    report_id: Optional[int] = None
    preferred_date: str          # "YYYY-MM-DD"
    preferred_time: str          # "HH:MM"
    mode: str = "online"         # online | call | chat
    user_notes: Optional[str] = None


class ExpertResponse(BaseModel):
    action: str                  # "accept" | "decline"
    expert_notes: Optional[str] = None
    rejection_reason: Optional[str] = None
    scheduled_datetime: Optional[str] = None   # ISO "YYYY-MM-DDTHH:MM" if accepting


# ── Helpers ───────────────────────────────────────────────────────────────────

def _consultation_dict(c: Consultation, db: Session) -> dict:
    user   = db.query(User).filter(User.id == c.user_id).first()
    expert = db.query(Expert).filter(Expert.id == c.expert_id).first()
    report = db.query(Report).filter(Report.id == c.report_id).first() if c.report_id else None
    return {
        "id":                  c.id,
        "user_id":             c.user_id,
        "user_name":           user.full_name if user else "",
        "user_phone":          user.phone or "" if user else "",
        "expert_id":           c.expert_id,
        "expert_name":         expert.full_name if expert else "",
        "expert_role":         expert.role if expert else "",
        "expert_specialization": expert.specialization or "" if expert else "",
        "report_id":           c.report_id,
        "report_code":         report.report_code if report else None,
        "report_type":         report.report_type if report else None,
        "preferred_date":      c.preferred_date,
        "preferred_time":      c.preferred_time,
        "duration_minutes":    c.duration_minutes,
        "mode":                c.mode,
        "user_notes":          c.user_notes or "",
        "fee":                 c.fee,
        "payment_status":      c.payment_status,
        "payment_screenshot":  c.payment_screenshot,
        "payment_txn_ref":     c.payment_txn_ref or "",
        "status":              c.status,
        "expert_notes":        c.expert_notes or "",
        "rejection_reason":    c.rejection_reason or "",
        "scheduled_at":        c.scheduled_at.isoformat() if c.scheduled_at else None,
        "created_at":          c.created_at.isoformat() if c.created_at else None,
        "updated_at":          c.updated_at.isoformat() if c.updated_at else None,
        "completed_at":        c.completed_at.isoformat() if c.completed_at else None,
    }


# ── Public: list active experts ───────────────────────────────────────────────

@router.get("/experts")
def list_experts_for_booking(db: Session = Depends(get_db)):
    """Return active experts — used by user to browse and pick one."""
    experts = db.query(Expert).filter(Expert.is_active == True).order_by(Expert.id).all()
    return [
        {
            "id":               e.id,
            "full_name":        e.full_name,
            "role":             e.role,
            "specialization":   e.specialization or "",
            "bio":              e.bio or "",
            "experience_years": e.experience_years or 0,
            "languages":        e.languages or "",
            "profile_pic":      e.profile_pic or "",
            "fee_per_hour":     CONSULTATION_FEE,
            "total_consultations": e.total_consultations or 0,
        }
        for e in experts
    ]


# ── User: book a consultation ─────────────────────────────────────────────────

@router.post("/book")
def book_consultation(
    data: BookingRequest,
    authorization: str = Header(None),
    db: Session = Depends(get_db),
):
    """User books a 1-hour consultation with a chosen expert."""
    user_payload = _user_from_header(authorization)
    user_id = user_payload.get("user_id") or user_payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Cannot determine user identity")

    expert = db.query(Expert).filter(Expert.id == data.expert_id, Expert.is_active == True).first()
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found or inactive")

    if data.report_id:
        report = db.query(Report).filter(
            Report.id == data.report_id, Report.user_id == user_id
        ).first()
        if not report:
            raise HTTPException(status_code=404, detail="Report not found or not yours")

    if data.mode not in ("online", "call", "chat"):
        raise HTTPException(status_code=400, detail="mode must be online | call | chat")

    consultation = Consultation(
        user_id=user_id,
        expert_id=data.expert_id,
        report_id=data.report_id,
        preferred_date=data.preferred_date,
        preferred_time=data.preferred_time,
        duration_minutes=60,
        mode=data.mode,
        user_notes=data.user_notes,
        fee=CONSULTATION_FEE,
        status="pending_payment",
        payment_status="pending",
    )
    db.add(consultation)
    db.commit()
    db.refresh(consultation)

    return {
        "success": True,
        "consultation_id": consultation.id,
        "fee": CONSULTATION_FEE,
        "upi_id": settings.upi_id,
        "payment_note": f"Astro Aacharya Consultation #{consultation.id}",
        "message": "Booking created. Please upload your UPI payment screenshot to confirm.",
    }


# ── User: upload payment screenshot ──────────────────────────────────────────

@router.post("/{consultation_id}/payment")
async def upload_consultation_payment(
    consultation_id: int,
    file: UploadFile = File(...),
    txn_ref: str = Form(""),
    authorization: str = Header(None),
    db: Session = Depends(get_db),
):
    """User uploads UPI payment screenshot for their consultation booking."""
    user_payload = _user_from_header(authorization)
    user_id = user_payload.get("user_id") or user_payload.get("sub")

    c = db.query(Consultation).filter(
        Consultation.id == consultation_id,
        Consultation.user_id == user_id,
    ).first()
    if not c:
        raise HTTPException(status_code=404, detail="Consultation not found")
    if c.status not in ("pending_payment",):
        raise HTTPException(status_code=400, detail=f"Cannot upload payment — status is '{c.status}'")

    ext = Path(file.filename or "pay.jpg").suffix.lower()
    if ext not in {".png", ".jpg", ".jpeg", ".webp", ".pdf"}:
        raise HTTPException(status_code=400, detail="Only PNG/JPG/WEBP/PDF allowed")

    safe_name = f"consult_{consultation_id}_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}{ext}"
    dest = _PAY_DIR / safe_name
    with dest.open("wb") as buf:
        shutil.copyfileobj(file.file, buf)

    c.payment_screenshot = f"/uploads/consultation_payments/{safe_name}"
    c.payment_txn_ref    = txn_ref.strip() or None
    c.payment_status     = "submitted"
    c.status             = "payment_submitted"
    db.commit()

    return {
        "success": True,
        "message": "Payment screenshot uploaded. Expert will confirm your booking shortly.",
        "status": c.status,
    }


# ── User: view own consultations ──────────────────────────────────────────────

@router.get("/my")
def my_consultations(
    authorization: str = Header(None),
    db: Session = Depends(get_db),
):
    user_payload = _user_from_header(authorization)
    user_id = user_payload.get("user_id") or user_payload.get("sub")

    rows = (
        db.query(Consultation)
        .filter(Consultation.user_id == user_id)
        .order_by(Consultation.created_at.desc())
        .all()
    )
    return [_consultation_dict(c, db) for c in rows]


@router.get("/my/{consultation_id}")
def my_consultation_detail(
    consultation_id: int,
    authorization: str = Header(None),
    db: Session = Depends(get_db),
):
    user_payload = _user_from_header(authorization)
    user_id = user_payload.get("user_id") or user_payload.get("sub")

    c = db.query(Consultation).filter(
        Consultation.id == consultation_id,
        Consultation.user_id == user_id,
    ).first()
    if not c:
        raise HTTPException(status_code=404, detail="Consultation not found")
    return _consultation_dict(c, db)


# ── User: cancel own pending consultation ─────────────────────────────────────

@router.delete("/my/{consultation_id}")
def cancel_consultation(
    consultation_id: int,
    authorization: str = Header(None),
    db: Session = Depends(get_db),
):
    user_payload = _user_from_header(authorization)
    user_id = user_payload.get("user_id") or user_payload.get("sub")

    c = db.query(Consultation).filter(
        Consultation.id == consultation_id,
        Consultation.user_id == user_id,
    ).first()
    if not c:
        raise HTTPException(status_code=404, detail="Consultation not found")
    if c.status not in ("pending_payment", "payment_submitted"):
        raise HTTPException(status_code=400, detail="Cannot cancel after expert has accepted")

    c.status = "cancelled"
    db.commit()
    return {"success": True, "message": "Consultation cancelled"}


# ── Expert: view incoming consultations ───────────────────────────────────────

@router.get("/incoming")
def expert_incoming(
    authorization: str = Header(None),
    db: Session = Depends(get_db),
):
    """Expert sees all consultations booked with them."""
    expert_payload = _expert_from_header(authorization)
    expert_id = expert_payload["expert_id"]

    rows = (
        db.query(Consultation)
        .filter(Consultation.expert_id == expert_id)
        .order_by(Consultation.created_at.desc())
        .all()
    )
    return [_consultation_dict(c, db) for c in rows]


# ── Expert: accept or decline a consultation ──────────────────────────────────

@router.post("/{consultation_id}/respond")
def expert_respond(
    consultation_id: int,
    data: ExpertResponse,
    authorization: str = Header(None),
    db: Session = Depends(get_db),
):
    expert_payload = _expert_from_header(authorization)
    expert_id = expert_payload["expert_id"]

    c = db.query(Consultation).filter(
        Consultation.id == consultation_id,
        Consultation.expert_id == expert_id,
    ).first()
    if not c:
        raise HTTPException(status_code=404, detail="Consultation not found")
    if c.status != "payment_submitted":
        raise HTTPException(
            status_code=400,
            detail=f"Can only respond to payment_submitted consultations (current: {c.status})"
        )

    if data.action == "accept":
        c.status       = "accepted"
        c.expert_notes = data.expert_notes
        if data.scheduled_datetime:
            try:
                c.scheduled_at = datetime.fromisoformat(data.scheduled_datetime)
            except ValueError:
                raise HTTPException(status_code=400, detail="Invalid scheduled_datetime format")
        else:
            # Default to preferred date + time
            try:
                c.scheduled_at = datetime.fromisoformat(f"{c.preferred_date}T{c.preferred_time}")
            except ValueError:
                pass

        # Update expert stats
        expert = db.query(Expert).filter(Expert.id == expert_id).first()
        if expert:
            expert.total_consultations = (expert.total_consultations or 0) + 1

    elif data.action == "decline":
        c.status           = "declined"
        c.rejection_reason = data.rejection_reason or ""
        c.expert_notes     = data.expert_notes

    else:
        raise HTTPException(status_code=400, detail="action must be 'accept' or 'decline'")

    db.commit()
    return {"success": True, "status": c.status}


# ── Expert: mark consultation as completed ────────────────────────────────────

@router.post("/{consultation_id}/complete")
def expert_complete(
    consultation_id: int,
    authorization: str = Header(None),
    db: Session = Depends(get_db),
):
    expert_payload = _expert_from_header(authorization)
    expert_id = expert_payload["expert_id"]

    c = db.query(Consultation).filter(
        Consultation.id == consultation_id,
        Consultation.expert_id == expert_id,
    ).first()
    if not c:
        raise HTTPException(status_code=404, detail="Consultation not found")
    if c.status != "accepted":
        raise HTTPException(status_code=400, detail="Consultation is not in accepted state")

    c.status       = "completed"
    c.completed_at = datetime.utcnow()

    expert = db.query(Expert).filter(Expert.id == expert_id).first()
    if expert:
        expert.total_earnings = (expert.total_earnings or 0.0) + c.fee

    db.commit()
    return {"success": True, "status": "completed"}


# ── Admin: list all consultations ─────────────────────────────────────────────

@router.get("/admin/all")
def admin_all_consultations(
    x_admin_password: str = Header(None),
    db: Session = Depends(get_db),
):
    _admin_check(x_admin_password)
    rows = db.query(Consultation).order_by(Consultation.created_at.desc()).all()
    return [_consultation_dict(c, db) for c in rows]


# ── Admin: verify payment manually ───────────────────────────────────────────

@router.post("/admin/{consultation_id}/verify-payment")
def admin_verify_payment(
    consultation_id: int,
    x_admin_password: str = Header(None),
    db: Session = Depends(get_db),
):
    _admin_check(x_admin_password)
    c = db.query(Consultation).filter(Consultation.id == consultation_id).first()
    if not c:
        raise HTTPException(status_code=404, detail="Consultation not found")

    c.payment_status = "verified"
    # Keep status as payment_submitted so expert can still accept
    db.commit()
    return {"success": True, "message": "Payment marked as verified"}


# ── Ping ──────────────────────────────────────────────────────────────────────

@router.get("/ping")
def ping():
    return {"status": "consultations route ok", "fee_per_hour": CONSULTATION_FEE}
