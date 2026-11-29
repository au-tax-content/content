"""RT-49: Should I become a company? The honest answer. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "Should I [[become]] a company? The honest answer.", "STRUCTURE", "navy", size=130), 3.0),
    (point(b, 1, "When it [[makes sense]]",
        steps(b, ["PROFIT CONSISTENTLY OVER $100K", "REINVESTING IN THE BUSINESS", "LONG-TERM PLAN IN PLACE"], start=0.8),
        "Company rate 25% vs sole trader up to 45%. Gap grows with profit. 2026–27."), 4.5),
    (point(b, 2, "What it [[costs]]",
        steps(b, ["SETUP: $1,000–$3,000+", "ASIC FEE: ~$310/YEAR", "EXTRA ACCOUNTING EVERY YEAR"], start=0.8),
        "More complexity, more reporting, more cost. Only worthwhile if the tax saving exceeds these ongoing costs."), 4.5),
    (point(b, 3, "Get [[advice]] first",
        stamp_el(b, "REGISTERED ADVISER", start=0.8, size=50),
        "Company structure is hard to undo. Worth paying a registered adviser to model the numbers before you switch."), 4.5),
    (end(b, "The structure follows the [[strategy]], not the other way around.", "SAVE THIS"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
