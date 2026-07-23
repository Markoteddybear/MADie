# -*- coding: utf-8 -*-
"""MADie static site assembler. Regenerate with: python build.py
Emits flat .html files in the project root so they open over file:// or any host."""
import os, re

ROOT = os.path.dirname(os.path.abspath(__file__))

NAV_ITEMS = [
    ("what-we-do.html",  "What we do"),
    ("how-we-work.html", "How we work"),
    ("industries.html",  "Industries"),
    ("contact.html",     "Contact"),
]

def nav(active):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h==active else ""}>{t}</a>'
        for h, t in NAV_ITEMS
    )
    menu = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h==active else ""}><span class="n">0{i+1}</span>{t}</a>'
        for i, (h, t) in enumerate(NAV_ITEMS)
    )
    return f'''<header class="nav" data-nav>
  <a class="nav__logo" href="index.html" aria-label="MADie — home">
    <img class="logo-white" src="assets/logo/madie-logo-white.webp" alt="MADie" width="180" height="66">
    <img class="logo-navy"  src="assets/logo/madie-logo-navy.webp"  alt="MADie" width="180" height="66">
  </a>
  <nav class="nav__links" aria-label="Primary">{links}</nav>
  <a class="nav__cta" href="contact.html">Start a conversation</a>
  <button class="nav__burger" aria-label="Open menu" aria-expanded="false" aria-controls="navmenu">
    <span></span><span></span><span></span>
  </button>
</header>
<nav class="navmenu" id="navmenu" aria-label="Mobile">{menu}
  <a href="contact.html"><span class="n">→</span>Start a conversation</a>
</nav>'''

SIGNAL = '''<div class="signal"><span class="signal-line"></span>
<svg width="17" height="9" viewBox="0 0 17 9" fill="none" aria-hidden="true"><path d="M1.5 7.6 L8.4 4.8 L6.2 4.1 L15.5 1.3" stroke="#D6379E" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round"/></svg>
<span class="signal-tail"></span></div>'''

def signal(draw=False, center=False):
    s = SIGNAL
    attrs = []
    if center: s = s.replace('class="signal"', 'class="signal center"')
    if draw:   s = s.replace('class="signal"', 'class="signal" data-draw=""')
    return s

def eyebrow(idx, label, reveal=True):
    r = ' data-reveal' if reveal else ''
    ix = f'<span class="idx">{idx}</span>' if idx else ''
    return f'<p class="eyebrow"{r}>{ix}{label}</p>'

FOOTER = '''<footer class="footer">
  <div class="wrap">
    ''' + signal() + '''
    <div class="footer__grid">
      <div>
        <div class="footer__logo"><img src="assets/logo/madie-logo-white.webp" alt="MADie" width="200" height="73"></div>
        <p class="footer__tag">Out of your mind solutions</p>
      </div>
      <div>
        <h4>Explore</h4>
        <nav class="footer__links" aria-label="Footer">
          <a href="what-we-do.html">What we do</a>
          <a href="how-we-work.html">How we work</a>
          <a href="industries.html">Industries</a>
          <a href="contact.html">Contact</a>
        </nav>
      </div>
      <div>
        <h4>Contact</h4>
        <address class="footer__contact">
          Johannesburg, South Africa<br>
          <a href="tel:+27796961533">+27&nbsp;79&nbsp;696&nbsp;1533</a><br>
          <a href="mailto:hello@madie.co.za">hello@madie.co.za</a>
        </address>
      </div>
    </div>
    <div class="footer__base">
      <span>&copy; <span id="year">2026</span> MADie &middot; Boutique technology consultancy</span>
      <span><a href="privacy.html">Privacy policy</a> &middot; Transforming information into innovation</span>
    </div>
  </div>
</footer>'''

JSONLD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": ["Organization","LocalBusiness","ProfessionalService"],
  "name": "MADie",
  "slogan": "Out of your mind solutions",
  "description": "A boutique technology consultancy for organisations that have outgrown off-the-shelf software \\u2014 designing bespoke digital, AI and operational technology solutions around the way your business actually works.",
  "url": "https://madie.co.za/",
  "email": "hello@madie.co.za",
  "telephone": "+27-79-696-1533",
  "areaServed": "ZA",
  "address": { "@type": "PostalAddress", "addressLocality": "Johannesburg", "addressCountry": "ZA" },
  "knowsAbout": ["Custom software engineering","Workflow automation","Artificial intelligence","Operational technology","Data & executive insight","Systems integration","Digital transformation"]
}
</script>'''

SITE_URL = "https://madie.co.za"

def head(title, desc, page_class, active, preload=None, canon=None):
    pl = ""
    if preload:
        pl = f'\n  <link rel="preload" as="image" href="{preload}" fetchpriority="high">'
    canon = canon or SITE_URL + "/"
    return f'''<!DOCTYPE html>
<html lang="en-ZA">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#14132A">
  <link rel="canonical" href="{canon}">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="assets/favicon-180.png">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{SITE_URL}/assets/og-image.png">
  <meta property="og:url" content="{canon}">
  <meta property="og:locale" content="en_ZA">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preload" href="assets/fonts/Poppins-300.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/Poppins-600.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/site.css">
  <link rel="stylesheet" href="assets/dynamic.css">{pl}
  {JSONLD}
</head>
<body class="{page_class}">
<a class="skip" href="#main">Skip to content</a>
{nav(active)}
<main id="main">'''

def page(fname, title, desc, page_class, active, main, preload=None):
    canon = SITE_URL + "/" + ("" if fname == "index.html" else fname)
    html = head(title, desc, page_class, active, preload, canon) + "\n" + main + "\n</main>\n" + FOOTER + '\n<script src="assets/site.js" defer></script>\n</body>\n</html>\n'
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", fname, len(html), "bytes")

def pic(base, alt, cls="", w="", h="", loading="lazy", sizes=None, decorative=False):
    """<picture> webp + original fallback."""
    orig = base
    webp = re.sub(r'\.(jpg|png)$', '.webp', base)
    a = '' if decorative else alt
    aria = ' alt="" aria-hidden="true"' if decorative else f' alt="{a}"'
    wh = (f' width="{w}"' if w else '') + (f' height="{h}"' if h else '')
    return (f'<picture><source srcset="{webp}" type="image/webp">'
            f'<img src="{orig}"{aria}{wh} loading="{loading}" decoding="async"{(" class=\""+cls+"\"") if cls else ""}></picture>')

def flame_edge():
    """A living, flickering flame anchored to a section edge (decorative)."""
    art = pic("assets/art/flame-tall.png", "", loading="lazy", decorative=True)
    return f'<div class="flame flame--edge" aria-hidden="true"><div class="flame__glow"></div>{art}</div>'

def rotor():
    """A knot that turns as you scroll past it (decorative)."""
    art = pic("assets/art/knot-ball.png", "", loading="lazy", decorative=True)
    return f'<div class="rotor" aria-hidden="true" data-rotate="120">{art}</div>'

# ---------------------------------------------------------------------------
# CAPABILITIES DATA
# ---------------------------------------------------------------------------
CAPS = [
 ("Custom software engineering","Enterprise applications, internal business platforms and cloud-native SaaS, built to your process rather than around it."),
 ("Workflow automation","Bespoke automation and process digitisation that removes manual handling from the operations carrying your volume, risk and cost."),
 ("Artificial intelligence","Decision support, forecasting, document and language intelligence, and agentic workflows — applied where the return can be demonstrated."),
 ("Operational technology","Industrial digitalisation and OT integration connecting plant, equipment and control systems to the enterprise, without disrupting production."),
 ("Data & executive insight","Analytics, business intelligence and executive dashboards that answer the questions leadership actually asks, from a single trusted source."),
 ("Blockchain technology","Distributed ledger, smart contracts and tokenisation, applied where provenance, shared records or verifiable trust between parties genuinely warrant it."),
 ("Systems integration","Making existing investments work as one estate, so information moves without re-keying, reconciliation or delay."),
 ("Executive & board advisory","Technology strategy, investment appraisal and independent assurance for leaders making decisions that are difficult to reverse."),
 ("Digital transformation","Industry 4.0 and 5.0 programmes — connected, instrumented operations first, then human-centred systems built on top, sequenced so each phase funds the next."),
]

DIFF = [
 ("Senior people do the work","The people who scope your problem are the people who build the solution. There is no layer between the conversation and the code."),
 ("You own what we build","Full intellectual property, documented architecture and clean handover. No licence trap, no dependency engineered into the design."),
 ("Fluent in OT and IT","We are equally comfortable with control systems and cloud platforms — the gap where most industrial digitalisation programmes stall."),
 ("Commercially grounded","Every engagement carries a value case. We measure ourselves against operational outcomes, not delivery activity."),
 ("Small, and intentionally so","Boutique scale means direct access, short decision paths and the agility to change course the week the business does."),
 ("Technology-agnostic","We hold no product allegiances. The architecture is chosen on merit, and we will say so when the right answer is to buy rather than build."),
]

STAGES = [
 ("01","Discover","We work alongside your people to understand the operation, quantify the problem and test whether technology is the right instrument at all.","Problem statement, value case, recommendation to proceed or stop"),
 ("02","Design","Solution architecture, data model, integration strategy and interface design, validated with prototypes before any commitment to build.","Architecture, prototypes, delivery plan and costing"),
 ("03","Develop","Short iterative cycles with working software reviewed in the open, so priorities can move as the business learns.","Tested increments, reviewed on a fixed cadence"),
 ("04","Deploy","Controlled release into the live environment, with integration, training, documentation and a handover designed for your team to carry.","Production system, documentation, enabled users"),
 ("05","Optimise","We measure performance against the original baseline, tune what the data exposes, and extend the platform as the returns justify it.","Measured outcomes and a prioritised roadmap"),
]

INDUSTRIES = [
 ("Mining","Production visibility, plant integration, safety and compliance reporting"),
 ("Manufacturing","Shop-floor digitalisation, quality intelligence, throughput optimisation"),
 ("Utilities & energy","Asset monitoring, outage and demand analytics, field workflow"),
 ("Smart cities","Sensor networks, service platforms, infrastructure and citizen data"),
 ("Financial services","Process automation, risk and exception handling, regulatory workflow"),
 ("Government & public sector","Service digitisation, case management, transparency and audit"),
 ("Healthcare","Clinical and administrative workflow, data integration, capacity planning"),
 ("Logistics & supply chain","Track-and-trace, scheduling, exception management, partner integration"),
 ("Professional services","Internal platforms, engagement and knowledge systems, client portals"),
]

VALUES = [
 ("Curiosity","We keep exploring what is newly possible, so our advice reflects the state of the art rather than the state of our habits."),
 ("Craft","Technical excellence is not a luxury in bespoke work. Systems built to last are cheaper than systems built to impress."),
 ("Candour","We give the assessment we would want to receive, including when it costs us the work."),
 ("Partnership","We work inside your teams, not adjacent to them, and we leave capability behind."),
 ("Stewardship","We treat client systems, data and reputation as things held in trust — because they are."),
]

TECH = ["Artificial intelligence","Machine learning","Intelligent automation","Cloud architecture","Data & analytics","Digital twins","Industrial IoT","Industry 4.0 & 5.0","Operational technology","SCADA & control integration","Enterprise software","Custom platforms","APIs & integration","Enterprise SaaS","Cybersecurity by design"]

def caps_grid(link=True):
    out = ['<div class="grid grid-3">']
    for i,(name,desc) in enumerate(CAPS):
        d = str((i%3)+0)
        tag = 'a' if link else 'div'
        href = ' href="what-we-do.html"' if link else ''
        more = '<span class="card__more">Explore &rarr;</span>' if link else ''
        out.append(f'<{tag} class="card"{href} data-reveal data-delay="{i%3}"><span class="card__index">0{i+1}</span><h3>{name}</h3><p>{desc}</p>{more}</{tag}>')
    out.append('</div>')
    return "\n".join(out)

def build():
    build_index()
    build_what()
    build_how()
    build_industries()
    build_contact()
    build_privacy()

# ------------------------------------------------------------------ HOME
def build_index():
    hero = f'''<section class="hero">
  <div class="hero__bg">{pic("assets/art/hero-wave.jpg","", w="1456", h="840", loading="eager", decorative=True)}</div>
  <canvas class="hero__net" aria-hidden="true"></canvas>
  <div class="wrap hero__inner">
    {eyebrow("", "Technology &amp; strategy consultancy &middot; Johannesburg", reveal=False)}
    <h1 data-reveal>The systems you<br><b>cannot buy.</b></h1>
    <p class="lead" data-reveal data-delay="1">A boutique technology consultancy for organisations that have outgrown off-the-shelf software — designing bespoke digital, AI and operational technology solutions around the way your business actually works.</p>
    {signal(draw=True)}
    <div class="cta-row" data-reveal data-delay="2">
      <a class="cta" href="contact.html">Start a conversation <span class="cta-arrow">&rarr;</span></a>
      <a class="cta-ghost" href="what-we-do.html">See what we do <span class="cta-arrow">&rarr;</span></a>
    </div>
  </div>
  <div class="wrap hero__meta">
    <span>Out of your mind solutions</span>
    <span class="hero__scroll">Scroll <span class="bar"></span></span>
  </div>
</section>'''

    problem = f'''<section class="band">
  <div class="wrap narrow">
    <div class="heading">
      {eyebrow("01", "The problem")}
      <h2 data-reveal>Off-the-shelf software<br><b>solves the average.</b></h2>
      {signal()}
    </div>
    <p class="lead" data-reveal>The problems that most affect performance — the exceptions, the handovers, the reconciliations, the decisions taken on partial information — are rarely the ones packaged software was written to solve.</p>
    <p data-reveal data-delay="1" style="margin-top:1.4rem">So organisations bend their operations to fit the tool, and quietly absorb the cost of that compromise for years. We were established to take the opposite position: start with the operating reality of the business, and build to it.</p>
  </div>
</section>'''

    capabilities = f'''<section class="band mist">
  <div class="wrap">
    <div class="heading">
      {eyebrow("02", "What we do")}
      <h2 data-reveal>Nine capabilities,<br><b>applied in combination.</b></h2>
      {signal()}
      <p data-reveal>Most engagements begin in one and end up drawing on three or four. Each is engineered for a specific organisation — and owned outright by the client who commissioned it.</p>
    </div>
    <div style="margin-top:3rem">{caps_grid(link=True)}</div>
  </div>
</section>'''

    why_cards = "\n".join(
      f'<div class="card" data-reveal data-delay="{i%2}"><h3>{n}</h3><p>{d}</p></div>'
      for i,(n,d) in enumerate(DIFF))
    why = f'''<section class="band dark">
  <div class="wrap">
    <div class="heading">
      {eyebrow("03", "Why MADie")}
      <h2 data-reveal>Six reasons clients<br><b>engage us twice.</b></h2>
      {signal()}
    </div>
    <div class="grid grid-2" style="margin-top:3rem">{why_cards}</div>
    <div class="callout" data-reveal style="margin-top:3.5rem;max-width:760px">
      <span class="kicker">The difference</span>
      <p>We are engaged as a long-term transformation partner, not a supplier of deliverables — and we are judged on what the business can do afterwards.</p>
    </div>
  </div>
</section>'''

    method_rows = "\n".join(
      f'''<div class="stage" data-reveal>
        <div class="stage__num">{num}</div>
        <div class="stage__body"><h3>{title}</h3><p>{line}</p></div>
      </div>''' for num,title,line,_ in [(s[0],s[1],s[2],s[3]) for s in STAGES])
    method = f'''<section class="band">
  <div class="wrap">
    <div class="heading">
      {eyebrow("04", "How we work")}
      <h2 data-reveal>Five stages.<br><b>One accountable team.</b></h2>
      {signal()}
      <p data-reveal>A structured method that keeps commercial intent visible from the first workshop to the last release.</p>
    </div>
    <div class="stages" style="margin-top:2.5rem"><div class="stages__rail"></div><div class="stages__fill"></div>{method_rows}</div>
    <div class="cta-row"><a class="cta-ghost" href="how-we-work.html">The full method &amp; philosophy <span class="cta-arrow">&rarr;</span></a></div>
  </div>
</section>'''

    tags = "".join(f'<a class="tag" href="industries.html">{n}</a>' for n,_ in INDUSTRIES)
    industries = f'''<section class="band dark" style="background:var(--madie-void)">
  <div class="hero__bg" style="position:absolute;inset:0;z-index:0">{pic("assets/art/iso-city.jpg","",loading="lazy",decorative=True)}</div>
  <style>#ind-home .hero__bg img{{opacity:.20;width:100%;height:100%;object-fit:cover}}</style>
  <div class="wrap" id="ind-home" style="position:relative;z-index:1">
    <div class="heading">
      {eyebrow("05", "Industries")}
      <h2 data-reveal>Where complexity<br><b>carries a cost.</b></h2>
      {signal()}
    </div>
    <div class="taglist" data-reveal style="margin-top:2rem;gap:0.9rem">{tags}</div>
    <div class="cta-row"><a class="cta-ghost" href="industries.html">Sector detail <span class="cta-arrow">&rarr;</span></a></div>
  </div>
</section>'''

    cta = f'''<section class="band dark flame-host">
  {flame_edge()}
  <div class="wrap narrow" style="text-align:left">
    {signal(center=False)}
    <p class="eyebrow" data-reveal>The invitation</p>
    <h2 data-reveal style="margin:.5rem 0 1.6rem;max-width:16ch">If the problem were simple, <b>you would have solved it already.</b></h2>
    <p class="lead" data-reveal>Bring us the part of the business that does not fit the software you have. We will tell you honestly whether it can be solved, what it is worth solving, and what it would take — before you commit to anything.</p>
    <div class="cta-row" data-reveal data-delay="1">
      <a class="cta" href="contact.html">Start a conversation <span class="cta-arrow">&rarr;</span></a>
      <a class="cta-ghost" href="tel:+27796961533">+27&nbsp;79&nbsp;696&nbsp;1533</a>
    </div>
  </div>
</section>'''

    main = "\n".join([hero, problem, capabilities, why, method, industries, cta])
    page("index.html",
         "MADie — bespoke software, AI &amp; operational technology consultancy",
         "A boutique technology consultancy for organisations that have outgrown off-the-shelf software — designing bespoke digital, AI and operational technology solutions around the way your business actually works.",
         "page-home", "index.html", main, preload="assets/art/hero-wave.webp")

# ------------------------------------------------------------ subpage hero
def subhero(eyebrow_label, h_html, lead, bg=None, dark=True):
    bgmarkup = ""
    cls = "hero"
    inner = f'''<div class="wrap hero__inner" style="padding-block:2rem">
    {eyebrow("", eyebrow_label, reveal=False)}
    <h1 data-reveal>{h_html}</h1>
    <p class="lead" data-reveal data-delay="1" style="max-width:52ch">{lead}</p>
    {signal(draw=True)}
  </div>'''
    if bg:
        bgmarkup = f'<div class="hero__bg">{pic(bg,"",loading="eager",decorative=True)}</div>'
    return f'''<section class="hero" style="min-height:66vh">
  {bgmarkup}
  {inner}
</section>'''

# ------------------------------------------------------------------ WHAT
def build_what():
    hero = subhero("What we do",
      "Built to your process,<br><b>not around it.</b>",
      "Nine capabilities, applied in combination. We are defined less by the technologies we use than by the problems we accept — high operational complexity, significant commercial consequence, and no product on the market that fits without compromise.",
      bg="assets/art/services-band.jpg")

    caps = f'''<section class="band">
  <div class="wrap">
    <div class="heading">
      {eyebrow("", "Core services")}
      <h2 data-reveal>The nine,<br><b>in full.</b></h2>
      {signal()}
    </div>
    <div style="margin-top:3rem">{caps_grid(link=False)}</div>
  </div>
</section>'''

    half = (len(TECH) + 1) // 2
    rowA = "".join(f'<span class="tag">{t}</span>' for t in TECH[:half])
    rowB = "".join(f'<span class="tag">{t}</span>' for t in TECH[half:])
    tech_marquee = (f'<div class="marquee" data-reveal>'
                    f'<div class="marquee__track a">{rowA}{rowA}</div>'
                    f'<div class="marquee__track b">{rowB}{rowB}</div></div>')
    tech_groups = "".join(
      f'<div class="card" data-reveal data-delay="{i}"><h3>{n}</h3><p>{d}</p></div>'
      for i,(n,d) in enumerate([
        ("Intelligence","Models and agents embedded in real workflows, with human oversight designed in rather than bolted on."),
        ("Convergence","OT and IT brought into one operating picture, so plant reality and enterprise reporting finally agree."),
        ("Foundation","Cloud, integration and security decisions taken early, because they are the ones that are expensive to revisit."),
      ]))
    tech = f'''<section class="band dark">
  <div class="wrap">
    <div class="heading">
      {eyebrow("", "Technology expertise")}
      <h2 data-reveal>Chosen on merit,<br><b>not allegiance.</b></h2>
      {signal()}
      <p data-reveal>We select deliberately from the enterprise stack and the industrial edge. The simplest architecture that will still be correct in five years is almost always the right one.</p>
    </div>
    <div style="margin-top:2rem">{tech_marquee}</div>
    <div class="grid grid-3" style="margin-top:3.5rem">{tech_groups}</div>
  </div>
</section>'''

    cta = cta_band()
    page("what-we-do.html",
         "What we do — MADie",
         "Nine capabilities from custom software engineering and workflow automation to AI, operational technology, systems integration and digital transformation — each built to your process, and owned by you.",
         "page-inner", "what-we-do.html", "\n".join([hero,caps,tech,cta]),
         preload="assets/art/services-band.webp")

# ------------------------------------------------------------------ HOW
def build_how():
    hero = subhero("How we work",
      "Amplify.<br><b>Never replace.</b>",
      "Technology should not replace people. It should extend what they are capable of — and every design decision we make follows from that.",
      bg="assets/art/city-light.jpg")

    philosophy = f'''<section class="band">
  <div class="wrap">
    <div class="split">
      <div>
        <div class="heading">
          {eyebrow("", "Our philosophy")}
          <h2 data-reveal>Human judgement,<br><b>amplified by systems.</b></h2>
          {signal()}
        </div>
        <p data-reveal>We believe the future belongs to organisations where human judgement and intelligent systems work in a symbiotic relationship — where technology augments creativity, accelerates decision-making, absorbs repetitive work, and frees people to solve problems that deserve their attention.</p>
        <p data-reveal data-delay="1" style="margin-top:1.3rem">That belief shapes every design decision we make. We automate the task, never the accountability. Systems are built so that the person answerable for an outcome can see why the system reached its recommendation, and overrule it.</p>
      </div>
      <div class="callout" data-reveal data-delay="1">
        <span class="kicker">Our belief</span>
        <p>The best technology decisions are still human ones. Our work is to make those decisions faster, better informed, and harder to get wrong.</p>
      </div>
    </div>
  </div>
</section>'''

    stage_rows = "\n".join(
      f'''<div class="stage" data-reveal>
        <div class="stage__num">{num}</div>
        <div class="stage__body">
          <h3>{title}</h3><p>{line}</p>
          <span class="stage__deliver"><b>Deliverable</b>{deliver}</span>
        </div>
      </div>''' for num,title,line,deliver in STAGES)
    method = f'''<section class="band mist">
  <div class="wrap">
    <div class="heading">
      {eyebrow("", "Our approach")}
      <h2 data-reveal>Five stages.<br><b>One accountable team.</b></h2>
      {signal()}
      <p data-reveal>A structured method that keeps commercial intent visible from the first workshop to the last release. The order carries meaning.</p>
    </div>
    <div class="stages" style="margin-top:2.5rem"><div class="stages__rail"></div><div class="stages__fill"></div>{stage_rows}</div>
  </div>
</section>'''

    val = "".join(
      f'<div class="value" data-reveal data-delay="{i%3}"><h3><b>{n}</b></h3><p>{d}</p></div>'
      for i,(n,d) in enumerate(VALUES))
    values = f'''<section class="band">
  <div class="wrap">
    <div class="heading">
      {eyebrow("", "Our values")}
      <h2 data-reveal>How we<br><b>hold ourselves.</b></h2>
      {signal()}
    </div>
    <div class="values" style="margin-top:3rem">{val}</div>
  </div>
</section>'''

    future = f'''<section class="band dark flame-host">
  {flame_edge()}
  <div class="wrap narrow">
    <div class="heading">
      {eyebrow("", "The future we are building")}
      <h2 data-reveal>Organisations that think<br><b>faster than they change.</b></h2>
      {signal()}
    </div>
    <p class="lead" data-reveal>The next decade will separate organisations that adopt technology from organisations that are reshaped by it. The difference will not be budget — it will be the ability to sense what is happening in the operation, decide quickly, and act without waiting for the next release cycle.</p>
    <p data-reveal data-delay="1" style="margin-top:1.4rem">That future is not delivered in a single programme. It is assembled — one well-chosen system at a time, each solving a real problem and each leaving the organisation more capable than it was. This is the work we choose, and the standard we hold ourselves to.</p>
  </div>
</section>'''

    page("how-we-work.html",
         "How we work — MADie",
         "Our philosophy, our five-stage method and the values behind it. We amplify people rather than replace them, automate the task and never the accountability.",
         "page-inner", "how-we-work.html", "\n".join([hero,philosophy,method,values,future,cta_band()]),
         preload="assets/art/city-light.webp")

# ------------------------------------------------------------------ INDUSTRIES
def build_industries():
    hero = subhero("Industries we serve",
      "Where complexity<br><b>carries a cost.</b>",
      "We work where operational complexity has real commercial consequence — and where the gap between the operating floor and the boardroom is expensive.",
      bg="assets/art/iso-city.jpg")

    rows = "\n".join(
      f'''<div class="sector" data-reveal>
        <div class="sector__name">{n}</div>
        <div class="sector__qual">{q}</div>
      </div>''' for n,q in INDUSTRIES)
    sectors = f'''<section class="band">
  <div class="wrap">
    <div class="heading">
      {eyebrow("", "Sectors")}
      <h2 data-reveal>Nine sectors.<br><b>One recurring shape.</b></h2>
      {signal()}
      <p data-reveal>The industries differ; the problems rhyme — production and process visibility, integration across systems that were never meant to talk, and decisions made on partial information.</p>
    </div>
    <div class="sectors" style="margin-top:3rem">{rows}</div>
  </div>
</section>'''

    page("industries.html",
         "Industries — MADie",
         "Mining, manufacturing, utilities and energy, smart cities, financial services, government, healthcare, logistics and professional services — where complexity carries a cost.",
         "page-inner", "industries.html", "\n".join([hero,sectors,cta_band()]),
         preload="assets/art/iso-city.webp")

# ------------------------------------------------------------------ CONTACT
def build_contact():
    hero = subhero("Contact",
      "Start a<br><b>conversation.</b>",
      "Bring us the part of the business that does not fit the software you have. We will tell you honestly whether it can be solved, what it is worth solving, and what it would take — before you commit to anything.",
      bg="assets/art/infra-light.jpg")

    form_block = f'''<section class="band">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <form class="form" id="enquiry" novalidate>
        <div class="field">
          <label for="f-name">Your name</label>
          <input id="f-name" name="name" type="text" autocomplete="name" required>
        </div>
        <div class="field">
          <label for="f-company">Company</label>
          <input id="f-company" name="company" type="text" autocomplete="organization">
        </div>
        <div class="field">
          <label for="f-email">Email</label>
          <input id="f-email" name="email" type="email" autocomplete="email" required>
        </div>
        <div class="field">
          <label for="f-msg">The problem that does not fit</label>
          <textarea id="f-msg" name="message" required placeholder="A sentence or two is plenty to start."></textarea>
        </div>
        <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="cta-row" style="margin-top:.5rem">
          <button class="cta" type="submit">Send enquiry <span class="cta-arrow">&rarr;</span></button>
        </div>
        <p class="form__status" role="status" aria-live="polite"></p>
        <p class="form__consent">By sending this enquiry you consent to MADie processing the details above in order to respond to you. We store them securely, never share them, and you can ask us to delete them at any time. See our <a href="privacy.html">privacy&nbsp;policy</a>.</p>
      </form>
      <aside class="form__aside">
        <div class="callout">
          <span class="kicker">The honest first assessment</span>
          <p>No qualification form, no sales sequence. We reply as senior people, within one working day.</p>
        </div>
        <dl class="contact-detail">
          <dt>Telephone — the fastest way</dt>
          <dd><a href="tel:+27796961533">+27&nbsp;79&nbsp;696&nbsp;1533</a></dd>
          <dt>Email</dt>
          <dd><a href="mailto:hello@madie.co.za">hello@madie.co.za</a></dd>
          <dt>Location</dt>
          <dd>Johannesburg, South Africa</dd>
        </dl>
      </aside>
    </div>
  </div>
</section>'''

    page("contact.html",
         "Contact — MADie",
         "Start a conversation with MADie. Call +27 79 696 1533 or send an enquiry — we give an honest first assessment before you commit to anything.",
         "page-inner", "contact.html", "\n".join([hero, form_block]),
         preload="assets/art/infra-light.webp")

def build_privacy():
    hero = subhero("Legal &middot; POPIA",
      "Privacy<br><b>policy.</b>",
      "How MADie collects, uses and protects your personal information, in line with South Africa's Protection of Personal Information Act (POPIA).")

    body = f'''<section class="band">
  <div class="wrap narrow legal">
    <p class="updated">Last updated: 23 July 2026</p>

    <h3>Who we are</h3>
    <p>MADie (“we”, “us”, “our”) is a boutique technology consultancy based in
    Johannesburg, South Africa. For the purposes of POPIA we are the <b>responsible party</b> for
    the personal information described below.</p>
    <p><b>Registered entity:</b> [Registered company name and registration number — to be
    confirmed before launch].<br>
    <b>Information Officer:</b> [Name — to be confirmed]. You can reach the Information Officer
    using the contact details at the end of this policy.</p>

    <h3>What we collect</h3>
    <p>We only collect the personal information you choose to give us. Through the enquiry form on
    this website, that is:</p>
    <ul class="legal-list">
      <li>your name;</li>
      <li>your company or organisation (optional);</li>
      <li>your email address;</li>
      <li>the message you write describing your enquiry.</li>
    </ul>
    <p>We record the page the enquiry was sent from, and the date and time it was received. This
    website sets <b>no advertising or tracking cookies</b> and uses no third-party analytics. Our
    fonts are served from our own site, not a third party.</p>

    <h3>Why we collect it, and our lawful basis</h3>
    <p>We use these details for one purpose: to read your enquiry and respond to it. Processing is
    justified under POPIA on the basis of your <b>consent</b> (given when you submit the form) and
    our <b>legitimate interest</b> in replying to a business enquiry you have initiated. We do not
    use your information for marketing without asking you separately first.</p>

    <h3>How it is stored, and who can see it</h3>
    <p>Enquiries are delivered to a private Google Workspace account and stored in Google Sheets,
    and a notification is emailed to us. Google acts as our <b>operator</b> (processor) and stores
    data on its secure infrastructure, which may be located outside South Africa. Where information
    is transferred across borders, it remains protected by Google’s security measures and
    contractual safeguards, consistent with POPIA’s conditions for trans-border information
    flows. Access is limited to MADie personnel who need it to respond to you.</p>

    <h3>How long we keep it</h3>
    <p>We keep enquiry information only as long as needed to deal with your enquiry and any
    engagement that follows from it, after which it is deleted or anonymised. If an enquiry does not
    lead to further contact, we remove it within 24&nbsp;months. You may ask us to delete it sooner.</p>

    <h3>Who we share it with</h3>
    <p>We do not sell your personal information and we do not share it with third parties for their
    own purposes. It is handled only by MADie and by Google as our operator, as described above.</p>

    <h3>Your rights under POPIA</h3>
    <p>As a data subject you have the right to:</p>
    <ul class="legal-list">
      <li>ask what personal information we hold about you, and request a copy;</li>
      <li>ask us to correct or update information that is wrong or incomplete;</li>
      <li>ask us to delete or destroy your information;</li>
      <li>object to our processing of your information;</li>
      <li>withdraw your consent at any time;</li>
      <li>lodge a complaint with the Information Regulator.</li>
    </ul>
    <p>To exercise any of these, contact us using the details below. We will respond within a
    reasonable period and at no charge for a reasonable request.</p>

    <h3>Contact us</h3>
    <p>For any privacy question, or to reach our Information Officer:</p>
    <p><b>Email:</b> <a href="mailto:hello@madie.co.za">hello@madie.co.za</a><br>
    <b>Telephone:</b> <a href="tel:+27796961533">+27&nbsp;79&nbsp;696&nbsp;1533</a><br>
    <b>Location:</b> Johannesburg, South Africa</p>

    <h3>Complaints to the Regulator</h3>
    <p>If you are unhappy with how we have handled your information, you may complain to the
    Information Regulator (South Africa): <a href="https://inforegulator.org.za" rel="noopener"
    target="_blank">inforegulator.org.za</a>. Their current complaint channels are published on
    that website.</p>

    <h3>Changes to this policy</h3>
    <p>We may update this policy from time to time. The date at the top shows when it was last
    revised; the current version always lives at this address.</p>
  </div>
</section>'''

    page("privacy.html",
         "Privacy policy — MADie",
         "How MADie collects, uses and protects your personal information under South Africa's POPIA.",
         "page-inner page-legal", "privacy.html", "\n".join([hero, body]))

def cta_band():
    return f'''<section class="band dark flame-host">
  {rotor()}
  <div class="wrap narrow">
    {signal()}
    <p class="eyebrow" data-reveal>The invitation</p>
    <h2 data-reveal style="margin:.5rem 0 1.4rem;max-width:16ch">If the problem were simple, <b>you would have solved it already.</b></h2>
    <p class="lead" data-reveal>Bring us the part of the business that does not fit the software you have. We will tell you honestly what it would take — before you commit to anything.</p>
    <div class="cta-row" data-reveal data-delay="1">
      <a class="cta" href="contact.html">Start a conversation <span class="cta-arrow">&rarr;</span></a>
      <a class="cta-ghost" href="tel:+27796961533">+27&nbsp;79&nbsp;696&nbsp;1533</a>
    </div>
  </div>
</section>'''

if __name__ == "__main__":
    build()
