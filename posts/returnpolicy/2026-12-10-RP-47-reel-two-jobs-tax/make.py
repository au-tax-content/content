"""RP-47: What actually happens when you have two jobs. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "What actually happens when you have [[two jobs]].", "PAY LESS, LEGALLY", "mint", size=130), 3.0),
    (point(b, 1, "One [[tax-free threshold]]",
        steps(b, ["CLAIM IT ON YOUR MAIN JOB", "SECOND JOB: TAXED FROM DOLLAR ONE", "AT YOUR PERSONAL MARGINAL RATE"], start=0.8),
        "You can only claim the tax-free threshold with one employer at a time."), 4.5),
    (point(b, 2, "Withholding won't [[add up]]",
        steps(b, ["EACH EMPLOYER WITHHOLDS SEPARATELY", "COMBINED INCOME MAY BE IN HIGHER BRACKET", "BILL OR REFUND AT TAX TIME"], start=0.8),
        "If total income pushes you into a higher bracket, you may owe more than withheld."), 4.5),
    (point(b, 3, "How to [[fix it]]",
        steps(b, ["CLAIM THRESHOLD ON MAIN JOB ONLY", "ASK SECOND EMPLOYER FOR EXTRA WITHHOLDING", "OR SET ASIDE % YOURSELF"], start=0.8),
        "A PAYG withholding variation (ATO form) can adjust how much is withheld. No surprise bill in July."), 4.5),
    (end(b, "Two jobs shouldn't mean a [[tax surprise]] in July.", "SAVE + SHARE"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
