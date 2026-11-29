"""RT-51: 1 January: six months left to use your super cap. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "1 January: six months left to use your [[super]] cap.", "KEEP MORE", "brass", size=120), 3.0),
    (point(b, 1, "The [[cap]] and the rate",
        big(b, "$32,500", "cap", count_to=32500, pre="$", size=140),
        "Concessional contributions taxed at 15% inside the fund. Not your personal rate. 2026–27."), 4.5),
    (point(b, 2, "Sole trader: [[personal]] contribution",
        steps(b, ["CONTRIBUTE FROM YOUR BANK", "LODGE NOTICE OF INTENT TO CLAIM", "DEDUCT ON YOUR TAX RETURN"], start=0.8),
        "Must lodge the notice before lodging your return. ATO form NAT 71121."), 4.5),
    (point(b, 3, "[[Carry-forward]] unused cap",
        steps(b, ["BALANCE UNDER $500K AT 30 JUNE", "USE UP TO 5 PRIOR YEARS' UNUSED CAP"], start=0.8),
        "Check your MyGov to see unused caps back to 2019–20. 2026–27."), 4.5),
    (end(b, "Start checking in [[January]], not June.", "SAVE THIS"), 3.2),
]

if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
