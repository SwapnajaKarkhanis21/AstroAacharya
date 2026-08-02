import os, logging
logging.disable(logging.CRITICAL)
from backend.app.services.report_service import build_report_payload
from backend.app.services.pdf.generator_factory import generate_premium_pdf

results = []
for lang in ["en", "hi", "mr"]:
    for rtype in ["astrology", "combined", "numerology"]:
        out = f"_test_{lang}_{rtype}.pdf"
        try:
            p = build_report_payload("Test User", "1990-06-15", "10:30", "Mumbai", lang=lang)
            p["report_type"] = rtype
            generate_premium_pdf(out, p, report_type=rtype, lang=lang)
            results.append(f"OK  [{lang}] {rtype:10s} {os.path.getsize(out)//1024}KB")
            os.remove(out)
        except Exception as e:
            import traceback
            results.append(f"ERR [{lang}] {rtype:10s} {e}")
            traceback.print_exc()

print("\n".join(results))
