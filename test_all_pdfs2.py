import os, sys, logging, traceback
logging.disable(logging.CRITICAL)

results = []
errors  = []

from backend.app.services.report_service import build_report_payload
from backend.app.services.pdf.generator_factory import generate_premium_pdf

for lang in ["en", "hi", "mr"]:
    for rtype in ["astrology", "combined", "numerology"]:
        out = f"_test_{lang}_{rtype}.pdf"
        try:
            p = build_report_payload("Test User", "1990-06-15", "10:30", "Mumbai", lang=lang)
            p["report_type"] = rtype
            generate_premium_pdf(out, p, report_type=rtype, lang=lang)
            size = os.path.getsize(out)
            results.append(f"OK  [{lang}] {rtype:<12} {size//1024}KB")
            os.remove(out)
        except Exception as e:
            tb = traceback.format_exc()
            results.append(f"ERR [{lang}] {rtype:<12} {e}")
            errors.append(f"\n=== [{lang}] {rtype} ===\n{tb}")

with open("test_all_pdfs_out.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(results))
    if errors:
        f.write("\n\n--- ERRORS ---")
        f.write("\n".join(errors))

print("Done")
