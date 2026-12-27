"""RT-68: native list Reel over a Pexels clip (This And No Internet 25, Pexels (office-team-meeting-in-bright-workspace-39931085)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rt", clip="broll.mp4",
            hook="HIRING IN 2027? 5 THINGS TO SORT BEFORE FIRST PAYDAY",
            items=[
    "Register for PAYG withholding before the first payment you withhold from",
    "Set up Single Touch Payroll: report pay, withholding and super each pay run",
    "Choose a default super fund and a payment method (super goes via SuperStream)",
    "Get the new hire's TFN declaration and super choice form: they have 28 days online",
    "Check state payroll tax: you may need to register once payments pass your state's threshold"
],
            kicker="ATO CHECKLIST · FIRST EMPLOYEE", cta="Save this before you hire", seconds=12)
