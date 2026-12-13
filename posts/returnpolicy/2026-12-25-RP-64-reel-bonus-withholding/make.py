"""RP-64: How tax is withheld from your [[bonus]]. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "How tax is withheld from your [[bonus]]",
        "EMPLOYEES · 2026–27",
        [
            ("Bonuses have their own ATO table", "Schedule 5", ""),
            ("Bonus for one pay period?", "normal", "the regular tax table applies"),
            ("Otherwise: spread over the year", "Method A", "bonus ÷ pay periods, added to pay"),
            ("ATO example: $900 bonus", "$260", "on $1,400/wk · +$104 if you have HELP"),
            ("Withholding is capped at", "47%", "of the bonus"),
            ("It's an estimate", "", "can fall short of your actual tax"),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        foot="Comment CLAIM for the free Claim Sheet",
        title_size=82,
        row_size=36,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
