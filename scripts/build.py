#!/usr/bin/env python3
"""Builds the static pages of aundreoldacre.com from shared layout + page content.

Run from the repo root:  python3 scripts/build.py
Edit content here (or the data lists below), rebuild, commit the generated HTML.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://aundreoldacre.com"
LINKEDIN = "https://www.linkedin.com/in/aundreoldacre/"
IG_PERSONAL = "https://www.instagram.com/deluxeonline/"
IG_OFFSITE = "https://www.instagram.com/bestinoffsite/"

NAV = [
    ("index.html", "Home"), ("journey.html", "Journey"), ("ventures.html", "Ventures"),
    ("recognition.html", "Recognition"), ("media.html", "Media"), ("blog/", "Writing"),
    ("gallery.html", "Gallery"), ("contact.html", "Contact"),
]

def ext(url, text, cls="text-blue-700 hover:underline font-semibold"):
    return f'<a href="{url}" target="_blank" rel="noopener noreferrer" class="{cls}">{text}</a>'

def mail(text, subject, cls):
    # Address is assembled by assets/site.js at runtime; it never appears in the HTML.
    return f'<a href="contact.html" data-mail data-subject="{escape(subject)}" class="{cls}">{text}</a>'

BTN = "px-5 py-2 bg-blue-700 text-white font-bold rounded hover:bg-blue-900 transition inline-block"
BTN_OUT = "px-5 py-2 text-blue-700 border-2 border-blue-700 font-bold rounded hover:bg-blue-700 hover:text-white transition inline-block"
CARD = "bg-white p-7 rounded-2xl shadow-lg card-hover"


def page(path, title, desc, active, body, extra_head=""):
    depth = path.count("/")
    pre = "../" * depth
    nav_items = []
    for href, label in NAV:
        cur = href == active
        cls = "nav-link px-2 py-1 " + ("border-b-2 border-blue-600 text-blue-700" if cur else "text-gray-700 hover:text-blue-700")
        aria = ' aria-current="page"' if cur else ""
        nav_items.append(f'<a href="{pre}{href}" class="{cls}"{aria}>{label}</a>')
    nav_html = "\n".join(nav_items)
    canonical = SITE + "/" + ("" if path == "index.html" else path.replace("index.html", ""))
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}/assets/aundre-headshot-blue-suit.webp">
<link href="https://cdn.jsdelivr.net/npm/tailwindcss@2.2.19/dist/tailwind.min.css" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@6.5.2/css/all.min.css" rel="stylesheet">
<link href="{pre}assets/site.css" rel="stylesheet">
<script defer src="{pre}assets/site.js"></script>
{extra_head}
</head>
<body class="text-gray-800">
<nav class="bg-white shadow-md sticky top-0 z-50">
  <div class="max-w-7xl mx-auto px-6 py-3 flex justify-between items-center">
    <a href="{pre}index.html" class="font-extrabold text-2xl gradient-text">Aundre Oldacre</a>
    <button class="menu-btn lg:hidden text-gray-700 text-2xl" aria-expanded="false" aria-controls="site-menu" aria-label="Open menu"><i class="fas fa-bars"></i></button>
    <div id="site-menu" class="nav-items hidden lg:flex items-center space-x-5 text-lg font-medium">
      {nav_html}
      <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer" class="hover:text-blue-600" aria-label="Aundre Oldacre on LinkedIn"><i class="fab fa-linkedin fa-lg"></i></a>
    </div>
  </div>
</nav>
<main class="max-w-7xl mx-auto px-4 py-10">
{body.replace("{pre}", pre)}
</main>
<footer class="bg-gray-50 border-t py-5 mt-20">
  <div class="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center px-4 gap-3">
    <div class="text-gray-700">&copy; 2026 Aundre Oldacre. All rights reserved.</div>
    <div class="flex gap-6 items-center text-gray-500">
      <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn" title="LinkedIn" class="hover:text-blue-600"><i class="fab fa-linkedin fa-xl"></i></a>
      <a href="{pre}contact.html" data-mail data-subject="Hello from aundreoldacre.com" aria-label="Email Aundre" title="Email" class="hover:text-blue-600"><i class="fas fa-envelope fa-xl"></i></a>
      <a href="{IG_PERSONAL}" target="_blank" rel="noopener noreferrer" aria-label="Instagram @deluxeonline" title="@deluxeonline" class="hover:text-pink-600 flex items-center gap-2"><i class="fab fa-instagram fa-xl"></i><span class="text-sm">@deluxeonline</span></a>
      <a href="{IG_OFFSITE}" target="_blank" rel="noopener noreferrer" aria-label="Instagram @bestinoffsite" title="@bestinoffsite" class="hover:text-green-700 flex items-center gap-2"><i class="fab fa-instagram fa-xl"></i><span class="text-sm">@bestinoffsite</span></a>
    </div>
  </div>
</footer>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    return path


def h1(dark, blue):
    return f'<h1 class="gradient-text text-4xl md:text-5xl font-extrabold mb-4">{dark} <span class="text-blue-700">{blue}</span></h1>'

def section_title(text, sub=""):
    s = f'<h1 class="section-title gradient-text text-3xl md:text-4xl font-extrabold mb-3">{text}</h1>'
    if sub:
        s += f'<p class="text-lg text-gray-600 max-w-3xl mb-8">{sub}</p>'
    return s


# ---------------------------------------------------------------- Home
PERSON_LD = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Aundre Oldacre","url":"https://aundreoldacre.com/",
"image":"https://aundreoldacre.com/assets/aundre-headshot-blue-suit.webp",
"jobTitle":"Co-Founder and Managing Partner, AoRa Development; Founder and CEO, IncentEdge",
"alumniOf":{"@type":"CollegeOrUniversity","name":"University of Virginia"},
"knowsAbout":["Triple net zero development","Modular construction","Offsite construction","Automated permitting","Incentive stacking","C-PACE","Local Law 97"],
"award":["Winner, NYC DOB Hack the Building Code Innovation Challenge 2021","Nominee, Energy New York Awards 2025"],
"sameAs":["https://www.linkedin.com/in/aundreoldacre/","https://www.instagram.com/deluxeonline/"]}
</script>"""

PIPE = [
    ("fa-map-location-dot", "Scout and acquire", "AI screening of value add, retrofit and new construction sites."),
    ("fa-calculator", "Underwrite", "Cheapest capital first, with every incentive modeled before equity is sized."),
    ("fa-layer-group", "Stack incentives", "Federal, state, utility and local programs matched and tracked. Live in IncentEdge."),
    ("fa-file-circle-check", "Permit automatically", "BIM models checked against code before filing. Won the 2021 DOB challenge."),
    ("fa-industry", "Build in a factory", "A robotic kit of parts for midrise buildings through Modular Midrise."),
    ("fa-leaf", "Operate at triple net zero", "Energy, water and waste closed on site and run as infrastructure."),
]
pipe_html = "".join(
    f'<li class="flex gap-3"><span class="step">{i}</span><div><div class="font-bold text-gray-900"><i class="fas {ic} text-blue-600 mr-1"></i>{t}</div><div class="text-gray-600">{d}</div></div></li>'
    for i, (ic, t, d) in enumerate(PIPE, 1)
)

home = f"""
<section class="hero-band"><div class="max-w-7xl mx-auto px-4 flex flex-col-reverse lg:flex-row lg:items-center gap-10">
  <div class="flex-1">
    {h1("Innovation in the", "Built Environment")}
    <p class="text-xl mb-5 font-semibold">Aundre Oldacre builds triple net zero housing and infrastructure, and the AI tools that make those projects pencil, from site search to permit to factory to grid.</p>
    <ul class="list-disc ml-6 text-lg text-gray-700 space-y-2">
      <li>Co-Founder &amp; Managing Partner, <a href="{{pre}}ventures.html" class="underline text-blue-700 font-semibold">AoRa Development</a></li>
      <li>Founder &amp; CEO, <a href="{{pre}}ventures.html" class="underline text-blue-700 font-semibold">IncentEdge</a> and CityLens</li>
      <li>Former Chair, Off-Site Construction Council, National Institute of Building Sciences (2021 to 2023)</li>
      <li>Winner, NYC Department of Buildings "Hack the Building Code" challenge for automated permitting</li>
      <li>Developing New York's first <b>Triple Net Zero</b> (energy, water, waste) project</li>
    </ul>
    <div class="mt-7 flex flex-wrap gap-5">
      {mail('<i class="fas fa-envelope mr-2"></i>Contact', "Introduction via aundreoldacre.com", BTN)}
      <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer" class="{BTN_OUT}"><i class="fab fa-linkedin mr-2"></i>LinkedIn</a>
    </div>
  </div>
  <div class="flex-1 flex justify-center items-center">
    <img src="{{pre}}assets/aundre-headshot-blue-suit.webp" fetchpriority="high" alt="Aundre Oldacre portrait" class="hero-portrait">
  </div>
</div></section>

<section class="mt-12 grid md:grid-cols-2 gap-8 items-start">
  <div class="{CARD}">
    <h2 class="section-title gradient-text text-2xl mb-3">AI Native Development, One Pipeline</h2>
    <p class="mb-4">Every stage of a real estate project is being turned into software, so deals that could not pencil last year can close this year.</p>
    <ol class="space-y-3">{pipe_html}</ol>
  </div>
  <div class="bg-white rounded-2xl shadow-lg card-hover flex flex-col overflow-hidden">
    <img src="{{pre}}assets/work/aora-center-street.webp" alt="Rendering of AoRa Center in Mount Vernon, New York, at street level" class="w-full h-56 object-cover" loading="lazy">
    <div class="p-7 flex flex-col flex-1">
    <h2 class="section-title gradient-text text-2xl mb-3">New York's First Triple Net Zero Project</h2>
    <p class="mb-3">AoRa Center in Mount Vernon is designed to produce its own energy, recycle its own water and divert its own waste, built with modular methods and financed through layered incentives.</p>
    <ul class="list-disc ml-6 text-gray-800 space-y-1 mb-4">
      <li>Transit oriented, mixed use, MWBE led</li>
      <li>Modular construction, BIM, robotics and digital twins</li>
      <li>Heat pumps, solar, geothermal, storage and water reuse</li>
      <li>Layered incentives: NYSERDA, PACE, IRA credits, green bonds</li>
    </ul>
    <p class="text-sm text-gray-500 mb-4">The same water, waste and energy systems now scale to data center and district energy campuses.</p>
    <span class="inline-flex items-center mt-auto text-blue-600 font-semibold"><i class="fas fa-lightbulb mr-2"></i>"Sustainability and profitability can coexist through innovation."</span>
    </div>
  </div>
</section>

<section class="mt-12 grid md:grid-cols-3 gap-8">
  <a href="{{pre}}blog/dob-made-it-policy.html" class="{CARD} block">
    <div class="text-sm font-semibold text-blue-700 mb-2"><i class="fas fa-pen-nib mr-1"></i>Latest writing</div>
    <h3 class="text-xl font-bold mb-2">We won a hackathon in 2021. In 2026, the city made it policy.</h3>
    <p class="text-gray-600">How our automated permitting entry became DOB Buildings Bulletin 2026-003.</p>
  </a>
  <a href="{{pre}}recognition.html" class="{CARD} block">
    <div class="text-sm font-semibold text-blue-700 mb-2"><i class="fas fa-award mr-1"></i>Recognition</div>
    <h3 class="text-xl font-bold mb-2">ENYA 2025 nominee, NIBS council chair, DOB challenge winner</h3>
    <p class="text-gray-600">Board seats at EIC NY PACE, Decarb Summits and Ember Charter School.</p>
  </a>
  <a href="{{pre}}gallery.html" class="{CARD} block overflow-hidden">
    <div class="text-sm font-semibold text-blue-700 mb-2"><i class="fas fa-images mr-1"></i>Gallery</div>
    <h3 class="text-xl font-bold mb-3">Track at Virginia, DJ Deluxe and life off the clock</h3>
    <div class="grid grid-cols-3 gap-2">
      <img src="{{pre}}assets/gallery/uva-400m.webp" alt="" class="rounded-lg h-20 w-full object-cover" loading="lazy">
      <img src="{{pre}}assets/gallery/djing.webp" alt="" class="rounded-lg h-20 w-full object-cover" loading="lazy">
      <img src="{{pre}}assets/gallery/zipline.webp" alt="" class="rounded-lg h-20 w-full object-cover" loading="lazy">
    </div>
  </a>
</section>
"""
page("index.html", "Aundre Oldacre | Innovation in the Built Environment",
     "Aundre Oldacre builds triple net zero housing and infrastructure and the AI tools behind them: AoRa Development, IncentEdge, CityLens and Modular Midrise.",
     "index.html", home, PERSON_LD)

# ---------------------------------------------------------------- Journey
JOURNEY = [
    ("1994 to 1998", "fa-person-running", "University of Virginia", "Ran the 400 and 800 meters for Virginia Track and Field and earned my bachelor's degree. Track still shapes how I execute: the clock does not negotiate.", "uva-400m.webp"),
    ("1998 to 2006", "fa-building-columns", "Morgan Stanley and Credit Suisse", "Structured finance and government treasuries on Wall Street, learning how capital is priced, stacked and protected. On the side I started C-10 Productions, a music production company.", "morgan-stanley.webp"),
    ("Early 2000s", "fa-house", "Brooklyn brownstones", "Bought and renovated my first homes in Brooklyn and became a multifamily owner operator. Two decades later I still own and run buildings, which keeps every theory honest.", None),
    ("2003", "fa-tv", "DJ Deluxe and the video remix", "Began showcasing video mixes nationally on the Weekend Vibe Show, the first time a video remix aired on a national television show. Mixes followed on BET, MTV and the Vibe Awards stage.", "vibe-awards.webp"),
    ("2005", "fa-video", "Founded VMIX", "Combined DJing, finance and production into VMIX, a media and events company whose clients included Pepsi, Interscope, Def Jam, Sony BMG, BET, ESPN, Ford and Vibe.", "production-studio.webp"),
    ("2018", "fa-city", "Co-founded AoRa Development", "An MWBE certified developer of transit oriented, triple net zero housing in New York. Earned certificates in real estate and construction finance from Cornell and Columbia to sharpen the craft.", None),
    ("2021", "fa-trophy", "NIBS council chair and DOB challenge winner", "Chaired the national Off-Site Construction Council at NIBS, and with Future Insight won the NYC Department of Buildings challenge for 3D automated permitting.", None),
    ("2022", "fa-hand-holding-dollar", "EIC NY PACE board", "Joined the board of the Energy Improvement Corporation, New York's statewide C-PACE program, and later became chair of its Finance Committee.", None),
    ("2024", "fa-microchip", "Founded IncentEdge", "Built an AI incentive intelligence platform, including CityLens for Local Law 97, without a coding background and on a lean budget.", None),
    ("2026", "fa-server", "Modular Midrise and infrastructure", "Designing triple net zero for the Mount Vernon project proved the same water, waste and energy systems work at district scale. That led to sustainable data center and district energy campuses, and to Modular Midrise, our robotic factory venture.", None),
]
j_items = ""
for yr, ic, t, d, img in JOURNEY:
    pic = f'<img src="{{pre}}assets/gallery/{img}" alt="" class="rounded-xl w-full md:w-48 h-36 object-cover" loading="lazy">' if img else ""
    j_items += f"""<li class="timeline-item">
  <span class="timeline-dot"><i class="fas {ic}"></i></span>
  <div class="{CARD} md:flex gap-6 items-center">
    <div class="flex-1"><div class="text-blue-700 font-extrabold text-lg">{yr}</div><h2 class="text-xl font-bold mb-1">{t}</h2><p class="text-gray-700">{d}</p></div>
    {pic}
  </div>
</li>"""
journey = f"""
{section_title("My Journey", "Finance taught me capital. Media taught me speed. Brooklyn brownstones taught me buildings. Everything since has been combining the three.")}
<ol class="timeline">{j_items}</ol>
<div class="mt-12 grid md:grid-cols-2 gap-8">
  <div class="{CARD}">
    <h2 class="font-bold text-xl mb-3 text-blue-700">Education</h2>
    <ul class="list-disc ml-6 space-y-1 text-lg">
      <li>University of Virginia, bachelor's degree, 1998</li>
      <li>Cornell University, commercial real estate certificate</li>
      <li>Columbia University, Construction Finance Management certificate</li>
      <li>AEC Business, Construction Robotics Today, 2022</li>
    </ul>
  </div>
  <div class="{CARD}">
    <h2 class="font-bold text-xl mb-3 text-blue-700">Skills &amp; Expertise</h2>
    <div class="flex flex-wrap gap-2 text-base">
      <span class="bg-blue-100 text-blue-800 px-3 py-1 rounded-full">Triple Net Zero</span>
      <span class="bg-yellow-100 text-yellow-700 px-3 py-1 rounded-full">Modular Construction</span>
      <span class="bg-purple-100 text-purple-700 px-3 py-1 rounded-full">BIM and Automated Permitting</span>
      <span class="bg-gray-200 text-gray-800 px-3 py-1 rounded-full">Incentive Stacking</span>
      <span class="bg-green-100 text-green-700 px-3 py-1 rounded-full">C-PACE Finance</span>
      <span class="bg-pink-100 text-pink-700 px-3 py-1 rounded-full">AI and PropTech</span>
      <span class="bg-indigo-100 text-indigo-700 px-3 py-1 rounded-full">District Energy</span>
      <span class="bg-gray-100 text-gray-800 px-3 py-1 rounded-full">Public Speaking</span>
    </div>
  </div>
</div>
"""
page("journey.html", "Journey | Aundre Oldacre",
     "From UVA track and Wall Street to DJ Deluxe, Brooklyn brownstones, AoRa Development, IncentEdge and triple net zero infrastructure.",
     "journey.html", journey)

# ---------------------------------------------------------------- Ventures
def soc(items):
    return '<div class="flex gap-4 mt-3 text-gray-500">' + "".join(
        f'<a href="{u}" target="_blank" rel="noopener noreferrer" aria-label="{escape(l)}" title="{escape(l)}" class="hover:text-blue-700"><i class="fab {i} fa-lg"></i></a>' for i, u, l in items) + "</div>"

VENTURES = [
    ("aora-development-logo.webp", 188, "AoRa Development", "text-blue-700", "Transit oriented, triple net zero development in New York that combines clean energy, offsite construction and incentive financing to reduce the equity a project needs.", [("https://www.aoradev.com/", "Visit AoRa Development")], [("fa-linkedin", "https://www.linkedin.com/company/aora-development", "AoRa Development on LinkedIn")]),
    ("modular-midrise-logo.webp", 162, "Modular Midrise", "text-green-700", "A robotic, factory finished kit of parts for multifamily housing, built with Garrison Architects and Arup, that shortens schedules, improves quality and reduces waste.", [("https://www.modularmidrise.com/", "Explore Modular Midrise")], []),
    ("incentedge-logo.webp", 208, "IncentEdge", "text-teal-700", "An incentive intelligence platform that matches buildings to grants, rebates and tax credits with a source on every dollar. Its CityLens tool shows New York owners their Local Law 97 exposure.", [("https://www.incentedge.com/", "Explore IncentEdge")], []),
    ("vmix-logo.webp", 126, "VMIX.TV", "text-pink-600", "Founded in 2005, the creative media and events company behind the DJ Deluxe video remixes, producing music, sports and entertainment content for networks and brands.", [("https://www.vmix.tv/", "Visit VMIX.TV"), ("https://thisishowwerock.com/", "Watch the work on This Is How We Rock")], []),
    ("deluxe-xl-logo.webp", 82, "Deluxe XL", "text-yellow-700", "A mobile entertainment and experiential marketing platform built for brand activations, live events and national tours.", [("https://www.deluxexl.com/", "Visit Deluxe XL")], [("fa-instagram", "https://www.instagram.com/deluxexl/", "Deluxe XL on Instagram"), ("fa-facebook", "https://www.facebook.com/deluxexl", "Deluxe XL on Facebook"), ("fa-x-twitter", "https://twitter.com/thedeluxexl", "Deluxe XL on X")]),
    ("custakey-logo.webp", 182, "CustaKey", "text-green-700", "A personalized key and property access venture that Aundre founded and led as CEO.", [("https://custakey.com/", "Visit CustaKey")], []),
]
v_cards = ""
for logo, w, name, color, desc, links, socials in VENTURES:
    lk = "".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer" class="{color} hover:underline font-semibold block">{t}</a>' for u, t in links)
    v_cards += f"""<article class="bg-white p-6 rounded-2xl shadow-md card-hover flex flex-col">
  <div class="venture-logo" style="--logo-width: {w}px"><img src="{{pre}}assets/{logo}" alt="{name} logo" loading="lazy" decoding="async"></div>
  <h2 class="text-xl font-bold mb-2 {color}">{name}</h2>
  <p class="mb-4">{desc}</p>
  <div class="mt-auto space-y-1">{lk}{soc(socials) if socials else ""}</div>
</article>"""
v_cards += f"""<article class="bg-white p-6 rounded-2xl shadow-md card-hover flex flex-col">
  <div class="venture-logo"><i class="fas fa-server text-6xl text-blue-700"></i></div>
  <h2 class="text-xl font-bold mb-2 text-blue-700">Infrastructure</h2>
  <p class="mb-4">Sustainable data center and district energy campuses that pair compute with shared energy, water and waste systems, so host communities gain heat, power and tax base instead of load.</p>
  <div class="mt-auto">{mail("Discuss a partnership", "Infrastructure partnership", "text-blue-700 hover:underline font-semibold")}</div>
</article>"""
ventures = f"""
{section_title("Ventures &amp; Entrepreneurship", "Each company does one job in the development pipeline. Together they move a project from site search to occupancy with fewer handoffs, less equity and a smaller footprint.")}
<div class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">{v_cards}</div>
"""
page("ventures.html", "Ventures | Aundre Oldacre",
     "AoRa Development, Modular Midrise, IncentEdge, VMIX, Deluxe XL, CustaKey and infrastructure ventures led by Aundre Oldacre.",
     "ventures.html", ventures)

# ---------------------------------------------------------------- Recognition
RECOG = [
    ("fa-file-shield", "2026", "DOB Buildings Bulletin 2026-003", "NYC now permits pre filing BIM code compliance software, the approach behind our 2021 winning entry.", "https://www.nyc.gov/assets/buildings/bldgs_bulletins/bb_2026-003.pdf", "Read the bulletin"),
    ("fa-bolt", "2025", "Nominee, Energy New York Awards (ENYA)", "Visionary and Sustainability, presented by the New York Energy Consumers Council.", "https://www.eventbrite.com/e/energy-new-york-awards-2025-tickets-1629037558189", "See the nominees"),
    ("fa-hard-hat", "2025", "Diversity in Construction Ambassador", "New York Build 2025.", "https://www.newyorkbuildexpo.com/diversity-in-construction-ambassadors/aundre-oldacre-managing-partner-aora-development", "New York Build"),
    ("fa-book", "2025", "Marquis Who's Who", "Selected for contributions to management and leadership.", "https://www.24-7pressrelease.com/press-release/519077/aundre-oldacre-recognized-for-contributions-to-the-field-of-management", "Announcement"),
    ("fa-trophy", "2021", "Winner, Hack the Building Code Innovation Challenge", "NYC Department of Buildings, with Future Insight, for a 3D automated permitting platform targeting up to 80% faster approvals.", "https://home4.nyc.gov/site/buildings/dob/pr-innovation-challenge-winners-2021.page", "DOB announcement"),
    ("fa-graduation-cap", "2024", "UVA Sustainability Spotlight", "Featured by the University of Virginia for sustainability leadership.", None, None),
]
BOARDS = [
    ("Energy Improvement Corporation (EIC NY PACE)", "Board member; Chair of the Finance Committee"),
    ("Decarb Summits", "Board member"),
    ("Ember Charter School, Brooklyn", "Board member"),
    ("National Institute of Building Sciences", "Chair, Off-Site Construction Council, 2021 to 2023 (<a class='text-blue-700 underline' target='_blank' rel='noopener noreferrer' href='https://drupal.nibs.org/blog/nibs-board-directors-and-councils-announce-2021-2022-leadership'>NIBS announcement</a>)"),
    ("New York Real Estate Chamber (NYREC)", "Member"),
]
r_cards = ""
for ic, yr, t, d, u, lt in RECOG:
    icon = ' <i class="fas fa-arrow-up-right-from-square text-xs ml-1"></i>'
    link = '<div class="mt-auto pt-3">' + ext(u, lt + icon) + '</div>' if u else ""
    r_cards += f"""<article class="bg-white p-6 rounded-2xl shadow-md card-hover flex flex-col">
  <div class="flex items-center gap-3 mb-3"><span class="icon-badge"><i class="fas {ic}"></i></span><span class="text-blue-700 font-extrabold">{yr}</span></div>
  <h2 class="text-lg font-bold mb-1">{t}</h2><p class="text-gray-700">{d}</p>{link}
</article>"""
b_rows = "".join(f'<li class="py-4 border-b last:border-0"><div class="font-bold">{n}</div><div class="text-gray-600">{r}</div></li>' for n, r in BOARDS)
recognition = f"""
{section_title("Leadership &amp; Recognition", "Awards, nominations and appointments, each linked to the organization that made it.")}
<div class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">{r_cards}</div>
<div class="mt-12 grid md:grid-cols-2 gap-8">
  <div class="{CARD}"><h2 class="font-bold text-2xl mb-2 text-blue-700">Board Memberships &amp; Service</h2><ul>{b_rows}</ul></div>
  <div class="{CARD}">
    <h2 class="font-bold text-2xl mb-4 text-blue-700">Testimonial</h2>
    <blockquote class="italic text-gray-700 text-lg">"Aundre is the consummate professional, expert in his field, focused and exceptionally dedicated. He is a leader and a role model, committed to making a significant contribution to sustainability and community."
      <div class="mt-3 font-semibold not-italic text-base text-right">Andrea Holmes Thompkins</div></blockquote>
  </div>
</div>
"""
page("recognition.html", "Recognition | Aundre Oldacre",
     "Awards, nominations and board service: NYC DOB challenge winner, ENYA 2025 nominee, NIBS Off-Site Construction Council chair, EIC NY PACE board.",
     "recognition.html", recognition)

# ---------------------------------------------------------------- Media
PRESS = [
    ("Modular Building Institute", "2025", "AoRa Development aims for New York's first triple net zero building using modular methods", "https://www.modular.org/2025/12/31/aora-development-aims-for-new-yorks-first-triple-net-zero-building-using-modular-methods/", "bg-green-700", "fa-cubes"),
    ("NYC Department of Buildings", "2021", "DOB announces winners of the Hack the Building Code Innovation Challenge", "https://home4.nyc.gov/site/buildings/dob/pr-innovation-challenge-winners-2021.page", "bg-blue-700", "fa-landmark"),
    ("Engineering News-Record", "2022", "On the Scene, New York: the Hack the Building Code winners", "https://www.enr.com/articles/53519-january-2022-on-the-scene-new-york", "bg-yellow-600", "fa-newspaper"),
    ("NYC Department of Buildings", "2026", "Buildings Bulletin 2026-003 on BIM code compliance software", "https://www.nyc.gov/assets/buildings/bldgs_bulletins/bb_2026-003.pdf", "bg-blue-900", "fa-file-shield"),
    ("National Institute of Building Sciences", "2022", "Annual Report to the President of the United States", "https://nibs.org/wp-content/uploads/2025/04/NIBS_AnnualReport_2022-1.pdf", "bg-gray-700", "fa-flag-usa"),
    ("LinkedIn feature", "2025", "NYC triple net zero building feature", "https://www.linkedin.com/posts/aundreoldacre_decarbonization-sustainableconstruction-activity-7300915843851325440-ksML/", "bg-blue-600", "fa-linkedin-in"),
]
p_cards = ""
for outlet, yr, t, u, bg, ic in PRESS:
    fam = "fab" if ic == "fa-linkedin-in" else "fas"
    p_cards += f"""<a href="{u}" target="_blank" rel="noopener noreferrer" class="bg-white rounded-2xl shadow-md card-hover overflow-hidden flex flex-col">
  <div class="{bg} text-white px-6 py-5 flex items-center justify-between"><span class="font-bold">{outlet}</span><i class="{fam} {ic} text-3xl opacity-80"></i></div>
  <div class="p-6 flex flex-col flex-1"><div class="text-blue-700 font-extrabold mb-1">{yr}</div><h3 class="text-lg font-bold mb-3">{t}</h3><span class="mt-auto text-blue-700 font-semibold">Read <i class="fas fa-arrow-up-right-from-square text-xs ml-1"></i></span></div>
</a>"""
media = f"""
{section_title("Media, Talks &amp; Thought Leadership", "Coverage, talks and appearances on triple net zero, modular construction, automated permitting and AI in real estate.")}
<h2 class="font-bold text-2xl mb-4">In the Press</h2>
<div class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">{p_cards}</div>

<div class="mt-14 grid lg:grid-cols-3 gap-8">
  <div class="{CARD} lg:col-span-2">
    <h2 class="font-bold text-2xl mb-2 text-blue-700">Featured Talk: Triple Net Zero, The Future of Smart Building</h2>
    <p class="mb-4">RETCON Conference. A walkthrough of AoRa's proposed large scale triple net zero (energy, water, waste) smart building.</p>
    {ext("https://retconference.com/videos/2025/#:~:text=Triple%20Net%20Zero%3A%20The%20Future%20of%20Smart%20Building", '<i class="fas fa-play mr-2"></i>Watch in the RETCON video archive', BTN)}
    <h3 class="font-bold text-lg mt-8 mb-2">Selected Appearances</h3>
    <ul class="list-disc pl-6 space-y-1">
      <li>Decarb Summits: Data Center Investing and Planning Summit, 7 World Trade Center, 2026</li>
      <li>New York Build Expo, 2025</li>
      <li>RETCON, IMN, World of Modular and iGlobal Forum</li>
      <li>Commercial Observer panels and NYC Decarbonization Summits</li>
    </ul>
  </div>
  <div class="bg-white rounded-2xl shadow-lg card-hover overflow-hidden">
    <img src="{{pre}}assets/gallery/dj-deluxe-press.webp" alt="Magazine profile of DJ Deluxe, founder and CEO of VMIX" class="w-full h-72 object-cover object-top" loading="lazy">
    <div class="p-6"><h2 class="font-bold text-lg mb-1">From the archive: DJ Deluxe</h2><p class="text-gray-700">A DJ technology conference profile of DJ Deluxe as one of the pioneers of the video mix. See the work on {ext("https://thisishowwerock.com/", "This Is How We Rock")}.</p></div>
  </div>
</div>

<div class="mt-12 max-w-2xl mx-auto text-center">
  <p class="font-semibold text-lg mb-3">Looking for a keynote speaker or advisor on triple net zero, modular construction or AI in real estate?</p>
  {mail('<i class="fas fa-microphone mr-1"></i> Book Aundre for Speaking', "Speaking request", "px-6 py-3 bg-blue-700 text-white rounded font-bold inline-block hover:bg-blue-900 transition")}
</div>
"""
page("media.html", "Media and Talks | Aundre Oldacre",
     "Press coverage, talks and appearances by Aundre Oldacre on triple net zero, modular construction, automated permitting and AI in real estate.",
     "media.html", media)

# ---------------------------------------------------------------- Gallery
GALLERY = [
    ("athletics", "uva-400m.webp", "Racing for Virginia Track and Field."),
    ("athletics", "uva-night-race.webp", "Night meet on the track at Virginia."),
    ("athletics", "uva-track-family-jmu.webp", "Family in the stands at a JMU meet, Virginia shirt on."),
    ("athletics", "soccer-header.webp", "High school yearbook: \"Aundre Oldacre shoots for the sky.\""),
    ("dj", "djing.webp", "Behind the decks as DJ Deluxe."),
    ("dj", "vibe-awards.webp", "DJ Deluxe on stage at the Vibe Awards."),
    ("dj", "production-studio.webp", "In the VMIX production studio."),
    ("dj", "dj-deluxe-press.webp", "DJ technology conference profile of DJ Deluxe and VMIX."),
    ("career", "morgan-stanley.webp", "Morgan Stanley badge from the Wall Street years."),
    ("career", "obama.webp", "Meeting Barack Obama."),
    ("career", "headshot-2022.webp", "Portrait, 2022."),
    ("life", "dad-hbc.webp", "With my dad in my youth soccer days."),
    ("life", "zipline.webp", "Upside down on a zipline. Same approach as most deals."),
    ("life", "skiing.webp", "Ski lodge break between runs."),
]
ALBUMS = [("all", "All"), ("athletics", "Athletics"), ("dj", "DJ Deluxe &amp; VMIX"), ("career", "Career &amp; Events"), ("life", "Family &amp; Life")]
chips = "".join(f'<button class="chip{" chip-on" if k == "all" else ""}" data-album="{k}" aria-pressed="{"true" if k == "all" else "false"}">{l}</button>' for k, l in ALBUMS)
tiles = "".join(f"""<figure class="g-item" data-album="{a}">
  <button class="block w-full text-left" data-full="{{pre}}assets/gallery/{f}" data-caption="{escape(c)}" aria-label="Open photo: {escape(c)}">
    <img src="{{pre}}assets/gallery/{f}" alt="{escape(c)}" loading="lazy" class="rounded-xl w-full shadow-md">
  </button>
  <figcaption class="text-sm text-gray-600 mt-2">{escape(c)}</figcaption>
</figure>""" for a, f, c in GALLERY)
gallery = f"""
{section_title("Gallery", "A look at life beyond the boardroom: track at Virginia, soccer and basketball, the DJ Deluxe years, and the people who matter most.")}
<div class="flex flex-wrap gap-2 mb-8" role="group" aria-label="Filter albums">{chips}</div>
<div class="gallery">{tiles}</div>
<p class="mt-8 text-gray-600">More day to day on Instagram at {ext(IG_PERSONAL, "@deluxeonline")}.</p>
<dialog id="lightbox" class="lightbox">
  <button class="lb-close" aria-label="Close"><i class="fas fa-xmark"></i></button>
  <button class="lb-prev" aria-label="Previous photo"><i class="fas fa-chevron-left"></i></button>
  <img alt="">
  <button class="lb-next" aria-label="Next photo"><i class="fas fa-chevron-right"></i></button>
  <p class="lb-cap"></p>
</dialog>
"""
page("gallery.html", "Gallery | Aundre Oldacre",
     "Photos of Aundre Oldacre: UVA track, soccer, DJ Deluxe and VMIX, career moments and family.",
     "gallery.html", gallery)

# ---------------------------------------------------------------- Contact
CONTACTS = [
    ("fa-handshake", "Capital and Co-GP partners", "Equity, Co-GP and balance sheet partners for triple net zero, transit oriented development.", "Partnership inquiry", "Discuss a partnership"),
    ("fa-tower-cell", "Infrastructure and municipalities", "Cities, utilities and operators planning data center or district energy campuses.", "Infrastructure inquiry", "Start a conversation"),
    ("fa-microphone", "Speaking and media", "Keynotes, panels and interviews on triple net zero, modular construction and AI in real estate.", "Speaking request", "Book a talk"),
    ("fa-magnifying-glass-dollar", "Building owners", "Find and finance the incentives your building qualifies for with IncentEdge and CityLens.", "IncentEdge inquiry", "Ask about IncentEdge"),
]
c_cards = "".join(f"""<div class="bg-white p-6 rounded-2xl shadow-md card-hover flex flex-col">
  <span class="icon-badge mb-3"><i class="fas {ic}"></i></span>
  <h2 class="text-xl font-bold mb-2">{t}</h2><p class="text-gray-700 mb-4">{d}</p>
  <div class="mt-auto">{mail(btn, subj, BTN)}</div>
</div>""" for ic, t, d, subj, btn in CONTACTS)
contact = f"""
{section_title("Contact", "Pick the reason you are reaching out and your email app will open with the subject filled in.")}
<div class="grid md:grid-cols-2 gap-8">{c_cards}</div>
<div class="mt-10 {CARD} text-center">
  <p class="text-lg mb-4">Prefer social? Connect on LinkedIn or follow along on Instagram.</p>
  <div class="flex flex-wrap justify-center gap-4">
    <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer" class="{BTN_OUT}"><i class="fab fa-linkedin mr-2"></i>LinkedIn</a>
    <a href="{IG_PERSONAL}" target="_blank" rel="noopener noreferrer" class="{BTN_OUT}"><i class="fab fa-instagram mr-2"></i>@deluxeonline</a>
    <a href="{IG_OFFSITE}" target="_blank" rel="noopener noreferrer" class="{BTN_OUT}"><i class="fab fa-instagram mr-2"></i>@bestinoffsite</a>
  </div>
</div>
"""
page("contact.html", "Contact | Aundre Oldacre",
     "Contact Aundre Oldacre about capital partnerships, infrastructure, speaking or IncentEdge.",
     "contact.html", contact)

# ---------------------------------------------------------------- Blog
POSTS = [
    ("dob-made-it-policy.html", "December 9, 2026", "2026-12-09", "We won a hackathon in 2021. In 2026, the city made it policy.",
     "How our 2021 DOB challenge entry for 3D automated permitting turned into Buildings Bulletin 2026-003.", "Permitting and AI"),
]
post_cards = "".join(f"""<a href="{f}" class="{CARD} block">
  <div class="text-sm font-semibold text-blue-700 mb-1">{tag}</div>
  <h2 class="text-2xl font-bold mb-2">{t}</h2><p class="text-gray-700 mb-2">{s}</p><time datetime="{iso}" class="text-sm text-gray-500">{d}</time>
</a>""" for f, d, iso, t, s, tag in POSTS)
blog_index = f"""
{section_title("Writing", "Notes from inside the deals on permitting and AI, capital and incentives, and triple net zero infrastructure.")}
<div class="grid gap-8 max-w-3xl">{post_cards}</div>
"""
page("blog/index.html", "Writing | Aundre Oldacre",
     "Aundre Oldacre on automated permitting, incentive stacking, modular construction and triple net zero infrastructure.",
     "blog/", blog_index)

post = f"""
<article class="max-w-3xl mx-auto bg-white rounded-2xl shadow-lg p-8 md:p-12 prose-post">
  <a href="./" class="text-blue-700 font-semibold"><i class="fas fa-arrow-left mr-1"></i>All writing</a>
  <h1 class="gradient-text text-3xl md:text-4xl font-extrabold mt-4 mb-3">We won a hackathon in 2021. In 2026, the city made it policy.</h1>
  <p class="text-gray-500 mb-8"><time datetime="2026-12-09">December 9, 2026</time> by Aundre Oldacre</p>
  <p>In November 2021 the NYC Department of Buildings named five winners of its second Hack the Building Code Innovation Challenge. One of them was a digital permitting platform from AoRa Development and Future Insight. The idea was simple to say and hard to build: let designers submit a BIM model, check it automatically against the building code and zoning rules, and fix problems before anyone at the city opens the file.</p>
  <p>At the time I described it as bringing a 3D automated permitting process to New York, so applicants could check their own plans before filing.</p>
  <h2>What changed in January</h2>
  <p>On January 21, 2026, DOB issued <a href="https://www.nyc.gov/assets/buildings/bldgs_bulletins/bb_2026-003.pdf" target="_blank" rel="noopener noreferrer">Buildings Bulletin 2026-003</a>. It gives registered design professionals guidance on using BIM compliance check software before filing, to test a 3D model against selected NYC Code provisions. The bulletin points back to the 2021 challenge and notes that one of the winning technologies used software to check BIM plans for code compliance. It names no company, and it is clear that the software is voluntary, is not evaluated by DOB and does not replace the required construction documents.</p>
  <p>Ours was the only BIM compliance entry among the five 2021 winners. Five years from a hackathon to formal agency guidance is fast for building code.</p>
  <h2>Why it matters for anyone building in New York</h2>
  <p>Permitting time is carrying cost. Every month a project waits on plan review is a month of interest, insurance and opportunity cost before a shovel moves. Our target for automated checking was to cut approval time by up to 80 percent. The bulletin does not promise that, and nothing yet proves it at city scale. What it does is make a pre filing code check a recognized step instead of a private experiment.</p>
  <blockquote>The fastest plan review is the one that finds nothing, because the model was already checked.</blockquote>
  <h2>Where this goes next</h2>
  <p>Automated permitting is one stage of a larger pipeline: AI site scouting, underwriting with every incentive modeled first, factory built midrise construction and buildings that run at triple net zero energy, water and waste. Each stage that becomes software removes weeks and equity from a deal. The permitting stage just got official support.</p>
  <p>If you are a design team, a city agency or a capital partner who wants to put this to work on a real project, <a href="../contact.html" data-mail data-subject="Automated permitting">email me</a>.</p>
</article>
"""
page("blog/dob-made-it-policy.html", "We won a hackathon in 2021. In 2026, the city made it policy. | Aundre Oldacre",
     "In 2021 AoRa Development and Future Insight won the NYC DOB Hack the Building Code challenge. In 2026, DOB Buildings Bulletin 2026-003 opened the door to BIM code compliance software.",
     "blog/", post)

# ---------------------------------------------------------------- SEO files
pages = ["", "journey.html", "ventures.html", "recognition.html", "media.html", "gallery.html", "contact.html", "blog/"] + ["blog/" + p[0] for p in POSTS]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}/{p}</loc></url>\n" for p in pages) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(ROOT / "llms.txt").write_text(f"""# Aundre Oldacre

> Co-Founder and Managing Partner of AoRa Development and Founder and CEO of IncentEdge. Works on innovation in the built environment: triple net zero (energy, water, waste) development, modular construction, automated permitting, incentive stacking and sustainable infrastructure.

- [Journey]({SITE}/journey.html): UVA track, Morgan Stanley and Credit Suisse, DJ Deluxe and VMIX, Brooklyn brownstones, AoRa, IncentEdge
- [Ventures]({SITE}/ventures.html): AoRa Development, Modular Midrise, IncentEdge, VMIX, Deluxe XL, CustaKey
- [Recognition]({SITE}/recognition.html): NYC DOB challenge winner 2021, ENYA 2025 nominee, NIBS Off-Site Construction Council chair 2021 to 2023, EIC NY PACE board
- [Media]({SITE}/media.html): press and talks
- [Writing]({SITE}/blog/): articles
""")
print("built", len(pages), "pages")
