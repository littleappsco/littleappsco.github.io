#!/usr/bin/env python3
"""Generates <app>/index.html from APPS below. Edit the data, run `python3 build.py`.
Text comes from the live App Store listings; update it when a listing changes."""
import html, os, re, colorsys
from PIL import Image

SITE = "https://littleappsco.github.io"
APPS = [
 dict(slug="stepnova", name="StepNova", sub="Step counter & walking coach", plat="iPhone, iPad + Apple Watch", tg="iPhone · iPad · Watch", os="iOS 18+", ext="jpg",
  id="6761737526", url="https://apps.apple.com/us/app/stepnova-interval-walking/id6761737526",
  tag="A friendly step counter that helps you walk more, every day.",
  intro="StepNova counts your steps, shows how your day is going at a glance, and gives you a simple score for how active you have been. It picks the best hours to head outside based on the weather, maps where you went, and lets you race friends or take virtual journeys to famous places. Guided walks with voice cues are there when you want a proper workout. Works with Apple Watch, widgets and Siri.",
  videos=["preview", "preview2"], shots=10, h=460,
  feats=[
   ("Japanese Walking and intervals", "3 minutes brisk, 3 easy, 5 rounds, built in. Also Walk-to-Run, HIIT 40/20, Tabata and Active Recovery, with voice cues for every phase."),
   ("Virtual Journeys", "Your real walking distance moves you along a famous route. Reach landmarks, collect postcards, answer quick quizzes. Starts on the Inca Trail to Machu Picchu."),
   ("Maps and routes", "Walk, run, cycle, hike or elliptical. GPS routes with pace, elevation, speed and cadence graphs, route replay and sharing."),
   ("Today at a glance", "Steps, distance and calories against your goal. Streaks with rest days, an Active Hours heatmap and Personal Bests."),
   ("Nova Score", "A daily score for the effort in your day, from your movement and, if you allow it, heart rate."),
   ("Best walk windows", "The best upcoming hours to head outside, ranked from real weather: air quality, temperature, UV, wind and rain."),
   ("Friends and challenges", "A weekly step leaderboard, or race friends to a step goal in a group challenge."),
   ("Apple Watch, widgets, Siri", "Start and finish walks from your wrist. Live Activity and Dynamic Island, Home and Lock Screen widgets, Control Center and Siri."),
  ],
  free=["Japanese Walking and the other interval presets", "Walk, run, cycle, hike and elliptical tracking with GPS routes", "Inca Trail Virtual Journey", "Today screen, streaks, Active Hours, Personal Bests", "Best walk windows", "Apple Watch app, widgets, Live Activity"],
  pro=["Custom intervals, all training plans and themes", "5 more Virtual Journeys", "Nova Score breakdown and mobility trends", "Safe Walk live location sharing", "Unlimited saved routes and unlimited friends", "25 more achievements, auto-detect activities"],
  proNote="Pro is a subscription or a one-time lifetime purchase, with a free trial for eligible new subscribers. See the App Store for current prices.",
  privacy="Your data is never sold. Walks and routes sync through your private iCloud. Weather and air quality services receive your location. If you sign in, your name and step totals go to Apple's iCloud public database, and Safe Walk keeps your first name, phone number and live location. The App Store privacy label lists data linked to you (health and fitness, location, contact info, contacts, user content and identifiers) and data not linked to you (health and fitness, purchases, location, identifiers, usage data and diagnostics)."),
 dict(slug="cardhaven", name="Cardhaven", sub="Loyalty card wallet", plat="iPhone, iPad + Apple Watch", tg="iPhone · iPad · Watch", os="iOS 17+", ext="jpg",
  id="6793699220", url="https://apps.apple.com/us/app/cardhaven-store-card-wallet/id6793699220",
  tag="All your store and rewards cards on your phone, so you never forget one at the checkout.",
  intro="Cardhaven replaces the stack of plastic in your wallet. Scan a store card, gym pass or membership barcode once and show it at the register from your iPhone or Apple Watch. Keep gift cards, punch cards, coupons and tickets there too, share cards with your family, and get everything back on a new phone. No account to create, no ads.",
  videos=["preview"], shots=9, h=460,
  feats=[
   ("Built for the register", "The checkout screen boosts brightness automatically and draws each barcode at full sharpness, so scanners read it first time."),
   ("Scan almost any card", "Recognizes loyalty and membership cards as you scan. Reads EAN-13, UPC-A, Code 128, QR, Aztec, PDF417 and more. Manual entry for the rest."),
   ("On your wrist", "Your favorite cards on Apple Watch with a barcode sized for the scanner, plus a watch complication."),
   ("Family collections", "Add the family's grocery, pharmacy and gym cards once. Everyone can scan them and updates sync both ways. Joining is always free."),
   ("Gift cards, stamps, coupons, tickets", "Track gift card balances (scan a receipt to fill the amount), stamp and punch cards, coupons and event tickets."),
   ("Never lose a card", "Cards sync through your own private iCloud, so a new iPhone or a reinstall brings your wallet back as it was."),
   ("Apple Wallet and sharing", "Add any card to Apple Wallet, or share one by image, number, link or QR code."),
   ("Switching is quick", "Bring your cards over from another app with a CSV file. Widgets, Face ID lock, expiry reminders and CSV export included."),
  ],
  free=["Up to 8 cards", "Scanning, manual entry and importing from another app", "iCloud sync", "Apple Watch app and widgets", "Joining shared family collections"],
  pro=["Unlimited cards", "Add cards to Apple Wallet", "Store location reminders", "Creating shared family collections"],
  proNote="Pro is a single one-time purchase, not a subscription. See the App Store for the current price.",
  privacy="Your cards live in your own iCloud account. No accounts, no ads, no advertising ID, no tracking across apps, and nothing is stored elsewhere unless you share a card by link. The App Store privacy label lists analytics and diagnostics data (purchases, coarse location, device ID, usage data and diagnostics), not linked to you, and location and user content used for app functionality (store reminders and shared cards)."),
 dict(slug="subspot", name="Subspot", sub="Subscription tracker", plat="iPhone + iPad", tg="iPhone · iPad", os="iOS 17+", ext="jpg",
  id="6818923111", url="https://apps.apple.com/us/app/subspot-subscription-tracker/id6818923111",
  tag="See what all your subscriptions cost, and get a reminder before each one charges you.",
  intro="Subspot keeps a list of everything you pay for every month or year, like streaming, apps, gym or cloud storage. It reminds you before a renewal or free trial ends so you can cancel in time, shows them on a calendar, and adds up what you really spend. Add them by hand or from a screenshot. No bank access, no accounts, no ads.",
  videos=[], shots=7, h=460,
  feats=[
   ("Add in seconds", "Templates for popular services, any billing cycle (weekly to yearly or custom) and any currency."),
   ("Import from screenshots", "Add subscriptions from a screenshot, a CSV file or a backup."),
   ("Renewal and trial reminders", "A heads-up before each renewal and when a free trial ends."),
   ("Renewal calendar", "See every upcoming payment on a calendar, and add it to your iOS calendar."),
   ("Understand your spending", "Totals by week, month, quarter or year and by category, month-over-month comparison and price history."),
   ("Budget and savings", "An alert when you go over budget, and how much you save by dropping services you no longer use."),
   ("Widgets", "Home Screen widgets with your next payment and monthly total."),
   ("For the household", "Share your list with family through iCloud and keep it up to date together."),
  ],
  free=["Track up to 5 subscriptions", "Reminders, calendar, spending charts and widgets", "Screenshot, CSV and backup import", "iCloud sync and automatic daily backups"],
  pro=["Unlimited subscriptions with one lifetime purchase (no subscription to track your subscriptions)", "Some extras, such as PDF/CSV reports, accent colors and creating a family share, are also Pro"],
  proNote="See the App Store for the current price.",
  privacy="Your subscription list is kept in the app and, if you choose, syncs privately through your own iCloud. No accounts, no bank access, no ads. The App Store privacy label lists analytics and diagnostics data (purchases, coarse location, device ID, usage data and diagnostics), not linked to you."),
 dict(slug="datewise", name="Datewise", sub="Date calculator", plat="iPhone", tg="iPhone", os="iOS 17+", ext="jpg",
  id="6825633071", url="https://apps.apple.com/us/app/datewise-date-calculator/id6825633071",
  tag="Answers every “how many days” question: until a date, between dates, someone’s age, working days.",
  intro="Datewise does the date maths for you. Find the days between two dates or until a birthday, add weeks to a date, get someone’s exact age, or count working days with public holidays for 25+ countries. It also helps plan time off, find meeting times across time zones, track travel-day limits and keep countdowns on your Home Screen. It shows how it got each answer, and every calculator is free.",
  videos=["preview", "preview2"], shots=9, h=460,
  feats=[
   ("Days between dates", "Days, weeks, months and years between any two dates, with one switch to include or exclude the end date."),
   ("Business days", "Skip weekends and public holidays, or add business days to hit a deadline."),
   ("Exact age", "Age in years, months and days, next birthday, zodiac sign and milestones like your 10,000th day."),
   ("Leave planner", "Finds the best days to take off around public holidays, turning a few days of leave into a long break."),
   ("Meeting planner", "Compare time zones, see daylight saving changes and find hours that fit everyone's work day."),
   ("Schengen and deadlines", "Track a Schengen 90/180-day allowance (an estimate, border authorities decide), deadline rules, recurring dates and paydays."),
   ("Calendar converter", "Hebrew, Islamic, Chinese, Japanese, Persian, Buddhist and Indian calendars."),
   ("Countdowns and widgets", "Save birthdays, trips and launches. Countdown and World Clock widgets, plus Siri and Shortcuts."),
  ],
  free=["Every calculator, no paywall on any result", "3 saved dates", "Countdown widget for the Home Screen", "Siri and Shortcuts, iCloud sync"],
  pro=["Unlimited saved dates", "Your own workdays and holiday calendars", "More widget sizes and Lock Screen widgets", "Live countdown on Lock Screen and Dynamic Island", "Reminders, calculation history, sharing Pro with up to 5 family members"],
  proNote="Pro is optional, one-time, no subscription. See the App Store for the current price.",
  privacy="Datewise works offline, with no account and no ads. If you use iCloud, your saved dates sync through your own private iCloud. The App Store privacy label lists analytics and diagnostics data (purchase history, coarse location, device ID, product interaction and other diagnostic data), not linked to you."),
 dict(slug="tidydisk", name="TidyDisk", sub="Mac storage cleaner", plat="Mac", tg="Mac", os="macOS 15+", ext="jpg",
  id="6804491948", url="https://apps.apple.com/us/app/tidydisk-disk-space-cleaner/id6804491948",
  tag="Find out what is filling your Mac and safely free up space.",
  intro="TidyDisk shows a map of what is taking up room on your Mac, then helps you clear it: junk files, the biggest forgotten files, duplicate copies, near-identical photos, and apps you no longer use. It checks everything is safe before touching it, sends files to the Trash rather than deleting them, and lets you undo any step.",
  videos=[], shots=7, h=270,
  feats=[
   ("See what you reclaim", "A preview of the space each cleanup frees, before anything moves to the Trash."),
   ("Storage map and largest files", "A visual map of where your space went, and a list of the biggest files."),
   ("Junk files", "Caches and logs, clearly marked when they will simply regenerate."),
   ("Byte-verified duplicates (Pro)", "Duplicates are matched byte for byte, never by name or size alone."),
   ("Photos and audio (Pro)", "Near-duplicates, bursts, low-quality shots and similar audio."),
   ("Compress (Pro)", "Compress files, with a before and after preview."),
   ("Uninstaller (free)", "Uninstall apps you no longer need."),
   ("Safe by design", "Everything goes to the Trash with undo, and protected folders are never suggested."),
  ],
  free=["Junk files, largest files, storage map, empty items", "Uninstaller: remove apps and their leftovers", "Unlimited deletes, no trial clock", "Everything goes to the Trash and is undoable"],
  pro=["Duplicate finder (byte-verified)", "Photos (near-duplicates, bursts, low-quality) and similar audio", "Compress, with before and after preview", "One free cleanup with each Pro tool, so you can try it first", "A one-time purchase, not a subscription"],
  proNote="The free tools are not a trial. See the App Store for the current price.",
  privacy="TidyDisk scans your own Mac and sends deleted files to the Trash, with undo. The App Store privacy label lists analytics data (purchases and usage data), not linked to you."),
]

e = html.escape
SHARE = """<script>
document.querySelectorAll('[data-share]').forEach(b=>{const m=b.parentNode.querySelector('.sharemsg');let t;const say=x=>{m.textContent=x;clearTimeout(t);t=setTimeout(()=>m.textContent='',4000)};
 b.onclick=async()=>{const d={title:document.title,url:location.href};
  try{if(navigator.share){await navigator.share(d)}else{await navigator.clipboard.writeText(d.url);say('Link copied')}}
  catch(err){if(err&&err.name==='AbortError')return;say(matchMedia('(pointer: coarse)').matches?'Copy failed. Long-press the address bar to copy the link.':'Copy failed, copy the address from your browser bar')}}});
</script>"""

# per-app look: accent color, hero screenshot, and which feature gets which screenshot
LAYOUT = {
 "stepnova": dict(c="#B01FC9", hero=1, rows={"Japanese Walking and intervals": 2, "Virtual Journeys": 3, "Maps and routes": 6, "Best walk windows": 4, "Apple Watch, widgets, Siri": 10}),
 "cardhaven": dict(c="#6B3FD4", hero=5, rows={"Built for the register": 1, "On your wrist": 2, "Family collections": 4, "Gift cards, stamps, coupons, tickets": 6, "Apple Wallet and sharing": 3}),
 "subspot": dict(c="#4B42DD", hero=1, rows={"Add in seconds": 6, "Renewal calendar": 2, "Understand your spending": 3, "Widgets": 7}),
 "datewise": dict(c="#C2560B", hero=4, rows={"Leave planner": 1, "Meeting planner": 2, "Exact age": 5, "Schengen and deadlines": 6, "Countdowns and widgets": 8}),
 "tidydisk": dict(c="#14808A", hero=1, wide=True, rows={"Storage map and largest files": 5, "Junk files": 4, "Byte-verified duplicates (Pro)": 3, "Photos and audio (Pro)": 6, "Safe by design": 2}),
}

def _lin(v):
    v/=255
    return v/12.92 if v <= .03928 else ((v+.055)/1.055)**2.4
def _lum(h):
    r_, g_, b_ = (int(h[i:i+2], 16) for i in (1, 3, 5))
    return .2126*_lin(r_)+.7152*_lin(g_)+.0722*_lin(b_)
def contrast(a, b):
    x, y = sorted([_lum(a), _lum(b)], reverse=True)
    return (x+.05)/(y+.05)
def tint(c, p=.09):
    v = [int(c[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(255*(1-p)+x*p) for x in v)
def darken(c, need=4.7):
    """Keep hue and saturation, lower lightness until text in c on its 9% tint (and white on c) passes."""
    r_, g_, b_ = (int(c[i:i+2], 16)/255 for i in (1, 3, 5))
    h, l, sat = colorsys.rgb_to_hls(r_, g_, b_)
    while contrast(c, tint(c)) < need:
        l -= .005
        r_, g_, b_ = colorsys.hls_to_rgb(h, l, sat)
        c = "#%02X%02X%02X" % (round(r_*255), round(g_*255), round(b_*255))
    return c
for _k in LAYOUT:
    LAYOUT[_k]["c"] = darken(LAYOUT[_k]["c"])

_dims = {}
def dims(path):
    if path not in _dims:
        _dims[path] = Image.open(path).size
    return _dims[path]

def page(a):
    L = LAYOUT[a["slug"]]
    base = f"../media/{a['slug']}"
    icon = f"../icons/{a['slug']}.{'png' if a['slug']=='tidydisk' else 'jpg'}"
    def shot(n, cls=""):
        w, h = dims(f"media/{a['slug']}/s{n}.jpg")
        load = 'loading="eager" fetchpriority="high"' if cls == "top" else 'loading="lazy"'
        return f'<img class="shot {cls}" src="{base}/s{n}.jpg" alt="{e(a["name"])} screenshot" width="{w}" height="{h}" {load}>'
    rows = "".join(
        f'<section class="row"><div class="rt"><h2>{e(t)}</h2><p>{e(d)}</p></div><div class="rs">{shot(L["rows"][t])}</div></section>'
        for t, d in a["feats"] if t in L["rows"])
    more = "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in a["feats"] if t not in L["rows"])
    vids = "".join(f'<video src="{base}/{v}.mp4" poster="{base}/{v}.jpg" controls playsinline preload="none" aria-label="{e(a["name"])} app preview"></video>' for v in a["videos"])
    band = f'<section class="band"><h2>See it in action</h2><div class="vids">{vids}</div></section>' if vids else ""
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    others = "".join(f'<a href="../{o["slug"]}/"><img src="../icons/{o["slug"]}.{"png" if o["slug"]=="tidydisk" else "jpg"}" alt="" width="40" height="40"><span>{o["name"]}</span></a>' for o in APPS if o is not a)
    og = f"{SITE}/media/og/{a['slug']}.png"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(a['name'])}: {e(a['sub'])} | Little Apps Co</title>
<meta name="description" content="{e(a['name'])}: {e(a['tag'])}">
<meta property="og:title" content="{e(a['name'])}: {e(a['sub'])}">
<meta property="og:description" content="{e(a['tag'])}">
<meta property="og:type" content="website">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{SITE}/{a['slug']}/">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1E2240">
<link rel="icon" href="../logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="../style.css">
</head>
<body class="app{' wide' if L.get('wide') else ''}" style="--c:{L['c']}">
<main>
  {nav('../', a['slug'])}
  <section class="hero">
    <div class="ht">
            <img class="icon big" src="{icon}" alt="" width="88" height="88">
      <h1>{e(a['name'])}</h1>
      <p class="lead">{e(a['tag'])}</p>
      <p class="sub"><span class="nw">{e(a['plat'])} ·</span> <span class="nw">{e(a['os'])} ·</span> <span class="nw free">Free download</span></p>
      <p class="cta"><a class="btn" href="{a['url']}">Get on the App Store</a> <button class="btn ghost" data-share>Share</button> <span class="sharemsg" role="status" aria-live="polite"></span></p>
    </div>
    <div class="hs">{shot(L['hero'], 'top')}</div>
  </section>
  <p class="intro">{e(a['intro'])}</p>
  {rows}
  {band}
  <h2 class="section">And more</h2>
  <ul class="feats">{more}</ul>

  <h2 class="section">Free to use. Pro if you want more.</h2>
  <div class="tiers">
    <div class="free"><h3>Free, forever</h3><ul>{li(a['free'])}</ul></div>
    <div class="pro"><h3>Pro adds</h3><ul>{li(a['pro'])}</ul></div>
  </div>
  <p class="note">{e(a['proNote'])}</p>

  <h2 class="section">Privacy</h2>
  <p class="note big">{e(a['privacy'])}</p>

  <section class="endcta"><h2>{e(a['name'])}</h2><p>{e(a['tag'])}</p><a class="btn light" href="{a['url']}">Get on the App Store</a></section>

  <h2 class="section">More from Little Apps Co</h2>
  <nav class="others">{others}</nav>
  <footer><p class="handle">@littleappsco · Details above are from the App Store listing.</p></footer>
</main>
{SHARE}
<script src="../reveal.js"></script>
</body>
</html>
"""

def nav(r, cur):
    # ponytail: one header for every page; app links double as the site index
    links = "".join(f'<a href="{r}{x['slug']}/"{' aria-current="page"' if x['slug']==cur else ''}><img src="{r}icons/{x['slug']}.{'png' if x['slug']=='tidydisk' else 'jpg'}" alt="" width="28" height="28">{e(x['name'])}</a>' for x in APPS)
    home = f'<a class="homelink" href="{r or './'}"><span aria-hidden="true">←</span> All apps</a>' if cur else ''
    return f'<header><a class="home" href="{r or './'}" aria-label="Little Apps Co home"><img class="logo" src="{r}logo.svg" alt="" width="48" height="48"><span class="brand">Little Apps Co</span></a>{home}<nav class="appnav" aria-label="Apps">{links}</nav></header>'

def home():
    old = open("index.html").read()
    foot = re.search(r"<footer>.*?</footer>", old, re.S).group(0)
    tiles = ""
    for a in APPS:
        L = LAYOUT[a["slug"]]
        ic = f"icons/{a['slug']}.{'png' if a['slug']=='tidydisk' else 'jpg'}"
        tiles += f'''<li><a class="tile" href="{a['slug']}/" style="--c:{L['c']}">
      <div class="tt"><img class="icon" src="{ic}" alt="" width="64" height="64"><div><h3>{e(a['name'])} <span class="tag">{e(a['tg'])}</span></h3><p>{e(a['tag'])}</p></div></div>
      <img class="peek{' wide' if L.get('wide') else ''}" src="media/{a['slug']}/s{L['hero']}.jpg" alt="" width="{dims(f"media/{a['slug']}/s{L['hero']}.jpg")[0]}" height="{dims(f"media/{a['slug']}/s{L['hero']}.jpg")[1]}" loading="{'eager' if a is APPS[0] else 'lazy'}"><span class="more">See what it does →</span></a></li>
    '''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Little Apps Co</title>
<meta name="description" content="Tiny apps for iPhone &amp; Mac.">
<meta property="og:title" content="Little Apps Co">
<meta property="og:description" content="Tiny apps for iPhone &amp; Mac. See what each one does before you download.">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/">
<meta property="og:image" content="{SITE}/media/og/home.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1E2240">
<link rel="icon" href="logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body class="homepage">
<main>
  {nav('', None)}

  <section class="homehero">
    <h1>Small apps that do one thing well.</h1>
    <p>See what each one does and download only what you need.</p>
    <p class="cta"><button class="btn ghost" data-share>Share this page</button> <span class="sharemsg" role="status" aria-live="polite"></span></p>
  </section>

  <ul class="tiles">
    {tiles}</ul>

  <a class="all" href="https://apps.apple.com/us/developer/id1891186234">All apps on the App Store →</a>

  {foot}
</main>
{SHARE}
<script src="reveal.js"></script>
</body>
</html>
'''

def og_cards():
    from PIL import ImageDraw, ImageFont
    os.makedirs("media/og", exist_ok=True)
    def font(sz, bold=True):
        for p, i in (("/System/Library/Fonts/HelveticaNeue.ttc", 1 if bold else 0), ("/System/Library/Fonts/Helvetica.ttc", 1 if bold else 0)):
            try: return ImageFont.truetype(p, sz, index=i)
            except Exception: pass
        return ImageFont.load_default()
    def rounded(im, r):
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), r, fill=255)
        out = im.convert("RGBA"); out.putalpha(m); return out
    def wrap(d, text, f, width):
        lines, cur = [], ""
        for w in text.split():
            t = (cur+" "+w).strip()
            if d.textlength(t, font=f) <= width: cur = t
            else: lines.append(cur); cur = w
        return lines+[cur]
    for a in APPS:
        L = LAYOUT[a["slug"]]
        im = Image.new("RGB", (1200, 630), L["c"]); d = ImageDraw.Draw(im)
        ic = Image.open(f"icons/{a['slug']}.{'png' if a['slug']=='tidydisk' else 'jpg'}").convert("RGB").resize((132, 132))
        im.paste(rounded(ic, 30), (72, 72), rounded(ic, 30))
        d.text((72, 240), a["name"], font=font(96), fill="#FFFFFF")
        y = 360
        for ln in wrap(d, a["tag"], font(38, False), 560 if not L.get("wide") else 480):
            d.text((72, y), ln, font=font(38, False), fill="#FFFFFF"); y += 52
        d.text((72, 548), "Little Apps Co  ·  " + a["tg"], font=font(28), fill="#FFFFFF")
        s = Image.open(f"media/{a['slug']}/s{L['hero']}.jpg").convert("RGB")
        if L.get("wide"):
            w = 560; s = s.resize((w, round(s.height*w/s.width))); x, yy = 600, 150
        else:
            w = 400; s = s.resize((w, round(s.height*w/s.width))); x, yy = 720, 90
        sh = rounded(s, 28); im.paste(sh, (x, yy), sh)
        im.save(f"media/og/{a['slug']}.png", optimize=True)
    im = Image.new("RGB", (1200, 630), "#1E2240"); d = ImageDraw.Draw(im)
    d.text((72, 150), "Little Apps Co", font=font(110), fill="#FFFFFF")
    d.text((72, 290), "Tiny apps for iPhone & Mac.", font=font(48, False), fill="#FFFFFF")
    for i, a in enumerate(APPS):
        ic = Image.open(f"icons/{a['slug']}.{'png' if a['slug']=='tidydisk' else 'jpg'}").convert("RGB").resize((160, 160))
        m = rounded(ic, 36); im.paste(m, (72+i*200, 400), m)
    im.save("media/og/home.png", optimize=True)

og_cards()
_h = home()
open("index.html", "w").write(_h)
for a in APPS:
    os.makedirs(a["slug"], exist_ok=True)
    open(f"{a['slug']}/index.html", "w").write(page(a))
print("built", [a["slug"] for a in APPS])
