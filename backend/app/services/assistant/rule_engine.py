from typing import Dict, Any, List, Optional


class RuleEngine:
    """Applies rules to determine appropriate responses based on context."""
    
    def __init__(self):
        self.rules = {
            "require_birth_details": [
                "numerology_life_path",
                "numerology_destiny",
                "numerology_soul",
                "numerology_personality",
                "astrology_zodiac",
                "astrology_ascendant",
                "astrology_moon",
                "astrology_planets",
            ],
            "require_login": [
                "report",
                "consultation",
                "account",
            ],
            "require_payment": [
                "report",
                "consultation",
            ],
            "escalate_to_expert": [
                "complex_prediction",
                "specific_remedy",
                "detailed_analysis",
            ],
        }
    
    def apply_rules(
        self,
        intent: str,
        entities: Dict[str, Any],
        user_context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Apply rules to determine response strategy.
        
        Args:
            intent: Detected intent
            entities: Extracted entities
            user_context: User context (logged in, has reports, etc.)
        
        Returns:
            Rule application result with required actions
        """
        result = {
            "intent": intent,
            "actions": [],
            "requirements": [],
            "escalation": None,
        }
        
        # Check if birth details are required
        if intent in self.rules["require_birth_details"]:
            if not self._has_birth_details(entities):
                result["requirements"].append("birth_details")
                result["actions"].append("request_birth_details")
        
        # Check if login is required
        if intent in self.rules["require_login"]:
            if user_context and not user_context.get("logged_in", False):
                result["requirements"].append("login")
                result["actions"].append("request_login")
        
        # Check if payment is required
        if intent in self.rules["require_payment"]:
            if user_context and not user_context.get("has_paid", False):
                result["requirements"].append("payment")
                result["actions"].append("request_payment")
        
        # Check if escalation to expert is needed
        if intent in self.rules["escalate_to_expert"]:
            result["escalation"] = "expert_consultation"
            result["actions"].append("suggest_consultation")
        
        # Add default action if no specific actions
        if not result["actions"]:
            result["actions"].append("provide_information")
        
        return result
    
    def _has_birth_details(self, entities: Dict[str, Any]) -> bool:
        """Check if birth details are available in entities."""
        return "dates" in entities or "numbers" in entities
    
    def get_response_strategy(self, rule_result: Dict[str, Any]) -> str:
        """
        Determine the response strategy based on rule application.
        
        Args:
            rule_result: Result from apply_rules
        
        Returns:
            Response strategy
        """
        if "login" in rule_result["requirements"]:
            return "request_login"
        elif "birth_details" in rule_result["requirements"]:
            return "request_birth_details"
        elif "payment" in rule_result["requirements"]:
            return "request_payment"
        elif rule_result["escalation"] == "expert_consultation":
            return "suggest_expert"
        else:
            return "provide_answer"
    
    def get_required_fields(self, intent: str) -> List[str]:
        """
        Get required fields for a specific intent.
        
        Args:
            intent: Intent to check
        
        Returns:
            List of required fields
        """
        required_fields = {
            "numerology_life_path": ["birth_date"],
            "numerology_destiny": ["name"],
            "numerology_soul": ["name"],
            "numerology_personality": ["name"],
            "astrology_zodiac": ["birth_date"],
            "astrology_ascendant": ["birth_date", "birth_time", "latitude", "longitude"],
            "astrology_moon": ["birth_date", "birth_time"],
            "astrology_planets": ["birth_date", "birth_time", "latitude", "longitude"],
            "report": ["birth_date", "birth_time", "birth_place"],
            "consultation": [],
        }
        
        return required_fields.get(intent, [])
