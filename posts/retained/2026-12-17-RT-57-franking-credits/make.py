"""RT-57: How franking credits flow from your company back to you. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "How [[franking credits]] flow from your company back to you", "COMPANY TAX", "navy", size=118), 3.0),
    (point(b, 1, "Company pays [[25% tax]] first",
           big(b, "25%", "base rate entity"),
           "A company with turnover under $50M (and passive income at most 80% of assessable income) pays 25% tax. It can then attach a franking credit to dividends paid to shareholders. 2026–27."), 4.5),
    (point(b, 2, "You include the [[grossed-up]] amount",
           big(b, "÷ 0.75", "to gross up"),
           "$750 dividend → $1,000 gross income → $250 franking credit → offset your personal tax. At 37% bracket: $370 tax minus $250 credit = $120 net. At 45%: $450 minus $250 = $200."), 4.5),
    (point(b, 3, "If credits [[exceed]] your tax",
           stamp_el(b, "REFUNDABLE", start=0.8, size=60),
           "Franking credits are refundable. If your personal tax on the grossed-up dividend is less than the credit, you get the difference back from the ATO. 2026–27."), 4.5),
    (end(b, "Franking makes company tax [[flow through]] to you as a credit.", "COMMENT ABN FOR THE FREE STARTER KIT"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
