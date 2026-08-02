import re
from typing import Dict, Any, Optional, List


class IntentDetector:
    """Detects user intent from queries using pattern matching and keyword analysis."""
    
    def __init__(self):
        self.intent_patterns = {
            "numerology_life_path": [
                r"life path",
                r"life path number",
                r"what is my life path",
                r"calculate life path",
            ],
            "numerology_destiny": [
                r"destiny number",
                r"expression number",
                r"what is my destiny",
                r"calculate destiny",
            ],
            "numerology_soul": [
                r"soul number",
                r"soul urge",
                r"heart's desire",
                r"what is my soul",
            ],
            "numerology_personality": [
                r"personality number",
                r"what is my personality",
                r"calculate personality",
            ],
            "numerology_general": [
                r"numerology",
                r"number meaning",
                r"what does.*number mean",
            ],
            "astrology_zodiac": [
                r"zodiac sign",
                r"sun sign",
                r"what is my zodiac",
                r"my sign",
            ],
            "astrology_ascendant": [
                r"ascendant",
                r"rising sign",
                r"what is my ascendant",
            ],
            "astrology_moon": [
                r"moon sign",
                r"what is my moon",
                r"moon in",
            ],
            "astrology_planets": [
                r"planet",
                r"planetary position",
                r"where is.*planet",
            ],
            "astrology_general": [
                r"astrology",
                r"horoscope",
                r"birth chart",
            ],
            "remedy": [
                r"remedy",
                r"remedies",
                r"how to fix",
                r"solution for",
            ],
            "prediction": [
                r"prediction",
                r"forecast",
                r"what will happen",
                r"future",
            ],
            "gemstone": [
                r"gemstone",
                r"gem",
                r"stone",
                r"which stone",
            ],
            "mantra": [
                r"mantra",
                r"chant",
                r"prayer",
            ],
            "consultation": [
                r"consultation",
                r"talk to expert",
                r"book.*expert",
                r"expert advice",
            ],
            "payment": [
                r"payment",
                r"price",
                r"cost",
                r"how much",
                r"fee",
            ],
            "report": [
                r"report",
                r"generate report",
                r"my report",
                r"download report",
            ],
            "account": [
                r"account",
                r"profile",
                r"login",
                r"register",
                r"signup",
            ],
            "greeting": [
                r"hello",
                r"hi",
                r"hey",
                r"good morning",
                r"good evening",
            ],
            "help": [
                r"help",
                r"what can you do",
                r"assist",
                r"support",
            ],
            "general": [
                r"what is",
                r"how does",
                r"explain",
                r"tell me about",
            ],
        }
    
    def detect_intent(self, query: str, language: str = "en") -> Dict[str, Any]:
        """
        Detect the intent of a user query.
        
        Args:
            query: User's query text
            language: Query language
        
        Returns:
            Intent detection result with intent type and confidence
        """
        query_lower = query.lower()
        
        # Check each intent pattern
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query_lower):
                    return {
                        "intent": intent,
                        "confidence": 0.9,
                        "matched_pattern": pattern,
                        "language": language,
                    }
        
        # If no specific intent detected, return general
        return {
            "intent": "general",
            "confidence": 0.5,
            "matched_pattern": None,
            "language": language,
        }
    
    def extract_entities(self, query: str, intent: str) -> Dict[str, Any]:
        """
        Extract entities from the query based on intent.
        
        Args:
            query: User's query text
            intent: Detected intent
        
        Returns:
            Extracted entities
        """
        entities = {}
        query_lower = query.lower()
        
        # Extract numbers
        numbers = re.findall(r'\b\d+\b', query)
        if numbers:
            entities["numbers"] = [int(n) for n in numbers]
        
        # Extract dates
        dates = re.findall(r'\b\d{4}-\d{2}-\d{2}\b|\b\d{2}/\d{2}/\d{4}\b', query)
        if dates:
            entities["dates"] = dates
        
        # Extract zodiac signs
        zodiac_signs = [
            "aries", "taurus", "gemini", "cancer", "leo", "virgo",
            "libra", "scorpio", "sagittarius", "capricorn", "aquarius", "pisces"
        ]
        for sign in zodiac_signs:
            if sign in query_lower:
                entities["zodiac_sign"] = sign.capitalize()
                break
        
        # Extract planets
        planets = ["sun", "moon", "mars", "mercury", "jupiter", "venus", "saturn", "rahu", "ketu"]
        for planet in planets:
            if planet in query_lower:
                entities["planet"] = planet.capitalize()
                break
        
        return entities
    
    def get_intent_description(self, intent: str) -> str:
        """Get a description of what an intent represents."""
        descriptions = {
            "numerology_life_path": "User wants to know about their life path number",
            "numerology_destiny": "User wants to know about their destiny number",
            "numerology_soul": "User wants to know about their soul number",
            "numerology_personality": "User wants to know about their personality number",
            "numerology_general": "User has a general numerology question",
            "astrology_zodiac": "User wants to know about their zodiac sign",
            "astrology_ascendant": "User wants to know about their ascendant",
            "astrology_moon": "User wants to know about their moon sign",
            "astrology_planets": "User wants to know about planetary positions",
            "astrology_general": "User has a general astrology question",
            "remedy": "User is asking for remedies",
            "prediction": "User wants predictions or forecasts",
            "gemstone": "User wants to know about gemstones",
            "mantra": "User wants to know about mantras",
            "consultation": "User wants to book a consultation",
            "payment": "User is asking about payment",
            "report": "User wants to generate or access a report",
            "account": "User has account-related questions",
            "greeting": "User is greeting the assistant",
            "help": "User is asking for help",
            "general": "User has a general question",
        }
        return descriptions.get(intent, "Unknown intent")
