"""RT-46: I ranked 6 December tax moves for business owners. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import tier, tier_len, end, render_motion

b = "rt"
ITEMS = [
    ("D", "IGNORING DECEMBER",    "Half the year gone with no plan. Harder to recover by June."),
    ("C", "CHRISTMAS PARTY SPEND","Under $300/person: no FBT. Nice move—not a tax strategy."),
    ("B", "BUYING STUFF TO CLAIM","Spend $1 to save 25–45c. Only right if you needed it anyway."),
    ("A", "PREPAYING EXPENSES",   "Up to 12 months: rent, insurance, subs. Pulls deductions forward."),
    ("A", "CHECKING SUPER CAP",   "Still room under $32,500? Plan contributions before 30 June."),
    ("S", "BOOKING ADVISER NOW",  "One meeting in Dec sets your whole June strategy."),
]
scenes = [
    (tier(b, "I ranked 6 [[December]] tax moves for business owners.", "LEGAL · GENERAL INFO · 2026–27", ITEMS), tier_len(ITEMS)),
    (end(b, "Which one are you [[missing?]]", "SAVE + SEND THIS"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
