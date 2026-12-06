"""RT-60: Going into business with someone? Here's how the tax works. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "Going into business with someone? Here's how the [[tax works]].", "PARTNERSHIP", "navy", size=124), 3.0),
    (point(b, 1, "The partnership [[doesn't pay tax]]",
           stamp_el(b, "FLOW-THROUGH ENTITY", start=0.8, size=50),
           "A partnership lodges its own tax return but pays no tax itself. Profit and loss flow through to each partner in proportion to their share, and each partner pays tax at their own marginal rate. 2026–27."), 4.5),
    (point(b, 2, "Partners [[can't pay themselves]] a wage",
           big(b, "$0", "drawings aren't deductible"),
           "Just like a sole trader, your share of partnership profit is not reduced by paying yourself. Partner salaries are only deductible if specifically allowed in your partnership deed and arm's length. 2026–27."), 4.5),
    (point(b, 3, "What you [[need]]",
           steps(b, ["Partnership deed (who gets what, decisions, exit)", "Joint ABN and business bank account", "Separate partnership tax return each year"], start=0.8),
           "Without a deed, state law decides how disputes are resolved — often 50/50 regardless of contribution. Worth paying an adviser to set up properly before you start."), 4.5),
    (end(b, "[[Partnerships are simple]] to start, complex if you skip the paperwork.", "COMMENT ABN FOR THE FREE STARTER KIT"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
