import json
from pathlib import Path
from typing import Dict, Any, List, Optional

from backend.app.config import settings


class KnowledgeEngine:
    """Retrieves knowledge from datasets and provides relevant information."""
    
    def __init__(self):
        self.data_root = settings.data_root
        self.cache = {}
    
    def get_knowledge(
        self,
        intent: str,
        entities: Dict[str, Any],
        language: str = "en"
    ) -> Dict[str, Any]:
        """
        Retrieve relevant knowledge based on intent and entities.
        
        Args:
            intent: User's intent
            entities: Extracted entities
            language: Response language
        
        Returns:
            Relevant knowledge data
        """
        # Check cache first
        cache_key = f"{intent}_{language}_{str(entities)}"
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        knowledge = {}
        
        # Route to appropriate knowledge source
        if intent.startswith("numerology"):
            knowledge = self._get_numerology_knowledge(intent, entities, language)
        elif intent.startswith("astrology"):
            knowledge = self._get_astrology_knowledge(intent, entities, language)
        elif intent == "remedy":
            knowledge = self._get_remedy_knowledge(entities, language)
        elif intent == "prediction":
            knowledge = self._get_prediction_knowledge(entities, language)
        elif intent == "gemstone":
            knowledge = self._get_gemstone_knowledge(entities, language)
        elif intent == "mantra":
            knowledge = self._get_mantra_knowledge(entities, language)
        elif intent == "consultation":
            knowledge = self._get_consultation_knowledge(language)
        elif intent == "payment":
            knowledge = self._get_payment_knowledge(language)
        elif intent == "report":
            knowledge = self._get_report_knowledge(language)
        elif intent == "account":
            knowledge = self._get_account_knowledge(language)
        elif intent == "greeting":
            knowledge = self._get_greeting_knowledge(language)
        elif intent == "help":
            knowledge = self._get_help_knowledge(language)
        else:
            knowledge = self._get_general_knowledge(entities, language)
        
        # Cache the result
        self.cache[cache_key] = knowledge
        
        return knowledge
    
    def _get_numerology_knowledge(
        self,
        intent: str,
        entities: Dict[str, Any],
        language: str
    ) -> Dict[str, Any]:
        """Get numerology-related knowledge."""
        knowledge = {
            "category": "numerology",
            "language": language,
        }
        
        # Load numerology dataset
        numerology_path = self.data_root / language / "numerology"
        
        if intent == "numerology_life_path":
            knowledge["topic"] = "Life Path Number"
            knowledge["description"] = "The Life Path number is the most important number in numerology. It reveals your life purpose, challenges, and opportunities."
            if "numbers" in entities:
                knowledge["specific_number"] = entities["numbers"][0]
                knowledge["interpretation"] = self._get_number_interpretation(
                    entities["numbers"][0], "life_path", language
                )
        
        elif intent == "numerology_destiny":
            knowledge["topic"] = "Destiny Number"
            knowledge["description"] = "The Destiny number reveals your life's purpose, goals, and the path you should follow."
            if "numbers" in entities:
                knowledge["specific_number"] = entities["numbers"][0]
                knowledge["interpretation"] = self._get_number_interpretation(
                    entities["numbers"][0], "destiny", language
                )
        
        elif intent == "numerology_soul":
            knowledge["topic"] = "Soul Number"
            knowledge["description"] = "The Soul number reveals your inner desires, emotional needs, and what truly motivates you."
            if "numbers" in entities:
                knowledge["specific_number"] = entities["numbers"][0]
                knowledge["interpretation"] = self._get_number_interpretation(
                    entities["numbers"][0], "soul", language
                )
        
        elif intent == "numerology_personality":
            knowledge["topic"] = "Personality Number"
            knowledge["description"] = "The Personality number reveals how others perceive you and the impression you make."
            if "numbers" in entities:
                knowledge["specific_number"] = entities["numbers"][0]
                knowledge["interpretation"] = self._get_number_interpretation(
                    entities["numbers"][0], "personality", language
                )
        
        else:
            knowledge["topic"] = "Numerology Overview"
            knowledge["description"] = "Numerology is the study of numbers and their influence on human life. Each number has unique vibrations and meanings."
        
        return knowledge
    
    def _get_astrology_knowledge(
        self,
        intent: str,
        entities: Dict[str, Any],
        language: str
    ) -> Dict[str, Any]:
        """Get astrology-related knowledge."""
        knowledge = {
            "category": "astrology",
            "language": language,
        }
        
        if intent == "astrology_zodiac":
            knowledge["topic"] = "Zodiac Sign"
            knowledge["description"] = "Your zodiac sign is determined by the position of the Sun at your birth. It reveals your core personality traits."
            if "zodiac_sign" in entities:
                knowledge["specific_sign"] = entities["zodiac_sign"]
                knowledge["interpretation"] = self._get_zodiac_interpretation(
                    entities["zodiac_sign"], language
                )
        
        elif intent == "astrology_ascendant":
            knowledge["topic"] = "Ascendant (Rising Sign)"
            knowledge["description"] = "The ascendant is the zodiac sign rising on the eastern horizon at your birth. It influences how others perceive you."
        
        elif intent == "astrology_moon":
            knowledge["topic"] = "Moon Sign"
            knowledge["description"] = "Your moon sign is determined by the position of the Moon at birth. It governs your emotional nature and inner self."
        
        elif intent == "astrology_planets":
            knowledge["topic"] = "Planetary Positions"
            knowledge["description"] = "Each planet in your birth chart influences different aspects of your life."
            if "planet" in entities:
                knowledge["specific_planet"] = entities["planet"]
                knowledge["interpretation"] = self._get_planet_interpretation(
                    entities["planet"], language
                )
        
        else:
            knowledge["topic"] = "Astrology Overview"
            knowledge["description"] = "Astrology is the study of celestial bodies and their influence on human affairs. Your birth chart is a map of the sky at your birth."
        
        return knowledge
    
    def _get_remedy_knowledge(self, entities: Dict[str, Any], language: str) -> Dict[str, Any]:
        """Get remedy-related knowledge."""
        return {
            "category": "remedies",
            "topic": "Astrological Remedies",
            "description": "Remedies help mitigate the negative effects of planetary positions and doshas.",
            "general_remedies": [
                "Regular meditation and yoga",
                "Mantra chanting",
                "Gemstone therapy",
                "Charity and donations",
                "Fasting on specific days",
            ],
            "language": language,
        }
    
    def _get_prediction_knowledge(self, entities: Dict[str, Any], language: str) -> Dict[str, Any]:
        """Get prediction-related knowledge."""
        return {
            "category": "predictions",
            "topic": "Astrological Predictions",
            "description": "Predictions are based on current planetary transits and their influence on your birth chart.",
            "note": "For detailed personalized predictions, please generate a complete report.",
            "language": language,
        }
    
    def _get_gemstone_knowledge(self, entities: Dict[str, Any], language: str) -> Dict[str, Any]:
        """Get gemstone-related knowledge."""
        return {
            "category": "gemstones",
            "topic": "Gemstone Recommendations",
            "description": "Gemstones can amplify positive planetary influences and mitigate negative effects.",
            "note": "Gemstone recommendations are provided in your complete report based on your birth details.",
            "language": language,
        }
    
    def _get_mantra_knowledge(self, entities: Dict[str, Any], language: str) -> Dict[str, Any]:
        """Get mantra-related knowledge."""
        return {
            "category": "mantras",
            "topic": "Mantra Recommendations",
            "description": "Mantras are sacred sounds that help connect with divine energies and bring positive changes.",
            "note": "Personalized mantra recommendations are provided in your complete report.",
            "language": language,
        }
    
    def _get_consultation_knowledge(self, language: str) -> Dict[str, Any]:
        """Get consultation-related knowledge."""
        return {
            "category": "consultation",
            "topic": "Expert Consultation",
            "description": "You can book a consultation with our expert astrologers for personalized guidance.",
            "action": "Please visit the consultation section to book an appointment with an expert.",
            "language": language,
        }
    
    def _get_payment_knowledge(self, language: str) -> Dict[str, Any]:
        """Get payment-related knowledge."""
        return {
            "category": "payment",
            "topic": "Payment Information",
            "description": f"Report prices: Numerology - ${settings.payment_amount_numerology}, Astrology - ${settings.payment_amount_astrology}, Combined - ${settings.payment_amount_combined}",
            "action": "You can pay via UPI QR code. Upload the payment screenshot for verification.",
            "language": language,
        }
    
    def _get_report_knowledge(self, language: str) -> Dict[str, Any]:
        """Get report-related knowledge."""
        return {
            "category": "report",
            "topic": "Report Generation",
            "description": "You can generate comprehensive numerology and astrology reports based on your birth details.",
            "action": "Please provide your birth details (date, time, place) to generate a report.",
            "language": language,
        }
    
    def _get_account_knowledge(self, language: str) -> Dict[str, Any]:
        """Get account-related knowledge."""
        return {
            "category": "account",
            "topic": "Account Management",
            "description": "You can manage your profile, view your reports, and track your consultations from your account dashboard.",
            "action": "Please log in to access your account features.",
            "language": language,
        }
    
    def _get_greeting_knowledge(self, language: str) -> Dict[str, Any]:
        """Get greeting response."""
        greetings = {
            "en": "Hello! I'm your Astro Aacharya assistant. How can I help you today?",
            "mr": "नमस्कार! मी तुमचा अस्ट्रो आचार्य सहाय्यक आहे. मी तुम्हाला कशी मदत करू शकतो?",
            "hi": "नमस्ते! मैं आपका अस्ट्रो आचार्य सहायक हूं। मैं आपकी कैसे मदत कर सकता हूं?",
            "gu": "નમસ્તે! હું તમારા એસ્ટ્રો આચાર્ય સહાયક છું. હું તમને કેવી રીતે મદદ કરી શકું?",
            "ta": "வணக்கம்! நான் உங்கள் ஆஸ்ட்ரோ ஆசார்ய உதவியாளர். நான் உங்களுக்கு எப்படி உதவ முடியும்?",
            "te": "హలో! నేను మీ ఆస్ట్రో ఆచార్య అసిస్టెంట్. నేను మీకు ఎలా సహాయం చేయగలను?",
            "kn": "ನಮಸ್ಕಾರ! ನಾನು ನಿಮ್ಮ ಆಸ್ಟ್ರೋ ಆಚಾರ್ಯ ಸಹಾಯಕ. ನಾನು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಬಹುದು?",
            "bn": "নমস্কার! আমি আপনার অ্যাস্ট্রো আচার্য সহকারী। আমি কীভাবে আপনাকে সাহায্য করতে পারি?",
        }
        
        return {
            "category": "greeting",
            "topic": "Greeting",
            "response": greetings.get(language, greetings["en"]),
            "language": language,
        }
    
    def _get_help_knowledge(self, language: str) -> Dict[str, Any]:
        """Get help information."""
        return {
            "category": "help",
            "topic": "Help",
            "description": "I can help you with:",
            "capabilities": [
                "Numerology questions (life path, destiny, soul, personality numbers)",
                "Astrology questions (zodiac signs, planets, houses, yogas)",
                "Remedies and solutions",
                "Predictions and forecasts",
                "Gemstone and mantra recommendations",
                "Report generation",
                "Consultation booking",
                "Payment information",
                "Account management",
            ],
            "language": language,
        }
    
    def _get_general_knowledge(self, entities: Dict[str, Any], language: str) -> Dict[str, Any]:
        """Get general knowledge response."""
        return {
            "category": "general",
            "topic": "General Information",
            "description": "I'm here to help with numerology, astrology, remedies, and spiritual guidance.",
            "suggestion": "Please ask a specific question about numerology, astrology, remedies, or report generation.",
            "language": language,
        }
    
    def _get_number_interpretation(self, number: int, number_type: str, language: str) -> str:
        """Get interpretation for a specific number."""
        # This would load from datasets in production
        interpretations = {
            1: "Leadership, independence, new beginnings",
            2: "Partnership, diplomacy, sensitivity",
            3: "Creativity, communication, expression",
            4: "Stability, hard work, foundation",
            5: "Freedom, change, adventure",
            6: "Responsibility, love, family",
            7: "Spirituality, analysis, wisdom",
            8: "Success, power, material abundance",
            9: "Humanitarianism, completion, wisdom",
            11: "Intuition, spiritual insight, illumination",
            22: "Master builder, practical vision, large-scale achievement",
            33: "Master teacher, healing, service to humanity",
        }
        return interpretations.get(number, f"Number {number} has unique vibrations")
    
    def _get_zodiac_interpretation(self, sign: str, language: str) -> str:
        """Get interpretation for a zodiac sign."""
        # This would load from datasets in production
        return f"{sign} is a powerful zodiac sign with unique characteristics and strengths."
    
    def _get_planet_interpretation(self, planet: str, language: str) -> str:
        """Get interpretation for a planet."""
        # This would load from datasets in production
        return f"{planet} plays a significant role in your birth chart and influences various aspects of your life."
