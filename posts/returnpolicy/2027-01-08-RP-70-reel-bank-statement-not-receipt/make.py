"""RP-70: native list Reel over a Pexels clip (Leeloo The First, Pexels (a-person-using-magnifying-glass-and-calculator-while-writing-on-notebook-8970367)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rp", clip="broll.mp4",
            hook="A BANK STATEMENT ISN'T A RECEIPT: WHAT THE ATO COUNTS AS PROOF",
            items=[
    "A bank or card statement on its own isn't written evidence: it isn't from the supplier",
    "Written evidence is a receipt or invoice from the supplier",
    "It shows the cost, the supplier, what it was and when you bought it",
    "A photo of the receipt counts if the copy is true and clear",
    "Keep it 5 years from the day you lodge"
],
            kicker="TAX RECORDS · ATO RULE", cta="Save this before you lodge", seconds=12)
