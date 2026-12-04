"""RP-47: What the ATO already knows before you lodge. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "What the ATO [[already knows]] before you lodge",
        "DATA MATCHING · 2026",
        [
            ('Your wages', 'STP', 'from your employer, every pay'),
            ('Bank interest', 'BANKS', 'pre-filled for you'),
            ('Share sales', 'REGISTRIES', 'from share registries'),
            ('Crypto buys and sells', 'EXCHANGES', 'reported by exchanges'),
            ('Rideshare and short stays', 'PLATFORMS', 'the platforms report it'),
            ('Property sales', 'LAND TITLES', 'from state land titles offices'),
            ('Government payments', 'PAYMENTS', 'pensions and benefits'),
            ('Rental bonds', 'BONDS', 'from state bond authorities'),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        foot="Save this before you lodge",
        title_size=80,
        row_size=38,
    ), 12.5),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
