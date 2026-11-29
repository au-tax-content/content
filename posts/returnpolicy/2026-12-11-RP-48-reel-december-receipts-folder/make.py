"""RP-48: December receipts folder: 6 things to file away now. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "December receipts folder: 6 things to [[file away]] now",
        "CLAIM CHECK · 2026–27",
        [
            ("Work tools and equipment",        "TOOLS",       "if you bought it, used it for work, keep the receipt"),
            ("Uniform or protective clothing",  "CLOTHING",    "branded, protective or occupation-specific only"),
            ("Professional development",        "STUDY",       "conference, course, textbook for your current role"),
            ("Work-related books or software",  "RESOURCES",   "reference materials used to earn income"),
            ("Income protection premium",       "PROTECTION",  "if paid outside super, deductible this year"),
            ("Last year's tax agent fee",       "TAX AGENT",   "deductible in the year you paid it — 2025–26 fee now"),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        title_size=78,
        row_size=38,
    ), 10.5),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
