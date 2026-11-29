"""RP-49: The $500 gift from the government most super accounts miss. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "The [[government]] will put $500 into your super. Most people miss it.", "PAY LESS, LEGALLY", "yellow", size=116), 3.0),
    (point(b, 1, "How the [[co-contribution]] works",
        big(b, "$500", "max", count_to=500, pre="$", size=160),
        "50 cents for every $1 of after-tax super you contribute. Max $500 per year. 2026–27."), 4.5),
    (point(b, 2, "Who [[qualifies]]",
        steps(b, ["INCOME UNDER $64,293", "PHASES OUT FROM $49,293", "AT LEAST 10% FROM WORK OR BUSINESS"], start=0.8),
        "Must have an eligible super fund and lodge a tax return. 2026–27 thresholds."), 4.5),
    (point(b, 3, "The [[catch]]",
        steps(b, ["AFTER-TAX MONEY (NON-CONCESSIONAL)", "ADDED AFTER YOU LODGE YOUR RETURN", "SUPER IS LOCKED UNTIL RETIREMENT"], start=0.8),
        "It's free money into your super — but it stays in super. The ATO adds it automatically after you lodge."), 4.5),
    (end(b, "[[$500]] from the government. All you have to do is contribute.", "SAVE + SHARE"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
