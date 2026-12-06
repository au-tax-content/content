"""RP-59: WFH actual cost method — and when it beats 70c/hr. Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rp"
scenes = [
    (hook_c(b, "The [[other]] way to claim working from home — and when it wins", "WFH DEDUCTIONS", "mint", size=118), 3.0),
    (point(b, 1, "Two methods — [[most people use the wrong one]]",
           big(b, "70¢/hr", "fixed rate"),
           "The fixed rate (70c/hr, 2026–27) is simple but can undercount. The actual cost method covers every real expense — it wins when your home costs are high or you have a dedicated work room."), 4.5),
    (point(b, 2, "What [[actual cost]] covers",
           steps(b, ["Electricity and gas (work portion)", "Internet (work proportion)", "Decline in value of furniture and equipment", "Repairs and stationery"], start=0.8),
           "You need records for every item. No blanket estimates. Keep invoices and calculate the work percentage for each. 2026–27."), 4.5),
    (point(b, 3, "When it [[wins]]",
           stamp_el(b, "DEDICATED ROOM REQUIRED", start=0.8, size=44),
           "If you use a room exclusively and regularly for work — a home office, not the kitchen table — you can also claim occupancy costs (a portion of rent or mortgage interest). The fixed rate cannot do this. 2026–27."), 4.5),
    (end(b, "[[70c/hr is easier.]] Actual cost is bigger when you have the records.", "COMMENT CLAIM FOR THE FREE CLAIM SHEET"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
