"""RT-45: First year on an ABN: do these 8 things. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "First year on an [[ABN]]: do these 8 things",
        "NEW SOLE TRADERS · 2026–27",
        [
            ('Open a business bank account', 'BANK', 'business money in, business money out'),
            ('Keep records for 5 years', 'RECORDS', 'receipts, invoices, bank statements'),
            ('Set aside tax from every job', 'SET ASIDE', 'nobody withholds tax for you'),
            ('GST at $75K turnover', 'GST', 'register within 21 days of reaching it'),
            ('Lodge BAS on time', 'BAS', 'Oct–Dec quarter due 28 Feb 2027'),
            ('Watch for PAYG instalments', 'PAYG', 'they can start after your first return'),
            ('Personal super can be deductible', 'SUPER', 'notice of intent to your fund first'),
            ('Assets under $20K', 'WRITE-OFF', 'written off at once · turnover < $10M'),
        ],
        head="RETAINED · LEDGER",
        foot="Comment ABN for the free Starter Kit",
        title_size=80,
        row_size=38,
    ), 13.0),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
