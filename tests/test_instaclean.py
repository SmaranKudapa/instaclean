"""Runs instaclean.user.js against mock Instagram pages. No network access needed.

    pip install playwright
    python -m playwright install chromium
    python tests/test_instaclean.py
"""
import os
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = open(os.path.join(HERE, "..", "instaclean.user.js")).read()
CHROME = os.environ.get("CHROME_PATH")  # optional: use an installed Chrome

NAV = """<nav><div class="tabbar">
  <div><a href="/" id="nav-home"><svg aria-label="Home"></svg></a></div>
  <div><a href="/explore/" id="nav-explore"><svg aria-label="Search"></svg></a></div>
  <div><div><a href="/reels/" id="nav-reels"><svg aria-label="Reels"></svg></a></div></div>
  <div><a href="/direct/inbox/" id="nav-dm"><svg aria-label="Messages"></svg></a></div>
  <div><a href="/smaran/" id="nav-profile"><img alt="smaran's profile picture"></a></div>
</div></nav>"""

TOPBAR = """<header id="topbar"><svg aria-label="Instagram"></svg>
<a href="/notifications/" aria-label="Notifications">heart</a></header>"""

HOME = f"""<!doctype html><html><head><meta name="apple-itunes-app" content="app-id=389801252"></head>
<body>{TOPBAR}<main><div id="col">
<div id="tray-wrap" style="overflow-x:auto"><div><div id="tray" style="display:flex">
  <div id="bubble-me"><div role="button"><canvas></canvas><span>Your story</span></div></div>
  <div id="bubble-alice"><div role="button" aria-label="Story by alice, not seen"><canvas></canvas><span>alice</span></div></div>
  <div id="bubble-bob"><a href="/stories/bob/"><span>bob</span></a></div>
</div></div></div>
<div id="feed">
  <article id="post-photo"><header><a href="/alice/">alice</a><span>2h</span></header><a href="/alice/"><canvas></canvas></a><a href="/p/ABC/">photo</a>
    <span>caption <a href="/explore/tags/sunset/" id="caption-tag">#sunset</a></span></article>
  <article id="post-reel"><a href="/reel/XYZ/">reel</a></article>
  <article id="post-suggested"><header><a href="/dave/">dave</a><span>Suggested for you</span><button>Follow</button></header><a href="/p/S1/">s</a></article>
  <article id="post-ad"><header><a href="/brand/">brand</a><span>Sponsored</span></header><a href="/p/AD/">ad</a></article>
  <div id="caughtup"><div><svg></svg><span>You're all caught up</span><span>You've seen all new posts from the past 3 days.</span></div></div>
  <div id="sugg-heading"><span>Suggested Posts</span></div>
  <article id="post-after"><header><a href="/eve/">eve</a></header><a href="/p/E1/">e</a></article>
  <div id="loader">loading…</div>
</div>
<div id="suggested"><ul><li id="sug-reel"><a href="/reel/QQQ/"><img></a></li></ul></div>
<a href="/stories/bob/" id="story-link-in-text">bob story</a>
<a href="/stories/smaran/" id="own-story-link">my story</a>
</div></main>{NAV}</body></html>"""

EXPLORE = f"""<!doctype html><html><body><main>
<div id="search-wrap"><input type="search" placeholder="Search"><div id="results"><ul>
  <li id="res-account"><a href="/carol/"><img>carol</a></li>
  <li id="res-tag"><a href="/explore/tags/cats/"><svg></svg>#cats</a></li>
  <li id="res-place"><a href="/explore/locations/123/berkeley/"><svg></svg>Berkeley</a></li>
  <li id="res-keyword"><a href="/explore/search/keyword/?q=cats"><svg></svg>cats</a></li>
</ul></div></div>
<div id="grid"><div class="row"><a href="/p/1/">1</a><a href="/reel/2/">2</a></div></div>
</main>{NAV}</body></html>"""

PROFILE = f"""<!doctype html><html><body><main><header>alice
  <div><a href="https://www.threads.com/@alice" id="threads"><svg aria-label="Threads"></svg></a></div></header>
<div role="tablist"><a role="tab" href="/alice/" id="tab-posts">Posts</a>
<a role="tab" href="/alice/reels/" id="tab-reels">Reels</a>
<a role="tab" href="/alice/tagged/" id="tab-tagged">Tagged</a></div>
<div id="highlights"><ul><li><a href="/stories/highlights/1/" id="hl">Trip</a></li></ul></div>
</main>{NAV}</body></html>"""


def handler(route):
    url = route.request.url
    path = url.split("instagram.com", 1)[1].split("?")[0].split("#")[0]
    if path.startswith("/explore"):
        body = EXPLORE
    elif path.startswith("/alice/"):
        body = PROFILE
    else:
        body = HOME
    route.fulfill(status=200, content_type="text/html", body=body)


fails = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


HIDDEN_JS = """e => {
  for (let n = e; n; n = n.parentElement) {
    if (getComputedStyle(n).display === 'none') return true;
  }
  return false;
}"""


def hidden(page, sel):
    return page.eval_on_selector(sel, HIDDEN_JS)


def set_settings(page, obj):
    import json
    page.evaluate(f"localStorage.setItem('instaclean:settings', {json.dumps(json.dumps(obj))})")


with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"]) if CHROME else p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844})
    ctx.route("https://www.instagram.com/**", handler)
    ctx.grant_permissions(["clipboard-read", "clipboard-write"], origin="https://www.instagram.com")
    ctx.add_init_script(SCRIPT)
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))

    # --- defaults -----------------------------------------------------------
    page.goto("https://www.instagram.com/")
    page.wait_for_timeout(500)
    check("Reels nav hidden", hidden(page, "#nav-reels"))
    check("Explore nav visible", not hidden(page, "#nav-explore"))
    check("reel post hidden", hidden(page, "#post-reel"))
    check("photo post visible", not hidden(page, "#post-photo"))
    check("suggested reel tile hidden", hidden(page, "#sug-reel"))
    check("caption hashtag visible", not hidden(page, "#caption-tag"))
    check("app banner meta removed", page.evaluate("document.querySelectorAll('meta[name=apple-itunes-app]').length") == 0)
    check("stories visible by default", not hidden(page, "#bubble-alice"))
    check("suggested shown by default", not hidden(page, "#post-suggested"))
    check("caught-up shown by default", not hidden(page, "#caughtup"))
    check("username detected", page.evaluate("localStorage.getItem('instaclean:me')") == "smaran")

    # --- settings button in the bottom bar ------------------------------------
    check("nav gear in bottom bar", page.locator("#instaclean-navgear").is_visible())
    check("nav gear sits where Reels was", page.evaluate(
        "document.getElementById('instaclean-navgear').previousElementSibling.contains(document.getElementById('nav-reels'))"))
    check("floating gear hidden when nav gear exists", not page.locator("#instaclean-gear").is_visible())
    page.click("#instaclean-navgear")
    check("nav gear opens settings", page.locator("#instaclean-panel").is_visible())

    # --- suggested posts & caught-up ------------------------------------------
    page.click('#instaclean-panel .ic-row[data-key="hideSuggested"]')
    page.wait_for_timeout(150)
    check("suggested post hidden", hidden(page, "#post-suggested"))
    check("ad hidden", hidden(page, "#post-ad"))
    check("caught-up hidden", hidden(page, "#caughtup"))
    check("'Suggested Posts' heading hidden", hidden(page, "#sugg-heading"))
    check("posts after caught-up hidden", hidden(page, "#post-after"))
    check("loader after caught-up hidden", hidden(page, "#loader"))
    check("followed post still visible", not hidden(page, "#post-photo"))
    page.click('#instaclean-panel .ic-row[data-key="hideSuggested"]')
    page.wait_for_timeout(100)
    check("caught-up back when switched off", not hidden(page, "#caughtup"))

    # --- home feed off ---------------------------------------------------------
    page.click('#instaclean-panel .ic-row[data-key="hideFeed"]')
    page.wait_for_timeout(150)
    check("feed off: followed posts hidden", hidden(page, "#post-photo"))
    check("feed off: caught-up hidden", hidden(page, "#caughtup"))
    check("feed off: suggested heading hidden", hidden(page, "#sugg-heading"))
    check("feed off: loader hidden", hidden(page, "#loader"))
    check("feed off: note visible", page.locator("#instaclean-feed-note").is_visible())
    check("feed off: note text", page.inner_text("#instaclean-feed-note").strip() == "Home feed is off ⚙️")
    check("feed off: stories row kept", not hidden(page, "#bubble-alice"))
    check("feed off: top bar kept", not hidden(page, "#topbar"))
    page.click('#instaclean-panel .ic-row[data-key="hideFeed"]')
    page.wait_for_timeout(100)
    check("feed back on", not hidden(page, "#post-photo") and not page.locator("#instaclean-feed-note").is_visible())

    # --- stories off: others hidden, yours kept --------------------------------
    page.click('#instaclean-panel .ic-row[data-key="hideStories"]')
    page.wait_for_timeout(150)
    check("stories off: alice hidden", hidden(page, "#bubble-alice"))
    check("stories off: bob hidden", hidden(page, "#bubble-bob"))
    check("stories off: 'Your story' kept", not hidden(page, "#bubble-me"))
    # Instagram re-renders the row: still consistent on a second pass
    page.evaluate("""() => { const t = document.getElementById('tray');
        const li = document.createElement('div'); li.id = 'bubble-carl';
        li.innerHTML = '<a href="/stories/carl/" aria-label="Story by carl">carl</a>'; t.appendChild(li); }""")
    page.wait_for_timeout(200)
    check("stories off: new bubble hidden", hidden(page, "#bubble-carl"))
    check("stories off: 'Your story' still kept", not hidden(page, "#bubble-me"))
    page.click("#instaclean-panel .ic-debug")
    page.wait_for_timeout(300)
    dbg = page.evaluate("navigator.clipboard.readText()")
    check("debug info copied", "== stories row ==" in dbg and "Story by USER" in dbg and "alice" not in dbg)
    page.evaluate("document.body.dispatchEvent(new MouseEvent('click', {bubbles:true}))")
    check("panel closes on outside tap", not page.locator("#instaclean-panel").is_visible())

    page.eval_on_selector("#story-link-in-text", "e => e.removeAttribute('data-ic-hide')")
    page.click("#story-link-in-text", force=True)
    page.wait_for_timeout(300)
    check("other story link blocked", page.url.rstrip("/") == "https://www.instagram.com")
    page.click("#own-story-link", force=True)
    page.wait_for_timeout(500)
    check("own story link allowed", "/stories/smaran" in page.url)

    # --- reels URLs ------------------------------------------------------------
    page.goto("https://www.instagram.com/reel/XYZ/")
    page.wait_for_timeout(700)
    check("direct /reel/ visit redirects home", page.url == "https://www.instagram.com/")
    check("toast after redirect", "Reels are off" in page.inner_text("#instaclean-toast"))
    page.evaluate("history.pushState({}, '', '/reels/')")
    page.wait_for_timeout(900)
    check("pushState to /reels/ redirects home", page.url == "https://www.instagram.com/")

    # --- no flash when switching tabs (checked in the very next frame) ---------
    set_settings(page, {"hideFeed": True})
    page.goto("https://www.instagram.com/direct/inbox/")
    page.wait_for_timeout(400)
    first_frame = page.evaluate("""() => new Promise(resolve => {
        history.pushState({}, '', '/explore/');
        const main = document.querySelector('main');
        main.innerHTML = '<input type="search"><div id="g2"><div><a id="tile-p" href="/p/9/">p</a><a id="tile-r" href="/reel/8/">r</a></div></div>';
        requestAnimationFrame(() => {
          const shown = id => getComputedStyle(document.getElementById(id)).display !== 'none'
              && !document.getElementById(id).closest('[data-ic-hide~="explore"]');
          resolve({p: shown('tile-p'), r: shown('tile-r'), page: document.documentElement.getAttribute('data-ic-page')});
        });
    })""")
    check("tab switch to Search: page type updated before paint", first_frame["page"] == "explore")
    check("tab switch to Search: grid never painted", not first_frame["p"] and not first_frame["r"])
    first_frame = page.evaluate("""() => new Promise(resolve => {
        history.pushState({}, '', '/');
        const main = document.querySelector('main');
        main.innerHTML = '<div><div id="f2"><article id="a1"><header><a href="/x/">x</a></header><a href="/p/1/">1</a></article><article id="a2"><a href="/reel/2/">r</a></article></div></div>';
        requestAnimationFrame(() => resolve({
          a1: getComputedStyle(document.getElementById('a1')).display,
          a2: getComputedStyle(document.getElementById('a2')).display}));
    })""")
    check("tab switch to Home (feed off): posts never painted", first_frame["a1"] == "none" and first_frame["a2"] == "none")
    set_settings(page, {})
    page.goto("https://www.instagram.com/direct/inbox/")
    page.wait_for_timeout(400)
    first_frame = page.evaluate("""() => new Promise(resolve => {
        history.pushState({}, '', '/');
        const main = document.querySelector('main');
        main.innerHTML = '<div><div><article id="b1"><header><a href="/x/">x</a></header><a href="/p/1/">1</a></article><article id="b2"><a href="/reel/2/">r</a></article></div></div>';
        requestAnimationFrame(() => resolve({
          b1: getComputedStyle(document.getElementById('b1')).display,
          b2: getComputedStyle(document.getElementById('b2')).display}));
    })""")
    check("tab switch to Home: Reel post never painted", first_frame["b2"] == "none")
    check("tab switch to Home: normal post shown", first_frame["b1"] != "none")
    set_settings(page, {"hideStories": True})

    # --- explore / search ---------------------------------------------------------
    page.goto("https://www.instagram.com/explore/")
    page.wait_for_timeout(500)
    check("explore: grid hidden", hidden(page, "#grid"))
    check("explore: search input visible", not hidden(page, "input"))
    check("explore: account result visible", not hidden(page, "#res-account"))
    check("explore: hashtag result hidden", hidden(page, "#res-tag"))
    check("explore: place result hidden", hidden(page, "#res-place"))
    check("explore: keyword result hidden", hidden(page, "#res-keyword"))

    # --- profile ---------------------------------------------------------------------
    page.goto("https://www.instagram.com/alice/")
    page.wait_for_timeout(500)
    check("profile: Reels tab hidden", hidden(page, "#tab-reels"))
    check("profile: Posts tab visible", not hidden(page, "#tab-posts"))
    check("profile: Threads icon hidden", hidden(page, "#threads"))
    check("profile: highlights hidden (stories off)", hidden(page, "#hl"))
    page.goto("https://www.instagram.com/alice/reels/")
    page.wait_for_timeout(700)
    check("profile /reels/ redirects to profile", page.url == "https://www.instagram.com/alice/")

    # --- switching Reels blocking off ------------------------------------------------
    set_settings(page, {"hideReels": False})
    page.goto("https://www.instagram.com/")
    page.wait_for_timeout(500)
    check("reels allowed: reel post visible", not hidden(page, "#post-reel"))
    check("reels allowed: nav Reels visible", not hidden(page, "#nav-reels"))

    # --- #instaclean opens settings --------------------------------------------------
    set_settings(page, {})
    page.goto("https://www.instagram.com/#instaclean")
    page.wait_for_timeout(400)
    check("#instaclean opens settings", page.locator("#instaclean-panel").is_visible())

    if os.environ.get("SCREENSHOT"):
        page.screenshot(path=os.environ["SCREENSHOT"])
    check("no page errors", not errors)
    if errors:
        print(errors)
    b.close()

print(f"\n{len(fails)} failures")
sys.exit(1 if fails else 0)
