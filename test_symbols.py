import freetype as ft
face = ft.Face(r'C:\Windows\Fonts\Nirmala.ttc', index=0)
symbols = [0x2736, 0x2605, 0x25CF, 0x2022, 0x00B7, 0x0964, 0x0950, 0x0902]
names   = ['star6(2736)', 'star(2605)', 'circle(25CF)', 'bullet(2022)', 'middot(00B7)', 'danda(0964)', 'om(0950)', 'anusvara(0902)']
for code, name in zip(symbols, names):
    idx = face.get_char_index(code)
    print(f'{name}: glyph_index={idx}')
