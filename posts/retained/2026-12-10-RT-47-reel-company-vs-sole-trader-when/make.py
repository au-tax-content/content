"""RT-47: What changes when you go from sole trader to company. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "Going from sole trader to [[company]]? Here's what actually changes.", "STRUCTURE", "green", size=116), 3.0),
    (point(b, 1, "Tax rate: [[25%]] instead of up to 45%",
        steps(b, ["SOLE TRADER: 0–45% (PERSONAL RATE)", "BASE RATE COMPANY: 25%"], start=0.8),
        "Only for retained profit in the company. 2026–27, turnover under $50M."), 4.5),
    (point(b, 2, "How you [[pay yourself]] changes",
        steps(b, ["SALARY: PAYG, SUPER REQUIRED", "DIVIDENDS: AFTER COMPANY TAX"], start=0.8),
        "More options — but also more paperwork, ASIC fees, and annual obligations."), 4.5),
    (point(b, 3, "The [[catch]]",
        stamp_el(b, "REGISTERED ADVISER REQUIRED", start=0.8, size=40),
        "Setup costs, ongoing fees, more complex tax. Worth paying a registered adviser to set up properly before switching."), 4.5),
    (end(b, "Right for some. [[Wrong]] for others.", "SAVE + SEND THIS"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
