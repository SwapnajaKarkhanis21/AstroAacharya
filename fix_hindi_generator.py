from pathlib import Path

path = Path('backend/app/services/pdf/generator_hindi.py')
text = path.read_text(encoding='utf-8')
replacements = {
    '[Cover unavailable]': '[कवर उपलब्ध नहीं]',
    '[Section unavailable]': '[विभाग उपलब्ध नहीं]',
    'सौर राशि (Sun Sign)': 'सौर राशि',
    ' at ': ' पर ',
    '<b>H': '<b>भाव ',
}
for old, new in replacements.items():
    text = text.replace(old, new)
path.write_text(text, encoding='utf-8')
print('done')
