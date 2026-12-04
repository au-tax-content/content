"""New ABN Starter Kit (Retained lead magnet, 2026-27).

Builds index.html (A4 portrait, ledger-on-letterhead look) and prints it to abn-starter-kit.pdf with Playwright.
Every figure comes from ato.gov.au pages checked on 5 Dec 2026 (figures.md, "## 5 Dec 2026: lead magnets").
The set-aside table is computed below two independent ways and the results must agree.

    python3 leadmagnets/abn-starter-kit/make.py            # writes index.html + abn-starter-kit.pdf
    python3 leadmagnets/abn-starter-kit/make.py --sheet D  # also writes page PNGs + contact sheet into folder D
"""
import os, subprocess, sys
from decimal import Decimal as D, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "brand"))
from motion import coin_mascot  # noqa: E402  (Penny)

CHECKED = "5 Dec 2026"
YEAR = "2026–27"
FOOT = (f"General information only, not personal advice. Rules as at {CHECKED}, {YEAR} income year. "
        "Check ato.gov.au or a registered tax agent for your situation.")

NAVY, NAVY2, BONE, PAPER, BRASS, BRASS_D = "#0F1B2D", "#1B2A41", "#F4F0E8", "#FBF8F2", "#B08D57", "#7A5C2E"
STONE, RULE, MUTED, GREEN, RED = "#E6DFD2", "#D9CFBE", "#5A6474", "#2E7D5B", "#A8432F"

# ---------------------------------------------------------------- set-aside arithmetic (2026-27 resident rates)
BANDS = [(18200, D("0")), (45000, D("0.15")), (135000, D("0.30")), (190000, D("0.37")), (None, D("0.45"))]


def tax_bracket(ti):
    """ATO table form: base amount + marginal rate over the threshold."""
    ti = D(ti)
    if ti <= 18200: return D(0)
    if ti <= 45000: return (ti - 18200) * D("0.15")
    if ti <= 135000: return D(4020) + (ti - 45000) * D("0.30")
    if ti <= 190000: return D(31020) + (ti - 135000) * D("0.37")
    return D(51370) + (ti - 190000) * D("0.45")


def tax_bands(ti):
    """Independent check: sum each band slice."""
    ti, lo, t = D(ti), D(0), D(0)
    for hi, r in BANDS:
        top = ti if hi is None else min(ti, D(hi))
        if top > lo: t += (top - lo) * r
        if hi is None or ti <= hi: break
        lo = D(hi)
    return t


assert tax_bracket(45000) == 4020 and tax_bracket(135000) == 31020 and tax_bracket(190000) == 51370
PROFITS = [20000, 40000, 60000, 80000, 100000, 120000, 150000]
ROWS = []
for p in PROFITS:
    t = tax_bracket(p)
    assert t == tax_bands(p), p
    ml = D(p) * D("0.02")
    sbo = min(t * D("0.16"), D(1000))
    total = t + ml - sbo
    pct = (total / p * 100).quantize(D("0.1"), ROUND_HALF_UP)
    month = (total / 12).quantize(D("1"), ROUND_HALF_UP)
    ROWS.append((p, t, ml, sbo, total, pct, month))
# hand-checked anchors
assert ROWS[3][4] == D("15120") and ROWS[4][4] == D("21520") and ROWS[0][4] == D("626.8")


def money(x, dp=0):
    q = D(1) if dp == 0 else D("0.01")
    return "$" + f"{D(x).quantize(q, ROUND_HALF_UP):,}"


# ---------------------------------------------------------------- helpers
def penny(size, style=""):
    m = coin_mascot(size)
    return f'<div style="position:absolute;{style}">{m.replace("position:absolute;left:0px;top:0px;", "position:relative;")}</div>'


def head(label):
    return (f'<div class="lh"><div class="lh-l"><span class="coin"></span>RETAINED</div>'
            f'<div class="lh-r">NEW ABN STARTER KIT · {YEAR}<br><span>{label}</span></div></div>')


def foot(n, total):
    return f'<div class="ft"><span>{FOOT}</span><span class="pn">{n} / {total}</span></div>'


def page(inner, n, total, label, cls=""):
    return f'<section class="page ledger {cls}">{head(label)}{inner}{foot(n, total)}</section>'


def check(title, body, tag=None):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    return f'<div class="ck"><span class="box"></span><div><div class="ckt">{title}{t}</div><div class="ckb">{body}</div></div></div>'


TOTAL = 6

# ---------------------------------------------------------------- page 1: cover
cover = f'''<section class="page cover">
  <div class="cv-rule"></div>
  <div class="cv-top"><div class="lh-l light"><span class="coin"></span>RETAINED</div><div class="cv-tr">FREE KIT · {YEAR} INCOME YEAR</div></div>
  <div class="cv-kick">FOR NEW ABN HOLDERS AND FIRST-YEAR SOLE TRADERS</div>
  <h1>New ABN<br><em>Starter Kit</em></h1>
  <p class="cv-sub">Year one, done properly: the checklist, the set-aside numbers and the calendar,
  checked against ato.gov.au.</p>
  <div class="cv-card">
    <div class="cv-card-h"><span>LEDGER · SET-ASIDE PREVIEW</span><span>P.4</span></div>
    <div class="cv-line"><span>Net business profit</span><b></b><em>$80,000</em></div>
    <div class="cv-line"><span>Income tax ({YEAR} resident rates)</span><b></b><em>$14,520</em></div>
    <div class="cv-line"><span>Medicare levy 2%</span><b></b><em>$1,600</em></div>
    <div class="cv-line"><span>Small business income tax offset</span><b></b><em class="g">−$1,000</em></div>
    <div class="cv-line tot"><span>Set aside</span><b></b><em>$15,120</em></div>
    <div class="cv-pct">18.9<small>% of profit</small></div>
  </div>
  <div class="cv-toc">
    <div><span>01</span>First-year checklist, part one<em>p.2</em></div>
    <div><span>02</span>First-year checklist, part two<em>p.3</em></div>
    <div><span>03</span>How much to set aside<em>p.4</em></div>
    <div><span>04</span>Your first-year calendar<em>p.5</em></div>
    <div><span>05</span>Year-end review<em>p.6</em></div>
  </div>
  {penny(180, "right:60px;top:610px;transform:rotate(-6deg)")}
  <div class="cv-foot">@retained.au · Education only. Not tax advice. We don't prepare or lodge returns.</div>
</section>'''

# ---------------------------------------------------------------- page 2: checklist I
p2 = page(f'''
  <div class="kick">FIRST-YEAR CHECKLIST · PART ONE</div>
  <h2>Set it up right <em>once</em></h2>
  <p class="lede">Tick these off in your first weeks. Each one is cheap to do now and painful to fix later.</p>
  <div class="sec"><div class="sech"><span>A</span>Registrations</div>
    {check("Get your ABN", "Your 11-digit Australian business number identifies your business to government and customers. Apply through the Business Registration Service (business.gov.au), which also handles other key registrations.")}
    {check("Trading under a different name?", "If you trade under anything other than your own name, you'll generally need to register a business name too. business.gov.au explains how.")}
    {check("Know your GST line", f"You must register for GST within <b>21 days</b> of your GST turnover reaching <b class='m'>$75,000</b> or more. GST turnover is your total business <b>income, not profit</b>: this month plus the previous 11 (current), or this month plus the next 11 (projected). Below that, registering is optional. You need an ABN first.", "$75K")}
    {check("Driving passengers? Different rule", "Taxi, limousine and ride-sourcing (rideshare) drivers must register for GST from the start, whatever their turnover.")}
  </div>
  <div class="sec"><div class="sech"><span>B</span>Money and records</div>
    {check("Open a separate business bank account", "Sole traders don't have to, but the ATO says it's advisable so business and personal money stay apart. Partnerships, companies and trusts must have one.")}
    {check("Pick a record system and keep everything 5 years", "You must keep records of every transaction for your tax, GST and super affairs. Most records need to be kept for <b class='m'>5 years</b>. Digital is fine, as long as records are protected from being altered.", "5 YRS")}
    {check("Set money aside from every payment", "No employer is withholding tax for you now. The ATO suggests putting money aside for your expected tax bill, making tax pre-payments, or voluntarily entering PAYG instalments. Page 4 shows how much.")}
  </div>
  <div class="strip"><div class="strip-n">ABN<span>≠</span>GST</div><div><b>Having an ABN doesn't mean you charge GST.</b>
  For most new sole traders, registering is only required once GST turnover reaches $75,000 (drivers carrying passengers for a fare register from the start). Not registered? Don't charge GST.</div></div>
''', 2, TOTAL, "PAGE 2 · CHECKLIST")

# ---------------------------------------------------------------- page 3: checklist II
p3 = page(f'''
  <div class="kick">FIRST-YEAR CHECKLIST · PART TWO</div>
  <h2>Lodge, pay, and <em>keep more</em></h2>
  <div class="sec"><div class="sech"><span>C</span>Lodging and paying</div>
    {check("Diary your BAS dates (once you're registered for GST)", "Quarterly BAS is due <b class='m'>28 Oct</b>, <b class='m'>28 Feb</b>, <b class='m'>28 Apr</b> and <b class='m'>28 Jul</b>. Monthly BAS is due on the 21st of the next month. Due date on a weekend or public holiday? You have until the next business day. Lodging online may get you an extra 2 weeks, except for the Oct–Dec quarter.")}
    {check("Know when PAYG instalments kick in", "The ATO enters you automatically when <b>all three</b> apply: instalment income of <b class='m'>$4,000+</b> on your latest return, tax payable of <b class='m'>$1,000+</b> on your latest assessment, and notional tax of <b class='m'>$500+</b>. New to business? The ATO says it's a good idea to enter voluntarily.")}
    {check("Your own tax return", "As a sole trader, your business profit goes in your individual return. Lodging it yourself? It's due by <b class='m'>31 October</b>. Registered tax agents can generally lodge later.")}
  </div>
  <div class="sec"><div class="sech"><span>D</span>Super for yourself</div>
    {check("No one pays super guarantee for you", "Sole traders don't have to pay super guarantee for themselves. You can choose to make personal contributions, and most people can claim a tax deduction for them until they turn 75.")}
    {check("Claiming it? Paperwork first", f"Give your fund a <b>notice of intent</b> and get its acknowledgment <b>before</b> you claim the deduction in your return. Deducted contributions count toward the concessional cap: <b class='m'>$32,500</b> in {YEAR}. The catch: that money is locked in super until you can access it.", "$32.5K")}
  </div>
  <div class="sec"><div class="sech"><span>E</span>Two concessions worth knowing</div>
    {check("Instant asset write-off", "Business assets costing <b class='m'>less than $20,000</b> each can be written off in the year they're first used or installed ready for use, if aggregated turnover is under <b class='m'>$10 million</b>. Permanent from 1 July 2026. Dearer assets can go into the small business pool (15% in year one, 30% after). The catch: you still spend the cash, and the deduction only saves tax at your rate.", "$20K")}
    {check("Small business income tax offset", "Sole traders (and partners) with aggregated turnover under <b class='m'>$5 million</b> get <b class='m'>16%</b> off the income tax on their net small business income, up to <b class='m'>$1,000</b> a year. The ATO works it out from your return; it's built into page 4.", "16%")}
  </div>
''', 3, TOTAL, "PAGE 3 · CHECKLIST")

# ---------------------------------------------------------------- page 4: set-aside table
maxpct = max(r[5] for r in ROWS)
trs = "".join(
    f'<tr><td class="p">{money(p)}</td><td>{money(t)}</td><td>{money(ml)}</td><td class="neg">−{money(s)}</td>'
    f'<td class="tot">{money(tot)}</td><td class="pct"><div class="barw"><div class="bar" style="width:{float(pc) / float(maxpct) * 100:.0f}%"></div></div><span>{pc}%</span></td>'
    f'<td>{money(mo)}</td></tr>'
    for p, t, ml, s, tot, pc, mo in ROWS)

p4 = page(f'''
  <div class="kick">THE NUMBER EVERY NEW SOLE TRADER ASKS FOR</div>
  <h2>How much to <em>set aside</em></h2>
  <p class="lede" style="max-width:470px">Estimated income tax plus Medicare levy, less the small business income tax offset, for an Australian-resident
  sole trader with no other income, at {YEAR} rates. Move the % into a separate account each time you're paid.</p>
  <table class="sa">
    <thead><tr><th>Net business profit</th><th>Income tax</th><th>Medicare levy 2%</th><th>Small business offset</th><th>Set aside</th><th>% of profit</th><th>Per month</th></tr></thead>
    <tbody>{trs}</tbody>
  </table>
  <div class="row2">
    <div class="panel">
      <div class="ph">THE METHOD</div>
      <ol class="meth">
        <li><b>Income tax</b> on profit at {YEAR} resident rates: nil to $18,200; 15c per $1 to $45,000; $4,020 + 30c to $135,000; $31,020 + 37c to $190,000; $51,370 + 45c above.</li>
        <li><b>Add Medicare levy</b>: 2% of taxable income.</li>
        <li><b>Subtract the offset</b>: 16% of the income tax, capped at $1,000.</li>
      </ol>
      <div class="ex"><span>EXAMPLE · $80,000 PROFIT</span>
        $4,020 + 30% × $35,000 = <b>$14,520</b> tax, + $1,600 Medicare levy, − $1,000 offset (16% would be $2,323, capped)
        = <b class="g">$15,120</b>, or 18.9%.</div>
    </div>
    <div class="panel navy">
      <div class="ph">WHAT THIS TABLE LEAVES OUT</div>
      <ul class="lo">
        <li><b>Other income</b>, such as a job or investments. It pushes your business profit into higher brackets.</li>
        <li><b>Study loan (HELP) repayments</b>, which come on top.</li>
        <li><b>Medicare levy low-income reduction and surcharge.</b></li>
        <li><b>Other tax offsets</b>, like the low income tax offset. At lower profits your real bill can be smaller, so treat those rows as a ceiling.</li>
        <li><b>GST.</b> If you're registered, the GST you collect isn't yours. Hold it separately for your BAS.</li>
      </ul>
    </div>
  </div>
  <div style="position:absolute;right:50px;top:96px;width:120px;height:120px;border-radius:50%;background:{NAVY}"></div>{penny(92, "right:64px;top:104px;transform:rotate(8deg)")}
''', 4, TOTAL, "PAGE 4 · SET-ASIDE TABLE")

# ---------------------------------------------------------------- page 5: calendar
MONTHS = [
    ("JUL", "2026", [("b", "1", "New income year. New rates, $32,500 super cap, $20K write-off now permanent"), ("q", "28", "BAS: Apr–Jun 2026 quarter")]),
    ("AUG", "2026", [("h", "", "Habit: reconcile the bank account and move this month's set-aside")]),
    ("SEP", "2026", [("h", "", "Check GST turnover against $75,000 (last 11 months + this one)")]),
    ("OCT", "2026", [("q", "28", "BAS: Jul–Sep quarter"), ("r", "31", "2025–26 return due if you lodge yourself")]),
    ("NOV", "2026", [("h", "", "Busy season ahead? Top up the set-aside account")]),
    ("DEC", "2026", [("h", "", "Half-year check: profit so far × 2 = rough full-year estimate")]),
    ("JAN", "2027", [("h", "", "Check GST turnover, projected over the next 11 months too")]),
    ("FEB", "2027", [("q", "28", "BAS: Oct–Dec quarter. Falls on a Sunday, so next business day")]),
    ("MAR", "2027", [("h", "", "Reconcile; file receipts digitally")]),
    ("APR", "2027", [("q", "28", "BAS: Jan–Mar quarter")]),
    ("MAY", "2027", [("p", "", "Plan: assets you need before year end? Personal super contributions?")]),
    ("JUN", "2027", [("p", "30", "Year ends. To write off an asset in 2026–27 it must be first used or installed by now")]),
    ("JUL", "2027", [("b", "1", "New income year"), ("q", "28", "BAS: Apr–Jun 2027 quarter")]),
    ("AUG", "2027", [("p", "", "Deducting super? Send the notice of intent and get the acknowledgment before you lodge")]),
    ("SEP", "2027", [("h", "", "Gather records for your first full return")]),
    ("OCT", "2027", [("q", "28", "BAS: Jul–Sep 2027 quarter"), ("r", "31", "2026–27 return due if you lodge yourself")]),
]
cells = ""
for m, y, evs in MONTHS:
    ev = "".join(f'<div class="ev {k}">{f"<b>{d}</b>" if d else ""}<span>{t}</span></div>' for k, d, t in evs)
    cells += f'<div class="mo{" fy" if y == "2027" and m in ("JUL", "AUG", "SEP", "OCT") else ""}"><div class="moh"><span>{m}</span><em>{y}</em></div>{ev}</div>'

p5 = page(f'''
  <div class="kick">ONE PAGE, ON THE FRIDGE</div>
  <h2>Your first-year <em>calendar</em></h2>
  <p class="lede">The {YEAR} income year runs 1 July 2026 to 30 June 2027, and its return is due in the months after.
  BAS dates only apply once you're registered for GST (quarterly shown).</p>
  <div class="legend"><span class="lg q">BAS due</span><span class="lg r">Tax return</span><span class="lg p">Plan before 30 June</span><span class="lg b">Year marker</span><span class="lg h">Monthly habit</span></div>
  <div class="cal">{cells}</div>
  <div class="every"><b>EVERY MONTH</b><span>Reconcile your bank account</span><span>Save receipts (photos OK)</span><span>Move the set-aside %</span><span>Check GST turnover</span></div>
''', 5, TOTAL, "PAGE 5 · CALENDAR")

# ---------------------------------------------------------------- page 6: review + close
p6 = page(f'''
  <div class="kick">BEFORE 30 JUNE 2027</div>
  <h2>The year-end <em>review</em></h2>
  <p class="lede">Ten minutes in May or June. These are the questions that change the bill, or stop a surprise one.</p>
  <div class="rev">
    <div class="rq"><span>01</span><div><b>Did GST turnover pass $75,000?</b>If so, you had 21 days to register. Income, not profit.</div></div>
    <div class="rq"><span>02</span><div><b>Is the set-aside account on track?</b>Compare it with your row on page 4, plus any GST you've collected.</div></div>
    <div class="rq"><span>03</span><div><b>Any assets to buy?</b>Under $20,000 each can be written off, but only once first used or installed ready for use by 30 June. Only buy what the business needs.</div></div>
    <div class="rq"><span>04</span><div><b>Personal super contribution?</b>It can cut your taxable income, inside the $32,500 concessional cap. Notice of intent first, and the money is locked away.</div></div>
    <div class="rq"><span>05</span><div><b>Records complete?</b>Every transaction, kept for 5 years, protected from changes.</div></div>
    <div class="rq"><span>06</span><div><b>Outgrowing sole trader?</b>Companies and trusts change how profit is taxed, with real costs and rules. Worth paying a registered adviser to set up properly.</div></div>
  </div>
  <div class="close">
    <div><div class="close-h">Keep more of what you make.</div>
    <p>Plain-English tax strategy for business owners, a few times a week.</p>
    <div class="handle">Follow @retained.au</div></div>
    {penny(150, "right:44px;top:-34px;transform:rotate(6deg)")}
  </div>
  <div class="src">Sources, all ato.gov.au, checked {CHECKED}: Tax rates for Australian residents; What is the Medicare levy;
  Small business income tax offset; Registering for GST; Before you start a business; Overview of record-keeping rules for business;
  Due dates for lodging and paying your BAS; Starting PAYG instalments; Super for sole traders and partnerships; Personal super contributions;
  Contributions caps; $20,000 instant asset write-off here to stay; Preparing your tax return. Retained is an education account,
  not a registered tax agent.</div>
''', 6, TOTAL, "PAGE 6 · REVIEW")

CSS = f"""
@font-face{{font-family:'DM Serif Display';src:url('../../brand/fonts/dmserif.woff2');font-weight:400}}
@font-face{{font-family:'IBM Plex Mono';src:url('../../brand/fonts/ibm-plex-mono-latin-400-normal.woff2');font-weight:400}}
@font-face{{font-family:'IBM Plex Mono';src:url('../../brand/fonts/ibm-plex-mono-latin-500-normal.woff2');font-weight:500}}
@font-face{{font-family:'IBM Plex Mono';src:url('../../brand/fonts/ibm-plex-mono-latin-600-normal.woff2');font-weight:600}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{background:#CFC7B8}}
body{{font-family:Inter,'Helvetica Neue',Arial,sans-serif;color:{NAVY};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;background:{BONE};padding:96px 50px 66px 74px;
  page-break-after:always;break-after:page;margin:0 auto}}
.page:last-child{{page-break-after:auto;break-after:auto}}
@media screen{{.page{{margin:24px auto;box-shadow:0 8px 30px rgba(0,0,0,.2)}}}}
.ledger{{background:{BONE} repeating-linear-gradient(180deg,transparent 0 27px,rgba(15,27,45,.055) 27px 28px)}}
.ledger::before{{content:"";position:absolute;left:52px;top:0;bottom:0;width:3px;border-left:1px solid rgba(168,67,47,.35);border-right:1px solid rgba(168,67,47,.35)}}
.lh{{position:absolute;left:74px;right:50px;top:30px;display:flex;justify-content:space-between;align-items:flex-start;padding-bottom:10px;
  border-bottom:1px solid {BRASS};box-shadow:0 3px 0 -2px {BRASS}}}
.lh::after{{content:"";position:absolute;left:0;right:0;bottom:-5px;border-bottom:1px solid {BRASS}}}
.lh-l{{display:flex;align-items:center;gap:9px;font:600 13px 'IBM Plex Mono',monospace;letter-spacing:.32em;color:{NAVY}}}
.lh-l.light{{color:{BONE}}}
.coin{{width:18px;height:18px;border-radius:50%;background:radial-gradient(circle at 38% 32%,#F6D58E,#C9A15F 62%,#8E6A2E);border:1.5px solid {BRASS_D}}}
.lh-r{{text-align:right;font:500 9.5px/1.5 'IBM Plex Mono',monospace;letter-spacing:.14em;color:{MUTED}}}
.lh-r span{{color:{BRASS_D}}}
.ft{{position:absolute;left:74px;right:50px;bottom:22px;display:flex;gap:20px;justify-content:space-between;align-items:flex-end;
  font:400 8.6px/1.4 'IBM Plex Mono',monospace;color:{MUTED};border-top:1px solid {RULE};padding-top:7px}}
.ft .pn{{font-weight:600;font-size:11px;color:{NAVY};white-space:nowrap}}
.kick{{font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.2em;color:{BRASS_D};margin-bottom:8px}}
h2{{font:400 42px/1.02 'DM Serif Display',serif;letter-spacing:-.01em;color:{NAVY}}}
h2 em{{font-style:normal;color:{BRASS}}}
.lede{{font-size:13.5px;line-height:1.5;color:#2C3a4f;margin:10px 0 16px;max-width:560px}}
b{{font-weight:700}} b.m{{font-family:'IBM Plex Mono',monospace;font-weight:600;color:{BRASS_D}}}
.sec{{margin-top:12px}}
.sech{{display:flex;align-items:center;gap:10px;font:400 21px 'DM Serif Display',serif;padding-bottom:6px;border-bottom:1.5px solid {NAVY};margin-bottom:2px}}
.sech span{{width:24px;height:24px;border-radius:50%;background:{NAVY};color:{BRASS};font:600 12px/24px 'IBM Plex Mono';text-align:center}}
.ck{{display:flex;gap:12px;padding:10px 0 10px;border-bottom:1px dashed {RULE}}}
.ck .box{{flex:0 0 15px;height:15px;border:1.6px solid {NAVY};border-radius:3px;margin-top:2px;background:{PAPER}}}
.ckt{{font-weight:700;font-size:14.2px;margin-bottom:3px;display:flex;align-items:center;gap:8px}}
.ckb{{font-size:12.8px;line-height:1.52;color:#2C3a4f}}
.tag{{font:600 9.5px 'IBM Plex Mono';letter-spacing:.08em;background:{NAVY};color:{BRASS};padding:2px 7px;border-radius:999px}}
/* table */
table.sa{{width:100%;border-collapse:collapse;margin:4px 0 18px;background:{PAPER};border:1.5px solid {NAVY}}}
.sa th{{background:{NAVY};color:{BONE};font:600 9.2px/1.3 'IBM Plex Mono',monospace;letter-spacing:.06em;text-transform:uppercase;padding:10px 8px;text-align:right}}
.sa th:first-child,.sa td:first-child{{text-align:left;padding-left:14px}}
.sa td{{font:500 13.4px 'IBM Plex Mono',monospace;padding:15px 8px;text-align:right;border-bottom:1px solid {RULE}}}
.sa tr:nth-child(even) td{{background:rgba(176,141,87,.07)}}
.sa td.p{{font-weight:600}}
.sa td.neg{{color:{GREEN}}}
.sa td.tot{{font-weight:600;font-size:14px;background:rgba(176,141,87,.16)!important;color:{NAVY}}}
.sa td.pct{{white-space:nowrap}}
.barw{{display:inline-block;width:62px;height:8px;background:{STONE};border-radius:4px;margin-right:8px;vertical-align:middle;overflow:hidden}}
.bar{{height:100%;background:{BRASS};border-radius:4px}}
.sa td.pct span{{display:inline-block;width:44px;font-weight:600}}
.row2{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.panel{{background:{PAPER};border:1.5px solid {NAVY};border-radius:10px;padding:15px 17px}}
.panel.navy{{background:{NAVY};color:{BONE}}}
.ph{{font:600 10px 'IBM Plex Mono',monospace;letter-spacing:.16em;color:{BRASS_D};margin-bottom:8px}}
.panel.navy .ph{{color:{BRASS}}}
.meth{{padding-left:18px}} .meth li{{font-size:12.8px;line-height:1.48;margin-bottom:6px}}
.meth li::marker{{font-family:'IBM Plex Mono';font-weight:600;color:{BRASS_D}}}
.ex{{margin-top:8px;border-top:1px dashed {RULE};padding-top:9px;font:500 11.2px/1.6 'IBM Plex Mono',monospace}}
.ex span{{display:block;font-weight:600;font-size:9.5px;letter-spacing:.14em;color:{BRASS_D};margin-bottom:2px}}
.g{{color:{GREEN}}}
.lo{{list-style:none}} .lo li{{font-size:12.6px;line-height:1.47;padding:6px 0 6px 16px;position:relative;border-top:1px solid {NAVY2}}}
.lo li:first-child{{border-top:0}}
.lo li::before{{content:"";position:absolute;left:0;top:11px;width:7px;height:7px;background:{BRASS};border-radius:50%}}
.lo b{{color:#fff}}
/* calendar */
.legend{{display:flex;gap:14px;flex-wrap:wrap;margin-bottom:10px;font:500 9.8px 'IBM Plex Mono',monospace;color:{MUTED}}}
.lg{{display:flex;align-items:center;gap:6px}} .lg::before{{content:"";width:11px;height:11px;border-radius:3px}}
.lg.q::before{{background:{BRASS}}} .lg.r::before{{background:{GREEN}}} .lg.p::before{{background:{BONE};border:2px solid {NAVY}}}
.lg.b::before{{background:{NAVY}}} .lg.h::before{{background:{STONE}}}
.cal{{display:grid;grid-template-columns:repeat(4,1fr);gap:9px}}
.mo{{background:{PAPER};border:1.2px solid {NAVY};border-radius:8px;min-height:172px;padding:0 0 6px;overflow:hidden}}
.mo.fy{{border-style:dashed}}
.moh{{display:flex;justify-content:space-between;align-items:baseline;background:{NAVY};color:{BONE};padding:6px 9px}}
.moh span{{font:400 17px 'DM Serif Display'}} .moh em{{font:500 9.5px 'IBM Plex Mono';font-style:normal;color:{BRASS}}}
.mo.fy .moh{{background:{NAVY2}}}
.ev{{margin:7px 7px 0;padding:6px 8px;border-radius:5px;font-size:11.2px;line-height:1.32;display:flex;gap:6px;align-items:flex-start}}
.ev b{{font:600 12px 'IBM Plex Mono';flex:0 0 auto}}
.ev.q{{background:{BRASS};color:{NAVY}}} .ev.r{{background:{GREEN};color:#fff}} .ev.p{{border:1.5px solid {NAVY};background:{BONE}}}
.ev.b{{background:{NAVY};color:{BONE}}} .ev.h{{background:{STONE};color:#2C3a4f}}
.every{{margin-top:14px;display:flex;flex-wrap:wrap;gap:7px;align-items:center;font-size:11.5px}} .every span{{white-space:nowrap}}
.every b{{font:600 10px 'IBM Plex Mono';letter-spacing:.16em;color:{BRASS_D};margin-right:4px}}
.every span{{border:1.2px solid {NAVY};border-radius:999px;padding:4px 9px;background:{PAPER}}}
/* review */
.rev{{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px}}
.rq{{display:flex;gap:12px;background:{PAPER};border:1.4px solid {NAVY};border-radius:10px;padding:16px 16px;min-height:136px}}
.rq span{{font:400 30px/1 'DM Serif Display';color:{BRASS}}}
.rq b{{display:block;font-size:15px;margin-bottom:4px}}
.rq div{{font-size:13px;line-height:1.48;color:#2C3a4f}}
.close{{position:relative;margin-top:28px;background:{NAVY};color:{BONE};border-radius:12px;padding:24px 26px;min-height:150px}}
.close-h{{font:400 30px/1.05 'DM Serif Display';color:{BONE};margin-bottom:6px}}
.close p{{font-size:13px;color:#C9C2B4;margin-bottom:14px;max-width:390px}}
.handle{{display:inline-block;background:{BRASS};color:{NAVY};font:600 13.5px 'IBM Plex Mono';padding:8px 14px;border-radius:999px}}
.src{{margin-top:16px;font:400 9.2px/1.55 'IBM Plex Mono',monospace;color:{MUTED}}}
/* cover */
.cover{{background:{NAVY};padding:0;color:{BONE}}}
.cover::before{{content:"";position:absolute;inset:0;background:radial-gradient(700px 540px at 85% 8%,rgba(201,161,95,.22),transparent 60%),
  repeating-linear-gradient(180deg,transparent 0 27px,rgba(244,240,232,.035) 27px 28px)}}
.cv-rule{{position:absolute;left:0;right:0;top:0;height:10px;background:{BRASS}}}
.cv-top{{position:absolute;left:58px;right:58px;top:46px;display:flex;justify-content:space-between;align-items:center}}
.cv-tr{{font:500 10.5px 'IBM Plex Mono';letter-spacing:.16em;color:{BRASS}}}
.cv-kick{{position:absolute;left:58px;top:150px;font:600 11px 'IBM Plex Mono';letter-spacing:.2em;color:{BRASS}}}
.cover h1{{position:absolute;left:54px;top:178px;font:400 100px/.95 'DM Serif Display';letter-spacing:-.015em;color:{BONE}}}
.cover h1 em{{font-style:normal;color:{BRASS}}}
.cv-sub{{position:absolute;left:58px;top:392px;width:470px;font-size:16px;line-height:1.5;color:#D5CFC3}}
.cv-card{{position:absolute;left:58px;top:488px;width:430px;background:{BONE};color:{NAVY};border-radius:6px;padding:18px 22px 16px 34px;
  transform:rotate(-1.5deg);box-shadow:0 24px 40px rgba(0,0,0,.45);
  background-image:repeating-linear-gradient(180deg,transparent 0 25px,rgba(15,27,45,.07) 25px 26px)}}
.cv-card::before{{content:"";position:absolute;left:20px;top:0;bottom:0;border-left:1px solid rgba(168,67,47,.45)}}
.cv-card-h{{display:flex;justify-content:space-between;font:600 9.5px 'IBM Plex Mono';letter-spacing:.16em;color:{BRASS_D};margin-bottom:6px}}
.cv-line{{display:flex;gap:8px;align-items:baseline;font:500 12.4px/26px 'IBM Plex Mono'}}
.cv-line b{{flex:1;border-bottom:2px dotted {RULE};transform:translateY(-4px)}}
.cv-line em{{font-style:normal;font-weight:600}} .cv-line em.g{{color:{GREEN}}}
.cv-line.tot{{border-top:1.5px solid {NAVY};margin-top:4px;font-weight:600;font-size:14px}}
.cv-pct{{position:absolute;right:-118px;top:-34px;width:104px;height:104px;border-radius:50%;background:{BRASS};color:{NAVY};
  font:400 34px/1 'DM Serif Display';display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(8deg);
  box-shadow:0 10px 20px rgba(0,0,0,.35)}}
.cv-pct small{{font:600 8.5px 'IBM Plex Mono';letter-spacing:.06em;margin-top:4px}}
.cv-toc{{position:absolute;left:58px;right:58px;bottom:88px;border-top:1px solid rgba(201,161,95,.5)}}
.cv-toc div{{display:flex;align-items:baseline;gap:14px;font-size:13px;padding:8px 0;border-bottom:1px solid rgba(201,161,95,.25);color:#E7E1D5}}
.cv-toc span{{font:600 11px 'IBM Plex Mono';color:{BRASS};width:22px}}
.cv-toc em{{margin-left:auto;font:500 11px 'IBM Plex Mono';font-style:normal;color:{BRASS}}}
.strip{{margin-top:16px;display:flex;gap:20px;align-items:center;background:{NAVY};color:{BONE};border-radius:10px;padding:16px 20px;font-size:13px;line-height:1.5}}
.strip b{{color:#fff}}
.strip-n{{font:400 30px/1 'DM Serif Display';color:{BRASS};white-space:nowrap}} .strip-n span{{color:{BONE};margin:0 6px}}
.cv-foot{{position:absolute;left:58px;right:58px;bottom:40px;font:500 10.5px 'IBM Plex Mono';letter-spacing:.06em;color:#8E97A6}}
"""

HTML = f"""<!doctype html><html lang="en-AU"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>New ABN Starter Kit {YEAR} · Retained</title>
<style>{CSS}</style></head><body>
{cover}{p2}{p3}{p4}{p5}{p6}
</body></html>"""


def render(sheet_dir=None):
    html_path = os.path.join(HERE, "index.html")
    pdf_path = os.path.join(HERE, "abn-starter-kit.pdf")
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
    for r in ROWS:
        print(" ", money(r[0]), "tax", money(r[1], 2), "ML", money(r[2], 2), "SBO", money(r[3], 2),
              "set aside", money(r[4], 2), f"{r[5]}%", "per month", money(r[6]))
    if sheet_dir:
        os.makedirs(sheet_dir, exist_ok=True)
        subprocess.run(["pdftoppm", "-r", "70", "-png", pdf_path, os.path.join(sheet_dir, "abn")], check=True)
        pngs = sorted(x for x in os.listdir(sheet_dir) if x.startswith("abn") and x.endswith(".png"))
        subprocess.run(["montage", *[os.path.join(sheet_dir, x) for x in pngs], "-tile", "3x", "-geometry", "+8+8",
                        "-background", "#888", os.path.join(sheet_dir, "abn-contact.png")], check=True)
        print("sheet", os.path.join(sheet_dir, "abn-contact.png"))


if __name__ == "__main__":
    d = sys.argv[sys.argv.index("--sheet") + 1] if "--sheet" in sys.argv else None
    render(d)
