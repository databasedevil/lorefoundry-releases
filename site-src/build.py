"""Builds the LoreFoundry website into docs/.

usage: python3 site-src/build.py <path to HelpTopics.cs in the app source> docs

Help pages come straight from the app's own F1 help (HelpTopics.cs), so the site
and the app say the same thing. Everything else is written here.
"""
import html, json, os, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from markup import to_html, inline, keys  # noqa: E402

HELP_CS, OUT = sys.argv[1], sys.argv[2]
REPO = "https://github.com/databasedevil/lorefoundry-releases"
LATEST = REPO + "/releases/latest"
SETUP = LATEST + "/download/LoreFoundry-win-Setup.exe"
PORTABLE = LATEST + "/download/LoreFoundry-win-Portable.zip"
ISSUES = REPO + "/issues"
LICENSE = REPO + "/blob/main/LICENSE.txt"
SITE = "https://databasedevil.github.io/lorefoundry-releases/"

src = open(HELP_CS, encoding="utf-8").read()
SHORTCUTS = re.findall(r'new\("([^"]+)", "([^"]+)"\),', src[: src.index("All { get; } =")])
tmp = os.path.join(tempfile.gettempdir(), "lorefoundry-help.json")
subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "parse_help.py"), HELP_CS, tmp], check=True, stdout=subprocess.DEVNULL)
TOPICS = json.load(open(tmp, encoding="utf-8"))

NAV = [("index.html", "Overview"), ("features.html", "Features"), ("gallery.html", "Screenshots"),
       ("help.html", "Help"), ("faq.html", "FAQ")]

def page(name, title, desc, body):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == name else ""}>{label}</a>' for href, label in NAV)
    full_title = "LoreFoundry" if name == "index.html" else f"{title} · LoreFoundry"
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}assets/social-preview.png">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#131317">
<link rel="icon" type="image/png" href="assets/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=JetBrains+Mono:wght@400;600&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body class="page-{name[:-5]}">
<a class="skip" href="#main">Skip to content</a>
<header class="masthead">
  <div class="wrap masthead-row">
    <a class="brand" href="index.html">
      <img src="assets/icon.png" alt="" width="36" height="36">
      <span class="brand-name">LoreFoundry</span>
      <span class="brand-by">by DigitalSerpent</span>
    </a>
    <nav class="nav" aria-label="Site">{nav}</nav>
    <a class="nav-download" href="index.html#download">Download</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="colophon">
  <div class="wrap colophon-grid">
    <div class="studio">
      <img class="studio-logo" src="assets/digitalserpent-mark.png" alt="DigitalSerpent logo: a ram's skull with a serpent coiled through it" width="96" height="96" loading="lazy">
      <p class="studio-mark">DIGITALSERPENT</p>
      <p>LoreFoundry is designed, built and published by DigitalSerpent.</p>
    </div>
    <nav class="colophon-links" aria-label="Footer">
      <p class="label">The app</p>
      <a href="{LATEST}">Releases and notes</a>
      <a href="{LICENSE}">License agreement</a>
      <a href="help.html#updates">How updates work</a>
    </nav>
    <nav class="colophon-links" aria-label="Support">
      <p class="label">Support</p>
      <a href="help.html">Help</a>
      <a href="faq.html">FAQ</a>
      <a href="{ISSUES}">Report a problem</a>
    </nav>
  </div>
  <div class="wrap colophon-base">
    <p>Copyright &copy; 2026 DigitalSerpent. All rights reserved. LoreFoundry is proprietary software, licensed under its End User License Agreement. The worlds you make with it are yours.</p>
  </div>
</footer>
<script src="site.js" defer></script>
</body>
</html>
"""


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def k(s):
    return keys(s)


# ----------------------------------------------------------------------------- shots
SHOTS = [
    ("dashboard", "The dashboard", "Each world opens on its own home page: what's in it, your writing streak, recent edits, continuity problems and loose ends."),
    ("profile", "A profile page", "Every character, place and faction reads like a wiki page, with portrait, details, connections and events."),
    ("timeline", "The timeline", "Events on one zoomable timeline, split into tracks per faction or character, with eras drawn as bands."),
    ("map", "Maps over time", "Pins, borders, fronts and marches. Drag the slider and the map redraws for that year."),
    ("graph", "Relationship graph", "Everyone as a dot, every link as a line, coloured by family, romance, alliance and rivalry."),
    ("family-tree", "Family trees", "Drawn from parent and spouse links, with houses, marriages and lines of succession."),
    ("manuscript", "Manuscript editor", "Chapters and scenes with statuses, word goals and linked names, beside the world they're set in."),
    ("plot-board", "Plot board", "Your story as a corkboard. Drag scenes between chapters and follow plot threads by colour."),
    ("continuity", "Continuity check", "Finds the contradictions: people at events after they died, children older than their parents."),
    ("generators", "Random generators", "NPCs, taverns, rumours and loot that pull in your world's own people and places."),
    ("goto", "Go to anything", "Ctrl+P jumps to any profile, event, chapter, map or glossary word, even from initials."),
    ("statblock", "Stat blocks", "d20-style stat blocks for characters and creatures, laid out like a printed one, with the sums done for you."),
    ("theme-parchment", "Parchment theme", "One of nine built-in looks. Make your own in the theme editor."),
    ("theme-dark-fantasy", "Dark Fantasy theme", "Gold on near-black. The dashboard, re-dressed."),
    ("theme-clean", "Clean theme", "The light look, here on a family tree."),
]


def shot(slug, title, caption, cls="shot", heading="h3"):
    return f"""<figure class="{cls}">
  <a class="shot-frame" href="screenshots/{slug}.png" data-lightbox data-caption="{html.escape(title)}: {html.escape(caption)}">
    <img src="screenshots/{slug}.png" alt="LoreFoundry screenshot: {html.escape(title.lower())}" loading="lazy" width="1586" height="993">
    <span class="shot-missing" aria-hidden="true">{html.escape(title)}</span>
  </a>
  <figcaption><{heading}>{html.escape(title)}</{heading}><p>{html.escape(caption)}</p></figcaption>
</figure>"""


# ----------------------------------------------------------------------------- features
FEATURES = [
    ("I", "people", "People, places and things", "The cast and the map of your world, and how they all connect.", [
        ("Profiles of any kind", "Characters, places and factions to start, plus any type you invent: creatures, items, religions, starships. Each has a portrait, photos and tabs of fields you rename, add and reorder."),
        ("Links that read both ways", "Make someone the parent of someone else and the other page says child of. Members carry roles, and links can hold for a span of years."),
        ("Wiki links", "Type <code>[[Name]]</code> in any text and it becomes a link. A link to a name that doesn't exist yet is drawn dashed; click it to create that profile. Every page lists where it's mentioned."),
        ("Relationship graph", "Everyone as a dot and every link as a line, laid out so allies cluster. <em>Over time</em> adds a year slider: links come and go, people appear at birth and fade at death."),
        ("Family trees and succession", "Ancestors, descendants or a whole dynasty from its founders down, with marriages, house colours and a line of succession read in any year."),
        ("Mood boards", "Pictures and sticky notes laid out freely for the look and feel of anything."),
        ("Version history", "Every profile keeps up to 100 past versions with what changed in each. Restore any of them, or bring back a deleted profile."),
    ]),
    ("II", "time", "Time and geography", "When things happened, where, and whether the record agrees with itself.", [
        ("Timeline", "Zoom from millennia down to single days. Filter, colour by category, and split into parallel tracks per faction or character."),
        ("Your own calendars", "Months, leap days, named weekdays, eras that count down, and as many moons as you like, with their phases. Convert dates between an elven reckoning and a temple calendar, or read every date as &ldquo;120 years before the Sundering&rdquo;."),
        ("Maps that move", "Pin places, battles and units, draw borders and fronts, give them dates, then press Play to watch territories shift year by year. Layers, a scale for measuring routes with travel times, and city maps inside region maps."),
        ("Continuity check", "Lists contradictions, worst first: people at events before they were born, children born after a parent died, forces fighting for a side they weren't on, links to names nobody has."),
    ]),
    ("III", "writing", "Writing the story", "A manuscript that lives next to the world it's set in.", [
        ("Manuscript editor", "Books in chapters and scenes, each with a status, synopsis and word goal. Track today's words and your streak, and press <kbd>F11</kbd> for a distraction-free Focus page."),
        ("Plot board", "A corkboard with a column per chapter. Drag scene cards around, colour them by plot thread, and follow one character's arc scene by scene."),
        ("Point of view and who's where", "Give scenes a POV character. A grid shows who's in every scene, when each character was last seen and how long they've been gone."),
        ("Names that link themselves", "Tick one box and the first mention of each character in a chapter becomes a link to their page."),
        ("Split view", "A character's page beside the chapter you're writing, or two profiles side by side."),
        ("Out to Word", "Export a book as one manuscript in Word, Markdown or plain text, with chapter headings and scene breaks."),
    ]),
    ("IV", "table", "At the gaming table", "For game masters running a campaign in the world.", [
        ("Session notes", "Each session with the date it was played, the in-world date, and the people and events involved."),
        ("Random generators", "NPCs with a secret, taverns, rumours (true or not), place names and loot priced in your own currency. Write your own tables with dice like <code>{2d6+1}</code>."),
        ("Stat blocks", "d20-style stat blocks for characters and creatures, with modifiers, saves and XP worked out for you."),
        ("Initiative tracker", "Roll initiative, step through turns, track hit points and conditions. The encounter is saved for next session."),
    ]),
    ("V", "kits", "World kits", "Ready-made types for the deeper layers of a setting, switched on when you want them.", [
        ("Languages", "A word builder for each language's sounds and syllables, glossaries with pronunciation, and name generators that sound like the culture that speaks it."),
        ("Religions and cultures", "Glossaries and naming styles of their own."),
        ("Economy and trade", "Currencies with coins and exchange rates, resources, and trade routes drawn on your maps. Pages show which needs are met and by whom."),
        ("Magic and technology", "Rules, costs and limits, abilities, who's allowed to use them and who does. The continuity check notices a rogue mage."),
        ("Military", "Forces, units, rank ladders, weapons and wars with sides that factions can switch. Order of battle and strength-over-time charts export as PNG or SVG."),
        ("Creatures and plants", "A bestiary and flora with habitats, rarity and seasons, and ranges shown on the map."),
    ]),
    ("VI", "keeping", "Keeping it all together", "Finding things, sharing them, and making the app your own.", [
        ("Go to anything", "<kbd>Ctrl</kbd>+<kbd>P</kbd> finds any profile, event, chapter or map as you type, even from initials, with filters like <code>type:place era:FA</code>."),
        ("Tags and saved views", "Tag profiles <code>#villain</code> or <code>#act2</code>, search for both at once, and keep searches as views in the sidebar."),
        ("Import", "Bring in an Obsidian vault or any folder of Markdown notes, a World Anvil export, or a Word document as a manuscript or as profiles."),
        ("Export", "A folder of Markdown that opens as an Obsidian vault, or one self-contained web page that's easy to share."),
        ("Co-writers without a server", "Each writer keeps their own copy and swaps small change packages, by hand or through a shared folder. Conflicts are shown for you to pick."),
        ("Themes and accessibility", "Nine built-in looks and your own. Scale everything up to 200%, a dyslexia-friendly font, high contrast and screen reader names throughout."),
        ("Plugins", "Add profile types, generators and exporters with small JavaScript files that run in a sandbox."),
        ("Big worlds stay quick", "A full-text index keeps search instant across tens of thousands of profiles."),
    ]),
]


def features_html():
    out = []
    for numeral, anchor, name, intro, items in FEATURES:
        rows = "".join(f'<div class="entry"><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items)
        out.append(f"""<section class="era" id="{anchor}">
  <header class="era-head">
    <p class="era-mark"><span class="node" aria-hidden="true"></span>Part {numeral}</p>
    <h2>{name}</h2>
    <p class="era-intro">{intro}</p>
  </header>
  <dl class="ledger">{rows}</dl>
</section>""")
    return "\n".join(out)


# ----------------------------------------------------------------------------- index
download_panel = f"""<aside class="download" id="download" aria-labelledby="dl-title">
  <p class="label" id="dl-title">Download for Windows</p>
  <a class="button" href="{SETUP}">Get the installer</a>
  <p class="release-line" data-release>Latest release on GitHub</p>
  <ul class="dl-facts">
    <li>Windows 10 or 11, 64-bit</li>
    <li>No administrator rights needed</li>
    <li>Updates itself in the background</li>
  </ul>
  <p class="dl-alt">Prefer no installer? <a href="{PORTABLE}">Portable zip</a> &middot; <a href="{LATEST}">All files and release notes</a></p>
</aside>"""

index_body = f"""
<section class="hero">
  <div class="wrap">
    <h1 class="sr-only">LoreFoundry</h1>
    <figure class="banner"><img src="assets/banner.png" alt="LoreFoundry by DigitalSerpent. Organise the characters, places, factions and history of your worlds." width="2560" height="800"></figure>
    <div class="hero-grid">
      <div class="hero-copy">
        <p class="kicker">A worldbuilding app for Windows</p>
        <p class="lede">Your world in one file: <em>who</em> lives there, <em>where</em> things are, <em>when</em> it all happened, and the story you're writing in it.</p>
        <p>LoreFoundry keeps the characters, places, factions and history of a fictional world together, connected, and checked for contradictions. It's made for novelists, game masters and anyone who has ever lost track of which year the bridge burned down.</p>
        <p>Every world is a single <code>.lore</code> file with its pictures inside, so it's easy to back up, move or hand to a co-writer. It works offline.</p>
      </div>
      {download_panel}
    </div>
  </div>
</section>

<section class="wrap readers" aria-labelledby="readers-title">
  <h2 id="readers-title" class="section-title">Made for three kinds of people</h2>
  <div class="readers-grid">
    <article>
      <p class="label">Novelists</p>
      <h3>Write the book next to the world</h3>
      <p>Chapters and scenes with word goals and streaks, a plot board, point-of-view tracking, and character pages one keystroke away. Export the manuscript to Word when it's done.</p>
      <a href="features.html#writing">Writing tools</a>
    </article>
    <article>
      <p class="label">Game masters</p>
      <h3>Run the campaign from it</h3>
      <p>Session notes, random NPCs and taverns that know your world, stat blocks and an initiative tracker, and a continuity check for when the players ask what happened forty years ago.</p>
      <a href="features.html#table">Tabletop tools</a>
    </article>
    <article>
      <p class="label">Worldbuilders</p>
      <h3>Go as deep as you like</h3>
      <p>Languages with their own sounds, calendars with moons, trade routes on maps, magic systems with rules, and armies whose borders move year by year.</p>
      <a href="features.html#kits">World kits</a>
    </article>
  </div>
</section>

<section class="showcase" aria-labelledby="look-title">
  <div class="wrap">
    <div class="showcase-head">
      <h2 id="look-title" class="section-title">A look inside</h2>
      <a href="gallery.html">All screenshots</a>
    </div>
    <div class="showcase-grid">
      {shot(*SHOTS[1], cls="shot shot-lead")}
      {shot(*SHOTS[3])}
      {shot(*SHOTS[7])}
    </div>
  </div>
</section>

<section class="wrap spine-list" aria-labelledby="tour-title">
  <h2 id="tour-title" class="section-title">What's in it</h2>
  <ol class="spine">
    {"".join(f'<li><a href="features.html#{a}"><span class="spine-num">{n}</span><span class="spine-name">{t}</span><span class="spine-note">{i}</span></a></li>' for n, a, t, i, _ in FEATURES)}
  </ol>
</section>

<section class="wrap promises" aria-labelledby="promise-title">
  <h2 id="promise-title" class="section-title">Your work stays yours</h2>
  <div class="promise-grid">
    <div><h3>One file per world</h3><p>Profiles, pictures, maps, timelines and chapters live in a single <code>.lore</code> file that you keep wherever you like.</p></div>
    <div><h3>Offline by default</h3><p>The internet is only used to check for updates, and that check sends nothing about you or your worlds.</p></div>
    <div><h3>Never locked in</h3><p>Export everything to Markdown that opens in Obsidian, to a single web page, or your manuscript to Word.</p></div>
    <div><h3>Updates leave worlds alone</h3><p>New versions install themselves when you restart and change only the app. Uninstalling doesn't touch your files.</p></div>
  </div>
</section>
"""

# ----------------------------------------------------------------------------- features page
features_body = f"""
<section class="wrap page-head">
  <p class="kicker">Features</p>
  <h1>Everything LoreFoundry does</h1>
  <p class="lede-sm">Six parts, from the people in your world to the tools that keep a big world manageable. The <a href="help.html">help</a> explains each one step by step.</p>
  <nav class="toc" aria-label="Parts">{"".join(f'<a href="#{a}"><span>{n}</span> {t}</a>' for n, a, t, _, _ in FEATURES)}</nav>
</section>
<div class="wrap chronicle">
{features_html()}
</div>
<section class="wrap cta-strip">
  <p>Ready to start a world?</p><a class="button" href="index.html#download">Download LoreFoundry</a>
</section>
"""

# ----------------------------------------------------------------------------- gallery
gallery_body = f"""
<section class="wrap page-head">
  <p class="kicker">Screenshots</p>
  <h1>LoreFoundry, as it looks</h1>
  <p class="lede-sm">Taken from a world built on the app's Fantasy starter, in the default Midnight theme unless noted. Click any picture to see it full size.</p>
</section>
<section class="wrap gallery">
{"".join(shot(*s) for s in SHOTS)}
</section>
<dialog class="lightbox" aria-label="Screenshot">
  <form method="dialog"><button class="lightbox-close" aria-label="Close">Close</button></form>
  <img alt="">
  <p class="lightbox-caption"></p>
  <div class="lightbox-nav"><button type="button" data-step="-1">Previous</button><button type="button" data-step="1">Next</button></div>
</dialog>
"""

# ----------------------------------------------------------------------------- faq
FAQ = [
    ("Getting it", [
        ("What does LoreFoundry run on?", "Windows 10 and Windows 11, 64-bit. It needs a few hundred MB of disk space and nothing else: .NET is built in, and the WebView2 component it uses for pages comes with Windows."),
        ("Installer or portable zip?", f"Most people should use the installer, <code>LoreFoundry-win-Setup.exe</code>. It installs for your Windows account only, adds Start menu and desktop shortcuts, and opens <code>.lore</code> files with LoreFoundry. The <a href=\"{PORTABLE}\">portable zip</a> runs from any folder you can write to, such as a USB stick, and still updates itself."),
        ("Do I need administrator rights?", "No. The installer puts LoreFoundry in your own user folder, so it never asks for them."),
        ("Windows says it protected my PC. Is that normal?", "Yes, for now. LoreFoundry isn't code-signed yet, so Windows SmartScreen warns about an unrecognised app the first time you run the installer. Click <strong>More info</strong>, then <strong>Run anyway</strong>. You'll only see it once; updates install without the warning."),
        ("How do updates work?", "When LoreFoundry starts it quietly checks for a new version and downloads it in the background. The status bar tells you when it's ready, and you can restart into it straight away or let it install the next time you open the app. Your work is saved first. You can turn the check off in <strong>Help → Check for Updates</strong>."),
        ("How do I uninstall it?", "Open <strong>Settings → Apps → Installed apps</strong> in Windows, find LoreFoundry and choose Uninstall. Your worlds are separate files, so they stay where they are."),
    ]),
    ("Your worlds", [
        ("Where is my world saved?", "In one <code>.lore</code> file, wherever you chose to save it. Pictures, maps, timelines and chapters are all inside it. To back it up or move it to another computer, copy that file."),
        ("Does it need the internet?", "Only to check for updates. Everything else works offline, and the update check sends nothing about you or your worlds."),
        ("Who owns what I write?", "You do. The license covers the app, not the worlds and writing you make with it."),
        ("Can I get my world out of LoreFoundry?", "Yes. <strong>File → Export</strong> writes a folder of Markdown notes that opens as an Obsidian vault, or a single self-contained web page. A book can be exported as one manuscript in Word, Markdown or plain text."),
        ("Can I bring in notes I already have?", "<strong>File → Import</strong> reads an Obsidian vault or any folder of Markdown notes, a World Anvil export (the .zip), or a Word document, either as a manuscript or as profiles. You see everything before it's added, and names already in your world are left alone."),
        ("I changed something by mistake. Can I undo it?", "Every profile keeps its earlier versions. Open <strong>Profile → History…</strong> (" + k("Ctrl+H") + "), pick a version and restore it. Deleted profiles come back from <strong>Profile → Deleted Profiles…</strong>."),
        ("How big can a world get?", "Big. Search is indexed, so it stays instant across tens of thousands of profiles, and long lists and the relationship graph load in pieces."),
    ]),
    ("Using it", [
        ("Is it for novels or for tabletop games?", "Both. Writers get a manuscript editor, plot board and point-of-view tracking. Game masters get session notes, random generators, stat blocks and an initiative tracker. They share the same world, so use whichever half you need."),
        ("Can I work on a world with someone else?", "Yes, without a server. Each writer keeps their own copy and swaps small change packages through <strong>File → Co-writers</strong>, by hand or through a shared folder such as OneDrive or Dropbox. When you've both changed the same thing, LoreFoundry shows both so you can pick."),
        ("Can I use my own calendar?", "Yes: your own months, leap days, weekdays, eras and moons. You can keep several calendars side by side and convert dates between them."),
        ("Can I add my own kinds of thing?", "Any type you like, with its own fields, under <strong>World → Profile Types…</strong>. Plugins can add types, generators and exporters too."),
        ("Is it accessible?", "Under <strong>File → Settings → Accessibility</strong> you can scale the whole app up to 200%, switch to a dyslexia-friendly font with wider spacing, and use a high contrast theme that follows Windows. Every box and view has a name for screen readers, and every main command has a shortcut you can change."),
    ]),
    ("Help and the app itself", [
        ("Where's the manual?", "Press " + k("F1") + " in LoreFoundry for searchable help on every feature. The same help is on this site: <a href=\"help.html\">LoreFoundry help</a>."),
        ("Something went wrong. What should I send?", f"<a href=\"{ISSUES}\">Open an issue</a> describing what you did and what happened. If LoreFoundry crashed, the details are saved to <code>%AppData%\\LoreFoundry\\crash.log</code>; attaching that file helps a lot."),
        ("Is LoreFoundry open source?", f"No. LoreFoundry is proprietary software by DigitalSerpent, licensed under its <a href=\"{LICENSE}\">End User License Agreement</a>, which you accept the first time it runs. The public repository holds release builds only."),
        ("Who makes it?", "DigitalSerpent designs, builds and publishes LoreFoundry. <strong>Help → About LoreFoundry</strong> shows the version and the full credits."),
    ]),
]


def faq_html():
    out = []
    for gi, (group, qs) in enumerate(FAQ):
        slug = re.sub(r"[^a-z]+", "-", group.lower()).strip("-")
        items = "".join(
            f'<details id="{slug}-{i+1}"><summary>{html.escape(q)}</summary><div class="answer"><p>{a}</p></div></details>'
            for i, (q, a) in enumerate(qs))
        out.append(f'<section class="faq-group" id="{slug}"><h2><span class="node" aria-hidden="true"></span>{group}</h2>{items}</section>')
    return "\n".join(out)


faq_body = f"""
<section class="wrap page-head">
  <p class="kicker">FAQ</p>
  <h1>Questions people ask</h1>
  <p class="lede-sm">Short answers about installing LoreFoundry, where your work lives and what it can do. For step-by-step instructions, see the <a href="help.html">help</a>.</p>
</section>
<div class="wrap faq">
{faq_html()}
<p class="faq-more">Didn't find it? <a href="{ISSUES}">Ask on GitHub</a>.</p>
</div>
"""

# ----------------------------------------------------------------------------- help
INSTALL_TOPIC = {
    "id": "install", "group": "Getting started", "title": "Installing LoreFoundry",
    "summary": "Download, install, and what happens on first run.",
    "html": f"""<ol class="steps">
<li>Download <a href="{SETUP}"><code>LoreFoundry-win-Setup.exe</code></a> from the latest release and run it. It installs for your Windows account only, so it doesn't ask for administrator rights, and it adds Start menu and desktop shortcuts.</li>
<li>If Windows says it protected your PC, click <strong>More info</strong>, then <strong>Run anyway</strong>. LoreFoundry isn't code-signed yet, so this appears once; updates install without it.</li>
<li>The first time LoreFoundry starts, read and accept the <a href="{LICENSE}">license agreement</a>.</li>
<li>A short welcome tour shows you around and ends with buttons to create or open a world. Take it again any time from <strong>Help → Welcome Tour</strong>.</li>
</ol>
<p>For the portable version, unzip <a href="{PORTABLE}"><code>LoreFoundry-win-Portable.zip</code></a> into a folder you can write to and run <code>LoreFoundry.exe</code>.</p>
<h4>System requirements</h4>
<ul>
<li>Windows 10 or Windows 11, 64-bit (x64), and a few hundred MB of disk space. .NET is built in.</li>
<li>Profile pages, the dashboard and help use the Microsoft Edge WebView2 runtime, which comes with Windows 10 and 11.</li>
<li>An internet connection only for checking for updates.</li>
</ul>
<h4>Uninstalling</h4>
<p>Open <strong>Settings → Apps → Installed apps</strong>, find LoreFoundry and choose <strong>Uninstall</strong>. Your worlds are separate files, so uninstalling doesn't delete them.</p>""",
    "keywords": "install download setup portable zip smartscreen windows protected run anyway requirements uninstall remove",
}
TROUBLE_TOPIC = {
    "id": "problems", "group": "Reference", "title": "Reporting a problem",
    "summary": "What to send when something goes wrong.",
    "html": f"""<p>To report a problem or suggest something, <a href="{ISSUES}">open an issue on GitHub</a>. Say what you were doing, what you expected and what happened instead.</p>
<p>If LoreFoundry ever crashes, the details are saved to <code>%AppData%\\LoreFoundry\\crash.log</code>. Attaching that file helps a lot.</p>
<ul><li>Profiles open straight in the editor instead of as a page? The Microsoft Edge WebView2 runtime is missing or damaged. It comes with Windows 10 and 11, and can be reinstalled from Microsoft.</li></ul>""",
    "keywords": "bug crash log error problem issue report support webview2",
}


def topic_html(t):
    body = t.get("html") or to_html(t["body"])
    if t["id"] == "shortcuts":
        rows = "".join(f"<tr><td>{k(a)}</td><td>{html.escape(b)}</td></tr>" for a, b in SHORTCUTS)
        body += f'<table class="shortcuts"><thead><tr><th scope="col">Keys</th><th scope="col">Action</th></tr></thead><tbody>{rows}</tbody></table>'
    # Search matches the body too, like the app's own help search.
    words = " ".join([t["title"], t["summary"], t.get("keywords", ""), html.unescape(re.sub(r"<[^>]+>", " ", body))])
    words = re.sub(r"\s+", " ", words).lower()
    return f"""<article class="topic" id="{t['id']}" data-search="{html.escape(words)}">
  <header><p class="topic-group">{html.escape(t['group'])}</p><h2>{html.escape(t['title'])}</h2><p class="topic-summary">{html.escape(t['summary'])}</p></header>
  <div class="prose">{body}</div>
  <p class="topic-top"><a href="#help-top">Back to contents</a></p>
</article>"""


topics = list(TOPICS)
topics.insert(0, INSTALL_TOPIC)
topics.insert(next(i for i, t in enumerate(topics) if t["id"] == "about"), TROUBLE_TOPIC)
groups = []
for t in topics:
    if not groups or groups[-1][0] != t["group"]:
        groups.append((t["group"], []))
    groups[-1][1].append(t)
contents = "".join(
    f'<li><p class="label">{html.escape(g)}</p><ul>' + "".join(f'<li><a href="#{t["id"]}">{html.escape(t["title"])}</a></li>' for t in ts) + "</ul></li>"
    for g, ts in groups)

help_body = f"""
<section class="wrap page-head" id="help-top">
  <p class="kicker">Help</p>
  <h1>LoreFoundry help</h1>
  <p class="lede-sm">The same help you get by pressing {k("F1")} in the app, with installation and troubleshooting added. Menu commands are written like <strong>File → New World</strong>.</p>
  <div class="help-search">
    <label for="help-q" class="label">Search the help</label>
    <input id="help-q" type="search" placeholder="Try &ldquo;calendar&rdquo;, &ldquo;borders&rdquo; or &ldquo;backup&rdquo;" autocomplete="off">
    <p class="help-count" aria-live="polite"></p>
  </div>
</section>
<div class="wrap help-layout">
  <nav class="help-contents" aria-label="Help topics"><ol>{contents}</ol></nav>
  <div class="help-topics">
{"".join(topic_html(t) for t in topics)}
  <p class="help-none" hidden>No topic matches that. Try fewer words, or <a href="faq.html">check the FAQ</a>.</p>
  </div>
</div>
"""


notfound_body = f"""
<section class="wrap page-head lost">
  <p class="kicker">404</p>
  <h1>This page isn't in the record</h1>
  <p class="lede-sm">It may have moved, or never existed. Try the <a href="index.html">overview</a>, the <a href="help.html">help</a> or the <a href="faq.html">FAQ</a>.</p>
</section>
"""

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
os.makedirs(os.path.join(OUT, "screenshots"), exist_ok=True)
for f in ("style.css", "site.js"):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
for f in ("banner.png", "icon.png", "social-preview.png", "digitalserpent-mark.png"):
    shutil.copy(os.path.join(HERE, "..", "assets", f), os.path.join(OUT, "assets", f))
open(os.path.join(OUT, ".nojekyll"), "w").close()
DESC = "LoreFoundry is a Windows app by DigitalSerpent for organising the characters, places, factions and history of fictional worlds, and writing the stories set in them."
write("index.html", page("index.html", "LoreFoundry", DESC, index_body))
write("features.html", page("features.html", "Features", "Everything LoreFoundry does: profiles, timelines, maps, family trees, a manuscript editor, plot board, tabletop tools and world kits.", features_body))
write("gallery.html", page("gallery.html", "Screenshots", "Screenshots of LoreFoundry: the dashboard, profiles, timeline, maps, relationship graph, family trees, manuscript editor and more.", gallery_body))
write("faq.html", page("faq.html", "FAQ", "Answers to common questions about installing LoreFoundry, where your worlds are saved, updates, and what it can do.", faq_body))
write("help.html", page("help.html", "Help", "LoreFoundry help: installing, building a world, timelines and maps, writing, world kits, sharing and keyboard shortcuts.", help_body))
write("404.html", page("404.html", "Not found", DESC, notfound_body).replace('href="', 'href="/lorefoundry-releases/').replace('href="/lorefoundry-releases/http', 'href="http').replace('href="/lorefoundry-releases/#', 'href="#').replace('src="assets', 'src="/lorefoundry-releases/assets').replace('src="site.js', 'src="/lorefoundry-releases/site.js'))
print("built", len(topics), "help topics,", len(SHOTS), "screenshots,", sum(len(q) for _, q in FAQ), "questions")
