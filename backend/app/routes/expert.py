"""
Expert portal routes — full-featured portal for astrologers/numerologists.
Roles: numerologist | astrologist
"""

from datetime import datetime
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, Depends, Header, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.app.auth import create_token, decode_token, hash_password, verify_password
from backend.app.config import settings
from backend.app.database import get_db
from backend.app.models.expert import Expert, ExpertNote, ExpertConsultation, ExpertUpload
from backend.app.models.payment import Payment
from backend.app.models.report import Report
from backend.app.models.user import User

router = APIRouter()

# Absolute path — works regardless of CWD
_ROOT = Path(__file__).resolve().parents[3]
UPLOADS_DIR = _ROOT / "uploads" / "expert"
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

# ── Schemas ───────────────────────────────────────────────────────────────────

class ExpertLogin(BaseModel):
    username: str
    password: str

class ExpertSignup(BaseModel):
    username: str
    full_name: str
    email: str = ""
    phone: str = ""
    password: str
    role: str = "numerologist"
    specialization: str = ""
    bio: str = ""
    experience_years: int = 0
    languages: str = ""

class ExpertCreate(BaseModel):
    username: str
    full_name: str
    email: str = ""
    password: str
    role: str = "numerologist"

class ExpertProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    specialization: Optional[str] = None
    bio: Optional[str] = None
    experience_years: Optional[int] = None
    languages: Optional[str] = None

class NoteCreate(BaseModel):
    note_type: str = "general"   # general | remedy | yearly_guidance | consultation
    content: str

class ConsultationCreate(BaseModel):
    report_id: int
    user_id: int
    consultation_date: str   # ISO datetime string
    duration_minutes: int = 30
    mode: str = "online"
    notes: str = ""
    fee: float = 0.0

class ConsultationUpdate(BaseModel):
    status: Optional[str] = None
    notes: Optional[str] = None
    duration_minutes: Optional[int] = None

class ReportAction(BaseModel):
    action: str   # "approve" | "reject"
    note: Optional[str] = None

# ── Auth dependency ───────────────────────────────────────────────────────────

def get_current_expert(authorization: str = Header(None)) -> dict:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Not authenticated")
    token = authorization.split(" ", 1)[1]
    payload = decode_token(token)
    if not payload or payload.get("type") != "expert":
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return payload

def verify_admin(x_admin_password: str = Header(None)):
    if x_admin_password != settings.admin_password:
        raise HTTPException(status_code=401, detail="Invalid admin credentials")

# ── Signup (self-registration, pending admin activation) ─────────────────────

@router.post("/signup")
def expert_signup(data: ExpertSignup, db: Session = Depends(get_db)):
    if data.role not in ("numerologist", "astrologist"):
        raise HTTPException(status_code=400, detail="Role must be numerologist or astrologist")
    existing = db.query(Expert).filter(Expert.username == data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already taken")
    expert = Expert(
        username=data.username,
        full_name=data.full_name,
        email=data.email,
        phone=data.phone,
        hashed_password=hash_password(data.password),
        role=data.role,
        specialization=data.specialization,
        bio=data.bio,
        experience_years=data.experience_years,
        languages=data.languages,
        is_active=False,   # requires admin activation
    )
    db.add(expert)
    db.commit()
    db.refresh(expert)
    return {"success": True, "message": "Account created. Awaiting admin activation.", "expert_id": expert.id}

# ── Login ─────────────────────────────────────────────────────────────────────

@router.post("/login")
def expert_login(data: ExpertLogin, db: Session = Depends(get_db)):
    expert = db.query(Expert).filter(Expert.username == data.username).first()
    if not expert or not verify_password(data.password, expert.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    if not expert.is_active:
        raise HTTPException(status_code=403, detail="Account is pending activation or deactivated")
    expert.last_login = datetime.utcnow()
    db.commit()
    token = create_token({
        "type": "expert",
        "expert_id": expert.id,
        "username": expert.username,
        "full_name": expert.full_name,
        "role": expert.role,
    })
    return {
        "token": token,
        "expert_id": expert.id,
        "username": expert.username,
        "full_name": expert.full_name,
        "role": expert.role,
        "specialization": expert.specialization or "",
    }

# ── Profile ───────────────────────────────────────────────────────────────────

@router.get("/me")
def expert_me(current: dict = Depends(get_current_expert), db: Session = Depends(get_db)):
    expert = db.query(Expert).filter(Expert.id == current["expert_id"]).first()
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found")
    return {
        "expert_id": expert.id,
        "username": expert.username,
        "full_name": expert.full_name,
        "email": expert.email or "",
        "phone": expert.phone or "",
        "role": expert.role,
        "specialization": expert.specialization or "",
        "bio": expert.bio or "",
        "experience_years": expert.experience_years or 0,
        "languages": expert.languages or "",
        "profile_pic": expert.profile_pic or "",
        "total_earnings": expert.total_earnings or 0.0,
        "total_consultations": expert.total_consultations or 0,
        "created_at": expert.created_at.isoformat() if expert.created_at else None,
        "last_login": expert.last_login.isoformat() if expert.last_login else None,
    }

@router.put("/me")
def update_profile(
    data: ExpertProfileUpdate,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    expert = db.query(Expert).filter(Expert.id == current["expert_id"]).first()
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found")
    for field, value in data.dict(exclude_none=True).items():
        setattr(expert, field, value)
    db.commit()
    return {"success": True, "message": "Profile updated"}

@router.post("/me/profile-pic")
async def upload_profile_pic(
    file: UploadFile = File(...),
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    expert = db.query(Expert).filter(Expert.id == current["expert_id"]).first()
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found")
    ext = Path(file.filename).suffix.lower()
    if ext not in (".jpg", ".jpeg", ".png", ".webp"):
        raise HTTPException(status_code=400, detail="Only JPG/PNG/WEBP allowed")
    pic_dir = UPLOADS_DIR / "profile_pics"
    pic_dir.mkdir(parents=True, exist_ok=True)
    filename = f"expert_{expert.id}{ext}"
    filepath = pic_dir / filename
    content = await file.read()
    filepath.write_bytes(content)
    expert.profile_pic = f"/uploads/expert/profile_pics/{filename}"
    db.commit()
    return {"success": True, "profile_pic": expert.profile_pic}

# ── Stats ─────────────────────────────────────────────────────────────────────

@router.get("/stats")
def expert_stats(current: dict = Depends(get_current_expert), db: Session = Depends(get_db)):
    role = current.get("role", "numerologist")
    expert_id = current.get("expert_id")
    all_reports = db.query(Report).all()

    relevant = []
    for r in all_reports:
        rtype = r.report_type or "combined"
        if role == "astrologist" and rtype == "numerology":
            continue
        if role == "numerologist" and rtype == "astrology":
            continue
        relevant.append(r)

    assigned = [r for r in relevant if r.assigned_expert_id == expert_id]
    ready = [r for r in relevant if r.status == "ready"]
    pending = [r for r in relevant if r.status in ("pending_payment", "payment_submitted", "approved", "generating")]
    expert_pending = [r for r in relevant if r.expert_status == "pending"]
    expert_approved = [r for r in relevant if r.expert_status == "approved"]

    consultations = db.query(ExpertConsultation).filter(
        ExpertConsultation.expert_id == expert_id
    ).all()
    completed_consults = [c for c in consultations if c.status == "completed"]
    scheduled_consults = [c for c in consultations if c.status == "scheduled"]

    expert = db.query(Expert).filter(Expert.id == expert_id).first()

    return {
        "total_reports": len(relevant),
        "ready_reports": len(ready),
        "pending_reports": len(pending),
        "assigned_reports": len(assigned),
        "expert_pending_review": len(expert_pending),
        "expert_approved": len(expert_approved),
        "total_consultations": len(consultations),
        "completed_consultations": len(completed_consults),
        "scheduled_consultations": len(scheduled_consults),
        "total_earnings": expert.total_earnings if expert else 0.0,
        "role": role,
        "expert_name": current.get("full_name", ""),
    }

# ── Reports ───────────────────────────────────────────────────────────────────

def _report_row(r, db):
    user = db.query(User).filter(User.id == r.user_id).first()
    payment = (
        db.query(Payment)
        .filter(Payment.report_id == r.id)
        .order_by(Payment.id.desc())
        .first()
    )
    notes_count = db.query(ExpertNote).filter(ExpertNote.report_id == r.id).count()
    return {
        "id": r.id,
        "report_code": r.report_code,
        "report_type": r.report_type or "combined",
        "status": r.status,
        "expert_status": r.expert_status or "pending",
        "assigned_expert_id": r.assigned_expert_id,
        "pdf_path": r.pdf_path,
        "full_name": user.full_name if user else "",
        "date_of_birth": str(user.date_of_birth) if user else "",
        "birth_place": user.birth_place if user else "",
        "payment_status": payment.status if payment else None,
        "notes_count": notes_count,
        "created_at": r.created_at.isoformat() if r.created_at else None,
    }

@router.get("/reports")
def expert_list_reports(current: dict = Depends(get_current_expert), db: Session = Depends(get_db)):
    role = current.get("role", "numerologist")
    reports = db.query(Report).order_by(Report.id.desc()).all()
    result = []
    for r in reports:
        rtype = r.report_type or "combined"
        if role == "astrologist" and rtype == "numerology":
            continue
        if role == "numerologist" and rtype == "astrology":
            continue
        result.append(_report_row(r, db))
    return result

@router.get("/reports/assigned")
def expert_assigned_reports(current: dict = Depends(get_current_expert), db: Session = Depends(get_db)):
    expert_id = current.get("expert_id")
    reports = db.query(Report).filter(
        Report.assigned_expert_id == expert_id
    ).order_by(Report.id.desc()).all()
    return [_report_row(r, db) for r in reports]

@router.get("/reports/{report_code}/detail")
def expert_report_detail(
    report_code: str,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    user = db.query(User).filter(User.id == report.user_id).first()
    notes = db.query(ExpertNote).filter(ExpertNote.report_id == report.id).order_by(ExpertNote.created_at.desc()).all()
    uploads = db.query(ExpertUpload).filter(ExpertUpload.report_id == report.id).all()
    consultations = db.query(ExpertConsultation).filter(ExpertConsultation.report_id == report.id).all()

    assigned_expert = None
    if report.assigned_expert_id:
        ae = db.query(Expert).filter(Expert.id == report.assigned_expert_id).first()
        if ae:
            assigned_expert = {"id": ae.id, "full_name": ae.full_name, "role": ae.role}

    return {
        "report_code": report.report_code,
        "report_type": report.report_type or "combined",
        "status": report.status,
        "expert_status": report.expert_status or "pending",
        "assigned_expert": assigned_expert,
        "pdf_path": report.pdf_path,
        "full_name": user.full_name if user else "",
        "date_of_birth": str(user.date_of_birth) if user else "",
        "birth_time": user.birth_time if user else "",
        "birth_place": user.birth_place if user else "",
        "email": user.email if user else "",
        "phone": user.phone if user else "",
        "created_at": report.created_at.isoformat() if report.created_at else None,
        "expert_approved_at": report.expert_approved_at.isoformat() if report.expert_approved_at else None,
        "notes": [
            {
                "id": n.id,
                "note_type": n.note_type,
                "content": n.content,
                "created_at": n.created_at.isoformat() if n.created_at else None,
            }
            for n in notes
        ],
        "uploads": [
            {
                "id": u.id,
                "filename": u.filename,
                "file_path": u.file_path,
                "description": u.description or "",
                "created_at": u.created_at.isoformat() if u.created_at else None,
            }
            for u in uploads
        ],
        "consultations": [
            {
                "id": c.id,
                "consultation_date": c.consultation_date.isoformat() if c.consultation_date else None,
                "duration_minutes": c.duration_minutes,
                "mode": c.mode,
                "status": c.status,
                "notes": c.notes or "",
                "fee": c.fee,
            }
            for c in consultations
        ],
    }

@router.get("/reports/{report_code}/download")
def expert_download_report(
    report_code: str,
    token: str = None,
    authorization: str = Header(None),
    db: Session = Depends(get_db),
):
    raw_token = token
    if not raw_token and authorization and authorization.startswith("Bearer "):
        raw_token = authorization.split(" ", 1)[1]
    if not raw_token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    payload = decode_token(raw_token)
    if not payload or payload.get("type") != "expert":
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    if not report.pdf_path:
        raise HTTPException(status_code=400, detail="No PDF available for this report")

    filename = report.pdf_path.split("/")[-1]
    filepath = _ROOT / "backend" / "reports" / filename
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="PDF file not found")

    user = db.query(User).filter(User.id == report.user_id).first()
    return FileResponse(
        path=str(filepath),
        filename=f"AstroAacharya_{user.full_name.replace(' ', '_') if user else 'Report'}.pdf",
        media_type="application/pdf",
    )

# ── Report Actions: Approve / Reject ─────────────────────────────────────────

@router.post("/reports/{report_code}/action")
def expert_report_action(
    report_code: str,
    data: ReportAction,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    if data.action == "approve":
        report.expert_status = "approved"
        report.expert_approved_at = datetime.utcnow()
        report.assigned_expert_id = current["expert_id"]
    elif data.action == "reject":
        report.expert_status = "rejected"
        report.assigned_expert_id = current["expert_id"]
    else:
        raise HTTPException(status_code=400, detail="Action must be 'approve' or 'reject'")
    if data.note:
        note = ExpertNote(
            expert_id=current["expert_id"],
            report_id=report.id,
            note_type="general",
            content=f"[{data.action.upper()}] {data.note}",
        )
        db.add(note)
    db.commit()
    return {"success": True, "expert_status": report.expert_status}

# ── Notes (manual notes, remedies, yearly guidance) ──────────────────────────

@router.get("/reports/{report_code}/notes")
def get_notes(
    report_code: str,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    notes = db.query(ExpertNote).filter(ExpertNote.report_id == report.id).order_by(ExpertNote.created_at.desc()).all()
    return [
        {
            "id": n.id,
            "note_type": n.note_type,
            "content": n.content,
            "created_at": n.created_at.isoformat() if n.created_at else None,
        }
        for n in notes
    ]

@router.post("/reports/{report_code}/notes")
def add_note(
    report_code: str,
    data: NoteCreate,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    if data.note_type not in ("general", "remedy", "yearly_guidance", "consultation"):
        raise HTTPException(status_code=400, detail="Invalid note_type")
    note = ExpertNote(
        expert_id=current["expert_id"],
        report_id=report.id,
        note_type=data.note_type,
        content=data.content,
    )
    db.add(note)
    db.commit()
    db.refresh(note)
    return {"success": True, "note_id": note.id}

@router.delete("/notes/{note_id}")
def delete_note(
    note_id: int,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    note = db.query(ExpertNote).filter(
        ExpertNote.id == note_id,
        ExpertNote.expert_id == current["expert_id"],
    ).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found or not yours")
    db.delete(note)
    db.commit()
    return {"success": True}

# ── Custom PDF Upload ─────────────────────────────────────────────────────────

@router.post("/reports/{report_code}/upload")
async def upload_expert_file(
    report_code: str,
    file: UploadFile = File(...),
    description: str = Form(""),
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    ext = Path(file.filename).suffix.lower()
    if ext not in (".pdf", ".jpg", ".jpeg", ".png", ".docx"):
        raise HTTPException(status_code=400, detail="Only PDF/JPG/PNG/DOCX allowed")
    upload_dir = UPLOADS_DIR / "reports" / report_code.upper()
    upload_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    safe_name = f"{ts}_{file.filename}"
    filepath = upload_dir / safe_name
    content = await file.read()
    filepath.write_bytes(content)
    rel_path = f"/uploads/expert/reports/{report_code.upper()}/{safe_name}"
    upload = ExpertUpload(
        expert_id=current["expert_id"],
        report_id=report.id,
        filename=file.filename,
        file_path=rel_path,
        description=description,
    )
    db.add(upload)
    db.commit()
    db.refresh(upload)
    return {"success": True, "upload_id": upload.id, "file_path": rel_path}

@router.delete("/uploads/{upload_id}")
def delete_upload(
    upload_id: int,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    upload = db.query(ExpertUpload).filter(
        ExpertUpload.id == upload_id,
        ExpertUpload.expert_id == current["expert_id"],
    ).first()
    if not upload:
        raise HTTPException(status_code=404, detail="Upload not found or not yours")
    try:
        p = Path(upload.file_path.lstrip("/"))
        if p.exists():
            p.unlink()
    except Exception:
        pass
    db.delete(upload)
    db.commit()
    return {"success": True}

# ── Consultations ─────────────────────────────────────────────────────────────

@router.get("/consultations")
def list_consultations(current: dict = Depends(get_current_expert), db: Session = Depends(get_db)):
    expert_id = current["expert_id"]
    consultations = db.query(ExpertConsultation).filter(
        ExpertConsultation.expert_id == expert_id
    ).order_by(ExpertConsultation.consultation_date.desc()).all()
    result = []
    for c in consultations:
        user = db.query(User).filter(User.id == c.user_id).first()
        report = db.query(Report).filter(Report.id == c.report_id).first()
        result.append({
            "id": c.id,
            "report_id": c.report_id,
            "report_code": report.report_code if report else "",
            "user_name": user.full_name if user else "",
            "consultation_date": c.consultation_date.isoformat() if c.consultation_date else None,
            "duration_minutes": c.duration_minutes,
            "mode": c.mode,
            "status": c.status,
            "notes": c.notes or "",
            "fee": c.fee,
            "created_at": c.created_at.isoformat() if c.created_at else None,
        })
    return result

@router.post("/consultations")
def create_consultation(
    data: ConsultationCreate,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    try:
        consult_dt = datetime.fromisoformat(data.consultation_date)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid consultation_date format (use ISO 8601)")
    consultation = ExpertConsultation(
        expert_id=current["expert_id"],
        report_id=data.report_id,
        user_id=data.user_id,
        consultation_date=consult_dt,
        duration_minutes=data.duration_minutes,
        mode=data.mode,
        notes=data.notes,
        fee=data.fee,
        status="scheduled",
    )
    db.add(consultation)
    expert = db.query(Expert).filter(Expert.id == current["expert_id"]).first()
    if expert:
        expert.total_consultations = (expert.total_consultations or 0) + 1
    db.commit()
    db.refresh(consultation)
    return {"success": True, "consultation_id": consultation.id}

@router.put("/consultations/{consultation_id}")
def update_consultation(
    consultation_id: int,
    data: ConsultationUpdate,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    c = db.query(ExpertConsultation).filter(
        ExpertConsultation.id == consultation_id,
        ExpertConsultation.expert_id == current["expert_id"],
    ).first()
    if not c:
        raise HTTPException(status_code=404, detail="Consultation not found")
    if data.status:
        c.status = data.status
        if data.status == "completed":
            expert = db.query(Expert).filter(Expert.id == current["expert_id"]).first()
            if expert:
                expert.total_earnings = (expert.total_earnings or 0.0) + c.fee
    if data.notes is not None:
        c.notes = data.notes
    if data.duration_minutes is not None:
        c.duration_minutes = data.duration_minutes
    db.commit()
    return {"success": True}

@router.delete("/consultations/{consultation_id}")
def delete_consultation(
    consultation_id: int,
    current: dict = Depends(get_current_expert),
    db: Session = Depends(get_db),
):
    c = db.query(ExpertConsultation).filter(
        ExpertConsultation.id == consultation_id,
        ExpertConsultation.expert_id == current["expert_id"],
    ).first()
    if not c:
        raise HTTPException(status_code=404, detail="Consultation not found")
    db.delete(c)
    db.commit()
    return {"success": True}

# ── Assigned Users ────────────────────────────────────────────────────────────

@router.get("/users")
def expert_users(current: dict = Depends(get_current_expert), db: Session = Depends(get_db)):
    """All users whose reports are assigned to this expert."""
    expert_id = current["expert_id"]
    reports = db.query(Report).filter(Report.assigned_expert_id == expert_id).all()
    seen_users = {}
    for r in reports:
        if r.user_id not in seen_users:
            user = db.query(User).filter(User.id == r.user_id).first()
            if user:
                seen_users[r.user_id] = {
                    "user_id": user.id,
                    "full_name": user.full_name,
                    "email": user.email or "",
                    "phone": user.phone or "",
                    "date_of_birth": str(user.date_of_birth),
                    "birth_place": user.birth_place,
                    "reports": [],
                }
        if r.user_id in seen_users:
            seen_users[r.user_id]["reports"].append({
                "report_code": r.report_code,
                "report_type": r.report_type,
                "status": r.status,
                "expert_status": r.expert_status or "pending",
            })
    return list(seen_users.values())

# ── Admin: manage experts ─────────────────────────────────────────────────────

@router.post("/create", dependencies=[Depends(verify_admin)])
def create_expert(data: ExpertCreate, db: Session = Depends(get_db)):
    if data.role not in ("numerologist", "astrologist"):
        raise HTTPException(status_code=400, detail="Role must be numerologist or astrologist")
    existing = db.query(Expert).filter(Expert.username == data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")
    expert = Expert(
        username=data.username,
        full_name=data.full_name,
        email=data.email,
        hashed_password=hash_password(data.password),
        role=data.role,
        is_active=True,
    )
    db.add(expert)
    db.commit()
    db.refresh(expert)
    return {"success": True, "message": f"Expert '{data.username}' created", "expert_id": expert.id}

@router.get("/list", dependencies=[Depends(verify_admin)])
def list_experts(db: Session = Depends(get_db)):
    experts = db.query(Expert).order_by(Expert.id.desc()).all()
    return [
        {
            "id": e.id,
            "username": e.username,
            "full_name": e.full_name,
            "email": e.email,
            "role": e.role,
            "is_active": e.is_active,
            "specialization": e.specialization or "",
            "total_consultations": e.total_consultations or 0,
            "total_earnings": e.total_earnings or 0.0,
            "created_at": e.created_at.isoformat() if e.created_at else None,
            "last_login": e.last_login.isoformat() if e.last_login else None,
        }
        for e in experts
    ]

@router.post("/{expert_id}/toggle", dependencies=[Depends(verify_admin)])
def toggle_expert(expert_id: int, db: Session = Depends(get_db)):
    expert = db.query(Expert).filter(Expert.id == expert_id).first()
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found")
    expert.is_active = not expert.is_active
    db.commit()
    status = "activated" if expert.is_active else "deactivated"
    return {"success": True, "message": f"Expert {status}", "is_active": expert.is_active}

@router.delete("/{expert_id}", dependencies=[Depends(verify_admin)])
def delete_expert(expert_id: int, db: Session = Depends(get_db)):
    expert = db.query(Expert).filter(Expert.id == expert_id).first()
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found")
    db.delete(expert)
    db.commit()
    return {"success": True, "message": "Expert deleted"}

# ── Admin: assign expert to report ───────────────────────────────────────────

class AssignExpert(BaseModel):
    expert_id: int

@router.post("/reports/{report_code}/assign", dependencies=[Depends(verify_admin)])
def assign_expert_to_report(
    report_code: str,
    data: AssignExpert,
    db: Session = Depends(get_db),
):
    report = db.query(Report).filter(Report.report_code == report_code.upper()).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    expert = db.query(Expert).filter(Expert.id == data.expert_id).first()
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found")
    report.assigned_expert_id = data.expert_id
    report.expert_status = "pending"
    db.commit()
    return {"success": True, "message": f"Report assigned to {expert.full_name}"}
