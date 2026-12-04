"""RT-47: What the ATO already sees about your business. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "What the ATO [[already sees]] about your business",
        "DATA MATCHING · 2026",
        [
            ('Card payments', 'TERMINALS', 'from your terminal provider'),
            ('Online sales totals', 'PLATFORMS', 'from online selling platforms'),
            ('Rideshare trips', 'RIDESHARE', 'reported by the platforms'),
            ('Contractor payments', 'TPAR', 'reported by the business that paid you'),
            ('Grants and gov payments', 'GRANTS', 'also reported through TPAR'),
            ('Vehicles bought or sold', 'REGO', 'via state registries'),
            ('Foreign income', 'OVERSEAS', 'AUSTRAC and treaty partners'),
        ],
        head="RETAINED · LEDGER",
        foot="Save this · keep records that match",
        title_size=80,
        row_size=38,
    ), 11.5),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
