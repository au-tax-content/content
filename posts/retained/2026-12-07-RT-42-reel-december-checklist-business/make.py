"""RT-42: 7 things smart business owners do in December. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "7 things smart business owners do in [[December]]",
        "KEEP MORE · 2026–27",
        [
            ("Check your super contributions", "SUPER",     "cap is $32,500 — how much is left?"),
            ("Prepay expenses for next year",  "PREPAY",    "insurance, rent, subs — 12 months ahead"),
            ("File every business receipt",    "RECEIPTS",  "parties, gifts, tools — sort at tax time"),
            ("Review your set-aside amount",   "SET ASIDE", "income grew? bump your percentage now"),
            ("Assess a sub-$20K purchase",     "WRITE-OFF", "use it this year, claim it this year"),
            ("Check your Q2 BAS timing",       "BAS",       "Oct–Dec quarter: due 28 February 2027"),
            ("Book a registered adviser now",  "ADVISER",   "not June — December, while you can act"),
        ],
        head="RETAINED · LEDGER",
        title_size=84,
        row_size=38,
    ), 11.5),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
