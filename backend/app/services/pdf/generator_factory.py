"""
PDF generator factory - selects appropriate generator based on language.
"""
import logging

log = logging.getLogger(__name__)


def get_generator_module(lang: str = "en"):
    """Dynamically import and return the appropriate generator module."""
    lang = (lang or "en").lower()
    
    if lang == "mr":
        from backend.app.services.pdf import generator_marathi
        return generator_marathi
    elif lang == "hi":
        from backend.app.services.pdf import generator_hindi
        return generator_hindi
    else:
        # Default to English for any unrecognized language
        from backend.app.services.pdf import generator
        return generator


def generate_premium_pdf(filepath: str, payload: dict, report_type: str = "combined", lang: str = "en"):
    """
    Route to the appropriate language-specific PDF generator.
    
    This factory function ensures that:
    - English reports use generator.py (Helvetica font)
    - Marathi reports use generator_marathi.py (NotoSansDevanagari font, Marathi text)
    - Hindi reports use generator_hindi.py (NotoSansDevanagari font, Hindi text)
    """
    module = get_generator_module(lang)
    return module.generate_premium_pdf(filepath, payload, report_type, lang)
