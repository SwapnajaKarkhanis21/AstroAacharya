# Astro Aacharya - PDF System Documentation

## Overview

The PDF generation system creates premium, professional-grade reports with multilingual support. The system uses ReportLab with custom fonts, themes, and rendering capabilities to produce 20-30 page reports.

## PDF Generation Architecture

### Components

1. **Generator** (`generator.py`)
   - Main PDF generation controller
   - Coordinates all PDF components
   - Handles page layout and flow

2. **Templates** (`templates.py`)
   - Page templates
   - Section layouts
   - Cover page designs

3. **Fonts** (`fonts.py`)
   - Font management
   - Language-specific fonts
   - Unicode support

4. **Theme** (`theme.py`)
   - Color schemes
   - Styling configurations
   - Branding elements

5. **Charts** (`charts.py`)
   - Chart generation
   - Visual elements
   - Lo Shu Grid rendering

6. **Renderer** (`renderer.py`)
   - Text rendering
   - Complex script support
   - Devanagari shaping

7. **Translator** (`translator.py`)
   - This legacy translator module has been removed.
   - Report generation is now English-only.

## Theme Configuration

### Color Scheme

The platform uses a Purple + Gold premium theme:

```python
colors = {
    "primary": "#6B46C1",      # Purple
    "secondary": "#D4AF37",    # Gold
    "accent": "#9F7AEA",       # Light Purple
    "text": "#1A202C",          # Dark Gray
    "light": "#F7FAFC",         # Light Gray
    "white": "#FFFFFF",         # White
    "border": "#E2E8F0",        # Border Gray
}
```

### Typography

```python
fonts = {
    "title": 24,
    "heading": 18,
    "subheading": 14,
    "body": 11,
    "caption": 9,
}
```

## Font System

### Language-Specific Fonts

```python
font_mapping = {
    "en": "Helvetica",
    "hi": "Noto Sans Devanagari",
    "mr": "Noto Sans Devanagari",
    "gu": "Noto Sans Gujarati",
    "ta": "Noto Sans Tamil",
    "te": "Noto Sans Telugu",
    "kn": "Noto Sans Kannada",
    "bn": "Noto Sans Bengali",
}
```

### Font Loading

Fonts are loaded dynamically based on language:

```python
def get_font(language: str, style: str = "regular"):
    font_name = font_mapping.get(language, "Helvetica")
    font_path = get_font_path(font_name, style)
    return register_font(font_path)
```

## Page Structure

### Cover Page

- Platform branding
- Report title
- User information
- Generation date
- Premium design elements

### Content Pages

Each section includes:
- Section header with styling
- Content body with proper formatting
- Tables where appropriate
- Visual elements (charts, grids)
- Page numbers
- Headers and footers

### Page Elements

**Header:**
- Report title
- Page number
- Branding logo

**Footer:**
- Copyright information
- Page number
- Generation date

## Report Sections

### Numerology Report (38 Sections)

1. Cover Page
2. User Information
3. Life Path Analysis
4. Destiny Analysis
5. Soul Analysis
6. Personality Analysis
7. Birthday Number
8. Maturity Number
9. Master Numbers
10. Karmic Debt Numbers
11. Lo Shu Grid
12. Missing Numbers
13. Repeated Numbers
14. Strengths
15. Weaknesses
16. Communication Style
17. Leadership Style
18. Career Guidance
19. Business Potential
20. Financial Outlook
21. Relationship Analysis
22. Marriage Guidance
23. Health Tendencies
24. Spiritual Growth
25. Lucky Numbers
26. Lucky Colors
27. Lucky Days
28. Lucky Directions
29. Gemstone Recommendations
30. Chakra Guidance
31. Personalized Remedies
32. Personal Year Analysis
33. Current Year Forecast
34. Next 5 Year Forecast
35. Opportunities
36. Challenges
37. Action Plan
38. Final Numerology Guidance

### Astrology Report (23 Sections)

1. Cover Page
2. Birth Details
3. Zodiac Analysis
4. Ascendant Analysis
5. Moon Sign Analysis
6. Planet Positions
7. House Analysis
8. Yogas
9. Doshas
10. Career Guidance
11. Wealth Guidance
12. Marriage Guidance
13. Relationship Analysis
14. Health Analysis
15. Spiritual Growth
16. Gemstone Suggestions
17. Mantras
18. Remedies
19. Current Period Analysis
20. Next 5 Year Forecast
21. Opportunities
22. Challenges
23. Final Astrology Guidance

## Complex Script Rendering

### Devanagari Support

For Hindi and Marathi, the system handles:
- Conjunct characters (क्ष, त्र, etc.)
- Vowel diacritics (ा, ी, ू, etc.)
- Character reordering
- Ligature formation

### Rendering Pipeline

```python
def render_devanagari_text(text, canvas, x, y, font, size):
    # Shape text for proper rendering
    shaped_text = devanagari_shaper.shape(text)
    
    # Render with proper positioning
    canvas.setFont(font, size)
    canvas.drawString(x, y, shaped_text)
```

### Other Indic Scripts

Similar rendering for:
- Gujarati
- Tamil
- Telugu
- Kannada
- Bengali

## Visual Elements

### Lo Shu Grid

The Lo Shu Grid is rendered as a 3x3 magic square:

```
+---+---+---+
| 4 | 9 | 2 |
+---+---+---+
| 3 | 5 | 7 |
+---+---+---+
| 8 | 1 | 6 |
+---+---+---+
```

Implementation:
- Draw grid lines
- Add numbers with styling
- Highlight missing/repeated numbers
- Add legend

### Tables

Tables are styled with:
- Header row with background color
- Alternating row colors
- Border styling
- Proper alignment

### Charts

Simple visual elements:
- Bar charts for number frequencies
- Pie charts for element distribution
- Line charts for yearly forecasts

## PDF Generation Workflow

### Step-by-Step Process

1. **Initialize PDF Document**
   - Set page size (A4)
   - Set margins
   - Initialize canvas

2. **Load Resources**
   - Load fonts for language
   - Load theme configuration
   - Load report data

3. **Generate Cover Page**
   - Draw branding elements
   - Add user information
   - Apply premium styling

4. **Generate Content Sections**
   - For each section:
     - Add section header
     - Render content
     - Add visual elements
     - Check page break

5. **Add Page Elements**
   - Headers and footers
   - Page numbers
   - Branding

6. **Finalize PDF**
   - Save to file
   - Verify integrity
   - Return file path

### Code Example

```python
from backend.app.services.pdf.generator import generate_pdf_report

report_data = build_numerology_report(name, birth_date, language)
pdf_path = generate_pdf_report(
    report_data=report_data,
    output_path="report.pdf",
    report_type="numerology",
    language="en"
)
```

## Performance Optimization

### Caching

- Font objects cached
- Theme configuration cached
- Report templates cached

### Streaming

- Large reports streamed to disk
- Memory-efficient rendering
- Progressive page generation

### Compression

- PDF compression enabled
- Image optimization
- Font subsetting

## Quality Assurance

### Validation

- PDF structure validation
- Font rendering verification
- Text encoding checks
- Page layout verification

### Testing

- Test each language
- Test each report type
- Test edge cases
- Verify PDF integrity

## Troubleshooting

### Common Issues

**Font Not Found:**
- Verify font file exists
- Check font path configuration
- Test with fallback font

**Text Clipping:**
- Check page margins
- Verify text wrapping
- Adjust font size

**Encoding Issues:**
- Verify UTF-8 encoding
- Check font supports characters
- Test with sample text

**Layout Problems:**
- Verify page dimensions
- Check margin settings
- Test with different content lengths

## File Management

### Storage Location

```
backend/app/reports_storage/
├── numerology/
│   ├── report_1_en.pdf
│   ├── report_1_hi.pdf
│   └── ...
└── astrology/
    ├── report_2_en.pdf
    ├── report_2_mr.pdf
    └── ...
```

### File Naming Convention

```
report_{report_id}_{language}.pdf
```

### Cleanup

Old reports can be cleaned up:
- Based on age
- Based on download count
- Manual deletion by admin

## Security

### File Access

- PDF files served through authenticated endpoints
- User can only access their own reports
- Admin can access all reports

### Validation

- File path validation
- User authorization checks
- Report ownership verification

## Future Enhancements

1. **Advanced Charts**: More sophisticated visualizations
2. **Interactive PDFs**: Form fields, bookmarks
3. **Digital Signatures**: Certificate-based signing
4. **Watermarking**: Custom watermarks
5. **Custom Templates**: User-selectable templates

## Conclusion

The PDF generation system is designed to produce professional, premium-quality reports with full multilingual support. The system handles complex scripts, maintains consistent branding, and provides a polished user experience.
