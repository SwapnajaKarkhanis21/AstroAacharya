from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List

from sqlalchemy.orm import Session

from backend.app.models import Consultation, Expert, User
from backend.app.config import settings


class ConsultationBooking:
    """Handles consultation booking logic."""
    
    def __init__(self):
        self.consultation_duration = 30  # minutes
        self.booking_window_days = 30  # days in advance
    
    def validate_booking_request(
        self,
        db: Session,
        user_id: int,
        expert_id: int,
        preferred_date: str,
        preferred_time: str
    ) -> tuple[bool, Optional[str]]:
        """
        Validate consultation booking request.
        
        Args:
            db: Database session
            user_id: User ID
            expert_id: Expert ID
            preferred_date: Preferred date (YYYY-MM-DD)
            preferred_time: Preferred time (HH:MM)
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Check if expert exists and is active
        expert = db.query(Expert).filter(Expert.id == expert_id).first()
        if not expert:
            return False, "Expert not found"
        
        if not expert.is_active:
            return False, "Expert is not available for consultations"
        
        # Parse date and time
        try:
            booking_datetime = datetime.strptime(f"{preferred_date} {preferred_time}", "%Y-%m-%d %H:%M")
        except ValueError:
            return False, "Invalid date or time format"
        
        # Check if booking is within allowed window
        now = datetime.now()
        min_date = now + timedelta(hours=24)  # At least 24 hours in advance
        max_date = now + timedelta(days=self.booking_window_days)
        
        if booking_datetime < min_date:
            return False, "Consultation must be booked at least 24 hours in advance"
        
        if booking_datetime > max_date:
            return False, f"Consultations can only be booked {self.booking_window_days} days in advance"
        
        # Check if expert is available at that time
        if not self._check_expert_availability(db, expert_id, booking_datetime):
            return False, "Expert is not available at the requested time"
        
        # Check if user has already booked a consultation at that time
        if self._check_user_conflict(db, user_id, booking_datetime):
            return False, "You already have a consultation booked at this time"
        
        return True, None
    
    def _check_expert_availability(
        self,
        db: Session,
        expert_id: int,
        booking_datetime: datetime
    ) -> bool:
        """Check if expert is available at the requested time."""
        # Get existing consultations for expert
        consultations = db.query(Consultation).filter(
            Consultation.expert_id == expert_id,
            Consultation.status.in_(["pending", "confirmed", "in_progress"])
        ).all()
        
        # Check for time conflicts
        booking_start = booking_datetime
        booking_end = booking_datetime + timedelta(minutes=self.consultation_duration)
        
        for consultation in consultations:
            try:
                cons_start = datetime.strptime(f"{consultation.scheduled_date} {consultation.scheduled_time}", "%Y-%m-%d %H:%M")
                cons_end = cons_start + timedelta(minutes=self.consultation_duration)
                
                # Check for overlap
                if not (booking_end <= cons_start or booking_start >= cons_end):
                    return False
            except (ValueError, AttributeError):
                continue
        
        return True
    
    def _check_user_conflict(
        self,
        db: Session,
        user_id: int,
        booking_datetime: datetime
    ) -> bool:
        """Check if user has a conflicting consultation."""
        consultations = db.query(Consultation).filter(
            Consultation.user_id == user_id,
            Consultation.status.in_(["pending", "confirmed", "in_progress"])
        ).all()
        
        booking_start = booking_datetime
        booking_end = booking_datetime + timedelta(minutes=self.consultation_duration)
        
        for consultation in consultations:
            try:
                cons_start = datetime.strptime(f"{consultation.scheduled_date} {consultation.scheduled_time}", "%Y-%m-%d %H:%M")
                cons_end = cons_start + timedelta(minutes=self.consultation_duration)
                
                # Check for overlap
                if not (booking_end <= cons_start or booking_start >= cons_end):
                    return True
            except (ValueError, AttributeError):
                continue
        
        return False
    
    def create_consultation(
        self,
        db: Session,
        user_id: int,
        expert_id: int,
        preferred_date: str,
        preferred_time: str,
        notes: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Create a consultation booking.
        
        Args:
            db: Database session
            user_id: User ID
            expert_id: Expert ID
            preferred_date: Preferred date
            preferred_time: Preferred time
            notes: Additional notes
        
        Returns:
            Created consultation record
        """
        # Validate request
        is_valid, error_message = self.validate_booking_request(
            db, user_id, expert_id, preferred_date, preferred_time
        )
        
        if not is_valid:
            return {"error": error_message}
        
        # Create consultation
        consultation = Consultation(
            user_id=user_id,
            expert_id=expert_id,
            preferred_date=preferred_date,
            preferred_time=preferred_time,
            scheduled_date=preferred_date,
            scheduled_time=preferred_time,
            status="pending",
            notes=notes,
            created_at=datetime.now(),
        )
        
        db.add(consultation)
        db.commit()
        db.refresh(consultation)
        
        return {
            "consultation_id": consultation.id,
            "status": consultation.status,
            "scheduled_date": consultation.scheduled_date,
            "scheduled_time": consultation.scheduled_time,
            "message": "Consultation booked successfully. Waiting for expert confirmation.",
        }
    
    def get_available_slots(
        self,
        db: Session,
        expert_id: int,
        date: str
    ) -> List[Dict[str, str]]:
        """
        Get available time slots for an expert on a specific date.
        
        Args:
            db: Database session
            expert_id: Expert ID
            date: Date (YYYY-MM-DD)
        
        Returns:
            List of available time slots
        """
        # Get existing consultations for the date
        consultations = db.query(Consultation).filter(
            Consultation.expert_id == expert_id,
            Consultation.scheduled_date == date,
            Consultation.status.in_(["pending", "confirmed", "in_progress"])
        ).all()
        
        # Generate all possible slots (9 AM to 9 PM, every 30 minutes)
        booked_times = set()
        for consultation in consultations:
            booked_times.add(consultation.scheduled_time)
        
        available_slots = []
        start_hour = 9
        end_hour = 21
        
        for hour in range(start_hour, end_hour):
            for minute in [0, 30]:
                time_str = f"{hour:02d}:{minute:02d}"
                if time_str not in booked_times:
                    available_slots.append({
                        "time": time_str,
                        "available": True,
                    })
        
        return available_slots
    
    def cancel_consultation(
        self,
        db: Session,
        consultation_id: int,
        user_id: int
    ) -> Dict[str, Any]:
        """
        Cancel a consultation.
        
        Args:
            db: Database session
            consultation_id: Consultation ID
            user_id: User ID (for authorization)
        
        Returns:
            Cancellation result
        """
        consultation = db.query(Consultation).filter(
            Consultation.id == consultation_id,
            Consultation.user_id == user_id
        ).first()
        
        if not consultation:
            return {"error": "Consultation not found"}
        
        # Check if consultation can be cancelled
        if consultation.status in ["completed", "cancelled"]:
            return {"error": f"Cannot cancel consultation with status: {consultation.status}"}
        
        # Check cancellation policy (at least 24 hours before)
        try:
            scheduled_datetime = datetime.strptime(
                f"{consultation.scheduled_date} {consultation.scheduled_time}",
                "%Y-%m-%d %H:%M"
            )
            if scheduled_datetime - datetime.now() < timedelta(hours=24):
                return {"error": "Consultation can only be cancelled at least 24 hours before scheduled time"}
        except ValueError:
            pass
        
        consultation.status = "cancelled"
        consultation.updated_at = datetime.now()
        
        db.commit()
        
        return {
            "success": True,
            "message": "Consultation cancelled successfully",
        }
