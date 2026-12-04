"""RP-42: 8 things you can't claim at tax time. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "8 things you [[can't]] claim at tax time",
        "EMPLOYEES · 2026–27",
        [
            ('Trips from home to work', 'COMMUTE', 'normal trips, even long ones'),
            ('Everyday clothes', 'CLOTHES', 'even if your job requires them'),
            ('Haircuts and grooming', 'GROOMING', 'cosmetics too'),
            ('Food in normal work hours', 'FOOD', 'coffee and lunch included'),
            ('Childcare and fines', 'PRIVATE', 'private costs, not work costs'),
            ('Flu shots', 'VACCINES', 'even if your job requires them'),
            ('Phone just for rosters', 'PHONE', "checking shifts isn't work use"),
            ('Anything paid back to you', 'REIMBURSED', "if your employer paid, you can't"),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        foot="Comment CLAIM for what you CAN claim",
        title_size=80,
        row_size=38,
    ), 13.0),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
