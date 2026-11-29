"""RP-46: I ranked 6 moves employees can make before June 30. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import tier, tier_len, end, render_motion

b = "rp"
ITEMS = [
    ("D", "DOING NOTHING",       "Half the year gone. The gap between earners starts here."),
    ("C", "HOSPITAL COVER",      "MLS kicks in over $105K — 1–1.5% surcharge. Worth checking if borderline."),
    ("B", "$1,000 STANDARD",     "Automatic floor. Useful only if your real deductions are under $1,000."),
    ("A", "ITEMISING DEDUCTIONS","Track and claim everything eligible. Union fees, study, tools, phone."),
    ("A", "CARRY-FORWARD SUPER", "Balance under $500K? Use up to 5 prior years' unused concessional cap."),
    ("S", "SALARY SACRIFICE",    "Pre-tax super: 15% fund rate vs your marginal rate. Set it up now."),
]
scenes = [
    (tier(b, "I ranked 6 moves [[employees]] can make before June 30.", "LEGAL · 2026–27", ITEMS), tier_len(ITEMS)),
    (end(b, "Which one are you [[missing?]]", "SAVE + SEND THIS"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
