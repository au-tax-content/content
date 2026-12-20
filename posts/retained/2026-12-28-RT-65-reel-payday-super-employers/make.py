"""RT-65: native list Reel over a Pexels clip (Glenn Langhorst, Pexels (skyscraper-at-night-11335976)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rt", clip="broll.mp4",
            hook='PAYDAY SUPER IS ALREADY LAW: EMPLOYERS, CHECK THESE 5',
            items=[
    "Super is paid every payday now, not quarterly",
    "It must reach the fund within 7 business days",
    "Still 12%, now on qualifying earnings",
    "Late? The ATO assesses a charge: daily compounding interest plus an admin uplift",
    "Year one runs to 30 June 2027: pay each payday, fix errors fast"
],
            kicker='2026–27 · ATO RULE', cta='Save this for your next pay run', seconds=12)
