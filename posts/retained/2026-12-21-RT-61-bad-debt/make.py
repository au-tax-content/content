"""RT-61: Someone owes you money and won't pay — can you deduct it? Run: python3 make.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from reel_formats import hook_c, render_motion
from reel_points import point, end, big, stamp_el, steps

b = "rt"
scenes = [
    (hook_c(b, "Someone owes you money and won't pay. Can you [[deduct it?]]", "BAD DEBT", "navy", size=118), 3.0),
    (point(b, 1, "Only if you're on [[accrual]] accounting",
           stamp_el(b, "NOT CASH BASIS", start=0.8, size=58),
           "Cash-basis businesses only recognise income when received — so there's no income to reverse. Accrual-basis businesses recognised the invoice as income when issued, so writing it off creates a deduction. 2026–27."), 4.5),
    (point(b, 2, "The debt must be [[genuinely bad]]",
           big(b, "WRITE OFF", size=120),
           "It must be truly irrecoverable — not just slow. The ATO expects you to have taken reasonable steps to recover it. Document: the invoice, your chase attempts, why you believe it's uncollectable. 2026–27."), 4.5),
    (point(b, 3, "[[How to claim]] it",
           steps(b, ["Write it off in your accounting software", "Claim in the year you write it off", "Keep all records (invoices, emails, chasing)"], start=0.8),
           "You must actually write it off before 30 June in the income year you're claiming. A debt you plan to write off next year can't be claimed this year. 2026–27."), 4.5),
    (end(b, "[[Accrual + genuinely bad + written off]] = deductible.", "COMMENT ABN FOR THE FREE STARTER KIT"), 3.2),
]
if __name__ == "__main__":
    render_motion(scenes, __file__, cover_scene=0, cover_y=215)
