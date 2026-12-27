"""RT-70: native list Reel over a Pexels clip (Mikhail Nilov, Pexels (people-signing-documents-8731585)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rt", clip="broll.mp4",
            hook="EMPLOYEE OR CONTRACTOR? THE ATO LOOKS PAST THE LABEL",
            items=[
    "Calling someone a \"contractor\" doesn't decide it",
    "Control: who decides how, where and when the work is done?",
    "Paid for time worked, or for a specific result?",
    "Can they send someone else, and is that right real, not a sham?",
    "Who supplies the tools and carries the risk if the work is faulty?",
    "Whose business gets the goodwill?"
],
            kicker="2026–27 · ATO GUIDANCE", cta="Save this before you sign anyone", seconds=12)
