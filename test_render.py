import sys
sys.path.insert(0, '.')

# Temporarily patch _DPI for testing
import backend.app.services.pdf.generator_marathi as gen
gen._DPI = 3

# Initialize font
gen._register_font()
print(f"Font path: {gen._FONT_PATH}")
print(f"Font index: {gen._FONT_INDEX}")
print(f"HarfBuzz available: {gen._HB_AVAILABLE}")
print(f"HB_FONT set: {gen._HB_FONT is not None}")
print(f"FT_FACE set: {gen._FT_FACE is not None}")

# Test rendering
test_strings = [
    "ज्योतिष आचार्य",
    "प्रीमियम संख्या शास्त्र अहवाल",
    "✦",
]

from PIL import Image
canvas = Image.new("RGB", (800, 300), (255, 255, 255))

y = 10
for txt in test_strings:
    print(f"\nRendering: '{txt}'")
    try:
        img = gen._render_shaped_line(txt, 30 * gen._DPI, (75, 0, 130))
        print(f"  Result: {img.size}")
        canvas.paste(Image.new("RGB", img.size, (255,255,255)), (10, y))
        # Convert RGBA to RGB for pasting
        if img.mode == 'RGBA':
            r, g, b, a = img.split()
            bg = Image.new("RGB", img.size, (255, 255, 255))
            bg.paste(img, mask=a)
            img_rgb = bg
        else:
            img_rgb = img
        canvas.paste(img_rgb, (10, y))
        y += img.height + 10
    except Exception as e:
        print(f"  ERROR: {e}")
        import traceback; traceback.print_exc()

canvas.save("test_render_output.png")
print(f"\nSaved test_render_output.png ({canvas.size})")
