from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional

from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import (
    NumerologyReport,
    AstrologyReport,
    Report,
    User,
)
from backend.app.services.reports.astrology_report_builder import build_astrology_report
from backend.app.services.reports.numerology_report_builder import build_numerology_report
from backend.app.services.pdf.generator import generate_pdf_report
from backend.app.config import settings


class ReportManager:
    """Manages report generation, storage, and retrieval."""
    
    def __init__(self):
        self.report_storage_root = settings.report_storage_root
    
    def generate_numerology_report(
        self,
        db: Session,
        user_id: int,
        name: str,
        birth_date: str,
        language: str = "en",
    ) -> Dict[str, Any]:
        """
        Generate a complete numerology report.
        
        Args:
            db: Database session
            user_id: User ID
            name: User's name
            birth_date: Birth date in YYYY-MM-DD format
            language: Report language
        
        Returns:
            Report data with metadata
        """
        try:
            # Build numerology report data
            report_data = build_numerology_report(name, birth_date, language)
            
            if "error" in report_data:
                return {"error": report_data["error"]}
            
            # Create report record in database
            report = Report(
                user_id=user_id,
                report_type="numerology",
                language=language,
                status="completed",
                generated_at=datetime.now(),
            )
            db.add(report)
            db.flush()
            
            # Create numerology report record
            numerology_report = NumerologyReport(
                report_id=report.id,
                name=name,
                birth_date=birth_date,
                life_path_number=report_data["life_path_analysis"]["life_path_number"],
                destiny_number=report_data["destiny_analysis"]["destiny_number"],
                soul_number=report_data["soul_analysis"]["soul_number"],
                personality_number=report_data["personality_analysis"]["personality_number"],
                report_data=report_data,
            )
            db.add(numerology_report)
            db.commit()
            db.refresh(report)
            
            # Generate PDF
            pdf_path = self._generate_pdf(report.id, "numerology", report_data, language)
            
            return {
                "report_id": report.id,
                "status": "completed",
                "pdf_path": pdf_path,
                "report_data": report_data,
            }
        except Exception as e:
            db.rollback()
            return {"error": str(e)}
    
    def generate_astrology_report(
        self,
        db: Session,
        user_id: int,
        name: str,
        birth_date: str,
        birth_time: str,
        birth_place: str,
        latitude: float,
        longitude: float,
        language: str = "en",
    ) -> Dict[str, Any]:
        """
        Generate a complete astrology report.
        
        Args:
            db: Database session
            user_id: User ID
            name: User's name
            birth_date: Birth date in YYYY-MM-DD format
            birth_time: Birth time in HH:MM format
            birth_place: Birth place name
            latitude: Birth place latitude
            longitude: Birth place longitude
            language: Report language
        
        Returns:
            Report data with metadata
        """
        try:
            # Build astrology report data
            report_data = build_astrology_report(
                name, birth_date, birth_time, birth_place, latitude, longitude, language
            )
            
            if "error" in report_data:
                return {"error": report_data["error"]}
            
            # Create report record in database
            report = Report(
                user_id=user_id,
                report_type="astrology",
                language=language,
                status="completed",
                generated_at=datetime.now(),
            )
            db.add(report)
            db.flush()
            
            # Create astrology report record
            astrology_report = AstrologyReport(
                report_id=report.id,
                name=name,
                birth_date=birth_date,
                birth_time=birth_time,
                birth_place=birth_place,
                latitude=latitude,
                longitude=longitude,
                zodiac_sign=report_data["zodiac_analysis"]["zodiac_sign"],
                ascendant=report_data["ascendant_analysis"]["ascendant"],
                moon_sign=report_data["moon_sign_analysis"]["moon_sign"],
                report_data=report_data,
            )
            db.add(astrology_report)
            db.commit()
            db.refresh(report)
            
            # Generate PDF
            pdf_path = self._generate_pdf(report.id, "astrology", report_data, language)
            
            return {
                "report_id": report.id,
                "status": "completed",
                "pdf_path": pdf_path,
                "report_data": report_data,
            }
        except Exception as e:
            db.rollback()
            return {"error": str(e)}
    
    def regenerate_report(
        self,
        db: Session,
        report_id: int,
        new_language: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Regenerate an existing report in a different language.
        
        Args:
            db: Database session
            report_id: Report ID
            new_language: New language for regeneration
        
        Returns:
            Updated report data
        """
        try:
            # Get existing report
            report = db.query(Report).filter(Report.id == report_id).first()
            if not report:
                return {"error": "Report not found"}
            
            language = new_language or report.language
            
            if report.report_type == "numerology":
                numerology_report = db.query(NumerologyReport).filter(
                    NumerologyReport.report_id == report_id
                ).first()
                if not numerology_report:
                    return {"error": "Numerology report not found"}
                
                # Regenerate with new language
                report_data = build_numerology_report(
                    numerology_report.name,
                    numerology_report.birth_date,
                    language,
                )
                
                # Update numerology report
                numerology_report.report_data = report_data
                report.language = language
                report.generated_at = datetime.now()
                
            elif report.report_type == "astrology":
                astrology_report = db.query(AstrologyReport).filter(
                    AstrologyReport.report_id == report_id
                ).first()
                if not astrology_report:
                    return {"error": "Astrology report not found"}
                
                # Regenerate with new language
                report_data = build_astrology_report(
                    astrology_report.name,
                    astrology_report.birth_date,
                    astrology_report.birth_time,
                    astrology_report.birth_place,
                    astrology_report.latitude,
                    astrology_report.longitude,
                    language,
                )
                
                # Update astrology report
                astrology_report.report_data = report_data
                report.language = language
                report.generated_at = datetime.now()
            
            else:
                return {"error": "Unknown report type"}
            
            db.commit()
            db.refresh(report)
            
            # Regenerate PDF
            pdf_path = self._generate_pdf(report.id, report.report_type, report_data, language)
            
            return {
                "report_id": report.id,
                "status": "completed",
                "pdf_path": pdf_path,
                "report_data": report_data,
            }
        except Exception as e:
            db.rollback()
            return {"error": str(e)}
    
    def get_report(self, db: Session, report_id: int) -> Dict[str, Any]:
        """
        Get report data by ID.
        
        Args:
            db: Database session
            report_id: Report ID
        
        Returns:
            Report data
        """
        try:
            report = db.query(Report).filter(Report.id == report_id).first()
            if not report:
                return {"error": "Report not found"}
            
            if report.report_type == "numerology":
                numerology_report = db.query(NumerologyReport).filter(
                    NumerologyReport.report_id == report_id
                ).first()
                return {
                    "report": report,
                    "data": numerology_report.report_data if numerology_report else None,
                }
            
            elif report.report_type == "astrology":
                astrology_report = db.query(AstrologyReport).filter(
                    AstrologyReport.report_id == report_id
                ).first()
                return {
                    "report": report,
                    "data": astrology_report.report_data if astrology_report else None,
                }
            
            else:
                return {"error": "Unknown report type"}
        except Exception as e:
            return {"error": str(e)}
    
    def get_user_reports(self, db: Session, user_id: int, report_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Get all reports for a user.
        
        Args:
            db: Database session
            user_id: User ID
            report_type: Filter by report type (optional)
        
        Returns:
            List of reports
        """
        try:
            query = db.query(Report).filter(Report.user_id == user_id)
            
            if report_type:
                query = query.filter(Report.report_type == report_type)
            
            reports = query.order_by(Report.generated_at.desc()).all()
            
            return {
                "reports": [
                    {
                        "id": r.id,
                        "report_type": r.report_type,
                        "language": r.language,
                        "status": r.status,
                        "generated_at": r.generated_at.isoformat() if r.generated_at else None,
                    }
                    for r in reports
                ],
                "total": len(reports),
            }
        except Exception as e:
            return {"error": str(e)}
    
    def _generate_pdf(
        self,
        report_id: int,
        report_type: str,
        report_data: Dict[str, Any],
        language: str,
    ) -> str:
        """
        Generate PDF for a report.
        
        Args:
            report_id: Report ID
            report_type: Report type (numerology/astrology)
            report_data: Report data
            language: Report language
        
        Returns:
            PDF file path
        """
        try:
            # Determine storage directory
            storage_dir = self.report_storage_root / report_type
            storage_dir.mkdir(parents=True, exist_ok=True)
            
            # Generate PDF filename
            pdf_filename = f"report_{report_id}_{language}.pdf"
            pdf_path = storage_dir / pdf_filename
            
            # Generate PDF using PDF generator
            generate_pdf_report(report_data, pdf_path, report_type, language)
            
            return str(pdf_path)
        except Exception as e:
            raise Exception(f"PDF generation failed: {str(e)}")
    
    def delete_report(self, db: Session, report_id: int) -> Dict[str, Any]:
        """
        Delete a report.
        
        Args:
            db: Database session
            report_id: Report ID
        
        Returns:
            Success/error message
        """
        try:
            report = db.query(Report).filter(Report.id == report_id).first()
            if not report:
                return {"error": "Report not found"}
            
            # Delete associated report data
            if report.report_type == "numerology":
                db.query(NumerologyReport).filter(
                    NumerologyReport.report_id == report_id
                ).delete()
            elif report.report_type == "astrology":
                db.query(AstrologyReport).filter(
                    AstrologyReport.report_id == report_id
                ).delete()
            
            # Delete PDF file
            storage_dir = self.report_storage_root / report.report_type
            pdf_path = storage_dir / f"report_{report_id}_{report.language}.pdf"
            if pdf_path.exists():
                pdf_path.unlink()
            
            # Delete report record
            db.delete(report)
            db.commit()
            
            return {"success": True, "message": "Report deleted successfully"}
        except Exception as e:
            db.rollback()
            return {"error": str(e)}


# Global report manager instance
report_manager = ReportManager()
