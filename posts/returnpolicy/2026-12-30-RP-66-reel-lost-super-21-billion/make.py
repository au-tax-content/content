"""RP-66: native list Reel over a Pexels clip (Natalya Fedorova, Pexels (modern-skyscrapers-at-night-9921286)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rp", clip="broll.mp4",
            hook='$21 BILLION OF LOST SUPER IS UNCLAIMED. IS SOME OF IT YOURS?',
            items=[
    "ATO: over $21 billion is waiting to be claimed. The average lost balance is around $41,000",
    "About 4 million people held 2+ super accounts at 30 June 2026",
    "Check: myGov, ATO online services, Super, Fund details",
    "Contact fund = lost, held by the fund. ATO-held super = already with the ATO",
    "Before you merge accounts: check fees and the insurance you'd lose"
],
            kicker='ATO · LOST SUPER', cta='Comment CLAIM for the free Claim Sheet', seconds=13)
