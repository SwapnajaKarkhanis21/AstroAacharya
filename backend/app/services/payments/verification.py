from datetime import datetime
from typing import Dict, Any, Optional
from enum import Enum

from sqlalchemy.orm import Session

from backend.app.models import Payment, User, Report
from backend.app.config import settings


class PaymentStatus(Enum):
    """Payment status enumeration."""
    PENDING = "pending"
    UPLOADED = "uploaded"
    VERIFIED = "verified"
    REJECTED = "rejected"


class PaymentVerifier:
    """Verifies payment screenshots and manages payment status."""
    
    def __init__(self):
        self.payment_amounts = {
            "numerology": settings.payment_amount_numerology,
            "astrology": settings.payment_amount_astrology,
            "combined": settings.payment_amount_combined,
        }
    
    def create_payment_record(
        self,
        db: Session,
        user_id: int,
        report_type: str,
        amount: int,
        screenshot_path: Optional[str] = None
    ) -> Payment:
        """
        Create a payment record.
        
        Args:
            db: Database session
            user_id: User ID
            report_type: Type of report
            amount: Payment amount
            screenshot_path: Path to screenshot (optional)
        
        Returns:
            Created payment record
        """
        payment = Payment(
            user_id=user_id,
            report_type=report_type,
            amount=amount,
            screenshot_path=screenshot_path,
            status=PaymentStatus.UPLOADED.value if screenshot_path else PaymentStatus.PENDING.value,
            created_at=datetime.now(),
        )
        
        db.add(payment)
        db.commit()
        db.refresh(payment)
        
        return payment
    
    def verify_payment(
        self,
        db: Session,
        payment_id: int,
        verified: bool,
        admin_id: int,
        notes: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Verify or reject a payment.
        
        Args:
            db: Database session
            payment_id: Payment ID
            verified: Whether payment is verified
            admin_id: Admin ID
            notes: Verification notes
        
        Returns:
            Updated payment record
        """
        payment = db.query(Payment).filter(Payment.id == payment_id).first()
        
        if not payment:
            return {"error": "Payment not found"}
        
        # Update payment status
        if verified:
            payment.status = PaymentStatus.VERIFIED.value
            payment.verified_by = admin_id
            payment.verified_at = datetime.now()
            
            # Enable report generation
            self._enable_report_generation(db, payment.user_id, payment.report_type)
        else:
            payment.status = PaymentStatus.REJECTED.value
            payment.rejection_reason = notes
        
        payment.verification_notes = notes
        payment.updated_at = datetime.now()
        
        db.commit()
        db.refresh(payment)
        
        return {
            "payment_id": payment.id,
            "status": payment.status,
            "verified": verified,
            "notes": notes,
        }
    
    def _enable_report_generation(self, db: Session, user_id: int, report_type: str) -> None:
        """
        Enable report generation for user after payment verification.
        
        Args:
            db: Database session
            user_id: User ID
            report_type: Report type
        """
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            # Update user's payment status
            if report_type == "numerology":
                user.paid_numerology = True
            elif report_type == "astrology":
                user.paid_astrology = True
            elif report_type == "combined":
                user.paid_numerology = True
                user.paid_astrology = True
            
            db.commit()
    
    def get_payment_status(self, db: Session, payment_id: int) -> Dict[str, Any]:
        """
        Get payment status.
        
        Args:
            db: Database session
            payment_id: Payment ID
        
        Returns:
            Payment status information
        """
        payment = db.query(Payment).filter(Payment.id == payment_id).first()
        
        if not payment:
            return {"error": "Payment not found"}
        
        return {
            "payment_id": payment.id,
            "user_id": payment.user_id,
            "report_type": payment.report_type,
            "amount": payment.amount,
            "status": payment.status,
            "screenshot_path": payment.screenshot_path,
            "created_at": payment.created_at.isoformat() if payment.created_at else None,
            "verified_at": payment.verified_at.isoformat() if payment.verified_at else None,
            "verification_notes": payment.verification_notes,
            "rejection_reason": payment.rejection_reason,
        }
    
    def get_user_payments(
        self,
        db: Session,
        user_id: int,
        status: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get all payments for a user.
        
        Args:
            db: Database session
            user_id: User ID
            status: Filter by status (optional)
        
        Returns:
            List of payments
        """
        query = db.query(Payment).filter(Payment.user_id == user_id)
        
        if status:
            query = query.filter(Payment.status == status)
        
        payments = query.order_by(Payment.created_at.desc()).all()
        
        return {
            "payments": [
                {
                    "id": p.id,
                    "report_type": p.report_type,
                    "amount": p.amount,
                    "status": p.status,
                    "created_at": p.created_at.isoformat() if p.created_at else None,
                    "verified_at": p.verified_at.isoformat() if p.verified_at else None,
                }
                for p in payments
            ],
            "total": len(payments),
        }
    
    def get_pending_payments(self, db: Session, limit: int = 50) -> Dict[str, Any]:
        """
        Get all pending payments for admin verification.
        
        Args:
            db: Database session
            limit: Maximum number of records
        
        Returns:
            List of pending payments
        """
        payments = db.query(Payment).filter(
            Payment.status == PaymentStatus.UPLOADED.value
        ).order_by(Payment.created_at.desc()).limit(limit).all()
        
        return {
            "payments": [
                {
                    "id": p.id,
                    "user_id": p.user_id,
                    "report_type": p.report_type,
                    "amount": p.amount,
                    "screenshot_path": p.screenshot_path,
                    "created_at": p.created_at.isoformat() if p.created_at else None,
                }
                for p in payments
            ],
            "total": len(payments),
        }
    
    def get_payment_statistics(self, db: Session) -> Dict[str, Any]:
        """
        Get payment statistics.
        
        Args:
            db: Database session
        
        Returns:
            Payment statistics
        """
        total_payments = db.query(Payment).count()
        verified_payments = db.query(Payment).filter(Payment.status == PaymentStatus.VERIFIED.value).count()
        pending_payments = db.query(Payment).filter(Payment.status == PaymentStatus.UPLOADED.value).count()
        rejected_payments = db.query(Payment).filter(Payment.status == PaymentStatus.REJECTED.value).count()
        
        # Calculate total revenue
        total_revenue = db.query(Payment).filter(Payment.status == PaymentStatus.VERIFIED.value).all()
        revenue = sum(p.amount for p in total_revenue)
        
        return {
            "total_payments": total_payments,
            "verified_payments": verified_payments,
            "pending_payments": pending_payments,
            "rejected_payments": rejected_payments,
            "total_revenue": revenue,
            "verification_rate": (verified_payments / total_payments * 100) if total_payments > 0 else 0,
        }
