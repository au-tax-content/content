"""RP-50: What your salary sacrifice actually saves you. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "What your salary sacrifice [[actually]] saves you.", "PAY LESS, LEGALLY", "ink", size=130), 3.0),
    (point(b, 1, "How it [[works]]",
        steps(b, ["PRE-TAX SALARY INTO SUPER", "TAXED AT 15% INSIDE THE FUND", "NOT AT YOUR PERSONAL RATE"], start=0.8),
        "If you earn $80K, your marginal rate is 32% (inc. Medicare). Super cuts that to 15%."), 4.5),
    (point(b, 2, "The [[saving]] on $10K sacrificed",
        big(b, "$1,700", "saved", count_to=1700, pre="$", size=160),
        "17% gap between 32% personal rate and 15% fund tax. On $10K sacrifice: $1,700 stays in your super instead of going to tax."), 4.5),
    (point(b, 3, "The [[catch]]",
        steps(b, ["REDUCES TAKE-HOME PAY", "LOCKED UNTIL RETIREMENT", "CAP: $32,500 TOTAL CONCESSIONAL"], start=0.8),
        "Only suitable if you can manage the lower take-home. Worth modelling before you set it up. 2026–27."), 4.5),
    (end(b, "Legal. 15% instead of 32%. [[Worth]] looking into.", "SAVE + SHARE"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
