from typing import Dict, Any, Optional


class ResponseBuilder:
    """Builds appropriate responses based on intent, knowledge, and rules."""
    
    def __init__(self):
        self.response_templates = {
            "request_login": {
                "en": "Please log in to access this feature. You can log in from the login page.",
                "mr": "कृपया या वैशिष्ट्यात प्रवेश करण्यासाठी लॉग इन करा. तुम्ही लॉगिन पृष्ठावरून लॉग इन करू शकता.",
                "hi": "कृपया इस सुविधा तक पहुंचने के लिए लॉग इन करें। आप लॉगिन पेज से लॉग इन कर सकते हैं।",
                "gu": "કૃપા કરીને આ સુવિધામાં પ્રવેશ કરવા માટે લોગ ઇન કરો. તમે લોગિન પેજમાંથી લોગ ઇન કરી શકો છો.",
                "ta": "இந்த அம்சத்தை அணுக உள்நுழையவும். நீங்கள் உள்நுழைப்பு பக்கத்தில் இருந்து உள்நுழையலாம்.",
                "te": "ఈ ఫీచర్‌కి యాక్సెస్ చేయడానికి దయచేసి లాగిన్ చేయండి. మీరు లాగిన్ పేజీ నుండి లాగిన్ చేయవచ్చు.",
                "kn": "ಈ ವೈಶಿಷ್ಟ್ಯವನ್ನು ಪ್ರವೇಶಿಸಲು ದಯವಿಟ್ಟು ಲಾಗಿನ್ ಮಾಡಿ. ನೀವು ಲಾಗಿನ್ ಪುಟದಿಂದ ಲಾಗಿನ್ ಮಾಡಬಹುದು.",
                "bn": "এই ফিচারটিতে অ্যাক্সেস করতে দয়া করে লগ ইন করুন। আপনি লগইন পেজ থেকে লগ ইন করতে পারেন।",
            },
            "request_birth_details": {
                "en": "To provide accurate information, I need your birth details. Please provide your birth date (YYYY-MM-DD).",
                "mr": "अचूक माहिती प्रदान करण्यासाठी, मला तुमच्या जन्म तपशीलांची आवश्यकता आहे. कृपया तुमचा जन्म तारीख (YYYY-MM-DD) प्रदान करा.",
                "hi": "सटीक जानकारी प्रदान करने के लिए, मुझे आपकी जन्म तिथि की आवश्यकता है। कृपया अपनी जन्म तिथि (YYYY-MM-DD) प्रदान करें।",
                "gu": "ચોક્કસ માહિતી પ્રદાન કરવા માટે, મને તમારી જન્મ તારીખની જરૂર છે. કૃપા કરીને તમારી જન્મ તારીખ (YYYY-MM-DD) પ્રદાન કરો.",
                "ta": "துல்லியமான தகவலை வழங்க, உங்கள் பிறந்த தேதி தேவை. தயவு செய்து உங்கள் பிறந்த தேதி (YYYY-MM-DD) வழங்கவும்.",
                "te": "ఖచ్చైన సమాచారాన్ని అందించడానికి, నాకు మీ జనన తేదీ అవసరం. దయచేసి మీ జనన తేదీ (YYYY-MM-DD) అందించండి.",
                "kn": "ನಿಖರವಾದ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸಲು, ನನಗೆ ನಿಮ್ಮ ಜನ್ಮ ದಿನಾಂಕದ ಅಗತ್ಯವಿದೆ. ದಯವಿಟ್ಟು ನಿಮ್ಮ ಜನ್ಮ ದಿನಾಂಕವನ್ನು (YYYY-MM-DD) ಒದಗಿಸಿ.",
                "bn": "সঠিক তথ্য প্রদান করতে, আমার আপনার জন্ম তারিখের প্রয়োজন। দয়া করে আপনার জন্ম তারিখ (YYYY-MM-DD) প্রদান করুন।",
            },
            "request_payment": {
                "en": "This feature requires payment. Please complete the payment to access this service.",
                "mr": "हे वैशिष्ट्य भरणी आवश्यक आहे. कृपया या सेवेमध्ये प्रवेश करण्यासाठी भरणी पूर्ण करा.",
                "hi": "इस सुविधा के लिए भुगतान की आवश्यकता है। कृपया इस सेवा तक पहुंचने के लिए भुगतान पूरा करें।",
                "gu": "આ સુવિધા માટે ચુકવણીની જરૂર છે. કૃપા કરીને આ સેવામાં પ્રવેશ કરવા માટે ચુકવણી પૂર્ણ કરો.",
                "ta": "இந்த அம்சத்திற்கு கட்டணம் தேவை. இந்த சேவையை அணுக கட்டணம் செலுத்தவும்.",
                "te": "ఈ ఫీచర్‌కి చెల్లింపు అవసరం. ఈ సేవను యాక్సెస్ చేయడానికి చెల్లింపు పూర్తి చేయండి.",
                "kn": "ಈ ವೈಶಿಷ್ಟ್ಯಕ್ಕೆ ಪಾವತಿಯ ಅಗತ್ಯವಿದೆ. ಈ ಸೇವೆಯನ್ನು ಪ್ರವೇಶಿಸಲು ಪಾವತಿಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ.",
                "bn": "এই ফিচারটির জন্য পেমেন্ট প্রয়োজন। এই পরিষেবাটি অ্যাক্সেস করতে পেমেন্ট সম্পূর্ণ করুন।",
            },
            "suggest_expert": {
                "en": "For detailed analysis and personalized guidance, I recommend booking a consultation with our expert astrologers.",
                "mr": "विस्तृत विश्लेषण आणि वैयक्तिकृत मार्गदर्शनासाठी, मी आमच्या तज्ञ ज्योतिष्यांसोबत सल्लागोष्ठी बुक करण्याची शिफारस करतो.",
                "hi": "विस्तृत विश्लेषण और व्यक्तिगत मार्गदर्शन के लिए, मैं हमारे विशेषज्ञ ज्योतिषियों के साथ परामर्श बुक करने की सिफारिश करता हूं।",
                "gu": "વિસ્તૃત વિશ્લેષણ અને વ્યક્તિગત માર્ગદર્શન માટે, હું અમારા નિષ્ણાત જ્યોતિષો સાથે પરામર્શ બુક કરવાની ભલામણ કરું છું.",
                "ta": "விரிவான பகுப்பாய்வு மற்றும் தனிப்பயனாக்கப்பட்ட வழிகாட்டுதலுக்கு, நான் எங்கள் நிபுணர் ஜோதிடர்களுடன் ஆலோசனை முன்பதிவு செய்ய பரிந்துரைக்கிறேன்.",
                "te": "వివరణాత్మక విశ్లేషణ మరియు వ్యక్తిగత మార్గదర్శనం కోసం, నేను మా నిపుణుల జ్యోతిష్యులతో సలహా బుక్ చేయమని సూచిస్తున్నాను.",
                "kn": "ವಿಸ್ತೃತ ವಿಶ್ಲೇಷಣೆ ಮತ್ತು ವೈಯಕ್ತಿಕ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ, ನಾನು ನಮ್ಮ ತಜ್ಞರ ಜ್ಯೋತಿಷ್ಯರೊಂದಿಗೆ ಸಮಾಲೋಚನೆಯನ್ನು ಬುಕ್ ಮಾಡಲು ಸೂಚಿಸುತ್ತೇನೆ.",
                "bn": "বিস্তারিত বিশ্লেষণ এবং ব্যক্তিগত নির্দেশনার জন্য, আমি আমাদের বিশেষজ্ঞ জ্যোতিষীদের সাথে পরামর্শ বুক করার পরামর্শ দিচ্ছি।",
            },
        }
    
    def build_response(
        self,
        intent: str,
        knowledge: Dict[str, Any],
        rule_result: Dict[str, Any],
        language: str = "en"
    ) -> Dict[str, Any]:
        """
        Build an appropriate response based on intent, knowledge, and rules.
        
        Args:
            intent: Detected intent
            knowledge: Retrieved knowledge
            rule_result: Result from rule engine
            language: Response language
        
        Returns:
            Formatted response
        """
        response = {
            "intent": intent,
            "language": language,
            "confidence": rule_result.get("confidence", 0.8),
        }
        
        # Determine response strategy
        strategy = rule_result.get("strategy", "provide_answer")
        
        if strategy == "request_login":
            response["text"] = self.response_templates["request_login"].get(language, self.response_templates["request_login"]["en"])
            response["action_required"] = "login"
        
        elif strategy == "request_birth_details":
            response["text"] = self.response_templates["request_birth_details"].get(language, self.response_templates["request_birth_details"]["en"])
            response["action_required"] = "provide_birth_details"
        
        elif strategy == "request_payment":
            response["text"] = self.response_templates["request_payment"].get(language, self.response_templates["request_payment"]["en"])
            response["action_required"] = "complete_payment"
        
        elif strategy == "suggest_expert":
            response["text"] = self.response_templates["suggest_expert"].get(language, self.response_templates["suggest_expert"]["en"])
            response["action_required"] = "book_consultation"
        
        else:
            # Provide information based on knowledge
            response["text"] = self._build_information_response(knowledge, language)
            response["knowledge"] = knowledge
        
        return response
    
    def _build_information_response(self, knowledge: Dict[str, Any], language: str) -> str:
        """Build an informational response from knowledge."""
        category = knowledge.get("category", "")
        topic = knowledge.get("topic", "")
        description = knowledge.get("description", "")
        
        response_parts = [f"{topic}: {description}"]
        
        # Add specific information if available
        if "specific_number" in knowledge:
            response_parts.append(f"Number: {knowledge['specific_number']}")
            if "interpretation" in knowledge:
                response_parts.append(f"Interpretation: {knowledge['interpretation']}")
        
        if "specific_sign" in knowledge:
            response_parts.append(f"Sign: {knowledge['specific_sign']}")
            if "interpretation" in knowledge:
                response_parts.append(f"Interpretation: {knowledge['interpretation']}")
        
        if "specific_planet" in knowledge:
            response_parts.append(f"Planet: {knowledge['specific_planet']}")
            if "interpretation" in knowledge:
                response_parts.append(f"Interpretation: {knowledge['interpretation']}")
        
        # Add action if available
        if "action" in knowledge:
            response_parts.append(f"Action: {knowledge['action']}")
        
        # Add capabilities for help
        if "capabilities" in knowledge:
            response_parts.append("I can help you with:")
            for capability in knowledge["capabilities"]:
                response_parts.append(f"- {capability}")
        
        return "\n\n".join(response_parts)
    
    def build_error_response(self, error: str, language: str = "en") -> Dict[str, Any]:
        """Build an error response."""
        error_messages = {
            "en": f"I apologize, but I encountered an error: {error}. Please try again or contact support.",
            "mr": f"माफी, पण मला एक त्रुटी आली: {error}. कृपया पुन्हा प्रयत्न करा किंवा सहाय्यकास संपर्क साधा.",
            "hi": f"माफ़ी, लेकिन मुझे एक त्रुटि मिली: {error}. कृपया पुनः प्रयास करें या सहायता से संपर्क करें.",
            "gu": f"માફ કરજો, પરંતુ મને એક ભૂલ મળી: {error}. કૃપા કરીને ફરી પ્રયત્ન કરો અથવા સપોર્ટનો સંપર્ક કરો.",
            "ta": f"மன்னிக்கவும், ஆனால் எனக்கு ஒரு பிழை ஏற்பட்டது: {error}. தயவு செய்து மீண்டும் முயற்சி செய்யவும் அல்லது ஆதரவைத் தொடர்பு கொள்ளவும்.",
            "te": f"క్షమించండి, కానీ నాకు ఒక లోపం ఎదురైంది: {error}. దయచేసి మళ్ళీ ప్రయత్నించండి లేదా సపోర్ట్‌ను సంప్రదించండి.",
            "kn": f"ಕ್ಷಮಿಸಿ, ಆದರೆ ನನಗೆ ಒಂದು ದೋಷ ಸಂಭವಿಸಿದೆ: {error}. ದಯವಿಟ್ಟು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ ಅಥವಾ ಬೆಂಬಲವನ್ನು ಸಂಪರ್ಕಿಸಿ.",
            "bn": f"দুঃখিত, কিন্তু আমি একটি ত্রুটির সম্মুখীন হয়েছি: {error}. অনুগ্রহ করে আবার চেষ্টা করুন বা সাপোর্টের সাথে যোগাযোগ করুন.",
        }
        
        return {
            "text": error_messages.get(language, error_messages["en"]),
            "error": error,
            "language": language,
        }
