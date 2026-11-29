"""RP-44: HELP debt: how the system actually works. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "HELP debt: how the system [[actually]] works.", "EDUCATION", "ink", size=130), 3.0),
    (point(b, 1, "Not standard [[interest]]",
        steps(b, ["INDEXED ANNUALLY TO CPI OR WPI", "WHICHEVER IS LOWER", "NOT A FIXED INTEREST RATE"], start=0.8),
        "HELP debt is indexed on 1 June each year. In recent years this has been higher than expected — it compounds."), 4.5),
    (point(b, 2, "Repayments are [[automatic]]",
        big(b, "$69,528", "threshold", count_to=69528, pre="$", size=130),
        "Above this income, your employer withholds extra. It goes straight to the ATO. 2026–27."), 4.5),
    (point(b, 3, "A pay rise near the threshold [[doesn't hurt]]",
        steps(b, ["REPAYMENT = % OF TOTAL INCOME", "NOT A CLIFF — A SLIDING SCALE"], start=0.8),
        "Moving above the threshold increases repayments gradually — you don't lose money by earning more."), 4.5),
    (end(b, "More income still means more in your pocket — [[always]].", "SAVE + SHARE"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
