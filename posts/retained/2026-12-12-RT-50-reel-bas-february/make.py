"""RT-50: Oct-Dec BAS is due 28 February 2027. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "Oct–Dec [[BAS]] is due 28 February 2027. Here's what goes in it.", "BAS", "green", size=118), 3.0),
    (point(b, 1, "[[GST]] net amount",
        steps(b, ["GST COLLECTED FROM CUSTOMERS", "MINUS GST CREDITS YOU PAID", "= WHAT YOU OWE OR GET BACK"], start=0.8),
        "Only if registered for GST. Threshold: $75,000 turnover."), 4.5),
    (point(b, 2, "[[PAYG]] withholding",
        steps(b, ["EMPLOYEES? REPORT TAX WITHHELD", "PAID TO ATO THROUGHOUT QUARTER"], start=0.8),
        "If you have employees or directors on payroll. Report amounts withheld from wages."), 4.5),
    (point(b, 3, "[[PAYG]] instalments",
        steps(b, ["ATO MAY REQUIRE QUARTERLY PREPAYS", "AGAINST YOUR INCOME TAX BILL"], start=0.8),
        "If the ATO has set a PAYG instalment rate, it goes in the BAS too."), 4.5),
    (end(b, "Lodge early. Pay on time. [[No surprises]].", "SAVE + SHARE"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
