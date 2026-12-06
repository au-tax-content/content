"""RT-53: What actually reduces your tax as a sole trader. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "What [[actually]] reduces your tax as a sole trader", "PAY LESS LEGALLY", "navy", size=132), 3.0),
    (point(b, 1, "You can't pay yourself a [[wage]]",
           big(b, "$0", "drawings aren't deductible"),
           "Your drawings are not an expense. The ATO treats your whole profit as your income, not what you transfer to your personal account. 2026–27."), 4.5),
    (point(b, 2, "Max your [[super]] first",
           big(b, "$32,500", "concessional cap 2026–27"),
           "Personal contributions are deductible at your marginal rate — up to 45% — and taxed at only 15% in the fund. The gap is real money."), 4.5),
    (point(b, 3, "Prepay expenses [[before June]]",
           stamp_el(b, "12-MONTH RULE", start=0.8, size=52),
           "Pay next year's insurance, subscriptions or rent before 30 June. Deductible this year if the service ends within 12 months. Turnover under $10M. 2026–27."), 4.5),
    (end(b, "Sole trader tax planning starts [[months before June,]] not on 30 June.", "COMMENT ABN FOR THE FREE STARTER KIT"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
