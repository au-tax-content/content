"""RT-42: How much to set aside for tax on an ABN. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "How much to [[set aside]] for tax on an ABN",
        "SOLE TRADERS · 2026–27",
        [
            ('$40K profit', '9%', 'set aside about $3,547'),
            ('$60K profit', '15%', 'set aside about $8,720'),
            ('$80K profit', '19%', 'set aside about $15,120'),
            ('$100K profit', '22%', 'set aside about $21,520'),
            ('$120K profit', '23%', 'set aside about $27,920'),
            ('$150K profit', '26%', 'set aside about $38,570'),
        ],
        head="RETAINED · LEDGER",
        foot="Comment ABN for the free Starter Kit",
        title_size=80,
        row_size=38,
    ), 12.0),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
