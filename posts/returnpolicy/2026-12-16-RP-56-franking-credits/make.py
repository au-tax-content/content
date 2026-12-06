"""RP-56: Dividends that can actually pay your tax bill. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "[[Dividends]] that can literally pay your tax bill", "FRANKING CREDITS", "mint", size=136), 3.0),
    (point(b, 1, "What [[franking]] means",
           stamp_el(b, "COMPANY TAX ALREADY PAID", start=0.8, size=44),
           "When an Australian company pays a dividend from after-tax profit, it attaches a franking credit — the tax it already paid. The company pays 25% or 30% before dividends leave. 2026–27."), 4.5),
    (point(b, 2, "How it works for [[you]]",
           big(b, "÷ 0.75", "to gross up at 25%"),
           "$750 dividend from a 25%-taxed company → $1,000 gross income → $250 franking credit. At 32.5% bracket: $325 tax minus $250 credit = $75 to pay. The credit does the work."), 4.5),
    (point(b, 3, "In a [[low bracket]]",
           stamp_el(b, "REFUNDABLE", start=0.8, size=58),
           "If the franking credit exceeds your tax liability, the ATO sends back the difference. Fully franked dividends are refundable — this is not a myth. 2026–27."), 4.5),
    (end(b, "Franking credits are company tax [[already paid,]] flowing back to you.", "COMMENT CLAIM FOR THE FREE CLAIM SHEET"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
