"""RP-62: [[Negative gearing]] changes on 1 July 2027. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rp"
scenes = [
    (listloop(b,
        "[[Negative gearing]] changes on 1 July 2027",
        "ATO UPDATE · RENTAL PROPERTY",
        [
            ("Rental loss rules change", "1 Jul 2027", "announced in the 2026–27 Budget"),
            ("2026–27: nothing changes", "✓", "losses still reduce your other income"),
            ("Bought before 7:30pm, 12 May 2026", "keeps it", "deduct losses until you sell it"),
            ("Established, bought after that", "limited", "loss deductions end 1 Jul 2027"),
            ("Limited losses are quarantined", "", "only offset rental income or gains"),
            ("New residential properties", "not caught", "losses still deductible until sold"),
        ],
        head="RETURN POLICY · CLAIM CHECK",
        foot="Some details aren't law yet. Comment CLAIM for the free Claim Sheet",
        title_size=82,
        row_size=36,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
