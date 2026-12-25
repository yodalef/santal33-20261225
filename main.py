import os

ENTRY = """Santal 33-inspired perfume, 100 g batch
Need: kitchen scale (0.1 g), clean glass jar, dark spray bottle.
Weigh into the jar:
- Perfumer's alcohol (or 190-proof vodka): 78.0 g
- Sandalwood oil: 6.0 g
- Cedarwood oil: 3.0 g
- Ambroxan (10% in alcohol): 4.0 g
- Iris butter (or orris): 1.5 g
- Violet leaf absolute: 0.5 g
- Cardamom oil: 1.0 g
- Leather accord (or diluted birch tar): 1.0 g
- Papyrus oil (or cypriol): 1.0 g
- Dipropylene glycol: 4.0 g
Total: 100.0 g.
Steps: 1) Swirl the oils and ambroxan in the jar until clear. 2) Stir in the glycol, then the alcohol slowly. 3) Seal, date-label, store cool and dark; shake gently daily for a week.
Maceration/curing: rest 4 weeks minimum, 6 for rounder, creamier sandalwood; the green top softens as the leather settles in.
Bottle via funnel; if hazy, chill overnight and coffee-filter.
Patch-test warning: dab a little on your inner wrist first and wait 24 hours. Stop if it itches, burns or reddens; keep off broken skin and out of eyes."""

LIMIT = 1000

def main():
    assert len(ENTRY) <= LIMIT, len(ENTRY)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")

if __name__ == "__main__":
    main()
