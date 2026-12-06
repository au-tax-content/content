"""RP-60: What happens to shares at tax time. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "What happens to [[shares]] at tax time", "SHARES + CGT", "ink", size=148), 3.0),
    (point(b, 1, "Dividends = [[income]] (include the franking)",
           stamp_el(b, "GROSS UP YOUR DIVIDEND", start=0.8, size=46),
           "Dividends are assessable income. If the company already paid tax (franking), you include the grossed-up amount and claim the credit against your own tax. Don't miss the credit — it can be refunded. 2026–27."), 4.5),
    (point(b, 2, "Selling = [[CGT]]",
           big(b, "50% OFF", "12-month discount"),
           "Capital gain = proceeds minus cost base. Hold shares for 12+ months as an individual or trust: 50% discount applies, so only half the gain is taxed at your marginal rate. Under 12 months: full gain. 2026–27."), 4.5),
    (point(b, 3, "[[Law change]] coming: July 2027",
           stamp_el(b, "COST-BASE INDEXATION RETURNING", start=0.8, size=40),
           "From 1 July 2027, individuals can choose to index their cost base by CPI instead of the 50% discount — whichever gives the lower gain. For long-held assets in a high-inflation period, indexation may win."), 4.5),
    (end(b, "[[Hold over 12 months.]] Include the franking. Know the 2027 change.", "COMMENT CLAIM FOR THE FREE CLAIM SHEET"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
