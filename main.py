#!/usr/bin/env python3
"""Write a DIY Coco Mademoiselle-inspired perfume recipe to entry.txt."""
import os
from pathlib import Path

RECIPE = """Citrus Rose, After Hours — Coco Mademoiselle-inspired perfume (15 ml)
An original home blend from the public notes, not the commercial formula.

You need: a dark 15 ml spray bottle, pipette, label, 12 ml perfumer's
alcohol (or 190-proof vodka), and the skin-safe oils below.
60 drops is about 3 ml, so this is roughly 20% strength.

Base:  12 drops white musk fragrance oil, 6 vanilla, 4 patchouli, 2 vetiver
Heart: 7 drops rose, 5 jasmine, 6 lychee fragrance oil
Top:   10 drops bergamot FCF, 8 Sicilian/sweet orange

1. Add the base, then the heart, to the bottle. Swirl 10 seconds.
2. Add half the top: 5 bergamot + 4 orange. Pour in the alcohol slowly,
   cap, and shake 30 seconds.
3. Label with the date. Keep dark and cool; shake daily for a week.
4. Day 7: add the remaining 5 bergamot + 4 orange — this split-top trick
   keeps the citrus opening bright instead of fading in the bottle. Shake.
5. Rest another 7 days (14 total). Test on paper first; if the patchouli
   shouts, give it one more week.

No lychee oil? Pear or raspberry fragrance oil works. No white musk?
Use ambrette or a clean-musk fragrance oil. Rose geranium can stand in
for rose, a little greener. Use only skin-safe (IFRA) oils, never
candle-only ones; FCF bergamot avoids sun sensitivity.

Wear 2-3 sprays. Patch-test inside the elbow for 24 hours first; avoid
broken skin and eyes, and keep away from flame. Yield: about 15 ml.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
