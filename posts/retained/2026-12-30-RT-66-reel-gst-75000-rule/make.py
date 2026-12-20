"""RT-66: native list Reel over a Pexels clip (Artem Podrez, Pexels (person-using-a-calculator-6781916)). Run: python3 make.py
Clip: drop the Pexels MP4 next to this file as broll.mp4 (make.py deletes it after rendering)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "brand"))
from native import native_list

native_list(__file__, brand="rt", clip="broll.mp4",
            hook='DO YOU HAVE TO REGISTER FOR GST? THE $75,000 RULE',
            items=[
    "Count income, not profit (less the GST in your sales)",
    "This month plus the last 11 reach $75,000? Register",
    "Or this month plus the next 11 will likely reach it",
    "You have 21 days to register once you pass it",
    "Taxi and ride-sourcing drivers register from dollar one",
    "Miss it and you can owe GST on sales since you should have registered"
],
            kicker='ATO GUIDE · SOLE TRADERS', cta='Comment ABN for the free Starter Kit', seconds=13)
