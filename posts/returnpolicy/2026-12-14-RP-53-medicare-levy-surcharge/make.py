"""RP-53: Medicare levy surcharge — the threshold that costs you 1%. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "The [[extra 1%]] on your tax bill most people don't see coming", "MEDICARE LEVY SURCHARGE", "ink", size=128), 3.0),
    (point(b, 1, "What [[triggers]] it",
           big(b, "$105,000", "singles · 2026–27"),
           "If your income for surcharge purposes is over $105,000 (singles) or $210,000 (families) and you don't hold private hospital cover, you pay the MLS on top of the standard 2% Medicare levy."), 4.5),
    (point(b, 2, "Three [[rates]]",
           steps(b, ["1.0% — $105,001 to $140,000", "1.25% — $140,001 to $180,000", "1.5% — above $180,001"], start=0.8),
           "The rate applies to your whole income for surcharge purposes — not just the slice above each threshold. 2026–27."), 4.5),
    (point(b, 3, "The [[fix]]",
           stamp_el(b, "PRIVATE HOSPITAL COVER", start=0.8, size=46),
           "Appropriate hospital cover from a registered health insurer removes the MLS entirely. The annual premium may be less than the surcharge. Check before 30 June."), 4.5),
    (end(b, "At $110,000, the MLS costs you at least [[an extra $1,100.]]", "COMMENT CLAIM FOR THE FREE CLAIM SHEET"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
