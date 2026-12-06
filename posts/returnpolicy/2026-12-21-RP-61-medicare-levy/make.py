"""RP-61: Medicare levy — the 2% that sits on top of income tax. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "Medicare levy: the [[2%]] that sits on top of income tax", "MEDICARE", "ink", size=130), 3.0),
    (point(b, 1, "[[2% of taxable income]] for most people",
           big(b, "2%", "on taxable income"),
           "If your taxable income is above the low-income threshold ($26,000 approx), you pay 2% on top of your regular income tax. It's collected with your tax — no separate payment. 2026–27."), 4.5),
    (point(b, 2, "Some pay [[extra]] — the Medicare Levy Surcharge",
           big(b, "$105K+", "singles · no hospital cover"),
           "Singles earning over $105,000 without private hospital cover pay an extra 1%–1.5% MLS on top of the 2%. At $105K–$140K: +1%. $140K–$180K: +1.25%. Over $180K: +1.5%. Fix: private hospital cover. 2026–27."), 4.5),
    (point(b, 3, "Some pay [[less or nothing]]",
           steps(b, ["Under the low-income threshold: reduced or nil", "Seniors and pensioners: higher phase-in threshold", "Certain exemptions: some veterans, some foreign residents"], start=0.8),
           "The low-income reduction reduces the levy progressively as income rises from the threshold. At very low incomes you pay nothing. 2026–27."), 4.5),
    (end(b, "[[2% Medicare,]] plus up to 1.5% more if you skip hospital cover.", "COMMENT CLAIM FOR THE FREE CLAIM SHEET"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
