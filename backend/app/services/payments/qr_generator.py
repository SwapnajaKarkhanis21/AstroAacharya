import qrcode
from io import BytesIO
from pathlib import Path
from typing import Optional

from backend.app.config import settings


class QRGenerator:
    """Generates UPI QR codes for payments."""
    
    def __init__(self):
        self.upi_id = settings.upi_id
        self.payment_amount = settings.payment_amount
    
    def generate_qr_code(
        self,
        amount: Optional[int] = None,
        name: Optional[str] = None,
        note: Optional[str] = None
    ) -> bytes:
        """
        Generate a UPI QR code for payment.
        
        Args:
            amount: Payment amount (default from settings)
            name: Payee name
            note: Payment note
        
        Returns:
            QR code image bytes
        """
        amount = amount or self.payment_amount
        name = name or "Astro Aacharya"
        note = note or "Report Payment"
        
        # Construct UPI URL
        upi_url = f"upi://pay?pa={self.upi_id}&pn={name}&am={amount}&tn={note}&cu=INR"
        
        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(upi_url)
        qr.make(fit=True)
        
        # Create image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Convert to bytes
        img_buffer = BytesIO()
        img.save(img_buffer, format='PNG')
        img_bytes = img_buffer.getvalue()
        
        return img_bytes
    
    def generate_qr_code_file(
        self,
        output_path: Path,
        amount: Optional[int] = None,
        name: Optional[str] = None,
        note: Optional[str] = None
    ) -> str:
        """
        Generate and save QR code to file.
        
        Args:
            output_path: Path to save QR code
            amount: Payment amount
            name: Payee name
            note: Payment note
        
        Returns:
            Path to saved QR code file
        """
        qr_bytes = self.generate_qr_code(amount, name, note)
        
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'wb') as f:
            f.write(qr_bytes)
        
        return str(output_path)
    
    def get_payment_info(self, report_type: str = "numerology") -> dict:
        """
        Get payment information for a report type.
        
        Args:
            report_type: Type of report (numerology, astrology, combined)
        
        Returns:
            Payment information dictionary
        """
        amounts = {
            "numerology": settings.payment_amount_numerology,
            "astrology": settings.payment_amount_astrology,
            "combined": settings.payment_amount_combined,
        }
        
        amount = amounts.get(report_type, settings.payment_amount)
        
        return {
            "upi_id": self.upi_id,
            "amount": amount,
            "currency": "INR",
            "payee_name": "Astro Aacharya",
            "note": f"{report_type.capitalize()} Report Payment",
        }
