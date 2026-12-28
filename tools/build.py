#!/usr/bin/env python3
"""Builds index.html for doophe.com.

App facts for the founder's apps come from ~/.claude/app-autopilot/tools/apps_facts.py
(the single source used by scottzhu.com and llms.txt). Doophe Inc.'s own apps are below.
Run: python3 tools/build.py
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.expanduser("~/.claude/app-autopilot/tools"))
import apps_facts as F  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import services as S  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
UPDATED = "December 2026"

DOOPHE = [
    dict(key="claulog", name="Claulog for Claude Code", short="Claulog", sub="Claude Code history viewer", cat="Developer Tools",
         line="A native Mac viewer for your Claude Code history: every session searchable, with an estimated cost per session.",
         platforms="Mac (macOS 13+)", price="Free", status="live",
         store="https://apps.apple.com/app/id6762034265?ct=doophe-web", site="https://claulog.com/",
         id="6762034265"),
    dict(key="dmv", name="DMV Test Practice Mock 2026", short="DMV Test Practice", sub="Permit test practice", cat="Education",
         line="DMV written-test practice for all 50 states, car and motorcycle, in English, Spanish and Chinese.",
         platforms="iPhone, iPad, Android", price="Free + Premium", status="live",
         store="https://apps.apple.com/app/id6636514993?ct=doophe-web", site="https://dmv.zone/",
         id="6636514993"),
]


def short_price(p):
    m = re.search(r"\$(\d+\.\d\d) paid", p)
    if m:
        return f"${m.group(1)}"
    m = re.search(r"\$(\d+\.\d\d) one-time", p)
    return f"Free + Pro ${m.group(1)}" if m else "Free"


def short_name(n):
    return n.split(":")[0]


founder = []
for a in F.APPS:
    founder.append(dict(
        key=a["key"], name=a["name"], short=short_name(a["name"]), cat=a["cat"], line=a["line"],
        platforms=a["platforms"], price=short_price(a["price"]), status=a["status"],
        store=f"https://apps.apple.com/app/id{a['id']}?ct=doophe-web" if a["status"] == "live" else None,
        site=f"https://scottzhu.com/{a['key']}-site/", id=a["id"]))

ALL = DOOPHE + founder
LIVE = [a for a in ALL if a["status"] == "live"]
CATS = []
for a in ALL:
    if a["cat"] not in CATS:
        CATS.append(a["cat"])

ICON = {  # inline SVG icons, 24px stroke
    "focus": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
    "price": '<path d="M20 12.5 12.5 20a2 2 0 0 1-2.8 0L4 14.3V4h10.3l5.7 5.7a2 2 0 0 1 0 2.8Z"/><circle cx="8.5" cy="8.5" r="1.3" fill="currentColor"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z"/>',
    "craft": '<path d="m14.7 6.3 3 3M4 20l4.5-1 10-10a2.1 2.1 0 0 0-3-3l-10 10L4 20Z"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "apple": '<path d="M16.4 12.6c0-2.3 1.9-3.4 2-3.5-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9-.7 0-1.8-.8-3-.8-1.5 0-3 .9-3.8 2.3-1.6 2.8-.4 7 1.2 9.3.8 1.1 1.7 2.4 2.9 2.3 1.2 0 1.6-.7 3-.7s1.8.7 3 .7c1.3 0 2.1-1.1 2.8-2.3.9-1.3 1.3-2.6 1.3-2.6s-2.5-1-2.5-3.8ZM14.2 5.8c.6-.8 1.1-1.9 1-3-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.9 1 .1 2.1-.5 2.7-1.3Z" fill="currentColor" stroke="none"/>',
    "play": '<path d="M5 3.5v17l14-8.5-14-8.5Z" fill="currentColor" stroke="none"/>',
    "rocket": '<path d="M5 15c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2.1-.1-2.9a2.1 2.1 0 0 0-2.9-.1Z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.9A12.9 12.9 0 0 1 22 2c0 2.7-.8 7.5-6 11a22.4 22.4 0 0 1-4 2Z"/><path d="M9 12H4s.6-3 2-4c1.6-1.1 5 0 5 0M12 15v5s3-.6 4-2c1.1-1.6 0-5 0-5"/>',
    "phone": '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 18.5h3"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
    "care": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
}


def svg(name, cls="i"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


LOGO = ('<svg class="logo" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#7c5cff"/><stop offset="1" stop-color="#22c3ee"/></linearGradient></defs>'
        '<rect width="64" height="64" rx="16" fill="url(#lg)"/>'
        '<circle cx="28" cy="36" r="11" fill="none" stroke="#fff" stroke-width="6"/>'
        '<rect x="36" y="13" width="6" height="34" rx="3" fill="#fff"/></svg>')


def card(a):
    by = "Doophe Inc." if a in DOOPHE else "Scott Zhu"
    sub = a.get("sub") or (a["name"].split(": ", 1)[1] if ": " in a["name"] else a["cat"])
    badge = '<span class="badge soon">Coming soon</span>' if a["status"] != "live" else f'<span class="badge pub">{E(by)}</span>'
    store = (f'<a class="mini" href="{E(a["store"])}">{svg("apple")}App Store</a>' if a["store"] else '<span class="mini off">In review</span>')
    return f'''      <article class="app" data-cat="{E(a["cat"])}">
        <div class="app-top"><img src="/assets/icons/{a["key"]}.png" alt="{E(a["short"])} icon" width="60" height="60" loading="lazy">{badge}</div>
        <h3>{E(a["short"])}</h3>
        <p class="sub">{E(sub)}</p>
        <p class="desc">{E(a["line"])}</p>
        <div class="tags"><span>{E(a["cat"])}</span><span>{E(a["price"])}</span></div>
        <div class="app-foot"><a class="more" href="{E(a["site"])}">Learn more {svg("arrow")}</a>{store}</div>
      </article>'''


faq = [
    ("What is Doophe Inc.?",
     f"Doophe Inc. is a small independent software company that designs and builds focused apps for Mac, iPhone, iPad, Apple Watch and Android. Together with its founder Scott Zhu, it has {len(LIVE)} apps on the App Store."),
    ("Which apps does Doophe Inc. publish?",
     "Doophe Inc. publishes Claulog for Claude Code (macOS) and DMV Test Practice Mock 2026 (iPhone, iPad and Android). The other apps on this page are built by the same team and published under founder Scott Zhu's App Store developer account."),
    ("Are Doophe's apps free?",
     "Every Doophe app is free to download. Most of the founder's apps unlock a Pro tier with a single one-time purchase; DMV Test Practice offers an optional Premium subscription, and Collodion is a $2.99 paid app."),
    ("Which languages do the apps support?",
     "Most of the apps listed here are available in eight languages: English, Simplified Chinese, Traditional Chinese, Japanese, Korean, German, French and Spanish. DMV Test Practice covers English, Spanish and Chinese."),
    ("How do I contact Doophe Inc.?",
     "Email Doophe Inc. at admin@doophe.com for business, partnership or press questions. For help with a specific app, use the support link on that app's page."),
]
faq += S.SERVICE_FAQ

ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "Organization", "@id": "https://doophe.com/#org", "name": "Doophe Inc.", "alternateName": "Doophe",
         "url": "https://doophe.com/", "logo": "https://doophe.com/assets/logo.png", "email": "admin@doophe.com",
         "description": "Independent software company that builds small, focused apps for Mac, iPhone, iPad, Apple Watch and Android.",
         "founder": {"@type": "Person", "name": "Scott Zhu", "url": "https://scottzhu.com/"},
         "sameAs": ["https://apps.apple.com/us/developer/doophe-inc/id1762911381", "https://claulog.com/", "https://dmv.zone/"],
         "knowsAbout": ["iOS app development", "macOS app development", "Flutter", "App Store Optimization", "SEO"],
         "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": sv["title"], "description": sv["lead"],
                         "provider": {"@id": "https://doophe.com/#org"}, "areaServed": "Worldwide"}} for sv in S.SERVICES]},
        {"@type": "WebSite", "@id": "https://doophe.com/#site", "url": "https://doophe.com/", "name": "Doophe Inc.",
         "publisher": {"@id": "https://doophe.com/#org"}},
        {"@type": "ItemList", "name": "Apps by Doophe Inc. and its founder", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": a["site"], "name": a["name"]} for i, a in enumerate(ALL)]},
        {"@type": "SoftwareApplication", "name": "Claulog for Claude Code", "applicationCategory": "DeveloperApplication",
         "operatingSystem": "macOS 13 or later", "url": "https://claulog.com/", "sameAs": "https://apps.apple.com/app/id6762034265",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": "https://doophe.com/#org"}},
        {"@type": "MobileApplication", "name": "DMV Test Practice Mock 2026", "applicationCategory": "EducationalApplication",
         "operatingSystem": "iOS 15 or later, Android", "url": "https://dmv.zone/",
         "sameAs": ["https://apps.apple.com/app/id6636514993", "https://play.google.com/store/apps/details?id=com.doophe.dmv_test_practice"],
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": "https://doophe.com/#org"}},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in faq]},
    ],
}

chips = '<button class="chip on" data-f="*">All</button>' + "".join(
    f'<button class="chip" data-f="{E(c)}">{E(c)}</button>' for c in CATS)
cards = "\n".join(card(a) for a in ALL)
faq_html = "\n".join(f'      <details><summary>{E(q)}</summary><p>{E(t)}</p></details>' for q, t in faq)
foot_apps = "".join(f'<li><a href="{E(a["site"])}">{E(a["short"])}</a></li>' for a in ALL)

NAV = f'''<header class="nav" id="nav">
  <div class="wrap nav-in">
    <a class="brand" href="/" aria-label="Doophe home">{LOGO}<span>Doophe</span></a>
    <nav class="links" aria-label="Main">
      <a href="/#services">Services</a><a href="/#work">Work</a><a href="/#products">Products</a><a href="/#apps">Apps</a><a href="/#about">Company</a>
    </nav>
    <a class="btn sm" href="/#contact">Start a project</a>
  </div>
</header>'''

foot_work = "".join(f'<li><a href="/work/{c["slug"]}.html">{E(c["app"].split(":")[0])}</a></li>' for c in S.CASES)
FOOT = f'''<footer class="foot">
  <div class="wrap foot-in">
    <div class="fcol brandcol"><a class="brand" href="/">{LOGO}<span>Doophe</span></a><p>Small, focused apps for Mac, iPhone and Android, and the team to build yours.</p></div>
    <div class="fcol"><h4>Company</h4><ul><li><a href="/#services">Services</a></li><li><a href="/#about">About</a></li><li><a href="/#approach">Approach</a></li><li><a href="/#contact">Contact</a></li><li><a href="https://scottzhu.com/">Founder</a></li></ul></div>
    <div class="fcol"><h4>Case studies</h4><ul>{foot_work}</ul></div>
    <div class="fcol wide"><h4>Apps</h4><ul class="cols">{foot_apps}</ul></div>
    <div class="fcol"><h4>Legal</h4><ul><li><a href="https://claulog.com/privacy/">Claulog privacy</a></li><li><a href="https://dmv.zone/privacy.html">DMV Test privacy</a></li><li><a href="/llms.txt">llms.txt</a></li></ul></div>
  </div>
  <div class="wrap legal">© 2026 Doophe Inc. All rights reserved. App Store is a service mark of Apple Inc. Google Play is a trademark of Google LLC.</div>
</footer>
<script>
{open(os.path.join(ROOT, "assets", "site.js"), encoding="utf-8").read()}</script>'''


def head(title, desc, url, ld_obj, og_title=None):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#070b1a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Doophe Inc.">
<meta property="og:title" content="{E(og_title or title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://doophe.com/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Doophe Inc. and its app icons">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/logo.png">
<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">
{json.dumps(ld_obj, ensure_ascii=False, indent=1)}
</script>
</head>'''


def svc_card(sv):
    lis = "".join(f"<li>{E(x)}</li>" for x in sv["items"])
    return f'''      <div class="svc reveal">{svg(sv["icon"], "pi")}<h3>{E(sv["title"])}</h3><p>{E(sv["lead"])}</p><ul class="checks">{lis}</ul></div>'''


def case_card(c):
    img, alt = c["shots"][0]
    n, lab = c["stats"][0]
    return f'''      <a class="case reveal" href="/work/{c["slug"]}.html">
        <div class="case-art"><img src="/assets/shots/{img}" alt="{E(alt)}" width="600" height="1304" loading="lazy"></div>
        <div class="case-body"><p class="eyebrow">{E(c["kind"])}</p><h3>{E(c["title"])}</h3><p>{E(c["summary"])}</p>
          <div class="kpi"><b>{E(n)}</b><span>{E(lab)}</span></div>
          <span class="more">Read the case study {svg("arrow")}</span></div>
      </a>'''


svc_html = "\n".join(svc_card(sv) for sv in S.SERVICES)
steps_html = "".join(f"<li><h3>{E(t)}</h3><p>{E(d)}</p></li>" for t, d in S.STEPS)
cases_html = "\n".join(case_card(c) for c in S.CASES)

HOME_TITLE = "Doophe Inc. — Apps for Mac, iPhone and Android, and app development services"
HOME_DESC = f"Doophe Inc. makes {len(LIVE)} apps on the App Store, including Claulog and DMV Test Practice, and builds, launches and grows apps and websites for clients."
page = head(HOME_TITLE, HOME_DESC, "https://doophe.com/", ld, "Doophe Inc. — Small, focused apps that do one job well") + f'''
<body>
{NAV}

<main>
<section class="hero">
  <div class="glow g1"></div><div class="glow g2"></div><div class="gridbg"></div>
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="pill"><span class="dot"></span>{len(LIVE)} apps live on the App Store</p>
      <h1>Small, focused apps <span class="grad">that do one job well.</span></h1>
      <p class="lede">Doophe is an independent software studio. We design and build native tools for Mac, iPhone, iPad and Apple Watch, plus Android, for developers, drivers, musicians and photographers. We also build and launch apps for other businesses.</p>
      <div class="ctas"><a class="btn" href="#apps">Explore our apps {svg("arrow")}</a><a class="btn ghost" href="#services">Work with us</a></div>
      <ul class="plats" aria-label="Platforms"><li>macOS</li><li>iOS</li><li>iPadOS</li><li>watchOS</li><li>Android</li></ul>
    </div>
    <div class="stage" aria-hidden="true">
      <div class="mac"><img src="/assets/shots/claulog.jpg" alt="" width="1200" height="701"></div>
      <div class="phone p1"><img src="/assets/shots/luxmark.jpg" alt="" width="414" height="900"></div>
      <div class="phone p2"><img src="/assets/shots/dmv1.jpg" alt="" width="405" height="900"></div>
      <img class="float f1" src="/assets/icons/tacto.png" alt="" width="64" height="64">
      <img class="float f2" src="/assets/icons/earshot.png" alt="" width="64" height="64">
      <img class="float f3" src="/assets/icons/cadenza.png" alt="" width="64" height="64">
    </div>
  </div>
</section>

<section class="stats">
  <div class="wrap stats-in">
    <div><b>{len(LIVE)}</b><span>apps on the App Store</span></div>
    <div><b>5</b><span>platforms, from Mac to Watch</span></div>
    <div><b>8</b><span>languages in most apps</span></div>
    <div><b>4.8★</b><span>DMV Test Practice, 371 ratings</span></div>
  </div>
</section>

<section class="band" id="in-short">
  <div class="wrap short">
    <h2 class="sr">In short</h2>
    <p><b>Doophe Inc.</b> is an independent software company founded by <a href="https://scottzhu.com/">Scott Zhu</a>. It publishes <b>Claulog for Claude Code</b> (Mac) and <b>DMV Test Practice Mock 2026</b> (iPhone, iPad, Android), and builds {len(founder)} more iPhone apps released under the founder's name. All apps are free to download.</p>
  </div>
</section>

<section id="services" class="sec">
  <div class="wrap">
    <div class="head reveal"><p class="eyebrow">Services</p><h2>We build and launch apps for others, too.</h2>
      <p class="lead">The team behind these {len(LIVE)} apps takes on a small number of client projects: new apps, App Store launches, websites that rank, and care after launch.</p></div>
    <div class="svcs">
{svc_html}
    </div>
    <ol class="steps reveal">{steps_html}</ol>
    <div class="ctas reveal"><a class="btn" href="{S.MAILTO}">Book a free 30-minute call {svg("arrow")}</a><a class="link" href="#work">See case studies {svg("arrow")}</a></div>
  </div>
</section>

<section id="work" class="sec alt">
  <div class="wrap">
    <div class="head reveal"><p class="eyebrow">Case studies</p><h2>Selected work</h2>
      <p class="lead">What we shipped, how long it took, and what happened after launch.</p></div>
    <div class="cases">
{cases_html}
    </div>
  </div>
</section>

<section id="products" class="sec">
  <div class="wrap">
    <div class="head reveal"><p class="eyebrow">Flagship products</p><h2>Built by Doophe Inc.</h2></div>

    <div class="feature reveal">
      <div class="f-copy">
        <img class="f-icon" src="/assets/icons/claulog.png" alt="Claulog icon" width="72" height="72">
        <p class="eyebrow">For developers · macOS</p>
        <h3>Claulog for Claude Code</h3>
        <p>Every Claude Code conversation is saved as a raw <code>.jsonl</code> file. Claulog turns that history into a clean, three-column Mac app: projects, sessions and the full conversation, with tool calls, edits and terminal commands rendered the way you'd read them.</p>
        <ul class="checks"><li>Full-text search across every session</li><li>Estimated cost per session from token usage</li><li>Reads your local <code>~/.claude/projects</code> folder; no account</li></ul>
        <div class="ctas"><a class="btn dark" href="https://apps.apple.com/app/id6762034265?ct=doophe-web">{svg("apple")} Mac App Store</a><a class="link" href="https://claulog.com/">claulog.com {svg("arrow")}</a></div>
      </div>
      <div class="f-art"><div class="mac big"><img src="/assets/shots/claulog.jpg" alt="Claulog showing projects, a session list and a Claude Code conversation" width="1200" height="701" loading="lazy"></div></div>
    </div>

    <div class="feature rev reveal">
      <div class="f-copy">
        <img class="f-icon" src="/assets/icons/dmv.png" alt="DMV Test Practice icon" width="72" height="72">
        <p class="eyebrow">For new drivers · iPhone, iPad, Android</p>
        <h3>DMV Test Practice Mock 2026</h3>
        <p>Practice for the DMV written (permit) test with questions for your own state. Study at random, work through the whole bank and revisit what you missed or bookmarked, then take a timed mock test that feels like the real one, with an estimated pass rate on your dashboard.</p>
        <ul class="checks"><li>All 50 U.S. states, car and motorcycle</li><li>English, Spanish and Chinese</li><li>Rated 4.8 by 371 App Store users</li></ul>
        <div class="ctas"><a class="btn dark" href="https://apps.apple.com/app/id6636514993?ct=doophe-web">{svg("apple")} App Store</a><a class="btn ghost-dark" href="https://play.google.com/store/apps/details?id=com.doophe.dmv_test_practice">{svg("play")} Google Play</a></div>
        <p class="fine">Free with ads; optional Premium subscription in the app.</p>
      </div>
      <div class="f-art phones"><div class="phone"><img src="/assets/shots/dmv1.jpg" alt="DMV Test Practice asking what a two-way traffic sign means" width="405" height="900" loading="lazy"></div><div class="phone off"><img src="/assets/shots/dmv2.jpg" alt="DMV Test Practice dashboard with estimated pass rate and test statistics" width="405" height="900" loading="lazy"></div></div>
    </div>
  </div>
</section>

<section id="apps" class="sec alt">
  <div class="wrap">
    <div class="head reveal"><p class="eyebrow">Portfolio</p><h2>Every app we make</h2>
      <p class="lead">Two apps published by Doophe Inc., and {len(founder)} iPhone apps built by the same team and released under founder Scott Zhu's developer account.</p></div>
    <div class="chips" role="toolbar" aria-label="Filter apps by category">{chips}</div>
    <div class="grid" id="grid">
{cards}
    </div>
  </div>
</section>

<section id="approach" class="sec">
  <div class="wrap">
    <div class="head reveal"><p class="eyebrow">Approach</p><h2>How we build software</h2></div>
    <div class="pillars">
      <div class="pillar reveal">{svg("focus","pi")}<h3>One job, done well</h3><p>Each app solves one clear problem — a metronome, a light meter, a permit test — and opens straight to it.</p></div>
      <div class="pillar reveal">{svg("price","pi")}<h3>Fair pricing</h3><p>Every app is free to try. Most unlock their full feature set with a single one-time purchase.</p></div>
      <div class="pillar reveal">{svg("globe","pi")}<h3>Made for everyone</h3><p>Most apps ship in eight languages and support Dark Mode and larger text sizes out of the box.</p></div>
      <div class="pillar reveal">{svg("craft","pi")}<h3>Native craft</h3><p>Most apps are built natively with Apple's own frameworks for speed and battery life, and run automated tests before every update.</p></div>
    </div>
  </div>
</section>

<section id="about" class="sec alt">
  <div class="wrap about">
    <div class="reveal">
      <p class="eyebrow">Company</p>
      <h2>About Doophe Inc.</h2>
      <p>Doophe Inc. is a small, independent software company based in California. We believe the best software is quiet: it opens fast, does what it says, and gets out of the way.</p>
      <p>The company was founded by <a href="https://scottzhu.com/">Scott Zhu</a>, an iOS engineer who also publishes iPhone apps under his own name. Those apps are listed above alongside Doophe's, because they come from the same hands and the same standards.</p>
    </div>
    <dl class="facts reveal">
      <div><dt>Legal name</dt><dd>Doophe Inc.</dd></div>
      <div><dt>Founder</dt><dd>Scott Zhu</dd></div>
      <div><dt>Location</dt><dd>California, USA</dd></div>
      <div><dt>Platforms</dt><dd>macOS, iOS, iPadOS, watchOS, Android</dd></div>
      <div><dt>App Store</dt><dd><a href="https://apps.apple.com/us/developer/doophe-inc/id1762911381">Doophe Inc. developer page</a></dd></div>
      <div><dt>Updated</dt><dd>{UPDATED}</dd></div>
    </dl>
  </div>
</section>

<section class="sec">
  <div class="wrap narrow">
    <div class="head reveal"><p class="eyebrow">FAQ</p><h2>Questions</h2></div>
    <div class="faq">
{faq_html}
    </div>
  </div>
</section>

<section id="contact" class="cta">
  <div class="wrap cta-in reveal">
    <h2>Have an app in mind?</h2>
    <p>Tell us what you want to build. We'll reply with next steps or a time for a free call.</p>
    <div class="ctas center"><a class="btn light" href="{S.MAILTO}">Start a project</a><a class="btn ghost" href="mailto:admin@doophe.com">admin@doophe.com</a></div>
  </div>
</section>
</main>

{FOOT}
</body>
</html>
'''
import hashlib
def _v(m):
    f = os.path.join(ROOT, m.group(1).lstrip("/"))
    h = hashlib.md5(open(f, "rb").read()).hexdigest()[:8] if os.path.exists(f) else "0"
    return f'"{m.group(1)}?v={h}"'
page = re.sub(r'"(/assets/(?:site\.css|site\.js|shots/[^"]+|icons/[^"]+))"', _v, page)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)

# case-study pages: /work/<slug>.html
os.makedirs(os.path.join(ROOT, "work"), exist_ok=True)
for c in S.CASES:
    url = f"https://doophe.com/work/{c['slug']}.html"
    kpis = "".join(f"<div><b>{E(n)}</b><span>{E(l)}</span></div>" for n, l in c["stats"])
    body = "".join(f"<h2>{E(h)}</h2>" + "".join(f"<p>{E(x)}</p>" for x in ps) for h, ps in c["sections"])
    shots = "".join(f'<img src="/assets/shots/{f}" alt="{E(a)}" width="600" height="1304" loading="lazy">' for f, a in c["shots"])
    links = "".join(f'<li><a href="{E(u)}">{E(t)} {svg("arrow")}</a></li>' for t, u in c["links"])
    others = "".join(f'<li><a href="/work/{o["slug"]}.html">{E(o["title"])}</a></li>' for o in S.CASES if o is not c)
    cld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": c["title"], "description": c["summary"], "url": url,
         "image": f"https://doophe.com/assets/shots/{c['shots'][0][0]}",
         "author": {"@id": "https://doophe.com/#org"}, "publisher": {"@type": "Organization", "@id": "https://doophe.com/#org", "name": "Doophe Inc.", "url": "https://doophe.com/"},
         "dateModified": "2026-12-28", "about": {"@type": "SoftwareApplication", "name": c["app"]}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Doophe", "item": "https://doophe.com/"},
            {"@type": "ListItem", "position": 2, "name": "Case studies", "item": "https://doophe.com/#work"},
            {"@type": "ListItem", "position": 3, "name": c["app"], "item": url}]}]}
    title = c["title"].split(":")[0] + " case study — Doophe Inc."
    cp = head(title, c["summary"], url, cld, c["title"]) + f'''
<body>
{NAV}
<main>
<section class="hero page">
  <div class="glow g1"></div><div class="glow g2"></div><div class="gridbg"></div>
  <div class="wrap page-in">
    <p class="crumb"><a href="/">Doophe</a> / <a href="/#work">Case studies</a></p>
    <p class="pill"><img class="pill-icon" src="/assets/icons/{c["icon"]}.png" alt="" width="22" height="22">{E(c["kind"])}</p>
    <h1>{E(c["title"])}</h1>
    <p class="lede">{E(c["summary"])}</p>
    <div class="kpis">{kpis}</div>
  </div>
</section>
<section class="sec">
  <div class="wrap article">
    <article class="prose">{body}
      <div class="linkbox"><h3>See it live</h3><ul>{links}</ul></div>
    </article>
    <aside class="shots">{shots}</aside>
  </div>
</section>
<section class="sec alt">
  <div class="wrap narrow"><h2 class="more-h">More case studies</h2><ul class="morelist">{others}</ul></div>
</section>
<section id="contact" class="cta">
  <div class="wrap cta-in">
    <h2>Want results like these?</h2>
    <p>Tell us about your app or website. The first call is free.</p>
    <div class="ctas center"><a class="btn light" href="{S.MAILTO}">Start a project</a><a class="btn ghost" href="/#services">See services</a></div>
  </div>
</section>
</main>
{FOOT}
</body>
</html>
'''
    cp = re.sub(r'"(/assets/(?:site\.css|site\.js|shots/[^"]+|icons/[^"]+))"', _v, cp)
    open(os.path.join(ROOT, "work", f"{c['slug']}.html"), "w", encoding="utf-8").write(cp)

# sitemap
urls = ["https://doophe.com/"] + [f"https://doophe.com/work/{c['slug']}.html" for c in S.CASES]
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc><lastmod>2026-12-28</lastmod></url>\n" for u in urls) + "</urlset>\n")

# llms.txt from the same facts
lines = ["# Doophe Inc.", "",
         f"> Doophe Inc. is an independent software company, founded by Scott Zhu, that builds small, focused apps for Mac, iPhone, iPad, Apple Watch and Android. {len(LIVE)} apps are live on the App Store; all are free to download.",
         "", "## Published by Doophe Inc.", ""]
for a in DOOPHE:
    lines.append(f"- [{a['name']}]({a['site']}): {a['line']} {a['platforms']}. {a['price']}. [App Store](https://apps.apple.com/app/id{a['id']})")
lines += ["", "## Built by the same team, published under founder Scott Zhu's App Store account", ""]
for a in founder:
    st = "" if a["status"] == "live" else " (in App Review)"
    lines.append(f"- [{a['name']}]({a['site']}){st}: {a['line']} {a['platforms']}. {a['price']}.")
lines += ["", "## Services for clients", "",
          "Doophe Inc. builds, launches and grows apps and websites for businesses and founders. Fixed price after a free 30-minute call; clients own the code and accounts.", ""]
for sv in S.SERVICES:
    lines.append(f"- {sv['title']}: {sv['lead']} " + "; ".join(sv["items"]) + ".")
lines += ["", "## Case studies", ""]
for c in S.CASES:
    lines.append(f"- [{c['title']}](https://doophe.com/work/{c['slug']}.html): {c['summary']}")
lines += ["", "## Company", "", "- Website: https://doophe.com/",
          "- App Store developer page: https://apps.apple.com/us/developer/doophe-inc/id1762911381",
          "- Contact: admin@doophe.com", "- Founder: Scott Zhu (https://scottzhu.com/)", ""]
open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines))
print("built", len(ALL), "apps,", len(LIVE), "live")
