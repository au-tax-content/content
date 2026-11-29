"""RT-48: What $1 of deduction saves you at each tax bracket. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import ladder, render_motion

b = "rt"
scenes = [
    (ladder(b,
        "What [[$1]] of deduction saves at each tax bracket",
        "SOLE TRADERS · 2026–27 · INC. MEDICARE LEVY",
        [
            ("Income $18K–$45K",   21, "19c income tax + 2c Medicare levy"),
            ("Income $45K–$135K",  32, "30c income tax + 2c Medicare levy"),
            ("Income $135K–$190K", 39, "37c income tax + 2c Medicare levy"),
            ("Income over $190K",  47, "45c income tax + 2c Medicare levy"),
        ],
        "Every $1 of genuine business deduction saves this many cents. Worth more the higher your income.",
        pre="",
        post="c",
        title_size=80,
    ), 10.0),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
