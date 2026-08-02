import sys
import os
import traceback
sys.path.insert(0, os.getcwd())
from backend.app.services.report_service import build_report_payload
from backend.app.services.pdf.generator_factory import generate_premium_pdf

try:
    payload = build_report_payload(
        full_name='प्रदीप देशमुख',
        date_of_birth='1990-01-15',
        birth_time='10:30',
        birth_place='19.0760,72.8777',
        lang='mr'
    )
    print('payload built:', payload['language'])
    print('life_path full keys:', payload['core_analyses']['life_path'].keys())
    out = 'debug_mr_pdf_test_combined.pdf'
    generate_premium_pdf(out, payload, report_type='combined', lang='mr')
    print('generated', out)
except Exception as e:
    print('FAIL', e)
    traceback.print_exc()
