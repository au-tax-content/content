"""RT-58: Super moves to make before 30 June. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "Super moves to make [[before 30 June]]",
        "BUSINESS OWNERS · 2026–27",
        [
            ("Personal concessional contribution", "$32,500 cap", "deductible · notify fund by lodgment"),
            ("Catch-up unused caps if balance < $500K", "up to 5 years", "oldest caps used first"),
            ("Employer super: must be PAID to fund", "→", "not just accrued · counts toward deduction"),
            ("Check carry-forward eligibility", "→", "balance under $500K at prior 30 June"),
            ("Review salary sacrifice amounts", "→", "ensure within concessional cap"),
        ],
        head="RETAINED · LEDGER",
        foot="Comment ABN for the free Starter Kit",
        title_size=86,
        row_size=38,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
