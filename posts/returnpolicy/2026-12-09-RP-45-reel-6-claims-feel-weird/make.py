"""RP-45: 6 work claims you're probably not making. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "6 work claims you're [[probably]] not making",
        "CLAIM CHECK · 2026–27",
        [
            ("Union and professional membership fees", "UNION FEES",   "claimable if related to your work"),
            ("Income protection insurance premiums",   "PROTECTION",   "outside super — deductible in year paid"),
            ("Sun protection for outdoor workers",     "SUN PROTECT",  "sunscreen, sunglasses, hats if outdoors"),
            ("Tax agent fee from last year's return",  "TAX AGENT",    "deductible this year if you paid an agent"),
            ("Self-education for your current role",   "STUDY",        "course, textbooks, travel to class"),
            ("Work phone and internet portion",        "PHONE/NET",    "usage log or reasonable estimate required"),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        title_size=86,
        row_size=38,
    ), 10.5),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
