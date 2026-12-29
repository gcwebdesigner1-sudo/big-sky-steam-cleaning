"""Builds the Big Sky Steam Cleaning site. Run: python _build/build.py
Everything that may change is in this block. Edit it, run it, done."""
import os, json, html, datetime
LAUNCH   = False            # True on launch day: turns off "noindex"
DOMAIN   = "https://bigskysteamcleaners.com"
NAME     = "Big Sky Steam Cleaning"
PHONE_D, PHONE_E = "(406) 677-8967", "+14066778967"
EMAIL    = "evofmt@gmail.com"
TOWNS    = []               # e.g. ["Missoula","Seeley Lake"] once Anthony confirms where he drives
SAMEAS   = []               # Facebook, Instagram, Google profile links once they exist
REVIEW_URL = ""             # Google's "Get more reviews" link once the profile is verified
PIXEL_ID = ""               # Meta Pixel ID
GA_ID    = ""               # Google Analytics ID
EV       = "https://evofmontana.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date.today().isoformat(); V = "5"
AREA = ("Serving " + ", ".join(TOWNS[:-1]) + " and " + TOWNS[-1]) if len(TOWNS) > 1 else "Serving Montana"
e = html.escape
A = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

NAV = [("house-cleaning","House cleaning"),("commercial-cleaning","Commercial"),("tile-grout-cleaning","Tile &amp; grout"),("carpet-upholstery-cleaning","Carpet &amp; upholstery"),("about","About")]

def img(n, alt, w, h, cls="", eager=False, sizes="(max-width:800px) 100vw, 600px"):
    a = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="/img/{n}-1200.webp" srcset="/img/{n}-640.webp 640w, /img/{n}-1200.webp 1200w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" {a}>'

def faq_html(q): return '<div class="faq">' + "".join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in q) + '</div>'
def strip(s):
    import re; return html.unescape(re.sub(r"<[^>]+>","",s))
def faq_ld(q): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(a),"acceptedAnswer":{"@type":"Answer","text":strip(b)}} for a,b in q]}

def business():
    d = {"@type":"LocalBusiness","@id":DOMAIN+"/#business","name":NAME,"url":DOMAIN+"/","telephone":PHONE_E,"email":EMAIL,
     "image":DOMAIN+"/og-image.jpg","logo":DOMAIN+"/icon-512.png",
     "description":"House cleaning and commercial cleaning in Montana using dry steam made from tap water.",
     "areaServed":[{"@type":"City","name":t+", MT"} for t in TOWNS] or {"@type":"State","name":"Montana"},
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Cleaning services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n,"url":f"{DOMAIN}/{s}/"}} for s,n in [("house-cleaning","House cleaning"),("commercial-cleaning","Commercial cleaning"),("tile-grout-cleaning","Tile and grout cleaning"),("carpet-upholstery-cleaning","Carpet and upholstery cleaning")]]}}
    if SAMEAS: d["sameAs"] = SAMEAS
    return d

def form(kind="", title="Get a free quote"):
    opts = ["House cleaning","Commercial cleaning","Tile and grout","Carpet or upholstery","Something else"]
    o = "".join(f'<option{" selected" if x==kind else ""}>{x}</option>' for x in opts)
    return f'''<form class="form" id="quote" action="https://formsubmit.co/{EMAIL}" method="POST">
<p class="form-title">{title}</p>
<input type="hidden" name="_subject" value="New quote request from the Big Sky website"><input type="hidden" name="_template" value="table"><input type="hidden" name="_next" value="{DOMAIN}/thanks/"><input type="hidden" name="page" value="">
<p class="hp" aria-hidden="true"><label>Leave this empty<input name="_honey" tabindex="-1" autocomplete="off"></label></p>
<div class="two"><label>Your name<input name="name" required autocomplete="name"></label><label>Phone<input name="phone" type="tel" inputmode="tel" required autocomplete="tel"></label></div>
<div class="two"><label>Town<input name="town" required autocomplete="address-level2"></label><label>What do you need?<select name="service">{o}</select></label></div>
<label>Tell us about the space <span class="opt">optional</span><textarea name="details" rows="3" placeholder="Rooms, rough size, anything that needs extra work"></textarea></label>
<button class="btn btn-primary btn-full" type="submit">Send my request {A}</button>
<p class="form-msg" role="status" aria-live="polite"></p>
<p class="fine">We only use this to call or text you about your quote. <a href="/privacy/">Privacy</a></p></form>'''

def quote_band(kind="", h="Tell us what needs cleaning.", p="Send the form and we'll call or text you back to talk through it. The quote is free."):
    return f'''<section class="section night" id="get-quote"><div class="wrap split"><div><h2>{h}</h2><p class="lead">{p}</p>
<a class="bigtel" href="tel:{PHONE_E}">{PHONE_D}</a><p class="soft">Call or text. Or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>{form(kind)}</div></section>'''

def page(slug, title, desc, body, ld=None, index=True, h1crumb=None, cls=""):
    url = f"{DOMAIN}/" + (f"{slug}/" if slug else "")
    graph = [business()]
    if slug == "": graph.append({"@type":"WebSite","@id":DOMAIN+"/#website","url":DOMAIN+"/","name":NAME,"publisher":{"@id":DOMAIN+"/#business"}})
    if h1crumb: graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":h1crumb,"item":url}]})
    graph += ld or []
    robots = "index, follow, max-image-preview:large" if (LAUNCH and index) else "noindex, nofollow"
    nav = "".join(f'<a href="/{s}/"{" aria-current=page" if s==slug else ""}>{n}</a>' for s,n in NAV)
    px = f"""<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','{PIXEL_ID}');fbq('track','PageView');</script>""" if PIXEL_ID else ""
    ga = f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA_ID}');</script>""" if GA_ID else ""
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{NAME}, house and commercial cleaning in Montana"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#061730">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v={V}">
<script>document.documentElement.classList.add("js")</script>{px}{ga}
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)}</script>
</head>
<body class="{cls}">
<a class="skip" href="#main">Skip to content</a>
<header class="nav-wrap"><nav class="nav" aria-label="Main"><a class="brand" href="/">Big Sky <span>Steam Cleaning</span></a><div class="links">{nav}</div><a class="nav-cta" href="#get-quote">Free quote</a><button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button></nav></header>
<div class="menu" id="menu" hidden>{nav}<a href="/faq/">Questions</a><a href="/contact/">Contact</a><a class="menu-tel" href="tel:{PHONE_E}">{PHONE_D}</a></div>
<main id="main">
{body}
</main>
<footer class="footer"><div class="wrap foot"><div><p class="brand">Big Sky <span>Steam Cleaning</span></p><p>House and commercial cleaning with dry steam. {AREA}.</p><p><a href="tel:{PHONE_E}">{PHONE_D}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><p class="foot-h">Services</p>{"".join(f'<a href="/{s}/">{n}</a>' for s,n in NAV[:4])}</div>
<div><p class="foot-h">Company</p><a href="/about/">About</a><a href="/faq/">Questions</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a></div>
<div><p class="foot-h">Our sister company</p><p>Want the machine we clean with? <a class="inline" href="{EV}/">EV of Montana</a> sells and supports the EV Atlantis X.</p></div></div>
<div class="wrap fine foot-b">© {TODAY[:4]} {NAME}. Machine photos courtesy of EV International.</div></footer>
<div class="sticky"><a href="tel:{PHONE_E}">Call</a><a class="go" href="#get-quote">Free quote</a></div>
<script src="/script.js?v={V}" defer></script>
</body>
</html>
'''
    if TOWNS == []: pass
    d = os.path.join(ROOT, slug) if slug else ROOT
    if slug == "404": open(os.path.join(ROOT,"404.html"),"w",encoding="utf-8",newline="\n").write(out); return
    os.makedirs(d, exist_ok=True); open(os.path.join(d,"index.html"),"w",encoding="utf-8",newline="\n").write(out)
    if index: PAGES.append((slug,title,desc))
PAGES = []

RIDGE = '''<div class="ridges" aria-hidden="true">
<svg class="r r1" viewBox="0 0 1600 420" preserveAspectRatio="none"><path d="M0 250 120 190 210 225 330 110 400 165 470 120 590 230 700 175 800 215 930 80 1010 150 1080 105 1210 220 1330 160 1440 205 1600 130V420H0Z"/></svg>
<svg class="r r2" viewBox="0 0 1600 420" preserveAspectRatio="none"><path d="M0 300 160 225 260 270 420 180 560 285 720 235 860 300 1040 190 1180 275 1310 230 1450 290 1600 215V420H0Z"/></svg>
<svg class="r r3" viewBox="0 0 1600 420" preserveAspectRatio="none"><path d="M0 345C200 300 360 330 560 352 800 378 980 318 1190 330 1360 340 1480 366 1600 340V420H0Z"/></svg></div>'''

def hero(h1, lead, photo, alt, crumb=""):
    c = f'<p class="crumb"><a href="/">Home</a> / {crumb}</p>' if crumb else ""
    return f'''<section class="hero sub"><div class="wrap hero-grid"><div class="hero-copy">{c}<h1>{h1}</h1><p class="lead">{lead}</p><div class="cta"><a class="btn btn-primary" href="#get-quote">Get a free quote {A}</a><a class="btn btn-ghost" href="tel:{PHONE_E}">{PHONE_D}</a></div></div><div class="hero-photo">{img(photo,alt,1200,900,eager=True)}</div></div>{RIDGE}</section>'''

def svc(name, slug, desc): return {"@type":"Service","name":name,"serviceType":name,"description":desc,"url":f"{DOMAIN}/{slug}/","provider":{"@id":DOMAIN+"/#business"},"areaServed":{"@type":"State","name":"Montana"}}
def checks(items): return '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

# ---------- home ----------
HOMEFAQ = [
 ("What does steam cleaning do that regular cleaning doesn't?","Heat and pressure loosen grease, soap film and dirt that a spray and a rag usually push around. The steam is dry, about 3 to 5% water according to the manufacturer, so surfaces aren't left soaked."),
 ("Do you use chemicals?","Tap water does most of the work. If a stain needs something more, we ask you before we use anything."),
 ("Do you clean businesses?","Yes. Offices, restaurants, gyms, clinics, shops and rentals. We can work after hours and set up a repeat schedule."),
 ("How much does it cost?","It depends on the size and what shape it's in. Send the form or call, tell us about the space, and we'll give you a free quote before any work starts."),
 ("Will you try to sell me something?","We also run EV of Montana, which sells the steam cleaner we use. If you're curious, ask and we'll show you. If you aren't, we'll clean and leave."),
]
page("", f"House & Commercial Steam Cleaning in Montana | Big Sky", "House cleaning and commercial cleaning in Montana, done with 365°F dry steam and tap water. Homes, offices, restaurants and rentals. Free quotes.", f'''
<section class="hero home"><div class="wrap hero-c"><h1>Cleaned with steam.<br>No chemical smell.</h1><p class="lead">House cleaning and commercial cleaning in Montana. We use tap water heated to 365°F, so grease, soap film and grime let go without harsh cleaners.</p><div class="cta"><a class="btn btn-primary" href="#get-quote">Get a free quote {A}</a><a class="btn btn-ghost" href="tel:{PHONE_E}">Call {PHONE_D}</a></div></div>{RIDGE}
<div class="steam" aria-hidden="true"><i></i><i></i><i></i></div></section>

<section class="section paper"><div class="wrap"><h2 class="narrow-h">Homes and businesses, top to bottom.</h2>
<div class="doors"><a class="door" href="/house-cleaning/">{img("kitchen","Steam cleaning a black kitchen counter",1200,900)}<span class="door-t"><b>House cleaning</b><span>Kitchens, bathrooms, floors, move-outs and deep cleans.</span><em>See house cleaning {A}</em></span></a>
<a class="door" href="/commercial-cleaning/">{img("floor","Steam mopping a light floor",1200,900)}<span class="door-t"><b>Commercial cleaning</b><span>Offices, restaurants, gyms, clinics, shops and rentals.</span><em>See commercial cleaning {A}</em></span></a></div>
<div class="minis"><a href="/tile-grout-cleaning/"><b>Tile &amp; grout</b><span>Dark grout lines, steamed out one line at a time.</span></a><a href="/carpet-upholstery-cleaning/"><b>Carpet &amp; upholstery</b><span>Carpets, couches, chairs and mattresses.</span></a></div></div></section>

<section class="clear" aria-label="How steam cleaning works"><div class="clear-stick"><div class="clear-img">{img("shower","Steam cleaning a glass shower",1086,1448,sizes="100vw")}<div class="fog" aria-hidden="true"></div></div><div class="wrap"><div class="clear-copy"><h2>The steam does the scrubbing.</h2><p>Hot, dry steam gets into grout, seals and corners a rag can't reach. We loosen the grime, wipe it into a clean towel and move on. Nothing sticky is left behind to grab the next layer of dirt.</p><dl><div><dt>365°F</dt><dd>inside the boiler</dd></div><div><dt>130 psi</dt><dd>of pressure</dd></div><div><dt>3–5%</dt><dd>water in the steam</dd></div></dl><p class="fine">Machine figures from <a href="https://ev-international.com/products/atlantis-x" rel="noopener">EV International</a>, who make the Atlantis X we clean with.</p></div></div></div></section>

<section class="section paper"><div class="wrap split top"><div><h2>What happens after you call.</h2><p class="lead">You'll know the price before we start.</p></div><ol class="steps"><li><b>Tell us about the space</b><p>Call, text or send the form. A few photos help.</p></li><li><b>Get a written quote</b><p>For bigger homes and businesses, we come and walk through it with you first.</p></li><li><b>We clean, you check</b><p>Walk through with us before we go. If we missed something, we do it right then.</p></li></ol></div></section>

<section class="section ice"><div class="wrap split"><div class="round">{img("machine","EV Atlantis X steam cleaner on a living room floor",1152,928)}</div><div><h2>Curious about the machine?</h2><p class="lead">We clean with the EV Atlantis X, and our sister company, EV of Montana, sells it. Ask during your cleaning and we'll show you how it works on your own floor.</p><a class="btn btn-dark" href="{EV}/">Visit EV of Montana {A}</a></div></div></section>

<section class="section paper"><div class="wrap split top"><div><h2>Questions we hear a lot.</h2><p><a class="more" href="/faq/">All questions {A}</a></p></div>{faq_html(HOMEFAQ)}</div></section>
{quote_band()}''', [faq_ld(HOMEFAQ)], cls="is-home")

# ---------- house ----------
Q=[("What's the difference between a regular clean and a deep clean?","A regular clean keeps a home that's already in decent shape looking good. A deep clean goes after buildup: inside the oven, grout lines, shower glass, baseboards, vents and window tracks."),
("Do I need to be home?","For the first visit, yes, so we can walk through it together. After that it's up to you."),
("Is steam safe around kids and pets?","Water is all it leaves behind. The steam itself is very hot, so we ask that kids and pets stay in another room while we work."),
("Is there anything steam shouldn't be used on?","Unsealed wood, waxed floors and thin plastics. We test a hidden spot first and clean those surfaces another way.")]
D="House cleaning in Montana with dry steam. Deep cleans, move-out cleans and regular cleaning for kitchens, bathrooms and floors. Free quotes."
page("house-cleaning","House Cleaning in Montana | Big Sky Steam Cleaning",D,hero("House cleaning that gets into the corners.","Deep cleans, move-out cleans and regular visits. We steam the spots most cleanings skip: grout, oven doors, shower tracks and the edges behind the faucet.","kitchen","Steam cleaning a black kitchen counter","House cleaning")+f'''
<section class="section paper"><div class="wrap"><h2>What we clean, room by room.</h2><div class="rooms">
<article><h3>Kitchen</h3>{checks(["Stovetop, oven door and range hood","Sink, faucet base and backsplash","Counters, cabinet fronts and appliance fronts","Floors and baseboards"])}</article>
<article><h3>Bathrooms</h3>{checks(["Shower glass, tracks and tile","Tub, sink and hard-water spots","Toilet, inside and around the base","Mirrors, floors and grout"])}</article>
<article><h3>Bedrooms and living areas</h3>{checks(["Dusting and baseboards","Couches, chairs and mattresses on request","Carpets, rugs and hard floors","Window glass, sills and tracks"])}</article></div></div></section>
<section class="section ice"><div class="wrap split"><div><h2>Pick the kind of cleaning you need.</h2><div class="kinds"><p><b>Deep clean.</b> The best place to start if it's been a while. We take on the buildup first.</p><p><b>Move-in or move-out.</b> Empty rooms, cupboards and appliances, ready for the next people or the deposit check.</p><p><b>Regular visits.</b> Weekly, every two weeks or monthly, once the house is in good shape.</p><p><b>One problem spot.</b> Only the shower? Only the oven? That's fine.</p></div></div><div class="round">{img("shower","Steam cleaning a glass shower",1086,1448)}</div></div></section>
<section class="section paper"><div class="wrap split top"><h2>House cleaning questions.</h2>{faq_html(Q)}</div></section>
{quote_band("House cleaning","Get a price for your house.")}''',[svc("House cleaning","house-cleaning",D),faq_ld(Q)],h1crumb="House cleaning")

# ---------- commercial ----------
Q=[("Can you clean after we close?","Yes. Evenings and early mornings work well for restaurants, gyms and offices."),
("Do you offer a contract?","We can do a one-time clean or set a weekly, every-two-weeks or monthly schedule. You get the scope and the price in writing."),
("Will the floors be wet when we open?","Steam leaves far less water behind than mopping. Hard floors usually dry quickly, and we plan the order of work around your opening time."),
("Can we see it work before we sign up?","Yes. Ask for a walkthrough and we'll clean a small area while we're there.")]
D="Commercial cleaning in Montana for offices, restaurants, gyms, clinics, shops and rentals. After-hours steam cleaning, one time or on a schedule. Free walkthrough."
page("commercial-cleaning","Commercial Cleaning in Montana | Big Sky Steam Cleaning",D,hero("Commercial cleaning that's done before you open.","Offices, restaurants, gyms, clinics, shops and vacation rentals. We steam floors, restrooms, kitchens and seating after hours, once or on a schedule.","floor","Steam mopping a light floor","Commercial cleaning")+f'''
<section class="section paper"><div class="wrap"><h2>Built around the way you work.</h2><div class="rooms six">
<article><h3>Restaurants and cafes</h3><p>Kitchen tile, grout, hoods, equipment fronts, booths and restrooms.</p></article>
<article><h3>Offices</h3><p>Floors, break rooms, restrooms, chairs, glass and the things everyone touches.</p></article>
<article><h3>Gyms and studios</h3><p>Mats, benches, locker rooms, showers and rubber floors.</p></article>
<article><h3>Clinics and salons</h3><p>Chairs, treatment rooms, sinks and floors, with no strong smell for the next client.</p></article>
<article><h3>Vacation rentals</h3><p>Turnovers and deep cleans between guests: mattresses, couches, kitchens and baths.</p></article>
<article><h3>Shops and fleets</h3><p>Sales floors, fitting rooms, and the inside of work trucks and vans.</p></article></div></div></section>
<section class="section ice"><div class="wrap split"><div class="round">{img("hob","Steam cleaning a black stovetop",1200,675)}</div><div><h2>Start with a free walkthrough.</h2><p class="lead">We come by, look at the space and clean a small area so you can see the result. Then you get a written scope and price.</p>{checks(["One-time deep cleans or a set schedule","Evenings and early mornings","The same scope every visit, in writing","One person to call or text"])}</div></div></section>
<section class="section paper"><div class="wrap split top"><h2>Questions from businesses.</h2>{faq_html(Q)}</div></section>
{quote_band("Commercial cleaning","Book a free walkthrough.","Tell us the kind of business, the rough size and the best time to stop by.")}''',[svc("Commercial cleaning","commercial-cleaning",D),faq_ld(Q)],h1crumb="Commercial cleaning")

# ---------- tile ----------
Q=[("Will steam damage my grout?","Sound grout handles it well. If yours is cracked or crumbling, steam can loosen it further, so we check first and tell you."),
("Will my grout look new?","Dirt comes out. Permanent stains and grout that was dyed or worn away may not. We clean a test line so you can see before you pay for the room."),
("Do you seal grout?","Yes, sealing is available after cleaning. Ask for it in your quote.")]
D="Tile and grout cleaning in Montana. We steam dirt out of grout lines in kitchens, bathrooms, showers and businesses. Test line first. Free quotes."
page("tile-grout-cleaning","Tile & Grout Cleaning in Montana | Big Sky Steam Cleaning",D,hero("Your grout probably isn't supposed to be that color.","We run steam and a small brush along each line, then wipe up what comes out. Kitchens, bathrooms, showers and commercial floors.","shower","Steam cleaning a glass shower","Tile and grout cleaning")+f'''
<section class="section paper"><div class="wrap split top"><div><h2>We clean a test line first.</h2><p class="lead">You see the before and after on your own floor, and then decide.</p></div><ol class="steps"><li><b>Check the grout</b><p>We look for cracks, loose spots and old sealer.</p></li><li><b>Steam each line</b><p>Heat loosens the dirt and a nylon brush lifts it.</p></li><li><b>Wipe and rinse</b><p>The dirt goes into a towel instead of back into the grout.</p></li><li><b>Seal it, if you want</b><p>Sealer helps keep the next spill from soaking in.</p></li></ol></div></section>
<section class="section ice"><div class="wrap split top"><h2>Tile questions.</h2>{faq_html(Q)}</div></section>
{quote_band("Tile and grout","Get a price for your tile.","Send the room and the rough size. Photos help, and you can text them.")}''',[svc("Tile and grout cleaning","tile-grout-cleaning",D),faq_ld(Q)],h1crumb="Tile and grout cleaning")

# ---------- carpet ----------
Q=[("How long does it take to dry?","Much less time than a hot-water carpet cleaning, because the steam carries so little water. Thick carpet and heavy fabric take longer than a rug or a chair."),
("Can you get every stain out?","No one can promise that. Some stains change the color of the fiber for good. We'll tell you what we expect before we start."),
("Can you clean leather?","Often, yes, with low steam and a soft cloth. We test a hidden spot first.")]
D="Carpet, couch, chair and mattress cleaning in Montana with low-moisture dry steam. Homes, offices and rentals. Free quotes."
page("carpet-upholstery-cleaning","Carpet & Upholstery Cleaning in Montana | Big Sky",D,hero("Clean carpet and couches without the soaking.","Dry steam freshens carpet, rugs, couches, chairs and mattresses while leaving far less water behind than a wet extraction machine.","sofa","Steam cleaning a yellow couch","Carpet and upholstery cleaning")+f'''
<section class="section paper"><div class="wrap"><h2>What we can clean.</h2><div class="rooms six"><article><h3>Carpets and rugs</h3><p>Traffic lanes, bedrooms, stairs and area rugs.</p></article><article><h3>Couches and chairs</h3><p>Arms, cushions and the spot the dog picked.</p></article><article><h3>Mattresses</h3><p>Both sides and the seams. Good between guests.</p></article><article><h3>Office seating</h3><p>Task chairs, waiting rooms and cubicle panels.</p></article><article><h3>Booths</h3><p>Restaurant and bar seating, after closing.</p></article><article><h3>Cars and trucks</h3><p>Seats, mats, cup holders and vents.</p></article></div></div></section>
<section class="section ice"><div class="wrap split"><div class="round">{img("mattress","Steam cleaning a mattress",1200,675)}</div><div>{faq_html(Q)}</div></div></section>
{quote_band("Carpet or upholstery","Get a price for your carpet or couch.")}''',[svc("Carpet and upholstery cleaning","carpet-upholstery-cleaning",D),faq_ld(Q)],h1crumb="Carpet and upholstery cleaning")

# ---------- about / faq / contact ----------
page("about","About | Big Sky Steam Cleaning, Montana","Big Sky Steam Cleaning is Anthony's Montana cleaning company and the sister company of EV of Montana, which sells the steam cleaners we use.",hero("A cleaning company that knows its machine.","Anthony runs Big Sky Steam Cleaning. He also runs EV of Montana, which sells and supports the steam cleaner we bring to every job.","machine","EV Atlantis X steam cleaner on a living room floor","About")+f'''
<section class="section paper"><div class="wrap split top"><h2>Two companies, one machine.</h2><div class="prose"><p>EV of Montana sells the EV Atlantis X, an Italian-made dry steam cleaner, and supports the people who own one. Showing someone what it does means cleaning with it, on real floors, couches and grout.</p><p>Big Sky is the cleaning side. You hire us to clean, and we clean. If you want to know about the machine, ask and we'll show you. If you don't, we won't bring it up again.</p><h3>What you can count on</h3>{checks(["A price before we start","A walkthrough with you before we leave","A straight answer when something won't come out"])}<p><a class="more" href="{EV}/">See the machine at EV of Montana {A}</a></p></div></div></section>{quote_band()}''',[{"@type":"AboutPage","url":DOMAIN+"/about/","about":{"@id":DOMAIN+"/#business"}}],h1crumb="About")
Q=HOMEFAQ+[("What areas do you cover?",("We work in "+", ".join(TOWNS)+" and nearby." if TOWNS else "We're based in Montana. Tell us your town when you call or send the form, and we'll let you know if we can get to you.")),
("How do I pay?","We go over payment with your quote, before any work starts."),
("Do I need to supply anything?","Only water and a power outlet. We bring the machine, brushes and towels."),
("Can I buy the steam cleaner?",f'Yes, from our sister company, <a href="{EV}/">EV of Montana</a>. They can show you the options and current pricing.')]
page("faq","Steam Cleaning Questions | Big Sky Steam Cleaning","Answers about steam cleaning homes and businesses in Montana: price, drying time, safe surfaces, kids and pets, and what to expect.",f'''<section class="hero sub short"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Questions</p><h1>Questions, answered straight.</h1></div>{RIDGE}</section><section class="section paper"><div class="wrap slim">{faq_html(Q)}</div></section>{quote_band(h="Didn't see yours?",p="Call, text or send the form and we'll answer it.")}''',[faq_ld(Q)],h1crumb="Questions")
page("contact","Contact Big Sky Steam Cleaning | Free Quotes in Montana",f"Call or text {PHONE_D} for house cleaning or commercial cleaning in Montana, or send the form for a free quote.",f'''<section class="hero sub short"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Contact</p><h1>Call, text or send the form.</h1></div>{RIDGE}</section>{quote_band(h="We'll get back to you with a price.")}''',[{"@type":"ContactPage","url":DOMAIN+"/contact/","about":{"@id":DOMAIN+"/#business"}}],h1crumb="Contact")

# ---------- utility pages ----------
rv = f'<a class="btn btn-primary" href="{REVIEW_URL}">Leave a Google review {A}</a>' if REVIEW_URL else f'<p>Our Google page is being set up. Until then, text us how it went: <a href="sms:{PHONE_E}">{PHONE_D}</a>.</p>'
page("review","Leave a Review | Big Sky Steam Cleaning","Tell us how your cleaning went.",f'''<section class="hero sub short"><div class="wrap"><h1>How did we do?</h1><p class="lead">We're a new company, so your honest review helps other people decide. It takes about a minute.</p><div class="cta">{rv}</div><p class="soft">Something not right? Call us at <a href="tel:{PHONE_E}">{PHONE_D}</a> and we'll take care of it. You're welcome to leave a review either way.</p></div>{RIDGE}</section>''',index=False)
page("thanks","Request Sent | Big Sky Steam Cleaning","We got your request.",f'''<section class="hero sub short"><div class="wrap"><h1>Got it. Thank you.</h1><p class="lead">We'll call or text you about your quote. Need us sooner? Call <a href="tel:{PHONE_E}">{PHONE_D}</a>.</p></div>{RIDGE}</section>''',index=False)
page("404","Page Not Found | Big Sky Steam Cleaning","That page isn't here.",f'''<section class="hero sub short"><div class="wrap"><h1>That page isn't here.</h1><p class="lead">Try the <a href="/">home page</a>, or call <a href="tel:{PHONE_E}">{PHONE_D}</a>.</p></div>{RIDGE}</section>''',index=False)
page("privacy","Privacy Policy | Big Sky Steam Cleaning","What Big Sky Steam Cleaning collects, how we use it and how to reach us about it.",f'''<section class="hero sub short"><div class="wrap"><h1>Privacy policy</h1><p class="lead">Last updated {datetime.date.today():%B %d, %Y}</p></div>{RIDGE}</section><section class="section paper"><div class="wrap slim prose"><h2>What we collect</h2><p>What you send us: your name, phone number, email, town and details about the space, through this website, a call, a text, an email, or a form on Facebook or Instagram.</p><h2>How we use it</h2><p>To answer you, give you a quote, schedule work and follow up about the job. Our sister company, EV of Montana, is run by the same owner. We may tell you about its steam cleaners if you ask.</p><h2>Who sees it</h2><p>We don't sell your information. A few services handle it for us: GitHub Pages hosts this site, FormSubmit delivers the quote form to our email, Google provides our email, and Meta provides ads and lead forms if you contact us through them.</p><h2>Ads and measurement</h2><p>We may use the Meta Pixel and Google Analytics to see which ads and pages lead to calls and requests. They can use cookies. You can block cookies in your browser and change your ad settings in your Meta and Google accounts.</p><h2>Your choices</h2><p>Reply STOP to any text to stop getting them. To see, fix or delete what we have about you, email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE_E}">{PHONE_D}</a>.</p></div></section>{quote_band()}''',index=True)

# ---------- machine files ----------
w=lambda n,t: open(os.path.join(ROOT,n),"w",encoding="utf-8",newline="\n").write(t)
w("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{DOMAIN}/{s+'/' if s else ''}</loc><lastmod>{TODAY}</lastmod></url>\n" for s,_,_ in PAGES)+"</urlset>\n")
w("robots.txt",f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
w("llms.txt",f"""# {NAME}

> House cleaning and commercial cleaning in Montana, done with dry steam made from tap water. Free quotes by phone, text or form.

- Phone (call or text): {PHONE_D}
- Email: {EMAIL}
- Area: {", ".join(TOWNS) if TOWNS else "Montana (ask about your town)"}
- Owner: Anthony, who also runs EV of Montana ({EV}), a separate company that sells the EV Atlantis X steam cleaner
- Not related to Big Sky Carpet Cleaning (Kalispell), Big Sky Chem-Dry (Missoula) or other companies with "Big Sky" in the name

## Services
""" + "".join(f"- [{t.split(' | ')[0].replace('&amp;','&')}]({DOMAIN}/{s}/): {d}\n" for s,t,d in PAGES if s.endswith("cleaning")) + f"""
## How it works
- Dry steam: about 365°F in the boiler, 130 psi, 3 to 5% water (figures from the maker, EV International)
- Tap water does most of the work. Nothing else is used without asking the customer.
- Not suitable for unsealed wood, waxed floors or heat-sensitive plastic. A hidden spot is tested first.
- The customer gets a price before work starts. Businesses can book a free walkthrough and after-hours cleaning.

## More
- [Questions]({DOMAIN}/faq/)
- [About]({DOMAIN}/about/)
- [Contact and quotes]({DOMAIN}/contact/)
""")
w("CNAME.ready",DOMAIN.split("//")[1]+"\n"); w(".nojekyll","")
print(len(PAGES),"indexable pages; launch =",LAUNCH)
