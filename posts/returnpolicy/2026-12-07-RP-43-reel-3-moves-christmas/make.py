"""RP-43: 3 things smart salary earners do before Christmas. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "3 things smart salary earners do before [[Christmas]].", "PAY LESS, LEGALLY", "yellow", size=130), 3.0),
    (point(b, 1, "Review your salary [[sacrifice]]",
        steps(b, ["6 MONTHS LEFT IN FY", "TALK TO YOUR EMPLOYER NOW", "CAP: $32,500 TOTAL CONCESSIONAL"], start=0.8),
        "Pre-tax super: taxed at 15% instead of your marginal rate. Best set up now — not June. 2026–27."), 4.5),
    (point(b, 2, "Start a [[December receipts]] folder",
        steps(b, ["WORK TOOLS & EQUIPMENT", "WORK-RELATED GIFTS", "PROFESSIONAL DEVELOPMENT"], start=0.8),
        "Christmas period: easy to lose receipts. A folder now saves you at tax time."), 4.5),
    (point(b, 3, "Review your [[withholding]]",
        steps(b, ["CHECK LAST YEAR'S NOTICE", "TOO LITTLE? ATO BILL IN JULY", "ADJUST WITH A WITHHELD VARIATION"], start=0.8),
        "If your circumstances changed this year, your PAYG withholding may not match what you'll owe."), 4.5),
    (end(b, "[[December]] planning beats [[June]] panic.", "SAVE + SHARE"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
