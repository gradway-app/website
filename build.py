#!/usr/bin/env python3
"""Builds gradwayapp.com's index.html and see-the-app.html in the GradWay app's look.
Icons come from the app's own js/icons.js; campus initials and colours from campus.json.
Run: python3 build.py /path/to/gradwayapp-main /path/to/campus.json"""
import json, re, sys, html
from pathlib import Path

APP = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/main")
CAMPUS = Path(sys.argv[2] if len(sys.argv) > 2 else "/tmp/campus.json")
OUT = Path(__file__).parent
OPEN = "https://campus.gradwayapp.com"

icons_src = (APP / "js/icons.js").read_text()
PATHS = dict(re.findall(r"^  (\w+): '([^']*)'", icons_src, re.M))
def icon(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{PATHS[name]}</svg>'

chips = json.loads(Path("/tmp/chips.json").read_text())
def chip(c):
    col = "#" + c["t"].lstrip("#")
    return f'<span class="chip"><span class="badge" style="background:{col}">{html.escape(c["i"])}</span>{html.escape(c["n"])}</span>'
CAMPUS_COUNT = f"{len(chips) // 10 * 10}+"   # 51 → "50+"

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0d1322">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://gradwayapp.com/og-image.jpg">
<meta property="og:url" content="https://gradwayapp.com/{path}">
<link rel="canonical" href="https://gradwayapp.com/{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/brand.png">
<link rel="apple-touch-icon" href="icon-512.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,650;1,9..144,500&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
</head>
<body>
"""

def nav(here=""):
    items = [("see-the-app.html", "See the app"), ("index.html#features", "Product"), ("index.html#story", "Story"),
             ("index.html#legacy", "Legacy"), ("index.html#timeline", "Timeline"), ("index.html#press", "Press kit")]
    links = "".join(f'<a href="{h}"{" class=\"here\" aria-current=\"page\"" if h == here else ""}>{t}</a>' for h, t in items)
    return f"""<nav class="nav" aria-label="Main"><div class="wrap navin">
<a class="brand" href="index.html"><img src="img/brand.png" alt="" width="34" height="34">GradWay</a>
<div class="links" id="links">{links}</div>
<a class="btn sm" href="{OPEN}">Open GradWay</a>
<button class="burger" id="burger" aria-expanded="false" aria-controls="links" type="button">Menu</button>
</div></nav>
"""

FOOT = f"""<footer class="foot"><div class="wrap">
<div class="foot-top">
<div class="foot-logo"><img src="img/oakland-software.png" alt="Oakland Software Co." width="56"><span>GradWay is built and maintained by Oakland Software Co., named for Terence Williams' hometown of Oakland, Mississippi.</span></div>
<nav class="foot-links" aria-label="Footer"><a href="{OPEN}">Open GradWay</a><a href="see-the-app.html">See the app</a><a href="index.html#story">Story</a><a href="index.html#timeline">Timeline</a><a href="index.html#press">Press kit</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="mailto:oaklandsoftwareco@gmail.com">Contact</a></nav>
</div>
<div class="foot-bottom"><span>© Oakland Software Co. GradWay, College Town and Bully Walk are products of Oakland Software Co.</span><span>GradWay is not affiliated with or endorsed by any university.</span></div>
</div></footer>
<script src="site.js" defer></script>
</body>
</html>
"""

def phone(img, alt, cls="phone", extra=""):
    return f'<div class="{cls}"{extra}><div class="screen"><img src="img/{img}" alt="{html.escape(alt)}" loading="lazy" width="540" height="1088"></div></div>'

ROUTE_RULE = '<div class="route-rule" aria-hidden="true">' + "<i></i>" * 9 + "<b></b></div>"

# ---------------------------------------------------------------- index.html
hero_slides = [("app-nav.jpg", "Turn-by-turn directions", "Turn-by-turn walking directions with the next street and turn"),
               ("app-building.jpg", "Find any building", "Lee Hall's card with the room's likely floor and walk, bike or drive"),
               ("app-parking.jpg", "Park, then walk", "A drive to a parking garage, then the walk to Mitchell Memorial Library"),
               ("app-tour.jpg", "Self-guided tours", "A five-stop Jackson State tour with walking times between stops"),
               ("app-arrived.jpg", "You've arrived", "Arrival card saying the destination is on your left")]
slides = "".join(f'<div class="slide{" on" if i == 0 else ""}" data-label="{l}"><img src="img/{f}" alt="{html.escape(a)}" width="540" height="1088"{"" if i == 0 else " loading=\"lazy\""}></div>'
                 for i, (f, l, a) in enumerate(hero_slides))

features = [
    ("navigate", "Turn-by-turn directions", "Walking, biking and driving routes with the next street, a turn arrow on the map and which side your stop is on."),
    ("search", "Search that gets you", "Type a building, a room number or what you need: printer, coffee, pharmacy, movie theater, flat tire."),
    ("parking", "Park, then walk", "Driving in? GradWay picks visitor parking near your building, pins where to park, then walks you to the door."),
    ("wheelchair", "Step-free routes", "Avoids stairs where the map knows them and ends at an accessible entrance when one is mapped."),
    ("flyover", "Preview your route", "Watch the map fly along a short route before you leave, so the turns feel familiar."),
    ("calendar", "Your class schedule", "Add classes once, or snap a screenshot of your schedule and GradWay reads it for you. The Next class card opens the building and route in one tap."),
    ("bell", "Leave-by reminders", "A heads-up when it's time to walk, based on where your next class is."),
    ("news", "Campus feed", "Your school's own news, scores, games and events, in one place."),
    ("pin", "Self-guided tours", "Build a tour for a campus visit or orientation and play it stop by stop."),
    ("book", "Black American history", "Stories from HBCU campuses and Black American inventors from your state."),
    ("visitor", "Student or visitor", "Students get classes and the portal. Visitors get parking, dining and events first."),
    ("shield", "Private by design", "No account and no sign-up. Your classes stay on your phone. Call 911 and campus safety in one tap."),
]
feature_cards = "".join(f'<div class="card rv"><span class="icon-tile">{icon(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in features)

timeline = [
    ("Jan 2016", "Bully Walk ships", "Terence Williams, then a senior, releases the first version of Bully Walk. Within a month it's on the front page of MSU's student newspaper, The Reflector."),
    ("Apr–Jun 2016", "Apple and MSU both take notice", "Bully Walk splits $1,250 across two MSU E-Week growth-startup prizes and wins People's Choice. Weeks later, Apple awards Williams one of 350 scholarships to WWDC 2016."),
    ("Oct 2016", "An invitation to the White House", "With Bully Walk past 20,000 users, Mississippi State announces Williams has been invited to the White House Frontiers Conference in Pittsburgh."),
    ("2020–2021", "Built for a campus in crisis", "Pandemic-era updates add campus testing data and safety information. By fall 2021, usage hits 40,000 semester opens."),
    ("2023–2024", "Rebuilt from the ground up", "The app is re-architected for scale and relaunched as College Town, built to support more than one university."),
    ("2025", "GradWay goes national", "The platform relaunches as GradWay, carrying a 4.8-star rating across 1,300-plus App Store reviews into its tenth year."),
    ("2026", "GradWay on the web", f"A new GradWay opens in any phone's browser at {CAMPUS_COUNT} colleges and universities: turn-by-turn directions, parking, tours, the campus feed and Black American history. An Android app is on the way to Google Play."),
]
tl = "".join(f'<div class="tl card rv{" now" if i == len(timeline) - 1 else ""}"><time>{d}</time><h3>{t}</h3><p>{p}</p></div>' for i, (d, t, p) in enumerate(timeline))

facts = [("19M+", "college students currently enrolled across the U.S."), ("85%", "of first-year students report feeling lost or overwhelmed navigating a new campus"),
         ("70%", "of visiting parents report feeling disconnected during orientation and family weekends"), ("95%", "of college students own a smartphone"),
         ("~16 hrs", "spent locating buildings per student, per semester, without a navigation tool"), ("78%", "of prospective students and parents say campus technology shapes their view of a university")]
facts_html = "".join(f'<div class="card rv"><b>{n}</b><span>{t}</span></div>' for n, t in facts)

reviews = [("I’ve been at MSU for 3 years now, and Bully Walk has been extremely useful in helping me get around campus and staying in touch with the latest updates.", "PhilipW_25, App Store review, Apr. 2024"),
           ("Whether it’s your first time on campus or you have a class in a unfamiliar part. Bully walk is the best app to help you find your way across campus. I used very often my first semester of college and I would recommend to anyone asking for directions. Super helpful!", "Blake B 22, App Store review, Jan. 2022"),
           ("This app is literally a life saver for anyone new to campus! It helped me find my way around my first few weeks and even helped me plan out meals and where to eat! It’s so helpful and easy to use too! Highly recommend!!", "ELV97, App Store review, Oct. 2020")]
reviews_html = "".join(f'<blockquote class="card rv"><span class="stars" aria-label="5 stars">★★★★★</span><p>“{html.escape(q)}”</p><cite>{c}</cite></blockquote>' for q, c in reviews)

press = [("press-courier-2015.jpg", "The Coffeeville Courier, September 2015, feature on Terence Williams", "The Coffeeville Courier, 2015"),
         ("press-reflector-2016.jpg", "The Reflector, Mississippi State's student newspaper, February 2016 front page on Bully Walk", "The Reflector, MSU, 2016"),
         ("press-whitehouse-2016.jpg", "Student newspaper article: President Obama invites student to conference at the White House", "White House Frontiers Conference coverage, 2016"),
         ("press-eweek-2016.jpg", "Terence Williams accepting MSU E-Week growth-startup prize checks for Bully Walk", "MSU E-Week awards, April 2016")]
press_html = "".join(f'<figure class="rv"><img src="img/{f}" alt="{html.escape(a)}" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, a, c in press)

marquee = "".join(chip(c) for c in chips)

index = HEAD.format(title="GradWay | Find your way on campus", path="", desc=f"GradWay is the free campus guide at {CAMPUS_COUNT} colleges and universities: turn-by-turn directions, parking, classes, tours and campus life. Built by a student, ten years on campus.") + nav() + f"""
<main>
<header class="hero glow"><div class="wrap">
<div class="hero-inner">
<div>
<span class="eyebrow"><span class="dot"></span>Ten years of campus navigation, 2016–2026</span>
<h1>From Bully Walk to <em>GradWay.</em></h1>
<p class="hero-sub">A wayfinding app one Mississippi State student built so freshmen wouldn't get lost is now a free campus guide at {CAMPUS_COUNT} colleges and universities. Turn-by-turn directions, parking, classes, tours and campus life, right in your phone's browser.</p>
<div class="cta-row"><a class="btn" href="{OPEN}">{icon("navigate")}Open GradWay</a><a class="btn glass" href="see-the-app.html">See the app</a></div>
<p class="cta-note">Free on any phone. No download, no account. Android app coming soon to Google Play.</p>
{ROUTE_RULE}
</div>
<div class="hero-stage" aria-roledescription="carousel" aria-label="GradWay app screens">
<span class="stage-pill" id="pill" aria-live="polite"></span>
<div class="phone"><div class="screen" id="slides">{slides}</div></div>
<div class="dots" id="dots"></div>
</div>
</div>
<div class="stats">
<div class="stat card rv"><b>1.3M+</b><span>routes delivered</span></div>
<div class="stat card rv"><b>{CAMPUS_COUNT}</b><span>colleges and universities</span></div>
<div class="stat card rv"><b>4.8★</b><span>across 1,300+ App Store reviews</span></div>
<div class="stat card rv"><b>10 years</b><span>in continuous development</span></div>
</div>
</div></header>

<div class="campuses deep" aria-label="Campuses on GradWay">
<p class="campuses-title">Live at {CAMPUS_COUNT} colleges and universities, including {sum(1 for c in chips if c["h"])} HBCUs</p>
<div class="marquee">{marquee}<span aria-hidden="true" style="display:contents">{marquee}</span></div>
</div>

<section class="dark" id="watch"><div class="wrap">
<div class="section-head center"><span class="eyebrow">See it in action</span><h2>A decade of building, in under three minutes</h2><p class="center">From a Mississippi State dorm room to campuses nationwide, here's GradWay in the words of the students and founder who built it.</p></div>
<div class="video rv"><video controls preload="metadata" playsinline poster="og-image.jpg"><source src="gradway-promo.mp4" type="video/mp4">Your browser doesn't play this video. <a href="gradway-promo.mp4">Download it instead.</a></video></div>
</div></section>

<section class="glow" id="features"><div class="wrap">
<div class="section-head"><span class="eyebrow">Inside the app</span><h2>Everything between the front gate and your next class</h2><p>The new GradWay, from picking your campus to the moment you arrive.</p></div>
<div class="rows">
<div class="row rv"><div class="row-art">{phone("app-nav.jpg", "Turn-by-turn directions: in 175 feet turn left, then turn right", "phone sm")}{phone("app-arrived.jpg", "You've arrived at Panera Bread, on your left", "phone sm")}</div>
<div><span class="eyebrow">Find your way</span><h3>Directions that talk like a friend who knows campus</h3><p>Pick a building and go. GradWay shows the next street, draws the turn on the map, and tells you which side your stop is on.</p>
<ul class="ticks"><li>Walk, bike or drive, with turn-by-turn directions in the app</li><li>Step-free routes that avoid stairs where the map knows them</li><li>Preview a short route before you leave</li></ul></div></div>
<div class="row flip rv"><div class="row-art">{phone("app-drive.jpg", "Driving route options to The Home Depot", "phone sm")}{phone("app-parking.jpg", "Park in garage pin on the way to Mitchell Memorial Library", "phone sm")}</div>
<div><span class="eyebrow">Visiting? Start with parking</span><h3>Drive in, park once, walk to the door</h3><p>For visitors and commuters, GradWay picks parking near your building, pins exactly where to park, then hands you walking directions for the rest.</p>
<ul class="ticks"><li>Visitor and hourly parking near where you're going</li><li>A "Park in garage" pin where the drive ends</li><li>Walking directions pick up from your spot</li></ul></div></div>
<div class="row rv"><div class="row-art">{phone("app-building.jpg", "Lee Hall building card: Room 302, likely 3rd floor", "phone sm")}{phone("app-coffee.jpg", "Coffee near campus, with a campus pick marked", "phone sm")}</div>
<div><span class="eyebrow">Search</span><h3>Type it the way you'd say it</h3><p>Search a building, a room number or the thing you need. GradWay knows "Room 302" is probably on the third floor, and that "flat tire" means a bike shop or an auto repair.</p>
<ul class="ticks"><li>Every building on your campus, with the right name</li><li>Coffee, printers, pharmacies, movies, bowling and more nearby</li><li>Your campus's own picks, marked as campus picks</li></ul></div></div>
<div class="row flip rv"><div class="row-art">{phone("app-tour.jpg", "My Jackson State tour with five stops", "phone sm")}{phone("app-history.jpg", "Black American history stories from a campus", "phone sm")}</div>
<div><span class="eyebrow">Tours and Legacy</span><h3>Know the campus, and the people who built it</h3><p>Make a self-guided tour for a visit or orientation and play it stop by stop. On HBCU campuses, the Legacy section tells the stories behind the buildings, plus Black American inventors from your state.</p>
<ul class="ticks"><li>Tours with walking times between stops</li><li>Stories from HBCU campuses, every one with its source</li><li>Black American inventors from every state GradWay serves</li></ul></div></div>
</div>
<div class="section-head" style="margin-top:110px"><span class="eyebrow">The product today</span><h2>One guide for the whole semester</h2></div>
<div class="grid">{feature_cards}</div>
<div class="cta-row" style="margin-top:40px"><a class="btn" href="{OPEN}">{icon("navigate")}Open GradWay</a><a class="btn glass" href="see-the-app.html">See every screen</a></div>
</div></section>

<section class="light" id="story"><div class="wrap story">
<figure class="story-photo rv" style="margin:0"><img src="img/founder.jpg" alt="Terence Williams demonstrating the GradWay app on a university campus" loading="lazy" width="1000" height="562"><figcaption>Terence Williams walks a student through GradWay on campus.</figcaption></figure>
<div class="prose rv">
<span class="eyebrow">The founder</span>
<h2 style="font-size:clamp(2rem,4vw,2.9rem)">Built by a first-generation Bulldog who wished this existed</h2>
<p>Terence Williams grew up in Oakland, Mississippi, a small town that later gave its name to the software company he founded. He arrived at Mississippi State University as a first-generation college student and an electrical engineering major, and like most freshmen, spent his first weeks turned around on a campus that felt enormous.</p>
<p>In a First Year Experience course that taught incoming students the basics of iPhone programming, Williams found the fix he'd been looking for. He kept building after the class ended, and by his senior year he'd shipped Bully Walk: a simple, fast way for students, parents and visitors to find their way around Mississippi State.</p>
<blockquote class="quote">“It's something I wish I had in my first years around campus.”<cite>Terence Williams, Mississippi State University News, 2016</cite></blockquote>
<p>The path to Bully Walk ran through Trensek, a Jackson, Mississippi mobile app studio founded by eight Black entrepreneurs from the metro Jackson area to close the tech industry's racial gap. Williams built a mobile gaming app there, and produced its soundtrack, before turning to the navigation problem on his own campus.</p>
<p>Recognition followed. Apple selected Williams for one of 350 scholarships to its 2016 Worldwide Developers Conference. MSU's College of Business awarded Bully Walk $1,250 across two E-Week startup prizes, and students voted it People's Choice. That fall, with more than 20,000 users, Williams was invited to the White House Frontiers Conference, hosted by President Obama in Pittsburgh with Carnegie Mellon University and the University of Pittsburgh.</p>
<p>He kept going after graduation: founding Nobility Tech, rebuilding the product through a decade of updates, a pandemic and two rebrands, and now running it through Oakland Software Co., named for the town where the idea started.</p>
<div class="awards"><span>Apple WWDC 2016 Scholar</span><span>MSU E-Week People's Choice</span><span>Invited, White House Frontiers Conference 2016</span><span>20,000+ users in year one</span><span>Founder, Oakland Software Co.</span></div>
</div>
</div></section>

<section class="glow" id="legacy"><div class="wrap legacy">
<figure style="margin:0" class="rv"><div class="legacy-portrait"><img src="img/gladys-west.jpg" alt="Dr. Gladys West" loading="lazy" width="320" height="320"></div><figcaption>1930–2026 · Dr. Gladys West, mathematician, a "hidden figure" of GPS</figcaption></figure>
<div class="prose rv">
<span class="eyebrow">Continuing a legacy</span>
<h2 style="font-size:clamp(2rem,4vw,2.9rem)">Navigation has always owed a debt to Black innovation</h2>
<p>Every turn-by-turn route GradWay draws rests, at some distance, on the work of Dr. Gladys West, a mathematician at the Naval Surface Warfare Center in Dahlgren, Virginia, whose calculations of the Earth's shape became part of the mathematical foundation of GPS. She worked largely uncredited for decades before the world caught up to what she'd built.</p>
<p>Dr. West passed away in January 2026 at age 95. Williams recorded a tribute that week, tracing a line from her calculations to his own campus navigation software. GradWay is one small continuation of that legacy, built by a Black founder from a town of a few hundred people in Mississippi. It's also why the app carries a Legacy section for HBCU campuses and the Black American inventors from each state.</p>
</div>
</div></section>

<section class="dark" id="timeline"><div class="wrap">
<div class="section-head"><span class="eyebrow">The road here</span><h2>Ten years. One mission.</h2><p>GradWay's growth was a decade of small, deliberate rebuilds, each keeping the same idea: give people one reliable way to find their way around campus.</p></div>
<div class="timeline">{tl}</div>
</div></section>

<section class="light2" id="why"><div class="wrap">
<div class="section-head"><span class="eyebrow">Why it matters</span><h2>The problem GradWay was built to fix</h2><p>Confusion in the first weeks of a semester isn't a small inconvenience. It's a widely reported friction point for students, families and the universities trying to keep them.</p></div>
<div class="facts">{facts_html}</div>
<p class="fine">Market and survey figures as compiled in GradWay's own research materials, drawn from sources including Campus Safety Magazine survey data. Presented here as GradWay's stated rationale for the product.</p>
</div></section>

<section class="light" id="reviews"><div class="wrap">
<div class="section-head"><span class="eyebrow">What students say</span><h2>Ten years of students finding their way</h2><p>Bully Walk and GradWay carry a 4.8-star rating across 1,300+ App Store reviews. A few, in students' own words.</p></div>
<div class="reviews">{reviews_html}</div>
</div></section>

<section class="light2" id="press"><div class="wrap">
<div class="section-head"><span class="eyebrow">Ten years of coverage</span><h2>As seen in</h2><p>From a local weekly to Mississippi State's own newsroom, GradWay's founder story has been in print since day one.</p></div>
<div class="press">{press_html}</div>
<div class="kit">
<div class="card rv"><span class="eyebrow">For editors and press</span><h3 style="font-size:1.6rem">Media boilerplate</h3>
<p style="margin-top:14px">GradWay is a free campus guide that gives students, staff and visitors one place to find buildings and parking, get turn-by-turn directions, keep their class schedule, follow campus news and events, and reach emergency services. Originally launched in 2016 as Bully Walk by then–Mississippi State University student Terence Williams, it has spent a decade in continuous development and is now available at {CAMPUS_COUNT} colleges and universities at campus.gradwayapp.com. GradWay is a product of Oakland Software Co.</p>
<p>Terence Williams is a first-generation college student from Oakland, Mississippi, and an Apple WWDC 2016 scholarship recipient. He continues to lead GradWay's development.</p>
<div class="cta-row" style="margin-top:22px"><a class="btn sm" href="mailto:oaklandsoftwareco@gmail.com">Press inquiries</a><a class="btn sm glass" href="https://www.newsarchive.msstate.edu/newsroom/article/2016/06/msu-app-developer-helps-new-students-they-join-bulldog-family" rel="noopener">2016 MSU coverage</a></div>
<p style="margin-top:14px;font-size:.92rem;color:var(--faint)">oaklandsoftwareco@gmail.com</p></div>
<div class="card rv"><dl>
<dt>Founder</dt><dd>Terence Williams</dd><dt>Founded</dt><dd>2016, at Mississippi State University</dd><dt>Original name</dt><dd>Bully Walk</dd><dt>Parent company</dt><dd>Oakland Software Co.</dd>
<dt>Campuses</dt><dd>{CAMPUS_COUNT}</dd><dt>Routes delivered</dt><dd>1.3M+</dd><dt>Rating</dt><dd>4.8 / 5 across 1,300+ App Store reviews</dd>
<dt>Recognition</dt><dd>Apple WWDC 2016 Scholar; invited, White House Frontiers Conference, Oct. 2016</dd><dt>Early users</dt><dd>20,000+ in the first year (per MSU)</dd><dt>Web</dt><dd>campus.gradwayapp.com</dd>
</dl></div>
</div>
</div></section>

<section class="glow closing"><div class="wrap">
<h2>Your campus is waiting.</h2>
<p>Free in your phone's browser, at {CAMPUS_COUNT} colleges and universities. Add it to your home screen and it opens like an app. Walk in like you've been there for years.</p>
<div class="cta-row"><a class="btn" href="{OPEN}">{icon("navigate")}Open GradWay</a><a class="btn glass" href="see-the-app.html">See the app</a></div>
</div></section>
</main>
""" + FOOT
(OUT / "index.html").write_text(index)

# ---------------------------------------------------------------- see-the-app.html
screens = [
    ("Pick your campus", "Choose from " + CAMPUS_COUNT + " colleges and universities, shown by their initials. Switch any time, or set up as a student or a visitor.", [("app-campuses.jpg", "Change campus list with campus initials")]),
    ("Find anything", "Every building, with its right name. Rooms come with their likely floor, and one tap gets a walking, biking or driving route.", [("app-building.jpg", "Lee Hall's building card"), ("app-coffee.jpg", "Coffee near campus")]),
    ("Turn-by-turn directions", "The next street, a turn arrow on the map, zoom in and out, and the side your stop is on when you arrive.", [("app-nav.jpg", "Walking directions: turn left in 175 feet"), ("app-nav2.jpg", "Turn right onto North Custer Road")]),
    ("Drive and park", "Routes under 15 miles drive right in the app. On campus, GradWay pins where to park and walks you the rest of the way.", [("app-drive.jpg", "Driving to The Home Depot"), ("app-parking.jpg", "Park in garage, then walk to Mitchell Memorial Library")]),
    ("You've arrived", "A clear finish, with the side of the street your stop is on.", [("app-arrived.jpg", "You've arrived at Panera Bread")]),
    ("Self-guided tours", "Pick the stops, see walking times between them, then play the tour one stop at a time. The map clears away so the tour is the page.", [("app-tour.jpg", "A five-stop Jackson State tour")]),
    ("Legacy", "On HBCU campuses: the stories behind the campus, every one sourced, and Black American inventors from your state.", [("app-history.jpg", "Black American history stories"), ("app-inventors.jpg", "Black American inventors from the state")]),
    ("The GradWay story", "From Bully Walk to GradWay, told in a short animated story inside the app.", [("app-story.jpg", "Teaching himself to build apps, from the GradWay story")]),
    ("Help when you need it", "Change campus, get help fast with 911 and campus safety, and send feedback straight to the GradWay team.", [("app-help.jpg", "Student help list with Get help fast")]),
]
rows = ""
for n, (t, d, imgs) in enumerate(screens):
    art = "".join(phone(f, a, "phone sm") for f, a in imgs)
    rows += f'<div class="row{" flip" if n % 2 else ""} rv"><div class="row-art">{art}</div><div><span class="eyebrow">{n + 1:02d}</span><h3>{t}</h3><p>{d}</p></div></div>'

see = HEAD.format(title="See the app | GradWay", path="see-the-app.html", desc="See the new GradWay: turn-by-turn directions, parking, tours, the campus feed and Black American history, at " + CAMPUS_COUNT + " colleges and universities.") + nav("see-the-app.html") + f"""
<main>
<header class="hero glow"><div class="wrap">
<span class="eyebrow"><span class="dot"></span>See the app</span>
<h1>Your campus, <em>sorted.</em></h1>
<p class="hero-sub">Class in six minutes? Visiting for the first time? Need a garage near the stadium? GradWay has a screen for that. These are real screens from the new GradWay.</p>
<div class="cta-row"><a class="btn" href="{OPEN}">{icon("navigate")}Open GradWay</a></div>
<p class="cta-note">Free on any phone. No download, no account.</p>
{ROUTE_RULE}
</div></header>
<section class="dark" style="padding-top:40px"><div class="wrap"><div class="rows">{rows}</div></div></section>
<section class="glow closing"><div class="wrap">
<h2>Try it on your campus.</h2>
<p>Open GradWay in your phone's browser, pick your school, and add it to your home screen.</p>
<div class="cta-row"><a class="btn" href="{OPEN}">{icon("navigate")}Open GradWay</a></div>
</div></section>
</main>
""" + FOOT
(OUT / "see-the-app.html").write_text(see)
print("built", len(index) // 1024, "KB index,", len(see) // 1024, "KB see-the-app")

# ---------------------------------------------------------------- privacy.html, terms.html: same text, new header and footer
SRC = Path(sys.argv[3] if len(sys.argv) > 3 else "/home/claude/gradway-site")
for name, here in (("privacy.html", "privacy"), ("terms.html", "terms")):
    s = (SRC / name).read_text()
    s = re.sub(r"data:image/\w+;base64,[A-Za-z0-9+/=]+", "img/brand.png", s)
    head_end = s.index("<body")
    title = re.search(r"<title>(.*?)</title>", s).group(1)
    desc = re.search(r'name="description" content="([^"]*)"', s)
    body = s[s.index("</nav>") + 6: s.index("<footer")]
    page = HEAD.format(title=title, path=name, desc=desc.group(1) if desc else title).replace('<meta property="og:type"', '<meta name="robots" content="index,follow">\n<meta property="og:type"') + nav() + body.replace('class="pagehead dark"', 'class="pagehead glow"') + FOOT
    (OUT / name).write_text(page)
print("legal pages restyled")
