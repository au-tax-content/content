"""RT-67: native list Reel over a Pexels clip (Artem Podrez, Pexels (person-putting-paper-on-table-6782251)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rt", clip="broll.mp4",
            hook='WHY THE ATO WANTS YOUR TAX BEFORE YOU LODGE',
            items=[
    "Instalments prepay tax on business and investment income, usually every 3 months",
    "Automatic if all 3 apply: instalment income $4,000+, tax payable $1,000+, notional tax $500+",
    "Two ways: the ATO sets the amount, or you apply a rate to your income",
    "The Oct–Dec quarter is generally due 28 Feb",
    "You can vary it, but a shortfall of 15% or more can mean interest"
],
            kicker='PAYG INSTALMENTS · SOLE TRADERS', cta='Comment ABN for the free Starter Kit', seconds=13)
