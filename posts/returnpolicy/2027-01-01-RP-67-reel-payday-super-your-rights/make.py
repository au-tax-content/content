"""RP-67: native list Reel over a Pexels clip (Mikhail Nilov, Pexels (a-woman-multi-tasking-at-the-office-8298299)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rp", clip="broll.mp4",
            hook='NEW RULE: YOUR EMPLOYER MUST NOW PAY YOUR SUPER EVERY PAYDAY',
            items=[
    "Since 1 July 2026 super is paid each payday, not quarterly",
    "It must reach your fund within 7 business days of being paid",
    "Still 12%, now on qualifying earnings",
    "Late payments trigger the super guarantee charge, assessed by the ATO",
    "Exceptions exist, like a new employee's first payment",
    "After payday, look at your fund's online account"
],
            kicker='PAYDAY SUPER · 2026–27', cta='Save this and check after your next payday', seconds=12)
