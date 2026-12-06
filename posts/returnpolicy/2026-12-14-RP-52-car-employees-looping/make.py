"""RP-52: 2 ways to claim your car as an employee. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "[[2 ways]] to claim your car as an employee",
        "EMPLOYEES · 2026–27",
        [
            ("CENTS PER KM", "91¢/km", "max 5,000 km · no logbook needed"),
            ("LOGBOOK METHOD", "actual %", "12-week logbook · all car costs"),
            ("Counts: travelling between workplaces", "", ""),
            ("Counts: carrying bulky tools with no secure storage at work", "", ""),
            ("Counts: required to attend different work sites", "", ""),
            ("NOT claimable: ordinary home-to-work commute", "✕", ""),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        foot="Comment CLAIM for the free Claim Sheet",
        title_size=82,
        row_size=36,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
