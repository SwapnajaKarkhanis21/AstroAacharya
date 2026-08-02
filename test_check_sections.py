import logging
logging.disable(logging.CRITICAL)

from backend.app.services.report_service import build_report_payload

# Check what data is in the payload for mr astrology
p = build_report_payload("Test User", "1990-06-15", "10:30", "Mumbai", lang="mr")
astro = p["astro_report"]

print("=== astro_yearly_predictions ===")
preds = astro.get("astro_yearly_predictions", [])
if preds:
    for yr in preds:
        print(f"  {yr['year']}: {yr['theme'][:50]}")
else:
    print("  MISSING")

print("\n=== planet_positions (house sample) ===")
planets = astro.get("planet_positions", {})
for name, data in list(planets.items())[:3]:
    print(f"  {name}: sign={data.get('sign')}, house={data.get('house')}")

print("\n=== houses sample ===")
houses = astro.get("houses", {})
for k, h in list(houses.items())[:3]:
    print(f"  {k}: sign={h.get('sign')}, ruler={h.get('ruler')}")
