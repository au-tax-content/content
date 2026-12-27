"""RP-68: native list Reel over a Pexels clip (RDNE Stock project, Pexels (a-hand-placing-bitcoins-in-a-mouse-bank-8370543)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rp", clip="broll.mp4",
            hook="5 CRYPTO MOVES THE ATO CAN TREAT AS A CGT EVENT",
            items=[
    "Selling crypto",
    "Swapping one crypto for another",
    "Converting crypto to dollars",
    "Buying goods or services with crypto",
    "Gifting crypto"
],
            kicker="CRYPTO · ATO RULE", cta="Save this before you swap", seconds=12,
            note="Keep the date, what it was for and the AUD value at the time.")
