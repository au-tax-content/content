"""RT-69: native list Reel over a Pexels clip (Mikhail Nilov, Pexels (person-typing-on-laptop-7821405)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rt", clip="broll.mp4",
            hook="IS YOUR INVOICE A TAX INVOICE? 7 THINGS IT MUST SHOW",
            items=[
    "The words \"tax invoice\" (it's meant to be one)",
    "Your business identity",
    "Your ABN",
    "The date you issued it",
    "What you sold: description, quantity and price",
    "The GST amount, or a line saying the total includes GST",
    "How much of each sale is taxable"
],
            kicker="GST · ATO RULE", cta="Save this for your next invoice", seconds=12,
            note="Sales of $1,000 or more: also show the buyer's name or ABN.")
