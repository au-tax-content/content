"""RT-52: 2 ways to claim your car on an ABN. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "[[2 ways]] to claim your car on an ABN",
        "SOLE TRADERS · 2026–27",
        [
            ("LOGBOOK METHOD", "actual costs", "work ÷ total km × all car costs"),
            ("Keep a 12-week logbook", "→", "represents the full year"),
            ("Claimable: fuel, rego, loan interest, insurance, depreciation", "", ""),
            ("CENTS PER KM", "91¢/km", "max 5,000 km · no logbook needed"),
            ("Counts: client visits · different workplaces · collect supplies", "", ""),
            ("Not claimable: home-to-work commute", "✕", ""),
        ],
        head="RETAINED · LEDGER",
        foot="Comment ABN for the free Starter Kit",
        title_size=86,
        row_size=36,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
