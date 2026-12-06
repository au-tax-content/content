"""RP-55: What landlords can deduct on a rental property. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "What [[landlords]] can deduct on a rental property",
        "INVESTMENT PROPERTY · 2026–27",
        [
            ("Loan interest on the investment property", "DEDUCT", ""),
            ("Council rates, strata fees, water charges", "DEDUCT", ""),
            ("Property management fees", "DEDUCT", ""),
            ("Landlord and building insurance", "DEDUCT", ""),
            ("Genuine repairs (not capital improvements)", "DEDUCT", ""),
            ("Depreciation on building + assets", "DEDUCT", "need a schedule · ask a QS"),
            ("Advertising for tenants", "DEDUCT", ""),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        foot="Comment CLAIM for the free Claim Sheet",
        title_size=82,
        row_size=36,
    ), 13.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
