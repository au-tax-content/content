"""RP-51: New year money reset: 3 things to set up in January. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "New year money reset: 3 things to set up in [[January]].", "PAY LESS, LEGALLY", "mint", size=120), 3.0),
    (point(b, 1, "Set up a [[receipts]] folder",
        steps(b, ["6 MONTHS LEFT UNTIL 30 JUNE", "PHOTO EVERY WORK RECEIPT", "TAX TIME TAKES MINUTES NOT HOURS"], start=0.8),
        "One folder in your phone. Work tools, uniforms, study, phone — whatever applies to you."), 4.5),
    (point(b, 2, "Review your [[PAYG withholding]]",
        steps(b, ["DID INCOME CHANGE THIS YEAR?", "SECOND JOB? SIDE INCOME?", "ASK HR TO ADJUST WITHHOLDING"], start=0.8),
        "If your circumstances changed, adjust now. Saves a July tax bill — or gets you a bigger refund sooner."), 4.5),
    (point(b, 3, "Find your [[lost super]]",
        big(b, "$21B+", "unclaimed", size=140),
        "About 4 million Australians held 2+ super accounts at 30 June 2026. Find and consolidate at MyGov."), 4.5),
    (end(b, "[[January]] is the best time to set up for June.", "SAVE + SHARE"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
