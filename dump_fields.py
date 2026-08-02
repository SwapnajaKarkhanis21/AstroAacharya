with open('backend/app/services/content/detailed_fields.py', encoding='utf-8') as f:
    content = f.read()
# chakra section
print("=== CHAKRA ===")
print(content[87870:98028])
print("=== SACRED REMEDIES ===")
print(content[98028:128480])
