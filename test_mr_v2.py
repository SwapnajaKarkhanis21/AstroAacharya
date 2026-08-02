import sys, logging, faulthandler
faulthandler.enable()
logging.getLogger('PIL').setLevel(logging.WARNING)
logging.basicConfig(level=logging.WARNING)
sys.path.insert(0, '.')

import backend.app.services.pdf.generator_marathi as gen
gen._register_font()

from backend.app.database import SessionLocal
from backend.app.models.report import Report
from backend.app.models.user import User
from backend.app.services.report_service import build_report_payload

db = SessionLocal()
report = db.query(Report).filter(
    Report.language == 'mr', Report.report_type == 'combined'
).order_by(Report.id.desc()).first()
user = db.query(User).filter(User.id == report.user_id).first()
payload = build_report_payload(user.full_name, user.date_of_birth, user.birth_time, user.birth_place, lang='mr')
payload['report_type'] = 'combined'
db.close()

# Count what's in yearly predictions  
yp = payload.get("yearly_predictions", [])
print(f"Yearly predictions: {len(yp)} years")
for pred in yp:
    yr = pred.get('year')
    fields = {k: len(str(v)) for k,v in pred.items() if isinstance(v, str) and v}
    print(f"  {yr}: {sum(fields.values())} total chars, keys={list(fields.keys())[:5]}")

# Test rendering the yearly section with all content
print("\nTesting full S11 yearly predictions rendering...")
st = gen._styles()
s = []
try:
    gen._heading(s, st, "११. वर्षभर तपशीलवार भविष्यवाणी")
    for pred in payload.get("yearly_predictions", []):
        py  = pred["personal_year_number"]
        uy  = pred["universal_year_number"]
        yr  = pred["year"]
        score = pred.get("energy_score", 0)
        bar   = "|" * int(score / 10) + "-" * (10 - int(score / 10))
        gen._sub(s, st, f"वर्ष {yr} — वैयक्तिक वर्ष {py} | सार्वत्रिक वर्ष {uy}")
        gen._para(s, st, f"मुख्य थीम: {pred['theme']} | ऊर्जा: {score}% [{bar}]")
        for label, key in [
            ("वर्ष विहंगावलोकन", "year_overview"),
            ("मुख्य सल्ला", "key_advice"),
            ("करिअर", "career"),
            ("वित्त", "financial"),
            ("संबंध", "relationships"),
            ("आरोग्य", "health"),
            ("आध्यात्मिक", "spiritual"),
            ("संधी", "opportunities"),
            ("आव्हाने", "challenges"),
            ("उपचार", "remedies"),
            ("सार्वत्रिक प्रभाव", "universal_influence"),
            ("जीवन पथ सुसंगतता", "life_path_compatibility"),
        ]:
            val = pred.get(key, "")
            if val:
                gen._field(s, st, label, str(val)[:800])
        lucky   = ", ".join(str(m) for m in pred.get("lucky_months", []))
        caution = ", ".join(str(m) for m in pred.get("caution_months", []))
        if lucky:
            gen._para(s, st, f"सर्वोत्तम महिने: {lucky}")
        if caution:
            gen._para(s, st, f"सावधानी महिने: {caution}")
        for q in pred.get("quarterly_forecasts", []):
            gen._para(s, st, f"{q['quarter']} ({q['personal_quarter_number']}): {str(q.get('forecast',''))[:300]}")
        gen._pb(s)
        print(f"  Year {yr} rendered OK, total flowables so far: {len(s)}")
    print(f"S11 OK - {len(s)} total flowables")
except Exception as e:
    import traceback
    print(f"S11 FAILED: {e}")
    traceback.print_exc()

print("\nBuilding final PDF from all flowables...")
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate
from io import BytesIO
try:
    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=50, rightMargin=50, topMargin=58, bottomMargin=62)
    doc._label = "संयुक्त अहवाल"
    doc.build(s, onFirstPage=gen._hf, onLaterPages=gen._hf)
    print(f"PDF built OK: {len(buf.getvalue())//1024} KB")
    with open('test_mr_v2.pdf', 'wb') as f:
        f.write(buf.getvalue())
    print("SAVED test_mr_v2.pdf")
except Exception as e:
    import traceback
    print(f"PDF build FAILED: {e}")
    traceback.print_exc()
