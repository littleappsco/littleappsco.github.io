#!/usr/bin/env python3
"""Generates <app>/index.html from APPS below. Edit the data, run `python3 build.py`.
Text comes from the live App Store listings; update it when a listing changes."""
import html, os, re

SITE = "https://littleappsco.github.io"
APPS = [
 dict(slug="stepnova", name="StepNova", sub="Interval walking", plat="iPhone + Apple Watch", os="iOS 18+", ext="jpg",
  id="6761737526", url="https://apps.apple.com/us/app/stepnova-interval-walking/id6761737526",
  tag="Interval walking timer with steps and route maps.",
  intro="StepNova is an interval walking app, step counter and pedometer. Time your brisk and easy phases with voice cues, map your route, and watch your progress build day after day.",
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
  privacy="Your data is never sold. Walks and routes sync through your private iCloud, and health samples are not sent to our servers. Some features do use online services: weather and air quality services receive your location, friends and challenges store names and step totals in Apple's iCloud public database, and anonymous usage statistics are collected. Details are in the privacy policy on the App Store page."),
 dict(slug="cardhaven", name="Cardhaven", sub="Store card wallet", plat="iPhone + Apple Watch", os="iOS 17+", ext="jpg",
  id="6793699220", url="https://apps.apple.com/us/app/cardhaven-store-card-wallet/id6793699220",
  tag="Every store and loyalty card in one wallet.",
  intro="Cardhaven keeps every rewards card, punch card and membership barcode in one private wallet: backed up automatically, on your wrist, and shareable with your family. No account to create, no ads.",
  videos=["preview"], shots=9, h=460,
  feats=[
   ("Built for the register", "The checkout screen boosts brightness automatically and draws each barcode at full sharpness, so scanners read it first time."),
   ("Scan almost any card", "Recognizes loyalty and membership cards as you scan. Reads EAN-13, UPC-A, Code 128, QR, Aztec, PDF417 and more. Manual entry for the rest."),
   ("On your wrist", "Your favorite cards on Apple Watch with a barcode sized for the scanner, plus a watch complication."),
   ("Family collections", "Add the family's grocery, pharmacy and gym cards once. Everyone can scan them and updates sync both ways. Joining is always free."),
   ("Gift cards, stamps, coupons, tickets", "Track gift card balances (scan a receipt to fill the amount), stamp and punch cards, coupons and event tickets."),
   ("Never lose a card", "Cards sync through your own private iCloud, so a new iPhone or a reinstall brings your wallet back as it was."),
   ("Apple Wallet and sharing", "Add any card to Apple Wallet, or share one by image, number, link or QR code."),
   ("Switching is quick", "Import existing cards from CSV or photos. Widgets, Face ID lock, expiry reminders and CSV export included."),
  ],
  free=["Up to 8 cards", "Scanning, manual entry and importing from another app", "iCloud sync and daily snapshots", "Apple Watch app and widgets", "Joining shared family collections"],
  pro=["Unlimited cards", "Add cards to Apple Wallet", "Store location reminders", "Creating shared family collections"],
  proNote="Pro is a single one-time purchase, not a subscription. See the App Store for the current price.",
  privacy="Your cards live in your own iCloud account. No accounts, no ads, no advertising ID, no tracking across apps. The app sends anonymous usage counts (which features get used, never what is on your cards) to a privacy-focused analytics service."),
 dict(slug="subspot", name="Subspot", sub="Subscription tracker", plat="iPhone", os="iOS 17+", ext="jpg",
  id="6818923111", url="https://apps.apple.com/us/app/subspot-subscription-tracker/id6818923111",
  tag="See what subscriptions cost and get reminded before renewals.",
  intro="Subspot shows what you spend on subscriptions and reminds you before every renewal, so no payment catches you off guard. No accounts, no bank access, no ads.",
  videos=[], shots=7, h=460,
  feats=[
   ("Add in seconds", "Templates for popular services, any billing cycle (weekly to yearly or custom) and any currency."),
   ("Import from screenshots", "Add subscriptions from a screenshot, a CSV file or a backup."),
   ("Renewal and trial reminders", "A heads-up before each renewal and when a free trial ends, with snooze."),
   ("Renewal calendar", "See every upcoming payment on a calendar, and add it to your iOS calendar."),
   ("Understand your spending", "Totals by week, month, quarter or year and by category, month-over-month comparison and price history."),
   ("Budget and savings", "An alert when you go over budget, and how much you save by dropping services you no longer use."),
   ("Widgets", "Home Screen widgets with your next payment and monthly total."),
   ("For the household", "Share your list with family through iCloud and keep it up to date together."),
  ],
  free=["Track up to 5 subscriptions", "Reminders, calendar, spending charts and widgets", "Screenshot, CSV and backup import", "iCloud sync and automatic daily backups"],
  pro=["Unlimited subscriptions with one lifetime purchase (no subscription to track your subscriptions)", "Some extras, such as PDF/CSV reports, accent colors and creating a family share, are also Pro"],
  proNote="See the App Store for the current price.",
  privacy="Your data stays on your device and, if you choose, syncs privately through your own iCloud. No accounts, no bank access, no ads."),
 dict(slug="datewise", name="Datewise", sub="Date calculator", plat="iPhone", os="iOS 17+", ext="jpg",
  id="6825633071", url="https://apps.apple.com/us/app/datewise-date-calculator/id6825633071",
  tag="Count days, ages and business days, with the working shown.",
  intro="Datewise is the date calculator that shows its working. Count days between dates, add or subtract time, find an exact age, or count business days with public holidays for 25+ countries. Every calculator is free, with no paywall on a result.",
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
  privacy="The App Store listing says Data Not Collected. Datewise works offline. If you use iCloud, your saved dates sync through your own private iCloud and nowhere else. No ads, no tracking, no account."),
 dict(slug="tidydisk", name="TidyDisk", sub="Disk space cleaner", plat="Mac", os="macOS 15+", ext="jpg",
  id="6804491948", url="https://apps.apple.com/us/app/tidydisk-disk-space-cleaner/id6804491948",
  tag="Find junk and big files and free up disk space.",
  intro="TidyDisk finds what is actually safe to delete and proves it before it touches anything. Everything goes to the Trash, and every action is undoable.",
  videos=[], shots=7, h=270,
  feats=[
   ("Biggest wins first", "See what would free the most space, with exactly how much you will reclaim before you commit."),
   ("Storage map and largest files", "A visual map of where your space went, and a list of the biggest files."),
   ("Junk files", "Caches and logs, clearly marked when they will simply regenerate."),
   ("Byte-verified duplicates", "Duplicates are matched byte for byte, never by name or size alone."),
   ("Photos and audio", "Near-duplicates, bursts, low-quality shots and similar audio."),
   ("Compress", "Shrink large videos with a before and after preview."),
   ("Uninstaller", "Remove an app together with its leftover files."),
   ("Safe by design", "Everything goes to the Trash with undo, and protected folders are never suggested."),
  ],
  free=["Junk files, largest files, storage map, empty items", "Unlimited deletes, no trial clock", "Everything goes to the Trash and is undoable"],
  pro=["Duplicate finder", "Photos and similar audio", "Compress", "A one-time purchase, not a subscription"],
  proNote="The free tools are not a trial. See the App Store for the current price.",
  privacy="TidyDisk works on your Mac. See the privacy policy on the App Store page for details."),
]

e = html.escape
SHARE = """<script>
document.querySelectorAll('[data-share]').forEach(b=>b.onclick=async()=>{const d={title:document.title,url:location.href};
 try{navigator.share?await navigator.share(d):(await navigator.clipboard.writeText(d.url),b.textContent='Link copied')}catch(_){}});
</script>"""

# per-app look: accent color, hero screenshot, and which feature gets which screenshot
LAYOUT = {
 "stepnova": dict(c="#B01FC9", hero=1, rows={"Japanese Walking and intervals": 2, "Virtual Journeys": 3, "Maps and routes": 6, "Best walk windows": 4, "Apple Watch, widgets, Siri": 10}),
 "cardhaven": dict(c="#6B3FD4", hero=5, rows={"Built for the register": 1, "On your wrist": 2, "Family collections": 4, "Gift cards, stamps, coupons, tickets": 6, "Apple Wallet and sharing": 3}),
 "subspot": dict(c="#4B42DD", hero=1, rows={"Add in seconds": 6, "Renewal calendar": 2, "Understand your spending": 3, "Widgets": 7}),
 "datewise": dict(c="#C2560B", hero=4, rows={"Leave planner": 1, "Meeting planner": 2, "Exact age": 5, "Schengen and deadlines": 6, "Countdowns and widgets": 8}),
 "tidydisk": dict(c="#14808A", hero=1, wide=True, rows={"Storage map and largest files": 5, "Junk files": 4, "Byte-verified duplicates": 3, "Photos and audio": 6, "Safe by design": 2}),
}

def page(a):
    L = LAYOUT[a["slug"]]
    base = f"../media/{a['slug']}"
    icon = f"../icons/{a['slug']}.{'png' if a['slug']=='tidydisk' else 'jpg'}"
    shot = lambda n, cls="": f'<img class="shot {cls}" src="{base}/s{n}.jpg" alt="{e(a["name"])} screenshot" loading="lazy">'
    rows = "".join(
        f'<section class="row"><div class="rt"><h3>{e(t)}</h3><p>{e(d)}</p></div><div class="rs">{shot(L["rows"][t])}</div></section>'
        for t, d in a["feats"] if t in L["rows"])
    more = "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in a["feats"] if t not in L["rows"])
    vids = "".join(f'<video src="{base}/{v}.mp4" poster="{base}/{v}.jpg" controls playsinline preload="none" aria-label="{e(a["name"])} app preview"></video>' for v in a["videos"])
    band = f'<section class="band"><h2>See it in action</h2><div class="vids">{vids}</div></section>' if vids else ""
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    others = "".join(f'<a href="../{o["slug"]}/"><img src="../icons/{o["slug"]}.{"png" if o["slug"]=="tidydisk" else "jpg"}" alt="" width="40" height="40"><span>{o["name"]}</span></a>' for o in APPS if o is not a)
    og = f"{SITE}/icons/{a['slug']}.{'png' if a['slug']=='tidydisk' else 'jpg'}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(a['name'])}: {e(a['sub'])} | Little Apps Co</title>
<meta name="description" content="{e(a['name'])}: {e(a['tag'])}">
<meta property="og:title" content="{e(a['name'])}: {e(a['sub'])}">
<meta property="og:description" content="{e(a['tag'])}">
<meta property="og:image" content="{og}">
<meta property="og:url" content="{SITE}/{a['slug']}/">
<meta name="theme-color" content="#1E2240">
<link rel="icon" href="../logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="../style.css">
</head>
<body class="app{' wide' if L.get('wide') else ''}" style="--c:{L['c']}">
<main>
  <header><a class="home" href="../" aria-label="Little Apps Co home"><img class="logo" src="../logo.svg" alt="" width="56" height="56"><div><h1>Little Apps Co</h1><p class="tagline">Tiny apps for iPhone &amp; Mac.</p></div></a></header>
  <section class="hero">
    <div class="ht">
      <a class="back" href="../">← All apps</a>
      <img class="icon big" src="{icon}" alt="" width="88" height="88">
      <h2>{e(a['name'])}</h2>
      <p class="lead">{e(a['tag'])}</p>
      <p class="sub">{e(a['plat'])} · {e(a['os'])}</p>
      <p class="cta"><a class="btn" href="{a['url']}">Get on the App Store</a> <button class="btn ghost" data-share>Share</button></p>
    </div>
    <div class="hs">{shot(L['hero'], 'top')}</div>
  </section>
  <p class="intro">{e(a['intro'])}</p>
  {rows}
  {band}
  <h2 class="section">And more</h2>
  <ul class="feats">{more}</ul>

  <h2 class="section">Free and Pro</h2>
  <div class="tiers">
    <div><h3>Free</h3><ul>{li(a['free'])}</ul></div>
    <div><h3>Pro</h3><ul>{li(a['pro'])}</ul></div>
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

def home():
    old = open("index.html").read()
    foot = re.search(r"<footer>.*?</footer>", old, re.S).group(0)
    tiles = ""
    for a in APPS:
        L = LAYOUT[a["slug"]]
        ic = f"icons/{a['slug']}.{'png' if a['slug']=='tidydisk' else 'jpg'}"
        tiles += f'''<li><a class="tile" href="{a['slug']}/" style="--c:{L['c']}">
      <div class="tt"><img class="icon" src="{ic}" alt="" width="64" height="64"><div><h3>{e(a['name'])} <span class="tag">{e(a['plat'].replace(' + Apple Watch',''))}</span></h3><p>{e(a['tag'])}</p></div></div>
      <img class="peek" src="media/{a['slug']}/s{L['hero']}.jpg" alt="" loading="lazy"><span class="more">See what it does →</span></a></li>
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
<meta name="theme-color" content="#1E2240">
<link rel="icon" href="logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body class="homepage">
<main>
  <header>
    <img class="logo" src="logo.svg" alt="Little Apps Co logo: a smiling letter a" width="56" height="56">
    <div><h1>Little Apps Co</h1>
    <p class="tagline">Tiny apps for iPhone &amp; Mac.</p></div>
  </header>

  <section class="homehero">
    <h2>Small apps that do one thing well.</h2>
    <p>See what each one does, watch it work, and download only what you need.</p>
  </section>

  <ul class="tiles">
    {tiles}</ul>

  <a class="all" href="https://apps.apple.com/us/developer/id1891186234">All apps on the App Store →</a>

  {foot}
</main>
<script>
document.querySelectorAll('[data-share]').forEach(b=>b.onclick=async()=>{{const d={{title:document.title,url:location.href}};try{{navigator.share?await navigator.share(d):(await navigator.clipboard.writeText(d.url),b.textContent='Link copied')}}catch(_){{}}}});
</script>
<script src="reveal.js"></script>
</body>
</html>
'''

_h = home()
open("index.html", "w").write(_h)
for a in APPS:
    os.makedirs(a["slug"], exist_ok=True)
    open(f"{a['slug']}/index.html", "w").write(page(a))
print("built", [a["slug"] for a in APPS])
