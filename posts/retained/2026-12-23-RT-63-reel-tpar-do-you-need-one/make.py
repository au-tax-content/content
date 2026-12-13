"""RT-63: Do you need to lodge a [[TPAR]]?. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import listloop, render_motion

b = "rt"
scenes = [
    (listloop(b,
        "Do you need to lodge a [[TPAR]]?",
        "CONTRACTORS · ATO GUIDE",
        [
            ("Pay contractors for these services?", "5 types", "building · cleaning · courier · IT · security"),
            ("Services only part of your income?", "10%+", "of business income → lodge"),
            ("Report each contractor", "name · ABN", "address · gross paid · GST · tax withheld"),
            ("Amounts in whole dollars", "", ""),
            ("Due every year", "28 Aug", "for the financial year just ended"),
            ("Keep during the year", "records", "name · address · ABN · amount paid"),
        ],
        head="RETAINED · LEDGER",
        foot="Comment ABN for the free Starter Kit",
        title_size=82,
        row_size=36,
    ), 12.0),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
