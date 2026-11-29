"""RT-45: 10 things your accountant does that you don't see. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "10 things your accountant does that you [[don't]] see",
        "SMALL BUSINESS · GENERAL",
        [
            ("Reconcile every bank transaction",  "RECONCILE",  "every dollar matched to a business record"),
            ("Review all your GST codes",          "GST",        "wrong code means wrong BAS — ATO notices"),
            ("Calculate tax to set aside",         "SET ASIDE",  "so the June bill doesn't hurt"),
            ("Check super is paid on time",        "SG",         "12% — late means interest and penalties"),
            ("Find expenses you haven't claimed",  "DEDUCTIONS", "home office, tools, subscriptions, training"),
            ("Track your super cap position",      "SUPER",      "cap is $32,500 — plan before 30 June"),
            ("Review your business structure",     "STRUCTURE",  "sole trader, company, trust — annual review"),
            ("Spot ATO risk patterns early",       "ATO RISK",   "some industries watched more closely"),
            ("Reconcile everything for lodgement", "LODGE",      "depreciation, final numbers, all matched"),
            ("Plan next year before it starts",    "STRATEGY",   "June deadline is 6 months away right now"),
        ],
        head="RETAINED · LEDGER",
        title_size=78,
        row_size=36,
    ), 15.0),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
