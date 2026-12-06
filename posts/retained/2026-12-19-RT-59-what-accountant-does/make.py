"""RT-59: What your accountant actually does at tax time. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "What your accountant [[actually]] does at tax time", "BEHIND THE SCENES", "navy", size=130), 3.0),
    (point(b, 1, "[[Reconciles]] your numbers",
           stamp_el(b, "BOOKS VS. BANK", start=0.8, size=58),
           "They match what you invoiced, spent and received against your bank statements and BAS lodgements. Gaps become questions. Errors become adjustments. This takes most of the time."), 4.5),
    (point(b, 2, "Finds [[deductions you missed]]",
           big(b, "$ MISSED", size=130),
           "Home office, super, prepaid expenses, depreciation on assets you forgot — an accountant reviews your activity against what the law allows. They ask questions you didn't think to ask. 2026–27."), 4.5),
    (point(b, 3, "[[Manages timing]] across years",
           steps(b, ["Defer income into next year if near a bracket", "Bring forward deductions before 30 June", "Match asset write-offs to your best year"], start=0.8),
           "Tax isn't just 'what did I earn'. It's when you recognise it and when you claim. Good timing is worth paying a registered adviser for. 2026–27."), 4.5),
    (end(b, "An accountant doesn't just [[lodge]] — they minimise.", "COMMENT ABN FOR THE FREE STARTER KIT"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
