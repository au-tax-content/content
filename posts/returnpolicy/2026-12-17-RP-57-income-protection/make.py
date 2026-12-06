"""RP-57: Income protection insurance — deductible or not? Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "Income protection insurance — [[deductible or not?]]", "INSURANCE", "ink", size=130), 3.0),
    (point(b, 1, "[[Outside super:]] yes, deductible",
           stamp_el(b, "INCOME REPLACEMENT POLICY", start=0.8, size=42),
           "Premiums for income protection held personally — outside super — are deductible if the policy replaces income, not capital. You must be paying the premiums yourself. 2026–27."), 4.5),
    (point(b, 2, "[[Inside super:]] not personally deductible",
           big(b, "× NOT", size=140),
           "Super funds can hold income protection for you. Premiums come from your super balance — not personally deductible. The benefit you receive may still be taxed as income. 2026–27."), 4.5),
    (point(b, 3, "What to [[check]]",
           steps(b, ["Policy is income replacement, not lump sum", "Held in your personal name, not via super", "Benefit is taxable income when received"], start=0.8),
           "TPD (total and permanent disability) lump-sum policies are not deductible the same way. Income protection = regular payments replacing your salary."), 4.5),
    (end(b, "One of the few personal [[insurance premiums]] you can actually deduct.", "COMMENT CLAIM FOR THE FREE CLAIM SHEET"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
