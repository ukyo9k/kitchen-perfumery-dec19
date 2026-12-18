import os

TEXT = """Kitchen Black Opium (inspired-by, 30g batch)
Weigh on a 0.01g scale into a clean glass bottle, base first:
Vanilla absolute 1.20g; black coffee CO2 extract 1.00g; patchouli essential oil 0.50g; cedarwood essential oil 0.40g; jasmine absolute 0.65g; orange blossom absolute 0.55g; pink pepper CO2 extract 0.15g; ethyl 2-methylbutyrate (pear note) 0.05g.
Add 25.50g perfumer's alcohol (96% ethanol): 30.00g total, 15% fragrance, about 35ml. Top: pear, pink pepper. Heart: jasmine, orange blossom. Base: coffee, vanilla, patchouli, cedar.
Cap, shake 1 minute; if absolutes stay thick, stand in warm (not hot) water 10 minutes, shake again. Label/date. Macerate 3 weeks dark and cool, shaking gently every few days, then rest 1 week. Filter through a coffee filter into a spray bottle if cloudy.
Safety: flammable; keep from heat/flames/children. Patch test one spray inside elbow, wait 24h; stop if red/itchy. Avoid eyes, broken/freshly shaved skin. Do not drink.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
