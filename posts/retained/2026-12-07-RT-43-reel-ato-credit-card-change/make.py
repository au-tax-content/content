"""RT-43: 3 legal moves that cut your December tax bill. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "3 legal moves that cut your [[December]] tax bill.", "KEEP MORE", "green", size=130), 3.0),
    (point(b, 1, "[[Prepay]] expenses now",
        steps(b, ["RENT", "INSURANCE", "SUBSCRIPTIONS"], start=0.8),
        "Up to 12 months ahead. Deduction lands this year — 2026–27."), 4.5),
    (point(b, 2, "Max out your [[super]] cap",
        big(b, "$32,500", "cap", count_to=32500, pre="$", size=160),
        "Contributions taxed at 15% — not your personal rate. Check how much room you have left."), 4.5),
    (point(b, 3, "Write off that sub-[[$20K]] purchase",
        steps(b, ["USE IT THIS YEAR", "CLAIM IT THIS YEAR"], start=0.8),
        "Instant write-off: <$20,000 per asset, turnover under $10M. 2026–27."), 4.5),
    (end(b, "All three work best with a [[registered adviser]] checking your numbers.", "SAVE + SHARE"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
