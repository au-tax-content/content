"""RT-62: Home-based business: [[what you can claim]]. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "Home-based business: [[what you can claim]]",
        "SOLE TRADERS · ATO GUIDE",
        [
            ("RUNNING EXPENSES", "any home", "extra costs from working at home"),
            ("Business portion only", "", "no private living costs"),
            ("OCCUPANCY: rent, interest, rates", "biz only", "only if it's a place of business"),
            ("Place-of-business test", "", "exclusive use · client visits · not domestic"),
            ("The catch: claiming occupancy", "CGT", "can cost part of your home's CGT exemption"),
            ("Keep records for 5 years", "", ""),
        ],
        head="RETAINED · LEDGER",
        foot="Comment ABN for the free Starter Kit",
        title_size=82,
        row_size=36,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
