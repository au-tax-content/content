"""RT-64: Own a trust? One date matters: [[30 June]]. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "Own a trust? One date matters: [[30 June]]",
        "TRUSTS · ATO GUIDE",
        [
            ("Trustee resolution", "30 June", "or earlier if the deed says so"),
            ("Make a beneficiary entitled", "income", "to the trust income by that date"),
            ("Nobody entitled by 30 June?", "trustee", "trustee assessed, may be top rate"),
            ("Capital gains to beneficiaries", "31 Aug", "record within 2 months of year end"),
            ("Check the trust deed first", "", ""),
            ("New minimum tax on trusts", "not 26–27", "stage one is law, starts later"),
        ],
        head="RETAINED · LEDGER",
        foot="Worth a registered adviser. Save this for 30 June",
        title_size=82,
        row_size=36,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
