"""RT-56: What happens to business assets over $20,000. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "What happens to business assets that cost [[over $20,000]]", "DEPRECIATION", "brass", size=130), 3.0),
    (point(b, 1, "[[Instant write-off]] under $20,000",
           big(b, "$19,999", "claim in full · same year"),
           "Businesses with turnover under $10M write off assets costing under $20,000 in the year they're first used or installed. Permanent from 1 July 2026. 2026–27."), 4.5),
    (point(b, 2, "$20,000+ goes to the [[small business pool]]",
           big(b, "15% / 30%", "year 1 / year 2+"),
           "15% deduction in year one (even part-year), then 30% each year on the declining balance. If the pool balance falls under $20,000 at year end, you can deduct the whole lot. 2026–27."), 4.5),
    (point(b, 3, "What [[doesn't]] qualify",
           steps(b, ["Not used or installed in the year", "Horticultural plants and in-house software have separate rules", "Assets not used for a business purpose"], start=0.8),
           "The asset must be used or installed ready for use in the same income year you claim. 2026–27."), 4.5),
    (end(b, "Under $20K: [[write off this year.]] Over $20K: pool it and depreciate.", "COMMENT ABN FOR THE FREE STARTER KIT"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
