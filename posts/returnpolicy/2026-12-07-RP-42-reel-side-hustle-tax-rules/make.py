"""RP-42: 10 side hustle tax rules every earner should know. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "10 side hustle tax rules you [[need]] to know",
        "GENERAL INFO · 2026–27",
        [
            ("Taxable from dollar one",          "INCOME",    "no tax-free threshold on a second source of income"),
            ("Register for GST at $75K",         "GST",       "threshold is annual turnover — not profit"),
            ("Platforms report you to ATO",      "SERR",      "Airbnb, Uber, Airtasker — data-matched"),
            ("Deduct genuine expenses",          "DEDUCTIONS","portion of phone, internet, supplies, platform fees"),
            ("Taxed at your personal rate",      "TAX RATE",  "added on top of your salary or other income"),
            ("Super is voluntary",               "SUPER",     "sole trader — you choose what to contribute"),
            ("Keep records for 5 years",         "RECORDS",   "invoices, receipts, bank statements"),
            ("BAS if GST-registered",            "BAS",       "quarterly or annual, depending on your turnover"),
            ("Don't hide cash income",           "ATO",       "data matching and tip-offs — not worth the risk"),
            ("SBIO offsets up to $1,000",        "OFFSET",    "if turnover under $5M — sole traders and partners"),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        title_size=78,
        row_size=36,
    ), 15.0),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
