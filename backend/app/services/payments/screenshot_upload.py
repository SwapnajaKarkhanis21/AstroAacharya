import os
import uuid
from pathlib import Path
from typing import Optional, Tuple
from datetime import datetime

from fastapi import UploadFile, HTTPException

from backend.app.config import settings


class ScreenshotUploadHandler:
    """Handles payment screenshot uploads."""
    
    def __init__(self):
        self.upload_root = settings.upload_root
        self.screenshots_dir = self.upload_root / "screenshots"
        self.screenshots_dir.mkdir(parents=True, exist_ok=True)
        
        # Allowed file types
        self.allowed_extensions = {".jpg", ".jpeg", ".png", ".webp"}
        self.max_file_size = 5 * 1024 * 1024  # 5MB
    
    def validate_file(self, file: UploadFile) -> Tuple[bool, Optional[str]]:
        """
        Validate uploaded file.
        
        Args:
            file: Uploaded file
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Check file extension
        file_ext = Path(file.filename).suffix.lower()
        if file_ext not in self.allowed_extensions:
            return False, f"File type {file_ext} not allowed. Allowed types: {', '.join(self.allowed_extensions)}"
        
        # Check file size
        file.file.seek(0, 2)  # Seek to end
        file_size = file.file.tell()
        file.file.seek(0)  # Seek back to beginning
        
        if file_size > self.max_file_size:
            return False, f"File size exceeds maximum limit of {self.max_file_size / (1024*1024)}MB"
        
        return True, None
    
    async def save_screenshot(
        self,
        file: UploadFile,
        user_id: int,
        report_id: Optional[int] = None
    ) -> dict:
        """
        Save uploaded payment screenshot.
        
        Args:
            file: Uploaded file
            user_id: User ID
            report_id: Associated report ID (optional)
        
        Returns:
            Dictionary with file information
        """
        # Validate file
        is_valid, error_message = self.validate_file(file)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_message)
        
        # Generate unique filename
        file_ext = Path(file.filename).suffix.lower()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        unique_id = str(uuid.uuid4())[:8]
        filename = f"payment_{user_id}_{timestamp}_{unique_id}{file_ext}"
        
        # Save file
        file_path = self.screenshots_dir / filename
        
        try:
            with open(file_path, "wb") as buffer:
                content = await file.read()
                buffer.write(content)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")
        
        return {
            "filename": filename,
            "filepath": str(file_path),
            "original_filename": file.filename,
            "file_size": file_path.stat().st_size,
            "uploaded_at": datetime.now().isoformat(),
            "user_id": user_id,
            "report_id": report_id,
        }
    
    def delete_screenshot(self, filepath: str) -> bool:
        """
        Delete a screenshot file.
        
        Args:
            filepath: Path to the file
        
        Returns:
            True if deleted successfully
        """
        try:
            file_path = Path(filepath)
            if file_path.exists():
                file_path.unlink()
                return True
            return False
        except Exception as e:
            print(f"Error deleting file: {e}")
            return False
    
    def get_screenshot_url(self, filename: str) -> str:
        """
        Get the URL for a screenshot.
        
        Args:
            filename: Filename
        
        Returns:
            URL path
        """
        return f"/uploads/screenshots/{filename}"
    
    def cleanup_old_screenshots(self, days: int = 7) -> int:
        """
        Clean up screenshots older than specified days.
        
        Args:
            days: Number of days to keep
        
        Returns:
            Number of files deleted
        """
        cutoff_time = datetime.now().timestamp() - (days * 24 * 60 * 60)
        deleted_count = 0
        
        try:
            for file_path in self.screenshots_dir.iterdir():
                if file_path.is_file() and file_path.stat().st_mtime < cutoff_time:
                    file_path.unlink()
                    deleted_count += 1
        except Exception as e:
            print(f"Error during cleanup: {e}")
        
        return deleted_count
