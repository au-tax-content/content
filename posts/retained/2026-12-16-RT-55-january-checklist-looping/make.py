"""RT-55: What to do in January as a business owner. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "What to do in [[January]] as a business owner",
        "2026–27",
        [
            ("Check super contributions to date", "$32,500 cap", "use it before 30 June"),
            ("Review P&L — are you ahead of PAYG estimates?", "→", "adjust if needed"),
            ("Q2 BAS due", "28 FEB", "Oct–Dec quarter · GST registered"),
            ("Check invoices and receipts are recorded", "→", "deductions need written evidence"),
            ("Employer super: paid each payday?", "PAYDAY SUPER", "must reach fund within 7 business days"),
        ],
        head="RETAINED · LEDGER",
        foot="Comment ABN for the free Starter Kit",
        title_size=84,
        row_size=38,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
