import re
with open('backend/app/services/content/detailed_fields.py', encoding='utf-8') as f:
    content = f.read()

sections = [(m.start(), m.group()) for m in re.finditer(r'LIFE_PATH_FIELD_DETAIL\["(\w+)"\]|SACRED_REMEDIES_DETAILED|LOSHU_DIGIT_DETAIL|NUMBER_ROLE_DETAIL', content)]
for pos, name in sections:
    print(f'pos={pos}: {name}')
print('Total length:', len(content))
