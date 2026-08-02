from datetime import datetime
from typing import Dict, Any, Optional, List

from sqlalchemy.orm import Session

from backend.app.models import Consultation, Expert, User, ExpertNote


class ConsultationManager:
    """Manages consultation lifecycle and expert interactions."""
    
    def get_expert_consultations(
        self,
        db: Session,
        expert_id: int,
        status: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get consultations for an expert.
        
        Args:
            db: Database session
            expert_id: Expert ID
            status: Filter by status (optional)
        
        Returns:
            List of consultations
        """
        query = db.query(Consultation).filter(Consultation.expert_id == expert_id)
        
        if status:
            query = query.filter(Consultation.status == status)
        
        consultations = query.order_by(Consultation.scheduled_date.asc(), Consultation.scheduled_time.asc()).all()
        
        return {
            "consultations": [
                {
                    "id": c.id,
                    "user_id": c.user_id,
                    "user_name": c.user.name if c.user else "Unknown",
                    "scheduled_date": c.scheduled_date,
                    "scheduled_time": c.scheduled_time,
                    "status": c.status,
                    "notes": c.notes,
                    "created_at": c.created_at.isoformat() if c.created_at else None,
                }
                for c in consultations
            ],
            "total": len(consultations),
        }
    
    def update_consultation_status(
        self,
        db: Session,
        consultation_id: int,
        expert_id: int,
        new_status: str,
        notes: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Update consultation status (expert action).
        
        Args:
            db: Database session
            consultation_id: Consultation ID
            expert_id: Expert ID
            new_status: New status
            notes: Optional notes
        
        Returns:
            Updated consultation
        """
        consultation = db.query(Consultation).filter(
            Consultation.id == consultation_id,
            Consultation.expert_id == expert_id
        ).first()
        
        if not consultation:
            return {"error": "Consultation not found"}
        
        # Validate status transition
        valid_transitions = {
            "pending": ["confirmed", "rejected"],
            "confirmed": ["in_progress", "cancelled"],
            "in_progress": ["completed"],
            "rejected": [],
            "completed": [],
            "cancelled": [],
        }
        
        if new_status not in valid_transitions.get(consultation.status, []):
            return {"error": f"Cannot transition from {consultation.status} to {new_status}"}
        
        consultation.status = new_status
        consultation.updated_at = datetime.now()
        
        if notes:
            consultation.expert_notes = notes
        
        db.commit()
        db.refresh(consultation)
        
        return {
            "consultation_id": consultation.id,
            "status": consultation.status,
            "message": f"Consultation status updated to {new_status}",
        }
    
    def add_expert_note(
        self,
        db: Session,
        consultation_id: int,
        expert_id: int,
        note: str,
        note_type: str = "general"
    ) -> Dict[str, Any]:
        """
        Add an expert note to a consultation.
        
        Args:
            db: Database session
            consultation_id: Consultation ID
            expert_id: Expert ID
            note: Note content
            note_type: Type of note (general, remedy, recommendation)
        
        Returns:
            Created note
        """
        consultation = db.query(Consultation).filter(
            Consultation.id == consultation_id,
            Consultation.expert_id == expert_id
        ).first()
        
        if not consultation:
            return {"error": "Consultation not found"}
        
        expert_note = ExpertNote(
            consultation_id=consultation_id,
            expert_id=expert_id,
            note=note,
            note_type=note_type,
            created_at=datetime.now(),
        )
        
        db.add(expert_note)
        db.commit()
        db.refresh(expert_note)
        
        return {
            "note_id": expert_note.id,
            "note": expert_note.note,
            "note_type": expert_note.note_type,
            "created_at": expert_note.created_at.isoformat() if expert_note.created_at else None,
        }
    
    def get_consultation_notes(
        self,
        db: Session,
        consultation_id: int,
        expert_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get notes for a consultation.
        
        Args:
            db: Database session
            consultation_id: Consultation ID
            expert_id: Expert ID (for authorization)
        
        Returns:
            List of notes
        """
        query = db.query(ExpertNote).filter(ExpertNote.consultation_id == consultation_id)
        
        if expert_id:
            query = query.filter(ExpertNote.expert_id == expert_id)
        
        notes = query.order_by(ExpertNote.created_at.desc()).all()
        
        return {
            "notes": [
                {
                    "id": n.id,
                    "expert_id": n.expert_id,
                    "expert_name": n.expert.name if n.expert else "Unknown",
                    "note": n.note,
                    "note_type": n.note_type,
                    "created_at": n.created_at.isoformat() if n.created_at else None,
                }
                for n in notes
            ],
            "total": len(notes),
        }
    
    def get_user_consultation_history(
        self,
        db: Session,
        user_id: int,
        limit: int = 50
    ) -> Dict[str, Any]:
        """
        Get consultation history for a user.
        
        Args:
            db: Database session
            user_id: User ID
            limit: Maximum number of records
        
        Returns:
            List of consultations
        """
        consultations = db.query(Consultation).filter(
            Consultation.user_id == user_id
        ).order_by(Consultation.created_at.desc()).limit(limit).all()
        
        return {
            "consultations": [
                {
                    "id": c.id,
                    "expert_id": c.expert_id,
                    "expert_name": c.expert.name if c.expert else "Unknown",
                    "scheduled_date": c.scheduled_date,
                    "scheduled_time": c.scheduled_time,
                    "status": c.status,
                    "expert_notes": c.expert_notes,
                    "created_at": c.created_at.isoformat() if c.created_at else None,
                }
                for c in consultations
            ],
            "total": len(consultations),
        }
    
    def get_upcoming_consultations(
        self,
        db: Session,
        expert_id: Optional[int] = None,
        user_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get upcoming consultations.
        
        Args:
            db: Database session
            expert_id: Filter by expert (optional)
            user_id: Filter by user (optional)
        
        Returns:
            List of upcoming consultations
        """
        now = datetime.now()
        
        query = db.query(Consultation).filter(
            Consultation.status.in_(["confirmed", "in_progress"])
        )
        
        if expert_id:
            query = query.filter(Consultation.expert_id == expert_id)
        
        if user_id:
            query = query.filter(Consultation.user_id == user_id)
        
        consultations = query.order_by(Consultation.scheduled_date.asc(), Consultation.scheduled_time.asc()).all()
        
        # Filter for future consultations
        upcoming = []
        for c in consultations:
            try:
                scheduled_datetime = datetime.strptime(
                    f"{c.scheduled_date} {c.scheduled_time}",
                    "%Y-%m-%d %H:%M"
                )
                if scheduled_datetime >= now:
                    upcoming.append(c)
            except ValueError:
                continue
        
        return {
            "consultations": [
                {
                    "id": c.id,
                    "user_id": c.user_id,
                    "expert_id": c.expert_id,
                    "scheduled_date": c.scheduled_date,
                    "scheduled_time": c.scheduled_time,
                    "status": c.status,
                }
                for c in upcoming
            ],
            "total": len(upcoming),
        }
    
    def get_consultation_statistics(
        self,
        db: Session,
        expert_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get consultation statistics.
        
        Args:
            db: Database session
            expert_id: Filter by expert (optional)
        
        Returns:
            Statistics dictionary
        """
        query = db.query(Consultation)
        
        if expert_id:
            query = query.filter(Consultation.expert_id == expert_id)
        
        total_consultations = query.count()
        pending = query.filter(Consultation.status == "pending").count()
        confirmed = query.filter(Consultation.status == "confirmed").count()
        in_progress = query.filter(Consultation.status == "in_progress").count()
        completed = query.filter(Consultation.status == "completed").count()
        cancelled = query.filter(Consultation.status == "cancelled").count()
        rejected = query.filter(Consultation.status == "rejected").count()
        
        return {
            "total_consultations": total_consultations,
            "pending": pending,
            "confirmed": confirmed,
            "in_progress": in_progress,
            "completed": completed,
            "cancelled": cancelled,
            "rejected": rejected,
            "completion_rate": (completed / total_consultations * 100) if total_consultations > 0 else 0,
        }
