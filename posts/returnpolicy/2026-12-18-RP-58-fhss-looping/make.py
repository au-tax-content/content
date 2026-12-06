"""RP-58: FHSS — use super to save for your first home. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "[[FHSS:]] use super to save for your first home",
        "FIRST HOME BUYERS · 2026–27",
        [
            ("Voluntary contributions counted", "$15,000/yr", "concessional or non-concessional"),
            ("Total cap across all years", "$50,000", "both types of contributions"),
            ("Tax benefit", "→", "taxed at 15% in fund, not your marginal rate"),
            ("Apply to ATO BEFORE signing a contract", "", "request a determination first"),
            ("Eligibility: never owned residential property in Australia", "", ""),
            ("Must intend to live in it 6+ months in first 12 months", "", ""),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        foot="Comment CLAIM for the free Claim Sheet",
        title_size=86,
        row_size=36,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
