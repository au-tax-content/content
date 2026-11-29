"""RT-44: Two businesses. Same profit. Different tax. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "Two businesses. Same $100K profit. One pays $5,500 [[more]] tax.", "KEEP MORE", "navy", size=118), 3.0),
    (point(b, 1, "Owner A: does [[nothing]]",
        big(b, "$21,520", "total tax", count_to=21520, pre="$", size=140),
        "Income tax $19,520 + Medicare levy $2,000. No planning."), 4.5),
    (point(b, 2, "Owner B: max [[super]] contribution",
        big(b, "$15,995", "total tax", count_to=15995, pre="$", size=140),
        "$32,500 into super taxed at 15%. Income tax lower — gap is ~$5,500. 2026–27."), 4.5),
    (point(b, 3, "The [[catch]]",
        steps(b, ["SUPER IS LOCKED", "REDUCES TAKE-HOME", "GET ADVICE FIRST"], start=0.8),
        "Super contributions are preserved until retirement. Worth it for many — not for everyone. Talk to a registered adviser."), 4.5),
    (end(b, "The gap isn't luck — it's [[planning]].", "SAVE THIS"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
