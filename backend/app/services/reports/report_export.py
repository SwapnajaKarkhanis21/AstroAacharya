from pathlib import Path
from typing import Dict, Any

from backend.app.services.pdf.generator import generate_pdf_report


def export_report_to_pdf(
    report_data: Dict[str, Any],
    output_path: Path,
    report_type: str,
    language: str = "en",
) -> str:
    """
    Export report data to PDF format.
    
    Args:
        report_data: Complete report data
        output_path: Output PDF file path
        report_type: Report type (numerology/astrology)
        language: Report language
    
    Returns:
        Path to generated PDF file
    """
    try:
        # Generate PDF using the PDF generator
        generate_pdf_report(report_data, output_path, report_type, language)
        
        return str(output_path)
    except Exception as e:
        raise Exception(f"PDF export failed: {str(e)}")


def export_report_to_json(report_data: Dict[str, Any], output_path: Path) -> str:
    """
    Export report data to JSON format.
    
    Args:
        report_data: Complete report data
        output_path: Output JSON file path
    
    Returns:
        Path to generated JSON file
    """
    import json
    
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, ensure_ascii=False, indent=2)
        
        return str(output_path)
    except Exception as e:
        raise Exception(f"JSON export failed: {str(e)}")
