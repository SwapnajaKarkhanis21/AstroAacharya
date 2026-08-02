# Astro Aacharya - Assistant Engine Documentation

## Overview

The Astro Aacharya Assistant is a custom intelligent assistant built without external AI APIs. It uses intent detection, knowledge retrieval, rule-based reasoning, and response generation to provide helpful responses about numerology, astrology, remedies, and platform features.

## Architecture

### Components

1. **Intent Detector** (`intent_detector.py`)
   - Identifies user intent from queries
   - Extracts entities (numbers, dates, signs)
   - Pattern-based classification

2. **Knowledge Engine** (`knowledge_engine.py`)
   - Retrieves relevant information from datasets
   - Provides structured knowledge
   - Caches responses for performance

3. **Rule Engine** (`rule_engine.py`)
   - Applies business rules
   - Determines required actions
   - Handles authorization requirements

4. **Response Builder** (`response_builder.py`)
   - Constructs appropriate responses
   - Applies language-specific templates
   - Handles error responses

5. **Memory** (`memory.py`)
   - Maintains conversation history
   - Stores user context
   - Provides conversation statistics

## Intent Detection

### Supported Intents

**Numerology:**
- `numerology_life_path` - Life path number questions
- `numerology_destiny` - Destiny number questions
- `numerology_soul` - Soul number questions
- `numerology_personality` - Personality number questions
- `numerology_general` - General numerology questions

**Astrology:**
- `astrology_zodiac` - Zodiac sign questions
- `astrology_ascendant` - Ascendant questions
- `astrology_moon` - Moon sign questions
- `astrology_planets` - Planet position questions
- `astrology_general` - General astrology questions

**Other:**
- `remedy` - Remedy-related questions
- `prediction` - Prediction questions
- `gemstone` - Gemstone questions
- `mantra` - Mantra questions
- `consultation` - Consultation booking
- `payment` - Payment information
- `report` - Report generation
- `account` - Account management
- `greeting` - Greetings
- `help` - Help requests
- `general` - General questions

### Detection Method

Pattern matching with regex:

```python
intent_patterns = {
    "numerology_life_path": [
        r"life path",
        r"life path number",
        r"what is my life path",
    ],
    "astrology_zodiac": [
        r"zodiac sign",
        r"sun sign",
        r"what is my zodiac",
    ],
    # ... more patterns
}
```

### Entity Extraction

Extracts relevant entities:
- Numbers (for numerology)
- Dates (for calculations)
- Zodiac signs
- Planets

Example:
```python
query = "What is my life path number if born on 15th January 1990?"
entities = {
    "numbers": [15, 1990],
    "dates": ["1990-01-15"],
}
```

## Knowledge Engine

### Knowledge Sources

The assistant retrieves knowledge from:

1. **Numerology Datasets**
   - Number interpretations
   - Meanings and characteristics
   - Career guidance

2. **Astrology Datasets**
   - Sign characteristics
   - Planet influences
   - Remedies and predictions

3. **Platform Information**
   - Pricing
   - Features
   - Processes

### Knowledge Retrieval

```python
knowledge = get_knowledge(
    intent="numerology_life_path",
    entities={"numbers": [5]},
    language="en"
)
```

Returns:
```json
{
  "category": "numerology",
  "topic": "Life Path Number",
  "description": "The Life Path number is the most important...",
  "specific_number": 5,
  "interpretation": "Life Path 5 represents freedom and adventure..."
}
```

### Caching

Knowledge responses are cached for performance:
- Cache key: `{intent}_{language}_{entities}`
- Reduces dataset loading
- Improves response time

## Rule Engine

### Business Rules

The rule engine applies:

1. **Authentication Requirements**
   - Login required for: reports, consultations, account
   - No login for: general questions, help

2. **Data Requirements**
   - Birth details required for: numerology, astrology calculations
   - Name required for: destiny, soul, personality numbers

3. **Payment Requirements**
   - Payment required for: report generation, consultations
   - Free for: general information, assistant queries

### Rule Application

```python
rule_result = apply_rules(
    intent="numerology_life_path",
    entities={"numbers": [5]},
    user_context={"logged_in": False}
)
```

Returns:
```json
{
  "intent": "numerology_life_path",
  "actions": ["request_birth_details"],
  "requirements": ["birth_details"],
  "escalation": null
}
```

## Response Builder

### Response Templates

Multilingual response templates for common scenarios:

```python
templates = {
    "request_login": {
        "en": "Please log in to access this feature.",
        "hi": "कृपया इस सुविधा तक पहुंचने के लिए लॉग इन करें।",
        "mr": "कृपया या वैशिष्ट्यात प्रवेश करण्यासाठी लॉग इन करा.",
        # ... more languages
    }
}
```

### Response Construction

1. **Determine Strategy**
   - Based on rule engine output
   - Check requirements
   - Select appropriate template

2. **Build Response**
   - Apply template
   - Add knowledge content
   - Include action instructions

3. **Handle Errors**
   - Provide error messages
   - Suggest alternatives
   - Maintain helpful tone

### Example Response

```python
response = build_response(
    intent="numerology_life_path",
    knowledge={...},
    rule_result={...},
    language="en"
)
```

Returns:
```json
{
  "intent": "numerology_life_path",
  "language": "en",
  "confidence": 0.9,
  "text": "Your Life Path number is 5. This represents freedom...",
  "knowledge": {...}
}
```

## Memory System

### Conversation History

Stores recent interactions:
- User queries
- Assistant responses
- Detected intents
- Timestamps

### User Context

Maintains user-specific context:
- Login status
- Payment status
- Report history
- Preferences

### Memory Operations

```python
# Add to history
add_to_history(
    user_id=1,
    query="What is my life path?",
    response="Your Life Path number is...",
    intent="numerology_life_path",
    language="en"
)

# Get recent context
context = get_recent_context(user_id=1, num_turns=3)

# Get statistics
stats = get_statistics(db, user_id=1)
```

### Database Storage

Conversation logs stored in database:
- For analytics
- For improvement
- For user history

## Assistant API

### Query Endpoint

```http
POST /api/assistant/query
Authorization: Bearer <token>
Content-Type: application/json

{
  "query": "What is my life path number?",
  "language": "en"
}
```

**Response:**
```json
{
  "response": "Your Life Path number is calculated from your birth date...",
  "intent": "numerology_life_path",
  "confidence": 0.9
}
```

### History Endpoint

```http
GET /api/assistant/history?limit=10
Authorization: Bearer <token>
```

**Response:**
```json
{
  "history": [
    {
      "query": "What is my life path?",
      "response": "...",
      "intent": "numerology_life_path",
      "timestamp": "2024-01-15T10:30:00"
    }
  ],
  "total": 1
}
```

## Capabilities

### Numerology Support

- Explain life path numbers
- Calculate destiny numbers
- Interpret soul numbers
- Describe personality numbers
- Provide remedies

### Astrology Support

- Explain zodiac signs
- Describe ascendant influence
- Interpret moon signs
- Explain planet positions
- Provide remedies

### Platform Support

- Explain report generation
- Guide payment process
- Help with consultations
- Account management
- Feature explanations

### General Support

- Answer FAQs
- Provide guidance
- Suggest resources
- Recommend experts

## Limitations

### No External AI

The assistant does NOT use:
- OpenAI APIs
- Gemini APIs
- Claude APIs
- Ollama
- Llama APIs
- Any external AI services

### Rule-Based

The assistant is:
- Pattern-based
- Rule-driven
- Dataset-reliant
- Deterministic

### Scope

The assistant can:
- Answer questions about numerology
- Answer questions about astrology
- Provide platform guidance
- Suggest remedies

The assistant cannot:
- Perform complex reasoning
- Generate new content
- Learn from interactions
- Handle ambiguous queries well

## Datasets

### Assistant Datasets

Located in `datasets/{language}/assistant/`:

1. **greetings.json**
   - Greeting messages
   - Welcome messages
   - Language-specific greetings

2. **responses.json**
   - Common responses
   - FAQ answers
   - Explanations

3. **faq.json**
   - Frequently asked questions
   - Detailed answers
   - References

### Dataset Structure

```json
{
  "greetings": {
    "en": "Hello! I'm your Astro Aacharya assistant.",
    "hi": "नमस्ते! मैं आपका अस्ट्रो आचार्य सहायक हूं।",
    "mr": "नमस्कार! मी तुमचा अस्ट्रो आचार्य सहायक आहे."
  },
  "faqs": {
    "life_path": {
      "question": "What is a life path number?",
      "answer": "The life path number is..."
    }
  }
}
```

## Performance

### Optimization

1. **Caching**
   - Intent detection patterns cached
   - Knowledge responses cached
   - Templates cached

2. **Efficient Matching**
   - Regex patterns optimized
   - Early exit on match
   - Minimal string operations

3. **Database**
   - Indexed queries
   - Connection pooling
   - Batch inserts

### Response Time

Target response time:
- Simple queries: < 100ms
- Complex queries: < 500ms
- Database queries: < 200ms

## Analytics

### Tracked Metrics

1. **Intent Distribution**
   - Most common intents
   - Intent frequency over time
   - Intent accuracy

2. **Language Distribution**
   - Languages used
   - Language preferences
   - Multilingual usage

3. **User Engagement**
   - Query frequency
   - Session length
   - Return rate

### Statistics Endpoint

```http
GET /api/admin/assistant/statistics
Authorization: Bearer <admin_token>
```

**Response:**
```json
{
  "total_conversations": 1000,
  "intent_distribution": {
    "numerology_life_path": 300,
    "astrology_zodiac": 250,
    "help": 200,
    ...
  },
  "language_distribution": {
    "en": 500,
    "hi": 300,
    "mr": 150,
    ...
  }
}
```

## Future Enhancements

1. **Machine Learning**
   - Intent classification with ML
   - Response ranking
   - Query understanding

2. **Context Awareness**
   - Better conversation memory
   - User preference learning
   - Personalized responses

3. **Multimodal**
   - Image recognition
   - Voice input
   - Handwriting recognition

4. **Integration**
   - Report generation
   - Consultation booking
   - Payment processing

## Troubleshooting

### Common Issues

**Intent Not Detected:**
- Check pattern matching
- Verify query format
- Add new patterns if needed

**Knowledge Not Found:**
- Verify dataset exists
- Check language code
- Validate JSON structure

**Response Generic:**
- Check knowledge content
- Verify templates
- Add specific responses

## Conclusion

The Astro Aacharya Assistant is a custom-built, rule-based intelligent assistant that provides helpful responses about numerology, astrology, and platform features without relying on external AI services. The system is designed to be fast, reliable, and multilingual.
