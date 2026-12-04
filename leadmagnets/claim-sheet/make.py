"""The Claim Sheet (Return Policy lead magnet, 2026-27).

Builds index.html (A4 portrait, thermal-receipt look) and prints it to claim-sheet.pdf with Playwright.
Every figure and claim line comes from ato.gov.au pages checked on 5 Dec 2026 (see figures.md,
"## 5 Dec 2026: lead magnets"). Job lines are paraphrased from the ATO occupation guides / summary PDFs.

    python3 leadmagnets/claim-sheet/make.py            # writes index.html + claim-sheet.pdf
    python3 leadmagnets/claim-sheet/make.py --sheet D  # also writes page PNGs + contact sheet into folder D
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "brand"))
from returnpolicy_kit import receipt_mascot  # noqa: E402  (Docket)

CHECKED = "5 Dec 2026"
YEAR = "2026–27"
FOOT = (f"General information only, not personal advice. Rules as at {CHECKED}, {YEAR} income year. "
        "Check ato.gov.au or a registered tax agent for your situation.")

PAPER, PAPER2, CARD, INK, MUTED = "#F6F1E6", "#EDE6D6", "#FFFDF8", "#1B1B1B", "#5B564C"
GREEN, MINT, HLY, RED, RULE = "#0E7A4B", "#3FD07F", "#FFE36E", "#C2361F", "#BDB4A0"

# ---------------------------------------------------------------- the 20 jobs
# (name, [usually claimable x5], [can't claim x2]); one line each, from the ATO guide for that job.
JOBS = [
    ("Nurse or midwife", [
        "Protective clothing like non-slip nursing shoes or scrubs",
        "Compulsory, distinctive uniforms: buying, repairing, cleaning",
        "CPD and courses that keep your current registration and skills up",
        "Union fees, agency fees and annual practising certificate fees",
        "A stethoscope, pin watch, and gloves or masks you buy yourself"],
     ["Plain white shirt and black pants, even if required",
      "Flu shots and other vaccinations, even if required for work"]),
    ("Teacher", [
        "A compulsory uniform set by a workplace agreement or policy",
        "Teaching aids and technical or professional publications",
        "Excursions, school trips and camps you pay for",
        "A first aid course if you're the designated first aid officer",
        "Work share of phone and internet; WFH running costs (ATO method)"],
     ["Gifts for students, or their lunch, excursions or books",
      "Trips from home to school, even for parent-teacher nights"]),
    ("Retail worker", [
        "A compulsory uniform, or a non-compulsory one on the ATO register",
        "Courses tied to your current job, e.g. customer service",
        "Overtime meals, if you're paid an award overtime meal allowance",
        "Driving directly between two separate jobs on the same day",
        "Union and professional association fees"],
     ["Haircuts, cosmetics and skin care, even if your employer requires them",
      "Parking at your normal workplace"]),
    ("Hospitality worker", [
        "Protective items such as aprons and gloves",
        "Occupation-specific clothing, e.g. chef's checked pants and hat",
        "Chef knives and other tools, plus their repairs and insurance",
        "Renewing your RSA or gaming certificate",
        "Courses that improve skills for your current duties"],
     ["The first RSA or gaming licence you need for the job",
      "Driving to work because knives can't go on public transport"]),
    ("Office worker", [
        "Working-from-home running costs, using an ATO method with records",
        "Work share of phone and internet",
        "Courses that maintain or improve skills for your current role",
        "Overnight work travel: meals, accommodation, fares, incidentals",
        "Union fees and technical or professional publications"],
     ["Coffee, tea and milk at home, even if work supplies them",
      "Prescription glasses, childcare and music subscriptions"]),
    ("IT professional", [
        "Working-from-home running costs, using an ATO method with records",
        "Work share of phone and internet",
        "Tools and equipment (dearer items are claimed over several years)",
        "Courses for your current duties, and technical publications",
        "Union and professional association fees"],
     ["Decline in value of a laptop or phone your employer supplied",
      "Your kids' iPads, desks or online learning subscriptions"]),
    ("Police officer", [
        "Compulsory uniforms and protective clothing",
        "Everyday clothes bought for a specific undercover operation",
        "Work share of phone, data and internet",
        "Courses that relate directly to your current police role",
        "Union fees and professional publications"],
     ["Haircuts, grooming and weight-loss programs",
      "General fitness, unless your role needs fitness well above standard"]),
    ("Tradie or construction worker", [
        "Steel-capped boots, safety glasses and other protective gear",
        "Tools and equipment, plus their repairs and insurance",
        "Sunscreen, sunhats and sunglasses for prolonged outdoor work",
        "Renewing licences, permits, tickets and cards you need for work",
        "Overnight work travel that isn't paid for or reimbursed"],
     ["Drill shorts, jeans and plain shirts, even if required",
      "Tools your employer supplies, and your driver's licence"]),
    ("Truck driver", [
        "Overnight travel costs, e.g. interstate runs, if not reimbursed",
        "Extra cost to renew a special licence or condition on your licence",
        "Protective clothing and compulsory, distinctive uniforms",
        "Sunglasses and sunscreen for prolonged sun exposure",
        "A sleeping bag and pillows for mandatory rest breaks away from home"],
     ["Accommodation when you sleep in your truck",
      "Your standard driver's licence, or a special licence's first cost"]),
    ("Cleaner", [
        "Aprons, non-slip shoes, and gloves or masks you buy",
        "A compulsory, distinctive uniform, e.g. an embroidered logo shirt",
        "Equipment such as a steam cleaner or vacuum, repairs and insurance",
        "Driving directly between separate cleaning jobs on the same day",
        "Overtime meals with an award overtime meal allowance"],
     ["Active wear, black pants, polo shirts and sneakers",
      "Food and drink during your shift"]),
    ("Hairdresser or beauty therapist", [
        "Scissors, styling tools and wax pots, plus repairs and insurance",
        "Aprons and other protective clothing",
        "A compulsory uniform, or one registered by your employer",
        "Courses for your current job, e.g. an advanced colouring course",
        "Union fees and technical or professional publications"],
     ["Your own haircuts, cosmetics, and hair and skin products",
      "Black pants or a black skirt, even if required"]),
    ("Factory worker", [
        "Protective clothing, goggles and breathing masks",
        "Renewing a special licence or certificate while you're employed",
        "Tools and equipment, plus their repairs and insurance",
        "Overtime meals with an award overtime meal allowance",
        "Union and professional association fees"],
     ["The first forklift (or similar) licence you need to get the job",
      "Jeans and sneakers, or parking at your normal workplace"]),
    ("Real estate employee", [
        "Advertising your services, if you earn commission",
        "Gifts to clients, if you're paid commission (not entertainment)",
        "Renewing your annual certificate of registration",
        "Work share of phone and internet; WFH running costs (ATO method)",
        "A compulsory uniform, or one on the ATO register"],
     ["Business attire, hairdressing and cosmetics",
      "Gifts on a fixed salary, or event tickets given as gifts"]),
    ("Sales and marketing", [
        "Overnight work travel: meals, accommodation, fares, incidentals",
        "Car trips between separate jobs or to another workplace",
        "Tools and equipment (dearer items are claimed over several years)",
        "Working-from-home running costs, using an ATO method with records",
        "Work share of phone and internet; compulsory uniforms"],
     ["Business attire, even if it's expected",
      "A home office setup your employer paid for or reimbursed"]),
    ("Engineer", [
        "Steel-capped boots, gloves and hi-vis vests",
        "Courses tied directly to your current engineering work",
        "Parking fees and tolls when you drive for work",
        "Renewing a licence, permit or certification for your work",
        "WFH running costs (ATO method); union and professional fees"],
     ["Food and drink during a shift, even split shifts",
      "The first licence you need to get the job, or gym fees"]),
    ("Paramedic", [
        "Protective clothing and a compulsory, distinctive uniform",
        "A stethoscope, pin watch, and gloves or masks you buy",
        "Extra cost to renew a licence condition, e.g. a heavy vehicle permit",
        "Sunscreen, sunhats and sunglasses for prolonged outdoor work",
        "Union and professional association fees"],
     ["Gym fees to keep up ordinary fitness",
      "Rent or living costs while posted to another station"]),
    ("Defence Force member", [
        "Compulsory mess subscriptions (work-related portion)",
        "Tools and equipment, plus their repairs and insurance",
        "Fitness costs, only if strenuous activity is essential and regular",
        "WFH running costs (ATO method) and professional publications",
        "Union and professional association fees"],
     ["Gym fees to keep the general ADF fitness standard",
      "Social functions (even compulsory ones), haircuts and grooming"]),
    ("Aged, disability or community carer", [
        "Non-slip shoes and other protective clothing",
        "Gloves, masks, sanitiser and anti-bacterial spray you buy",
        "Car trips to another workplace for the same employer, same day",
        "Courses that build skills for your current duties",
        "Overtime meals with an award allowance; union fees"],
     ["A client's coffee, lunch or movie ticket",
      "Gym fees, pay TV and streaming services"]),
    ("Call centre operator", [
        "Working-from-home running costs, using an ATO method with records",
        "Logbooks, diaries and pens your employer doesn't supply",
        "Work share of phone and internet",
        "Courses that relate directly to your current job",
        "Union and professional association fees"],
     ["Pre-employment assessments, or paying someone to write a job application",
      "Plain black pants or other business attire"]),
    ("Mining site employee", [
        "Steel-capped boots and fire-resistant clothing",
        "Sunscreen, sunhats and sunglasses for prolonged outdoor work",
        "Renewing a special licence or certificate (not the first one)",
        "Overnight work travel you pay for (an allowance alone isn't enough)",
        "Overtime meals with an award overtime meal allowance"],
     ["Jeans, drill shirts and plain pants",
      "Food and drink in normal hours, even if you get an allowance"]),
]
assert len(JOBS) == 20 and all(len(c) == 5 and len(n) == 2 for _, c, n in JOBS)

# ---------------------------------------------------------------- building blocks
TICK = f'<svg viewBox="0 0 16 16" width="15" height="15"><circle cx="8" cy="8" r="8" fill="{GREEN}"/><path d="M4.3 8.4l2.4 2.3 5-5.2" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS = f'<svg viewBox="0 0 16 16" width="15" height="15"><circle cx="8" cy="8" r="8" fill="{RED}"/><path d="M5.2 5.2l5.6 5.6M10.8 5.2l-5.6 5.6" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'


def docket(size, dark=False, style=""):
    m = receipt_mascot(size, limb=PAPER if dark else INK)
    return f'<div style="position:absolute;{style}">{m.replace("position:absolute;left:0px;top:0px;", "position:relative;")}</div>'


def head(left):
    return f'''<div class="hd"><span>THE CLAIM SHEET · {YEAR}</span><span>{left}</span><span>@returnpolicy.au</span></div>'''


def foot(n, total):
    return f'<div class="ft"><span>{FOOT}</span><span class="pn">{n:02d}/{total:02d}</span></div>'


def page(inner, n, total, cls="", hd=""):
    return f'<section class="page {cls}">{head(hd) if hd else ""}{inner}{foot(n, total) if n else ""}</section>'


def card(i, name, can, cant):
    li = "".join(f'<li><i>{TICK}</i><span>{t}</span></li>' for t in can)
    lx = "".join(f'<li><i>{CROSS}</i><span>{t}</span></li>' for t in cant)
    return f'''<article class="card">
  <div class="ctop"><span class="cno">{i:02d}</span><span class="cname">{name}</span></div>
  <div class="cbody">
    <div class="lab">USUALLY CLAIMABLE</div><ul>{li}</ul>
    <div class="lab no">CAN'T CLAIM</div><ul class="x">{lx}</ul>
  </div>
  <div class="tear"></div>
</article>'''


# ---------------------------------------------------------------- pages
TOTAL = 9

cover = f'''<section class="page cover">
  <div class="cv-top"><span>RETURN POLICY</span><span>FREE GUIDE · {YEAR}</span></div>
  <div class="cv-bigdollar">$</div>
  <div class="rcpt">
    <div class="tear top"></div>
    <div class="rin">
      <div class="rc-shop">RETURN POLICY<br><span>@returnpolicy.au · TAX, EXPLAINED</span></div>
      <div class="dash"></div>
      <h1>THE<br>CLAIM<br>SHEET</h1>
      <p class="rc-sub">What 20 common jobs can usually claim, built from the ATO's own occupation guides.</p>
      <div class="dash"></div>
      <div class="it"><span>20 JOBS, CLAIM / CAN'T CLAIM</span><b></b><em>P.4</em></div>
      <div class="it"><span>THE NEW $1,000 STANDARD DEDUCTION</span><b></b><em>P.2</em></div>
      <div class="it"><span>ITEMISE OR TAKE THE $1,000?</span><b></b><em>P.3</em></div>
      <div class="it"><span>3 RECORD-KEEPING RULES</span><b></b><em>P.3</em></div>
      <div class="it"><span>NEVER CLAIMABLE, ANY JOB</span><b></b><em>P.9</em></div>
      <div class="dash"></div>
      <div class="tot"><span>TOTAL</span><span>LESS GUESSWORK</span></div>
      <div class="bar"></div>
      <div class="rc-foot">INCOME YEAR {YEAR} · RULES AS AT {CHECKED.upper()}</div>
    </div>
    <div class="tear"></div>
    <div class="stamp">FREE<br>GUIDE</div>
  </div>
  {docket(190, dark=True, style="right:40px;bottom:74px;transform:rotate(8deg)")}
  <div class="cv-hl"><span>2026–27 RETURN EDITION</span></div>
  <div class="cv-foot">Education only. Not tax advice. Not a tax agent.</div>
</section>'''

p2 = page(f'''
  <div class="kick">START HERE</div>
  <h2>The $1,000 you get <span class="hl">without a single receipt</span></h2>
  <p class="lede">From the {YEAR} income year there's a new <b>standard deduction for work-related expenses</b>
  (the ATO also calls it the &ldquo;instant tax deduction&rdquo;). It doesn't apply to 2025–26 returns.</p>
  <div class="row2">
    <div class="big">
      <div class="bign">$1,000</div>
      <div class="bigl">STANDARD DEDUCTION · {YEAR} ONWARDS</div>
      <ul class="plain">
        <li>Applied <b>automatically</b>: the ATO says you don't need to do anything to claim it.</li>
        <li>For <b>Australian residents</b> with <b>labour income</b> (salary and wages, director fees, parental leave pay and similar).</li>
        <li>Your maximum is the lower of <b>$1,000</b> or your total labour income.</li>
        <li>Only investment or business income? It doesn't apply.</li>
      </ul>
    </div>
    <div class="mini">
      <div class="mini-h">HOW IT MEETS YOUR CLAIMS</div>
      <p>It's reduced <b>dollar for dollar</b> by the work expenses you claim. The ATO's own examples:</p>
      <div class="ex"><div class="exh">YOU CLAIM $0</div>
        <div class="it sm"><span>Work expenses claimed</span><b></b><em>$0</em></div>
        <div class="it sm"><span>Standard deduction</span><b></b><em>$1,000</em></div>
        <div class="it sm t"><span>Total deduction</span><b></b><em>$1,000</em></div></div>
      <div class="ex"><div class="exh">YOU CLAIM $550</div>
        <div class="it sm"><span>Work expenses claimed</span><b></b><em>$550</em></div>
        <div class="it sm"><span>Standard deduction</span><b></b><em>$450</em></div>
        <div class="it sm t"><span>Total deduction</span><b></b><em>$1,000</em></div></div>
      <div class="ex"><div class="exh">YOU CLAIM $3,500</div>
        <div class="it sm"><span>Work expenses claimed</span><b></b><em>$3,500</em></div>
        <div class="it sm"><span>Standard deduction</span><b></b><em>$0</em></div>
        <div class="it sm t g"><span>Total deduction</span><b></b><em>$3,500</em></div></div>
    </div>
  </div>
  <div class="row2 tight">
    <div class="box">
      <div class="boxh">COUNTS TOWARD THE $1,000</div>
      <p>Car expenses · uniform and laundry · working from home · stationery · tolls · travel between separate
      workplaces · travel-allowance expenses. Most of the &ldquo;claimable&rdquo; lines in this sheet sit here.</p>
    </div>
    <div class="box g">
      <div class="boxh">SITS ON TOP (CLAIM SEPARATELY)</div>
      <p>Union fees and professional association memberships · gifts and donations · the cost of managing your
      tax affairs · personal super contributions · income protection premiums · investment and rental deductions.</p>
    </div>
  </div>
  <div class="band">
    <div class="bandh">WHAT IT MEANS IN PRACTICE</div>
    <div class="three">
      <div><b>Few work costs?</b><span>The $1,000 probably covers you. Keep receipts for union or professional fees, which sit on top.</span></div>
      <div><b>Big work costs?</b><span>Tools, travel, car or study can pass $1,000 fast. Keep written evidence for every one and itemise.</span></div>
      <div><b>Not sure yet?</b><span>Track the year as you go (the tally on page 3 helps), then compare before you lodge.</span></div>
    </div>
  </div>
  <div class="fine">The ATO's detailed guidance is in a draft ruling (LCR 2026/D5), so details may still change. Check the ATO page before you lodge your {YEAR} return.</div>
''', 2, TOTAL, hd="PAGE 02")

p3 = page(f'''
  <div class="kick">THE DECISION</div>
  <h2>Itemise, or let the <span class="hl">$1,000</span> do the work?</h2>
  <div class="flow">
    <div class="step"><div class="sn">1</div><div><b>Add up your covered work expenses</b> for the year
      (everything in the left box on page 2). Leave union fees, donations and the other &ldquo;on top&rdquo; items out.</div></div>
    <div class="fork">
      <div class="leg"><div class="legh">UNDER $1,000</div><p>Itemising gains nothing extra. The standard deduction
        tops you up to $1,000 automatically, and you don't need receipts for it.</p></div>
      <div class="leg g"><div class="legh">OVER $1,000</div><p>Itemising beats it, by exactly the amount you're over.
        But from {YEAR} you <b>must have written evidence for every work expense</b> you claim.</p></div>
    </div>
    <div class="note">Heads up: from 1 July 2026 the old $300 &ldquo;no receipts&rdquo; limit and the $150 laundry limit no longer
      apply, for everyone. If you itemise, every dollar needs a record.</div>
  </div>
  <div class="row2 tight">
    <div class="box">
      <div class="boxh">EVERY CLAIM, ANY JOB: 3 GOLDEN RULES</div>
      <ol class="gold">
        <li>You spent the money yourself and <b>weren't reimbursed</b>.</li>
        <li>It <b>directly relates</b> to earning your income.</li>
        <li>You have a <b>record</b> to prove it.</li>
      </ol>
      <p class="small">Used for work and privately? You can only claim the work-related part.</p>
    </div>
    <div class="box ink">
      <div class="boxh">3 RECORD-KEEPING RULES</div>
      <ol class="gold">
        <li><b>Keep it 5 years</b> from the date you lodge your return (for things you depreciate, 5 years from your last claim).</li>
        <li><b>A receipt must show</b> the supplier, the cost, what you bought and the date. A bank statement on its own isn't enough.</li>
        <li><b>Photos count.</b> Paper or digital is fine, including photos of receipts, if it's a true and clear copy (myDeductions in the ATO app does this).</li>
      </ol>
    </div>
  </div>
  <div class="tally">
    <div class="tallyh"><span>YOUR {YEAR} TALLY</span><span>FILL IN AS YOU GO</span></div>
    <div class="tcols"><div class="tl"><span>Car and travel between workplaces</span><b></b><em>$</em></div><div class="tl"><span>Uniform and laundry</span><b></b><em>$</em></div><div class="tl"><span>Working from home running costs</span><b></b><em>$</em></div><div class="tl"><span>Self-education</span><b></b><em>$</em></div><div class="tl"><span>Tools and equipment</span><b></b><em>$</em></div><div class="tl"><span>Phone and internet (work share)</span><b></b><em>$</em></div><div class="tl"><span>Stationery, tolls, other work costs</span><b></b><em>$</em></div><div class="tl tt"><span>TOTAL vs $1,000</span><b></b><em>$</em></div></div>
    <div class="tnote">Over $1,000 with a receipt for every line? Itemising wins. Under? The standard deduction does it for you.</div>
  </div>
  {docket(120, style="right:52px;top:96px;transform:rotate(6deg)")}
''', 3, TOTAL, hd="PAGE 03")

job_pages = []
for k in range(5):
    chunk = JOBS[k * 4:(k + 1) * 4]
    first, last = k * 4 + 1, k * 4 + 4
    cards = "".join(card(first + j, *c) for j, c in enumerate(chunk))
    names = " · ".join(c[0] for c in chunk)
    job_pages.append(page(f'''
  <div class="jtitle"><div><div class="kick">JOBS {first:02d}–{last:02d}</div>
    <h3>What you can <span class="hl">usually</span> claim</h3></div>
    <div class="legend"><span>{TICK} usually claimable if you paid, weren't reimbursed and kept a record</span>
    <span>{CROSS} can't claim, even if your employer requires it</span></div></div>
  <div class="grid">{cards}</div>
  <div class="jnote">Check the ATO guide for your occupation at ato.gov.au before you claim: search &ldquo;[your job] income and work-related deductions&rdquo;.
  Most lines above count toward the $1,000 standard deduction; union and professional association fees sit on top.</div>
''', 4 + k, TOTAL, hd=f"PAGE {4 + k:02d}"))

p9 = page(f'''
  <div class="kick">THE &ldquo;NOPE&rdquo; LIST</div>
  <h2>Never claimable, <span class="hl">whatever your job</span></h2>
  <p class="lede" style="max-width:520px">These show up as &ldquo;can't claim&rdquo; across the ATO's occupation guides. If it's on this list, leave it off.</p>
  <div class="nope">
    <div class="np"><i>{CROSS}</i><div><b>Normal trips between home and work</b><span>Even if you live a long way away, work odd hours or are on call.</span></div></div>
    <div class="np"><i>{CROSS}</i><div><b>Conventional clothing</b><span>Everyday clothes like black pants or business attire, even if your employer requires them and you only wear them at work.</span></div></div>
    <div class="np"><i>{CROSS}</i><div><b>Anything your employer paid for or paid you back for</b><span>Including a home office setup or a course they reimbursed.</span></div></div>
    <div class="np"><i>{CROSS}</i><div><b>Private costs</b><span>Childcare, fines, music subscriptions, and flu shots or vaccinations even if work requires them.</span></div></div>
    <div class="np"><i>{CROSS}</i><div><b>Food and drink in normal working hours</b><span>Even if you get an allowance. Overtime meals are a separate, narrower rule.</span></div></div>
    <div class="np"><i>{CROSS}</i><div><b>Study for a new career</b><span>Courses only generally related to your job, or designed to get you a different one.</span></div></div>
  </div>
  <div class="row2 tight">
    <div class="box">
      <div class="boxh">BEFORE YOU LODGE</div>
      <ul class="chk">
        <li>Read the ATO guide for your occupation.</li>
        <li>Total your covered work expenses. Over $1,000? Itemise.</li>
        <li>Itemising? Have written evidence for every claim.</li>
        <li>Claim union and professional fees on top.</li>
        <li>Work-use portion only for mixed-use items.</li>
      </ul>
    </div>
    <div class="box ink end">
      <div class="endh">Saved you a guess?</div>
      <p>There's a new one most weeks, in plain English.</p>
      <div class="handle">Follow @returnpolicy.au</div>
    </div>
  </div>
  <div class="src">Sources: ATO occupation and industry guides and summary sheets; ATO &ldquo;Standard deduction for work-related expenses&rdquo;
  (updated 2 Nov 2026); ATO &ldquo;Records you need to keep&rdquo;. All at ato.gov.au, checked {CHECKED}. Return Policy is an education
  account. We don't prepare or lodge returns.</div>
  {docket(130, style="right:56px;top:70px;transform:rotate(-7deg)")}
''', 9, TOTAL, hd="PAGE 09")

CSS = f"""
@font-face{{font-family:'Space Grotesk';src:url('../../brand/fonts/space-grotesk-latin-500-normal.woff2');font-weight:500}}
@font-face{{font-family:'Space Grotesk';src:url('../../brand/fonts/space-grotesk-latin-700-normal.woff2');font-weight:700}}
@font-face{{font-family:'IBM Plex Mono';src:url('../../brand/fonts/ibm-plex-mono-latin-400-normal.woff2');font-weight:400}}
@font-face{{font-family:'IBM Plex Mono';src:url('../../brand/fonts/ibm-plex-mono-latin-500-normal.woff2');font-weight:500}}
@font-face{{font-family:'IBM Plex Mono';src:url('../../brand/fonts/ibm-plex-mono-latin-600-normal.woff2');font-weight:600}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{background:#D9D1BF}}
body{{font-family:'Space Grotesk',sans-serif;font-weight:500;color:{INK};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;background:{PAPER};padding:58px 46px 64px;
  page-break-after:always;break-after:page;margin:0 auto}}
.page:last-child{{page-break-after:auto;break-after:auto}}
.page::before{{content:"";position:absolute;inset:0;pointer-events:none;
  background:repeating-linear-gradient(0deg,rgba(0,0,0,.018) 0 1px,transparent 1px 4px)}}
@media screen{{.page{{margin:24px auto;box-shadow:0 8px 30px rgba(0,0,0,.2)}}}}
.hd{{position:absolute;left:46px;right:46px;top:22px;display:flex;justify-content:space-between;
  font:500 9.5px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:{MUTED};padding-bottom:7px;border-bottom:1.5px dashed {RULE}}}
.ft{{position:absolute;left:46px;right:46px;bottom:20px;display:flex;gap:20px;align-items:flex-end;justify-content:space-between;
  font:400 8.6px/1.4 'IBM Plex Mono',monospace;color:{MUTED};padding-top:7px;border-top:1.5px dashed {RULE}}}
.ft .pn{{font-weight:600;font-size:11px;color:{INK};white-space:nowrap}}
.kick{{font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.18em;color:{GREEN};margin-bottom:6px}}
h2{{font-weight:700;font-size:38px;line-height:1.02;letter-spacing:-.03em;max-width:560px}}
h3{{font-weight:700;font-size:30px;line-height:1;letter-spacing:-.03em}}
.hl{{background:linear-gradient(transparent 18%,{HLY} 18%,{HLY} 94%,transparent 94%);padding:0 6px;
  box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.lede{{font-size:14px;line-height:1.45;margin:12px 0 18px;max-width:600px;color:#2b2a27}}
b{{font-weight:700}}
.row2{{display:grid;grid-template-columns:1.05fr 1fr;gap:18px}}
.row2.tight{{margin-top:18px;grid-template-columns:1fr 1fr}}
.big{{background:{INK};color:{PAPER};border-radius:14px;padding:22px 22px 20px;position:relative}}
.bign{{font:700 84px/0.9 'Space Grotesk';letter-spacing:-.04em;color:{MINT}}}
.bigl{{font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.14em;margin:10px 0 14px;color:{HLY}}}
.plain{{list-style:none}}
.plain li{{font-size:13px;line-height:1.42;padding:7px 0 7px 18px;border-top:1px dashed #4a4740;position:relative}}
.plain li::before{{content:"→";position:absolute;left:0;color:{MINT}}}
.mini{{background:{CARD};border:1.5px solid {INK};border-radius:14px;padding:16px 16px 12px}}
.mini-h,.boxh{{font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.14em;margin-bottom:6px}}
.mini p{{font-size:12.5px;line-height:1.4;margin-bottom:8px}}
.ex{{border-top:1.5px dashed {RULE};padding:7px 0 4px}}
.exh{{font:600 10px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:{GREEN};margin-bottom:3px}}
.it{{display:flex;align-items:baseline;gap:8px;font:500 12.5px 'IBM Plex Mono',monospace;line-height:1.6}}
.it b{{flex:1;border-bottom:2px dotted {RULE};transform:translateY(-3px)}}
.it em{{font-style:normal;font-weight:600}}
.it.sm{{font-size:11.5px;line-height:1.55}}
.it.t{{font-weight:600}} .it.t em{{font-size:13px}} .it.g em{{color:{GREEN}}}
.box{{background:{CARD};border:1.5px solid {INK};border-radius:14px;padding:16px 18px}}
.box p{{font-size:12.8px;line-height:1.48}}
.box.g{{background:#E3F1E8;border-color:{GREEN}}} .box.g .boxh{{color:{GREEN}}}
.box.ink{{background:{INK};color:{PAPER};border-color:{INK}}} .box.ink .boxh{{color:{HLY}}}
.flow{{margin-top:18px}}
.step{{display:flex;gap:14px;align-items:flex-start;background:{CARD};border:1.5px solid {INK};border-radius:14px;padding:14px 16px;font-size:13.5px;line-height:1.45;max-width:560px}}
.sn{{flex:0 0 30px;height:30px;border-radius:50%;background:{INK};color:{HLY};font:700 16px/30px 'IBM Plex Mono';text-align:center}}
.fork{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px;position:relative}}
.leg{{border-radius:14px;padding:16px 18px;background:{PAPER2};border:1.5px solid {INK}}}
.leg.g{{background:{GREEN};color:#fff;border-color:{GREEN}}}
.legh{{font:700 22px 'Space Grotesk';letter-spacing:-.02em;margin-bottom:6px}}
.leg p{{font-size:13px;line-height:1.45}}
.note{{margin-top:14px;font:500 11.5px/1.5 'IBM Plex Mono',monospace;background:{HLY};padding:10px 14px;border-radius:10px}}
.gold{{list-style:none;counter-reset:g}}
.gold li{{counter-increment:g;position:relative;padding:8px 0 8px 34px;font-size:12.8px;line-height:1.42;border-top:1px dashed rgba(127,120,105,.5)}}
.gold li:first-child{{border-top:0}}
.gold li::before{{content:counter(g);position:absolute;left:0;top:8px;width:22px;height:22px;border-radius:50%;
  background:{GREEN};color:#fff;font:700 12px/22px 'IBM Plex Mono';text-align:center}}
.box.ink .gold li::before{{background:{MINT};color:{INK}}}
.small{{font-size:11.5px!important;color:{MUTED};margin-top:4px}}
/* job pages */
.jtitle{{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:14px}}
.legend{{display:flex;flex-direction:column;gap:4px;font:500 9.6px/1.3 'IBM Plex Mono',monospace;color:{MUTED};max-width:290px}}
.legend span{{display:flex;gap:6px;align-items:center}} .legend svg{{flex:0 0 12px;width:12px;height:12px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:16px 16px;height:840px}}
.card{{position:relative;display:flex;flex-direction:column;filter:drop-shadow(0 3px 5px rgba(0,0,0,.12))}}
.ctop{{background:{INK};color:{PAPER};border-radius:12px 12px 0 0;padding:12px 14px 11px;display:flex;gap:10px;align-items:baseline}}
.cno{{font:600 13px 'IBM Plex Mono',monospace;color:{MINT}}}
.cname{{font:700 17.5px/1.1 'Space Grotesk';letter-spacing:-.02em}}
.cbody{{flex:1;background:{CARD};padding:10px 14px 6px}}
.lab{{font:600 9.5px 'IBM Plex Mono',monospace;letter-spacing:.15em;color:{GREEN};padding:4px 0 4px;border-bottom:1.5px dashed {RULE}}}
.lab.no{{color:{RED};margin-top:6px}}
.card ul{{list-style:none}}
.card li{{display:flex;gap:8px;align-items:flex-start;font-size:12.4px;line-height:1.32;padding:5.5px 0;border-bottom:1px dotted #DDD5C4}}
.card li:last-child{{border-bottom:0}}
.card li i{{flex:0 0 15px;margin-top:1px}}
.card ul.x li{{color:#3a3732}}
.tear{{height:10px;background:linear-gradient(45deg,{CARD} 5px,transparent 0) 0 0/10px 10px repeat-x,
  linear-gradient(-45deg,{CARD} 5px,transparent 0) 0 0/10px 10px repeat-x;transform:rotate(180deg)}}
.jnote{{margin-top:14px;font:500 10.5px/1.5 'IBM Plex Mono',monospace;color:#3a3732;border-left:4px solid {GREEN};padding:4px 0 4px 12px}}
/* page 9 */
.nope{{display:grid;grid-template-columns:1fr 1fr;gap:12px 16px}}
.np{{display:flex;gap:12px;align-items:flex-start;background:{CARD};border:1.5px solid {INK};border-radius:12px;padding:20px 16px;min-height:118px}}
.np i{{flex:0 0 18px;margin-top:2px}} .np i svg{{width:18px;height:18px}}
.np b{{display:block;font-size:16px;line-height:1.2;margin-bottom:4px;letter-spacing:-.01em}}
.np span{{display:block;font-size:13px;line-height:1.45;color:#3a3732}}
.chk{{list-style:none}}
.chk li{{position:relative;padding:9px 0 9px 26px;font-size:13.4px;line-height:1.38;border-top:1px dashed {RULE}}}
.chk li:first-child{{border-top:0}}
.chk li::before{{content:"";position:absolute;left:0;top:10px;width:14px;height:14px;border:2px solid {INK};border-radius:3px}}
.end{{display:flex;flex-direction:column;justify-content:center}}
.endh{{font:700 28px/1.05 'Space Grotesk';letter-spacing:-.03em;color:{MINT};margin-bottom:8px}}
.end p{{color:{PAPER};font-size:13px;margin-bottom:16px}}
.handle{{align-self:flex-start;background:{HLY};color:{INK};font:600 14px 'IBM Plex Mono';padding:8px 14px;border-radius:999px}}
.src{{margin-top:16px;font:400 9.6px/1.5 'IBM Plex Mono',monospace;color:{MUTED}}}
/* cover */
.cover{{background:{INK};padding:0}}
.cover::before{{background:radial-gradient(700px 520px at 18% 12%,rgba(63,208,127,.16),transparent 60%),radial-gradient(600px 600px at 92% 92%,rgba(255,227,110,.12),transparent 60%)}}
.cv-top{{position:absolute;left:48px;right:48px;top:40px;display:flex;justify-content:space-between;font:600 12px 'IBM Plex Mono';letter-spacing:.2em;color:{HLY}}}
.cv-bigdollar{{position:absolute;left:-30px;top:110px;font:700 760px/1 'Space Grotesk';color:rgba(255,255,255,.035)}}
.rcpt{{position:absolute;left:150px;top:118px;width:470px;transform:rotate(-2.2deg);filter:drop-shadow(0 22px 34px rgba(0,0,0,.55))}}
.rcpt .tear{{height:16px;background:linear-gradient(45deg,{PAPER} 8px,transparent 0) 0 0/16px 16px repeat-x,
  linear-gradient(-45deg,{PAPER} 8px,transparent 0) 0 0/16px 16px repeat-x}}
.rcpt .tear.top{{transform:none}}
.rcpt .tear:not(.top){{transform:rotate(180deg)}}
.rin{{background:{PAPER};padding:20px 34px 22px}}
.rc-shop{{text-align:center;font:600 15px/1.5 'IBM Plex Mono';letter-spacing:.2em}}
.rc-shop span{{font-weight:500;font-size:10px;letter-spacing:.12em;color:{MUTED}}}
.dash{{border-top:2px dashed {RULE};margin:14px 0}}
.rin h1{{font:700 98px/.86 'Space Grotesk';letter-spacing:-.05em;margin:4px 0 12px}}
.rc-sub{{font-size:16px;line-height:1.35;max-width:360px}}
.rin .it{{font-size:12.4px;line-height:2}}
.tot{{display:flex;justify-content:space-between;align-items:baseline;font:600 15px 'IBM Plex Mono';letter-spacing:.06em}}
.tot span:last-child{{font:700 25px 'Space Grotesk';letter-spacing:-.02em;color:{GREEN}}}
.bar{{height:44px;margin:16px 0 8px;background:repeating-linear-gradient(90deg,{INK} 0 2px,transparent 2px 4px,{INK} 4px 7px,transparent 7px 9px,{INK} 9px 10px,transparent 10px 14px)}}
.rc-foot{{text-align:center;font:500 9.5px 'IBM Plex Mono';letter-spacing:.14em;color:{MUTED}}}
.stamp{{position:absolute;right:-48px;top:250px;transform:rotate(14deg);font:700 26px/1 'IBM Plex Mono';letter-spacing:.06em;color:{GREEN};
  border:5px solid {GREEN};border-radius:14px;padding:10px 16px;text-align:center;background:rgba(246,241,230,.0);mix-blend-mode:multiply}}
.cv-hl{{position:absolute;left:48px;bottom:96px;transform:rotate(-3deg)}}
.cv-hl span{{display:inline-block;background:{HLY};color:{INK};font:700 22px 'Space Grotesk';letter-spacing:-.01em;padding:8px 16px}}
.cv-foot{{position:absolute;left:48px;right:48px;bottom:40px;font:500 11px 'IBM Plex Mono';letter-spacing:.08em;color:#A8A193}}
.band{{margin-top:18px;background:{INK};color:{PAPER};border-radius:14px;padding:16px 18px}}
.bandh{{font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.14em;color:{HLY};margin-bottom:10px}}
.three{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px}}
.three b{{display:block;font-size:16px;color:{MINT};margin-bottom:4px}} .three span{{font-size:12.5px;line-height:1.45}}
.fine{{margin-top:12px;font:500 10.5px/1.5 'IBM Plex Mono',monospace;color:{MUTED}}}
.tally{{margin-top:18px;background:{CARD};border:1.5px dashed {INK};border-radius:14px;padding:14px 18px}}
.tallyh{{display:flex;justify-content:space-between;font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.14em;margin-bottom:8px}}
.tallyh span:last-child{{color:{GREEN}}}
.tcols{{display:grid;grid-template-columns:1fr 1fr;gap:0 26px}}
.tl{{display:flex;align-items:flex-end;gap:8px;font:500 11.5px 'IBM Plex Mono',monospace;padding:9px 0 3px}}
.tl b{{flex:1;border-bottom:1.5px solid {RULE}}} .tl em{{font-style:normal;font-weight:600;width:70px;border-bottom:1.5px solid {INK}}}
.tl.tt{{font-weight:600;color:{GREEN}}}
.tnote{{margin-top:10px;font-size:12px;color:#3a3732}}
"""

HTML = f"""<!doctype html><html lang="en-AU"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Claim Sheet {YEAR} · Return Policy</title>
<style>{CSS}</style></head><body>
{cover}{p2}{p3}{''.join(job_pages)}{p9}
</body></html>"""


def render(sheet_dir=None):
    html_path = os.path.join(HERE, "index.html")
    pdf_path = os.path.join(HERE, "claim-sheet.pdf")
    with open(html_path, "w") as f:
        f.write(HTML)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto("file://" + html_path)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        pg.pdf(path=pdf_path, format="A4", print_background=True, prefer_css_page_size=True)
        b.close()
    print("wrote", pdf_path)
    if sheet_dir:
        os.makedirs(sheet_dir, exist_ok=True)
        subprocess.run(["pdftoppm", "-r", "70", "-png", pdf_path, os.path.join(sheet_dir, "cs")], check=True)
        pngs = sorted(x for x in os.listdir(sheet_dir) if x.startswith("cs") and x.endswith(".png"))
        subprocess.run(["montage", *[os.path.join(sheet_dir, x) for x in pngs], "-tile", "5x", "-geometry", "+8+8",
                        "-background", "#888", os.path.join(sheet_dir, "claim-sheet-contact.png")], check=True)
        print("sheet", os.path.join(sheet_dir, "claim-sheet-contact.png"))


if __name__ == "__main__":
    d = sys.argv[sys.argv.index("--sheet") + 1] if "--sheet" in sys.argv else None
    render(d)
