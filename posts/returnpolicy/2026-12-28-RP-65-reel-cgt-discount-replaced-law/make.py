"""RP-65: native list Reel over a Pexels clip (Cheng, Pexels (escalator-to-public-transportation-station-12463035)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rp", clip="broll.mp4",
            hook='THE 50% CGT DISCOUNT IS BEING REPLACED ON 1 JULY 2027 (ALREADY LAW)',
            items=[
    "From 1 July 2027, indexation replaces the 50% discount for resident individuals, trusts and partnerships",
    "It applies to gains from that date. Assets held across it are split",
    "Individuals: a minimum 30% tax on certain net gains from then",
    "Acquired and sold before 1 July 2027: no change",
    "First return affected: 2027–28. Your 2025–26 return isn't"
],
            kicker='ATO UPDATE · 18 DEC 2026', cta='Save this one', seconds=13)
