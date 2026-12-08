#!/usr/bin/env python3
"""Radhika Developers - static site generator.
Edit CONFIG / PROJECTS below, then run:  python3 build.py
Outputs plain HTML into ./ (same folder level as /css /js /assets)."""
import os, random, html

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("SITE_OUT", os.path.dirname(ROOT))

CONFIG = dict(
    name="Radhika Developers",
    domain="radhikadevelopers.in",          # placeholder domain - replace with yours
    tagline="Building homes. Building trust.",
    phone1="+91 98765 43210", phone1_raw="919876543210",
    phone2="+91 79 1234 5678",
    email="info@radhikadevelopers.in",
    address="Radhika House, Near City Center, SG Highway, Ahmedabad, Gujarat 380054",
    city="Ahmedabad",
    maps="https://www.google.com/maps?q=Ahmedabad&output=embed",
    facebook="#", instagram="#", linkedin="#", youtube="#",
)

PROJECTS = [
    dict(slug="shradha-pioneer", name="Shradha Pioneer", status="ongoing", kind="residential",
         loc="Ahmedabad", tag="Elevate your pride", pal=("#1d2a5b", "#f2a65a", "#3b4b8f"),
         blurb="A home of happiness, an address of pride. Premium residences with a lifestyle podium and landscaped gardens.",
         meta="RERA Registered | Possession 2028"),
    dict(slug="radhika-heights", name="Radhika Heights", status="ongoing", kind="residential",
         loc="Ahmedabad", tag="Sky living", pal=("#14313a", "#e9c46a", "#2a6f7f"),
         blurb="3 & 4 BHK sky residences with clubhouse, pool and 24x7 security.",
         meta="Under Construction"),
    dict(slug="radhika-skyline", name="Radhika Skyline", status="ongoing", kind="commercial",
         loc="Ahmedabad", tag="Business, elevated", pal=("#2b2d42", "#ef8354", "#5c6182"),
         blurb="Grade-A offices and showrooms on a prime arterial road.",
         meta="Launching Soon"),
    dict(slug="radhika-residency", name="Radhika Residency", status="completed", kind="residential",
         loc="Ahmedabad", tag="Delivered with pride", pal=("#3a2d4f", "#f4a261", "#6b5b95"),
         blurb="A completed township of 2 & 3 BHK homes, home to 200+ happy families.",
         meta="BU Received | Ready to Move"),
    dict(slug="radhika-corporate-square", name="Radhika Corporate Square", status="completed", kind="commercial",
         loc="Ahmedabad", tag="Where business grows", pal=("#1b3a4b", "#f6bd60", "#3d7a91"),
         blurb="Fully leased commercial tower with modern infrastructure.",
         meta="BU Received | Fully Operational"),
    dict(slug="radhika-arcade", name="Radhika Arcade", status="completed", kind="commercial",
         loc="Ahmedabad", tag="Retail destination", pal=("#4a2c2a", "#e9c46a", "#8a5a54"),
         blurb="High-footfall retail arcade with shops and showrooms.",
         meta="Completed"),
]

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("projects.html", "Projects"),
       ("sustainability.html", "Sustainability"), ("career.html", "Career"), ("nri.html", "NRI"),
       ("contact.html", "Contact")]

# ---------------------------------------------------------------- SVG art
def building_svg(pal, seed):
    random.seed(seed)
    sky, accent, bld = pal
    W, H = 800, 560
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">',
         f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky}"/><stop offset="1" stop-color="{accent}" stop-opacity=".85"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#g)"/>',
         f'<circle cx="{random.randint(560,700)}" cy="{random.randint(110,170)}" r="46" fill="#fff" opacity=".18"/>']
    x = -20
    while x < W:  # back skyline
        w = random.randint(50, 90); h = random.randint(140, 300)
        s.append(f'<rect x="{x}" y="{H-60-h}" width="{w}" height="{h}" fill="{bld}" opacity=".45"/>')
        x += w + random.randint(4, 14)
    # hero tower
    tx, tw, th = 250, 300, 400
    s.append(f'<rect x="{tx}" y="{H-60-th}" width="{tw}" height="{th}" fill="{sky}" stroke="#fff" stroke-opacity=".25"/>')
    for r in range(14):
        for c in range(6):
            lit = random.random() > .45
            fill = "#ffe9a8" if lit else "#ffffff"
            op = .85 if lit else .16
            s.append(f'<rect x="{tx+14+c*47}" y="{H-60-th+16+r*27}" width="32" height="16" fill="{fill}" opacity="{op}"/>')
    s.append(f'<rect x="{tx+tw//2-4}" y="{H-60-th-44}" width="8" height="44" fill="#fff" opacity=".6"/>')
    s.append(f'<rect x="0" y="{H-60}" width="{W}" height="60" fill="#0b1220" opacity=".55"/>')
    for i in range(9):  # trees
        cx = 30 + i * 90 + random.randint(-10, 10)
        s.append(f'<circle cx="{cx}" cy="{H-62}" r="{random.randint(16,24)}" fill="#2f7d4f" opacity=".85"/>')
    s.append('</svg>')
    return "".join(s)

def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

# ---------------------------------------------------------------- partials
C = CONFIG
e = html.escape

def head(title, desc, page):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | {C['name']}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="https://{C['domain']}/{'' if page=='index.html' else page}">
<meta property="og:title" content="{e(title)} | {C['name']}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://{C['domain']}/assets/poster.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Poppins:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body class="{'home' if page=='index.html' else 'inner'}">
"""

def header(page):
    links = ""
    for href, label in NAV:
        if href == "projects.html":
            sub = "".join(f'<a href="projects.html#{s}">{s.title()}</a>' for s in ("ongoing", "completed"))
            links += f'<li class="has-sub"><a href="{href}" class="{"active" if page==href else ""}">{label}</a><div class="sub">{sub}</div></li>'
        else:
            links += f'<li><a href="{href}" class="{"active" if page==href else ""}">{label}</a></li>'
    return f"""<header class="site-header" id="hdr">
  <a class="logo" href="index.html" aria-label="{C['name']}"><span class="logo-mark">R</span><span class="logo-text">RADHIKA<small>DEVELOPERS</small></span></a>
  <nav id="nav"><ul>{links}</ul></nav>
  <button class="btn btn-gold enq-open" type="button">Enquiry</button>
  <button class="burger" id="burger" aria-label="Menu"><span></span><span></span><span></span></button>
</header>
"""

def footer():
    foot_links = "".join(f'<a href="{h}">{l}</a>' for h, l in NAV)
    proj_links = "".join(f'<a href="project.html#{p["slug"]}">{p["name"]}</a>' for p in PROJECTS)
    return f"""
<footer class="site-footer">
  <div class="wrap fgrid">
    <div>
      <a class="logo" href="index.html"><span class="logo-mark">R</span><span class="logo-text">RADHIKA<small>DEVELOPERS</small></span></a>
      <p class="fabout">{C['tagline']} Quality residential and commercial spaces across {C['city']}, delivered on time with integrity.</p>
      <div class="social"><a href="{C['facebook']}">Facebook</a><a href="{C['instagram']}">Instagram</a><a href="{C['linkedin']}">LinkedIn</a><a href="{C['youtube']}">YouTube</a></div>
    </div>
    <div><h4>Explore</h4>{foot_links}</div>
    <div><h4>Projects</h4>{proj_links}</div>
    <div><h4>Contact</h4>
      <p>{C['address']}</p>
      <a href="tel:+{C['phone1_raw']}">{C['phone1']}</a>
      <a href="tel:{C['phone2'].replace(' ','')}">{C['phone2']}</a>
      <a href="mailto:{C['email']}">{C['email']}</a>
    </div>
  </div>
  <div class="copy wrap"><span>&copy; <span id="yr">2026</span> {C['name']}. All rights reserved.</span><span>RERA details are available on request. Images are for representation only.</span></div>
</footer>

<a class="wa-float" href="https://wa.me/{C['phone1_raw']}?text=Hello%20Radhika%20Developers%2C%20I%20would%20like%20to%20know%20more." target="_blank" rel="noopener" aria-label="WhatsApp">
  <svg viewBox="0 0 32 32" width="30" height="30" fill="#fff"><path d="M16 3C9 3 3.4 8.6 3.4 15.5c0 2.4.7 4.7 1.9 6.6L3 29l7.1-2.3c1.8 1 3.8 1.5 5.9 1.5 6.9 0 12.6-5.6 12.6-12.5S22.900 3 16 3zm0 22.800c-1.900 0-3.700-.5-5.300-1.500l-.4-.2-4.200 1.400 1.400-4.100-.3-.4c-1.100-1.700-1.700-3.600-1.700-5.600C5.500 9.800 10.200 5.200 16 5.200S26.500 9.800 26.500 15.500 21.800 25.800 16 25.800zm5.800-7.700c-.3-.2-1.900-.9-2.200-1-.3-.1-.5-.2-.7.200-.2.300-.8 1-1 1.200-.2.200-.4.200-.7.100-.3-.2-1.400-.5-2.600-1.600-1-.9-1.600-1.900-1.800-2.200-.2-.3 0-.5.100-.7l.5-.6c.2-.2.200-.3.300-.5.100-.2.100-.4 0-.6-.1-.2-.7-1.700-1-2.300-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.100-.9.400-.3.300-1.200 1.100-1.200 2.800s1.200 3.200 1.400 3.500c.2.200 2.400 3.700 5.800 5.100 3.400 1.400 3.400.9 4 .9.600-.1 1.900-.8 2.200-1.500.3-.7.300-1.400.2-1.500-.1-.1-.3-.2-.6-.4z"/></svg>
</a>

<div class="modal" id="enqModal" aria-hidden="true">
  <div class="modal-box">
    <button class="modal-x" id="enqClose" aria-label="Close">&times;</button>
    <h3>Let's connect</h3>
    <p>Share your details and our team will call you back shortly.</p>
    {form('modal')}
  </div>
</div>
<script src="js/main.js"></script>
</body>
</html>
"""

def form(idp, with_project=True):
    opts = "".join(f'<option>{p["name"]}</option>' for p in PROJECTS)
    sel = f'<select name="project" required><option value="">Select project</option>{opts}<option>Other</option></select>' if with_project else ""
    return f"""<form class="enq-form" data-wa="{C['phone1_raw']}" data-mail="{C['email']}">
  <input name="name" placeholder="Full name" required>
  <input name="phone" type="tel" placeholder="Mobile number" pattern="[0-9+ ]{{8,15}}" required>
  <input name="email" type="email" placeholder="Email address">
  {sel}
  <textarea name="message" rows="3" placeholder="Message (optional)"></textarea>
  <button class="btn btn-gold" type="submit">Submit enquiry</button>
  <small class="form-note">Opens WhatsApp / your email app with the details filled in. Connect a backend (see README) for direct submissions.</small>
</form>"""

def page_hero(title, sub, img="assets/city1.jpg"):
    return f"""<section class="page-hero" style="background-image:linear-gradient(rgba(8,14,32,.72),rgba(8,14,32,.78)),url('{img}')">
  <div class="wrap"><p class="crumb"><a href="index.html">Home</a> / {e(title)}</p><h1>{e(title)}</h1><p>{e(sub)}</p></div>
</section>"""

def card(p):
    return f"""<a class="pcard" data-status="{p['status']}" data-kind="{p['kind']}" href="project.html#{p['slug']}">
  <div class="pimg"><img loading="lazy" src="assets/projects/{p['slug']}.svg" alt="{p['name']}"><span class="badge {p['status']}">{p['status'].title()}</span></div>
  <div class="pbody"><h3>{p['name']}</h3><p class="ploc">{p['loc']} &middot; {p['kind'].title()}</p><p class="pmeta">{p['meta']}</p></div>
</a>"""

# ---------------------------------------------------------------- pages
def home():
    ongoing = [p for p in PROJECTS if p["status"] == "ongoing"]
    completed = [p for p in PROJECTS if p["status"] == "completed"]
    feats = [("01", "Uncompromising Quality", "Premium materials and rigorous site supervision on every floor."),
             ("02", "Thoughtful Amenities", "Clubhouses, gardens, play areas and fitness spaces designed for real life."),
             ("03", "On-Time Delivery", "A track record of handing over projects on or before the committed date."),
             ("04", "Green Environment", "Landscaped open spaces, rainwater harvesting and energy-efficient design."),
             ("05", "Safety &amp; Security", "Gated campuses, CCTV surveillance and 24x7 trained security teams."),
             ("06", "Vibrant Community", "Neighbourhoods where families grow and celebrate together.")]
    fcards = "".join(f'<div class="fcard reveal"><span class="fnum">{n}</span><h4>{t}</h4><p>{d}</p></div>' for n, t, d in feats)
    stats = [("15", "+", "Years of experience"), ("2500", "+", "Happy families"), ("6", "", "Landmark projects"), ("1.5", "M", "Sq. ft. developed")]
    scards = "".join(f'<div class="stat"><b data-count="{n}" data-suffix="{s}">0</b><span>{l}</span></div>' for n, s, l in stats)
    tests = [("The team was transparent from booking to possession. Our home was delivered on schedule with excellent finishing.", "Mr. &amp; Mrs. Shah", "Radhika Residency"),
             ("Great construction quality and a very responsive management team. Happy to recommend Radhika Developers.", "Rakesh Patel", "Shradha Pioneer")]
    tcards = "".join(f'<blockquote class="tcard reveal"><p>&ldquo;{q}&rdquo;</p><cite>{n}<small>{pr}</small></cite></blockquote>' for q, n, pr in tests)
    body = head("Home", f"{C['name']} - premium residential and commercial developers in {C['city']}.", "index.html") + header("index.html") + f"""
<section class="hero">
  <video id="heroVid" autoplay muted loop playsinline preload="auto" poster="assets/poster.jpg">
    <source src="assets/hero.mp4" type="video/mp4">
  </video>
  <div class="hero-shade"></div>
  <div class="hero-content wrap">
    <p class="eyebrow">Radhika Developers</p>
    <h1>Building where<br><em>your future lives.</em></h1>
    <p class="lead">Premium residential and commercial spaces crafted with trust, transparency and timeless design.</p>
    <div class="hero-cta"><a class="btn btn-gold" href="projects.html">Explore projects</a><button class="btn btn-ghost enq-open" type="button">Enquire now</button></div>
  </div>
  <button class="snd" id="sndBtn" type="button" aria-label="Toggle sound" title="Toggle sound">
    <svg id="sndOff" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#fff" stroke-width="2"><path d="M11 5 6 9H2v6h4l5 4V5z"/><path d="m22 9-6 6M16 9l6 6"/></svg>
    <svg id="sndOn" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#fff" stroke-width="2" style="display:none"><path d="M11 5 6 9H2v6h4l5 4V5z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg>
  </button>
  <div class="scroll-cue"><span></span></div>
</section>

<section class="sec wrap about-split">
  <div class="reveal">
    <p class="eyebrow dark">About us</p>
    <h2>A legacy of homes built on trust</h2>
    <p>For over a decade, {C['name']} has shaped the skyline of {C['city']} with thoughtfully planned residential and commercial developments. Every project is a promise &mdash; of quality, of transparency and of a better way to live.</p>
    <p>Our in-house engineering and design teams work closely with leading architects to deliver spaces that are functional today and valuable for generations.</p>
    <a class="btn btn-navy" href="about.html">More about us</a>
  </div>
  <div class="about-imgs reveal"><img loading="lazy" src="assets/city1.jpg" alt="City skyline"><img loading="lazy" src="assets/city2.jpg" alt="Urban development"></div>
</section>

<section class="sec sec-dark"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">Our developments</p><h2>Ongoing projects</h2></div>
  <div class="pgrid">{"".join(card(p) for p in ongoing)}</div>
  <div class="sec-head" style="margin-top:70px"><p class="eyebrow">Our legacy</p><h2>Completed projects</h2></div>
  <div class="pgrid">{"".join(card(p) for p in completed)}</div>
  <p class="center"><a class="btn btn-ghost" href="projects.html">View all projects</a></p>
</div></section>

<section class="stats"><div class="wrap sgrid">{scards}</div></section>

<section class="sec wrap">
  <div class="sec-head"><p class="eyebrow dark">Why Radhika</p><h2>Where happiness lives</h2></div>
  <div class="fgrid3">{fcards}</div>
</section>

<section class="sec sec-soft"><div class="wrap">
  <div class="sec-head"><p class="eyebrow dark">Testimonials</p><h2>Words from our families</h2></div>
  <div class="tgrid">{tcards}</div>
</div></section>

<section class="sec wrap cta-split">
  <div class="reveal"><p class="eyebrow dark">Want more information?</p><h2>Talk to our team</h2>
    <p>Choose a project and leave your details. We will call you back with brochures, pricing and site-visit options.</p>
    <p class="cinfo"><b>{C['phone1']}</b><br>{C['email']}<br>{C['address']}</p></div>
  <div class="card-form reveal">{form('home')}</div>
</section>
""" + footer()
    write("index.html", body)

def about():
    vals = [("Integrity", "Honest pricing, clear paperwork, no surprises."), ("Quality", "Material testing and supervision at every stage."),
            ("Innovation", "Smart layouts, sustainable techniques, modern amenities."), ("Customer first", "Support that continues long after possession.")]
    v = "".join(f'<div class="fcard reveal"><h4>{t}</h4><p>{d}</p></div>' for t, d in vals)
    body = head("About Us", f"About {C['name']} - our story, vision and values.", "about.html") + header("about.html") + page_hero("About Us", "Our story, vision and values") + f"""
<section class="sec wrap about-split">
  <div class="reveal"><p class="eyebrow dark">Our story</p><h2>Building more than buildings</h2>
    <p>{C['name']} began with a simple belief: a home is the most important purchase of a family's life and deserves to be built with care. From our first residential project to landmark commercial addresses, we have kept that belief at the centre of everything we do.</p>
    <p>Today we are known across {C['city']} for timely delivery, honest dealings and homes that stand the test of time.</p></div>
  <div class="about-imgs reveal"><img loading="lazy" src="assets/city2.jpg" alt=""><img loading="lazy" src="assets/city1.jpg" alt=""></div>
</section>
<section class="sec sec-soft"><div class="wrap two">
  <div class="reveal"><h3>Our vision</h3><p>To be the most trusted real-estate brand in Gujarat, creating communities where families thrive and businesses grow.</p></div>
  <div class="reveal"><h3>Our mission</h3><p>To deliver superior-quality developments on time, with complete transparency, while enriching the neighbourhoods we build in.</p></div>
</div></section>
<section class="sec wrap"><div class="sec-head"><p class="eyebrow dark">What drives us</p><h2>Our values</h2></div><div class="fgrid3 four">{v}</div></section>
<section class="sec sec-dark"><div class="wrap"><div class="sec-head"><p class="eyebrow">Recognition</p><h2>Awards &amp; achievements</h2></div>
  <div class="awards"><div class="award reveal"><b>Excellence in Residential Development</b><span>Regional Real Estate Awards</span></div><div class="award reveal"><b>Best Upcoming Project</b><span>Shradha Pioneer</span></div><div class="award reveal"><b>On-Time Delivery Champion</b><span>Builders Association</span></div></div>
  <p class="center small muted">Replace these sample awards with your real recognitions.</p></div></section>
""" + footer()
    write("about.html", body)

def projects():
    body = head("Projects", f"Ongoing and completed residential and commercial projects by {C['name']}.", "projects.html") + header("projects.html") + page_hero("Our Projects", "Residential and commercial developments across " + C['city']) + f"""
<section class="sec wrap">
  <div class="filters" id="filters">
    <button class="chip on" data-f="all">All</button><button class="chip" data-f="ongoing">Ongoing</button><button class="chip" data-f="completed">Completed</button>
    <span class="sep"></span><button class="chip" data-k="residential">Residential</button><button class="chip" data-k="commercial">Commercial</button>
  </div>
  <div class="pgrid" id="pgrid">{"".join(card(p) for p in PROJECTS)}</div>
</section>
""" + footer()
    write("projects.html", body)

def project_detail():
    data = {p["slug"]: p for p in PROJECTS}
    import json
    jd = json.dumps(data)
    body = head("Project", f"Project details - {C['name']}", "project.html") + header("projects.html") + f"""
<section class="page-hero" id="pdHero" style="background-image:linear-gradient(rgba(8,14,32,.6),rgba(8,14,32,.75)),url('assets/city1.jpg')">
  <div class="wrap"><p class="crumb"><a href="index.html">Home</a> / <a href="projects.html">Projects</a> / <span id="pdCrumb"></span></p><h1 id="pdName"></h1><p id="pdTag"></p></div>
</section>
<section class="sec wrap pd">
  <div class="pd-main reveal"><img id="pdImg" alt="" class="pd-img"><h2>Overview</h2><p id="pdBlurb"></p>
    <ul class="ticks"><li>Vastu-compliant, well-ventilated layouts</li><li>Landscaped gardens and podium amenities</li><li>Clubhouse, gym and children's play area</li><li>Covered parking and 24x7 security</li><li>Close to schools, hospitals and highways</li></ul>
    <p class="small muted">Edit highlights, floor plans and gallery for each project in build.py / project.html.</p></div>
  <aside class="pd-side reveal"><div class="card-form"><h3 id="pdSideT">Enquire</h3><p id="pdMeta" class="pmeta"></p>{form('pd')}</div></aside>
</section>
<script>window.PROJECTS={jd};</script>
""" + footer()
    write("project.html", body)

def simple_page(file, title, sub, inner):
    write(file, head(title, sub, file) + header(file) + page_hero(title, sub) + inner + footer())

def other_pages():
    simple_page("sustainability.html", "Sustainability", "Building responsibly for the next generation", """
<section class="sec wrap"><div class="fgrid3">
 <div class="fcard reveal"><span class="fnum">01</span><h4>Green spaces</h4><p>Landscaped open areas and tree plantation in every campus.</p></div>
 <div class="fcard reveal"><span class="fnum">02</span><h4>Water conservation</h4><p>Rainwater harvesting and sewage treatment plants.</p></div>
 <div class="fcard reveal"><span class="fnum">03</span><h4>Energy efficiency</h4><p>LED lighting, solar-ready terraces and cross-ventilated planning.</p></div>
</div></section>""")
    simple_page("career.html", "Career", "Build your career with us", f"""
<section class="sec wrap two"><div class="reveal"><h2>Join our team</h2><p>We are always looking for civil engineers, architects, sales and CRM professionals who share our passion for building well. Send your resume and tell us how you would like to contribute.</p>
<p><a class="btn btn-navy" href="mailto:{C['email']}?subject=Career%20application">Email your resume</a></p></div>
<div class="card-form reveal"><h3>Open positions</h3><ul class="ticks"><li>Site Engineer (Civil)</li><li>Sales Executive</li><li>Architect / Draftsman</li><li>Customer Relationship Manager</li></ul></div></section>""")
    simple_page("nri.html", "NRI Corner", "Invest in your homeland with confidence", f"""
<section class="sec wrap two"><div class="reveal"><h2>Dedicated support for NRIs</h2><p>We make owning a home in India simple for overseas Indians: transparent documentation, virtual site tours, assistance with legal formalities, and regular construction updates.</p>
<ul class="ticks"><li>Virtual project walkthroughs</li><li>Power-of-attorney assistance</li><li>Property management after possession</li><li>Regular progress photos and reports</li></ul></div>
<div class="card-form reveal"><h3>NRI enquiry</h3>{form('nri')}</div></section>""")
    simple_page("contact.html", "Contact Us", "We would love to hear from you", f"""
<section class="sec wrap two"><div class="reveal"><h2>Get in touch</h2>
<p><b>Address</b><br>{C['address']}</p><p><b>Phone</b><br><a href="tel:+{C['phone1_raw']}">{C['phone1']}</a><br><a href="tel:{C['phone2'].replace(' ','')}">{C['phone2']}</a></p><p><b>Email</b><br><a href="mailto:{C['email']}">{C['email']}</a></p><p><b>Office hours</b><br>Mon - Sat, 10:00 am - 7:00 pm</p></div>
<div class="card-form reveal"><h3>Send an enquiry</h3>{form('contact')}</div></section>
<section class="map"><iframe title="Map" loading="lazy" src="{C['maps']}" allowfullscreen></iframe></section>""")

def assets():
    for i, p in enumerate(PROJECTS):
        write(f"assets/projects/{p['slug']}.svg", building_svg(p["pal"], i + 7))
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: https://{C['domain']}/sitemap.xml\n")
    urls = [n for n, _ in NAV] + ["projects.html"]
    sm = "".join(f"<url><loc>https://{C['domain']}/{'' if u=='index.html' else u}</loc></url>" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')

if __name__ == "__main__":
    home(); about(); projects(); project_detail(); other_pages(); assets()
    print("built")
