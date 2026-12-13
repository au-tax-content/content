"""RP-63: Donations: [[what you can claim]]. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "Donations: [[what you can claim]]",
        "ATO GUIDE · 2025–26 RULES",
        [
            ("Voluntary gift to a DGR charity", "✓", "keep the receipt"),
            ("Not sure it's a DGR?", "check", "look it up on ABN Lookup"),
            ("Bucket collection", "up to $10", "a year, no receipt needed"),
            ("Raffle ticket or charity dinner", "✕", "you got something in return"),
            ("Crowdfunding page", "✕", "unless it's a registered DGR"),
            ("Donation via salary sacrifice", "✕", ""),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        foot="Comment CLAIM for the free Claim Sheet",
        title_size=82,
        row_size=36,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
