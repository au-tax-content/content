"""RT-54: Personal services income — what it means for your deductions. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "Personal services income — when the [[ATO treats your business like a job]]", "PSI RULES", "navy", size=116), 3.0),
    (point(b, 1, "What [[PSI]] is",
           stamp_el(b, "YOUR SKILLS · YOUR LABOUR", start=0.8, size=46),
           "PSI rules apply when 50% or more of what you earn comes from your personal labour and skills — not from providing goods, equipment or a team. Common in consulting, IT contracting and trades. 2026–27."), 4.5),
    (point(b, 2, "The [[80% rule]]",
           big(b, "80%", "one-client test"),
           "If 80% or more of your PSI comes from one client, you likely fail the PSI tests and the rules apply. The ATO also looks at whether you work at the client's premises and use their tools."), 4.5),
    (point(b, 3, "What PSI [[limits]]",
           steps(b, ["Can't split income to associates", "Can't deduct non-arm's-length costs", "Still deduct genuine work expenses"], start=0.8),
           "If PSI applies, any payment to a family member must be at a commercial rate for genuine work. The ATO may reclassify the split as your own income. 2026–27."), 4.5),
    (end(b, "Not sure if PSI applies? Use the [[ATO's PSI decision tool.]]", "COMMENT ABN FOR THE FREE STARTER KIT"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
