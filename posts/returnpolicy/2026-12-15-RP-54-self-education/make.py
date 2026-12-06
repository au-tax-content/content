"""RP-54: Can employees claim study expenses? Yes — with conditions. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "Can you claim your [[study expenses?]] Here's the test.", "SELF-EDUCATION", "mint", size=130), 3.0),
    (point(b, 1, "The [[main test]]",
           stamp_el(b, "CURRENT JOB · CURRENT INCOME", start=0.8, size=44),
           "Deductible if the course maintains or improves skills for your current role, or is likely to increase your income from that job. It's not deductible for a career you're not in yet. 2026–27."), 4.5),
    (point(b, 2, "What you [[can]] claim",
           steps(b, ["Course fees and textbooks", "Professional journals", "Travel to lectures", "Home office while studying"], start=0.8),
           "HELP/HECS repayments are not deductible — only the ATO takes those after you lodge. But the upfront course fee itself may be, if the test is met. 2026–27."), 4.5),
    (point(b, 3, "What you [[can't]] claim",
           big(b, "FUTURE CAREER ✕", size=90),
           "A degree for a job you don't yet have — even a closely related one — is not deductible. First degree at uni with no current related job: not deductible. The connection must be to your current income. 2026–27."), 4.5),
    (end(b, "[[Study in your current job = deductible.]] Study for a new career = not yet.", "COMMENT CLAIM FOR THE FREE CLAIM SHEET"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
