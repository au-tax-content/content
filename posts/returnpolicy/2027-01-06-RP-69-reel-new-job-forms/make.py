"""RP-69: native list Reel over a Pexels clip (Mizuno K, Pexels (man-crossing-the-street-13801230)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rp", clip="broll.mp4",
            hook="NEW JOB IN 2027? 5 THINGS TO SORT IN YOUR FIRST 28 DAYS",
            items=[
    "Do the online commencement forms in myGov: ATO online services, Employment menu, New Employment (within 28 days of starting)",
    "Your TFN declaration covers your TFN, residency, study loan debt and the tax-free threshold",
    "No TFN given? Your employer must withhold at the top rate plus Medicare",
    "Most employees can choose their own super fund (standard choice form)",
    "Print the summary and give it to your employer. Don't send it to the ATO"
],
            kicker="TAX · NEW EMPLOYEES", cta="Save this for day one", seconds=12)
