"""RP-48: Your tax rate drops again on 1 July 2027. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "Your tax rate [[drops again]] on 1 July 2027",
        "ALREADY LAW · ATO",
        [
            ('2025–26', '16c', 'per $1 from $18,201 to $45,000'),
            ('2026–27', '15c', 'per $1 from $18,201 to $45,000'),
            ('2027–28', '14c', "it's law, says the ATO"),
            ('Earn over $45K?', 'YOU TOO', 'you still get the cut on that slice'),
            ('Worth up to $268 a year', 'EACH STEP', '1c on $26,800 of income'),
        ],
        head="RETURN POLICY · TAX NEWS",
        foot="Follow so the next change doesn't surprise you",
        title_size=80,
        row_size=38,
    ), 10.5),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
