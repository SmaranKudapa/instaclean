"""Runs instaclean.user.js against mock Instagram pages. No network access needed."""
import sys
from playwright.sync_api import sync_playwright

import os
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = open(os.path.join(HERE, "..", "instaclean.user.js")).read()
CHROME = os.environ.get("CHROME_PATH")  # optional: use an installed Chrome

NAV = '''<nav><div class="tabbar">
  <div><a href="/" id="nav-home"><svg aria-label="Home"></svg></a></div>
  <div><a href="/explore/" id="nav-explore"><svg aria-label="Search"></svg></a></div>
  <div><div><a href="/reels/" id="nav-reels"><svg aria-label="Reels"></svg></a></div></div>
  <div><a href="/direct/inbox/" id="nav-dm"><svg aria-label="Messages"></svg></a></div>
</div></nav>'''

HOME = f'''<!doctype html><html><head><meta name="apple-itunes-app" content="app-id=389801252"></head><body><main>
<div id="tray-wrap"><ul id="tray">
  <li><button aria-label="Your story">me</button></li>
  <li><a href="/stories/alice/" aria-label="Story by alice, not seen">alice</a></li>
</ul></div>
<article id="post-photo"><header><a href="/alice/">alice</a><span>2h</span></header><a href="/alice/"><canvas></canvas></a><a href="/p/ABC/">photo</a>
  <span>caption <a href="/explore/tags/sunset/" id="caption-tag">#sunset</a></span></article>
<article id="post-reel"><a href="/reel/XYZ/">reel</a></article>
<article id="post-suggested"><header><a href="/dave/">dave</a><span>Suggested for you</span><button>Follow</button></header><a href="/p/S1/">s</a></article>
<article id="post-ad"><header><a href="/brand/">brand</a><span>Sponsored</span></header><a href="/p/AD/">ad</a></article>
<div id="suggested"><ul><li id="sug-reel"><a href="/reel/QQQ/"><img></a></li></ul></div>
<a href="/stories/bob/" id="story-link-in-text">bob story</a>
</main>{NAV}</body></html>'''

EXPLORE = f'''<!doctype html><html><body><main>
<div id="search-wrap"><input type="search" placeholder="Search"><div id="results"><ul>
  <li id="res-account"><a href="/carol/"><img>carol</a></li>
  <li id="res-tag"><a href="/explore/tags/cats/"><svg></svg>#cats</a></li>
  <li id="res-place"><a href="/explore/locations/123/berkeley/"><svg></svg>Berkeley</a></li>
  <li id="res-keyword"><a href="/explore/search/keyword/?q=cats"><svg></svg>cats</a></li>
</ul></div></div>
<div id="grid"><div class="row"><a href="/p/1/">1</a><a href="/reel/2/">2</a></div></div>
</main>{NAV}</body></html>'''

PROFILE = f'''<!doctype html><html><body><main><header>alice</header>
<div role="tablist"><a role="tab" href="/alice/" id="tab-posts">Posts</a>
<a role="tab" href="/alice/reels/" id="tab-reels">Reels</a>
<a role="tab" href="/alice/tagged/" id="tab-tagged">Tagged</a></div>
<div id="highlights"><ul><li><a href="/stories/highlights/1/" id="hl">Trip</a></li></ul></div>
</main>{NAV}</body></html>'''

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
    if not cond: fails.append(name)

def hidden(page, sel):
    return page.eval_on_selector(sel, "e => getComputedStyle(e).display === 'none' || e.closest('[data-ic-hide]') && getComputedStyle(e.closest('[data-ic-hide]')).display === 'none' || e.offsetParent === null")

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"]) if CHROME else p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844})
    ctx.route("https://www.instagram.com/**", handler)
    ctx.add_init_script(SCRIPT)
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))

    page.goto("https://www.instagram.com/")
    page.wait_for_timeout(500)
    check("home: Reels nav hidden", hidden(page, "#nav-reels"))
    check("home: Explore nav visible", not hidden(page, "#nav-explore"))
    check("home: reel post hidden", hidden(page, "#post-reel"))
    check("home: photo post visible", not hidden(page, "#post-photo"))
    check("home: suggested reel tile hidden", hidden(page, "#sug-reel"))
    check("home: caption hashtag visible", not hidden(page, "#caption-tag"))
    check("home: stories visible by default", not hidden(page, "#tray"))
    check("home: app banner meta removed", page.evaluate("document.querySelectorAll('meta[name=apple-itunes-app]').length") == 0)
    check("home: gear exists", page.locator("#instaclean-gear").is_visible())

    check("home: suggested shown by default", not hidden(page, "#post-suggested"))
    page.click("#instaclean-gear")
    page.click('#instaclean-panel .ic-row[data-key="hideSuggested"]')
    page.wait_for_timeout(100)
    check("suggested post hidden", hidden(page, "#post-suggested"))
    check("ad hidden", hidden(page, "#post-ad"))
    check("followed post still visible", not hidden(page, "#post-photo"))
    page.click('#instaclean-panel .ic-row[data-key="hideFeed"]')
    page.wait_for_timeout(100)
    check("home feed off hides followed posts", hidden(page, "#post-photo"))
    check("home feed off shows note", page.locator("#instaclean-feed-note").is_visible())
    check("home feed off keeps stories", not hidden(page, "#tray"))
    page.click('#instaclean-panel .ic-row[data-key="hideFeed"]')
    page.wait_for_timeout(100)
    check("home feed back on", not hidden(page, "#post-photo") and not page.locator("#instaclean-feed-note").is_visible())
    page.evaluate("document.body.dispatchEvent(new MouseEvent('click', {bubbles:true}))")

    # Toggle stories off via panel
    page.click("#instaclean-gear")
    check("panel opens", page.locator("#instaclean-panel").is_visible())
    page.click('#instaclean-panel .ic-row[data-key="hideStories"]')
    page.wait_for_timeout(100)
    check("stories hidden after toggle", hidden(page, "#tray"))
    check("stories setting saved", '"hideStories":true' in page.evaluate("localStorage.getItem('instaclean:settings')"))
    page.evaluate("document.body.dispatchEvent(new MouseEvent('click', {bubbles:true}))")
    check("panel closes on outside tap", not page.locator("#instaclean-panel").is_visible())

    # Story link blocked when stories off
    page.evaluate("document.getElementById('story-link-in-text').style.display='block'")
    page.eval_on_selector("#story-link-in-text", "e => e.removeAttribute('data-ic-hide')")
    page.click("#story-link-in-text", force=True)
    page.wait_for_timeout(300)
    check("story link click blocked", page.url.rstrip("/") == "https://www.instagram.com")

    # Direct visit to a reel redirects home
    page.goto("https://www.instagram.com/reel/XYZ/")
    page.wait_for_timeout(700)
    check("direct /reel/ visit redirects home", page.url == "https://www.instagram.com/")
    check("toast shown after redirect", "Reels are off" in page.inner_text("#instaclean-toast"))

    # SPA navigation via pushState to /reels/
    page.evaluate("history.pushState({}, '', '/reels/')")
    page.wait_for_timeout(900)
    check("pushState to /reels/ redirects home", page.url == "https://www.instagram.com/")

    # Explore page
    page.goto("https://www.instagram.com/explore/")
    page.wait_for_timeout(500)
    check("explore: grid hidden", hidden(page, "#grid"))
    check("explore: search input visible", not hidden(page, "input"))
    check("explore: account result visible", not hidden(page, "#res-account"))
    check("explore: hashtag result hidden", hidden(page, "#res-tag"))
    check("explore: place result hidden", hidden(page, "#res-place"))
    check("explore: keyword result hidden", hidden(page, "#res-keyword"))

    # Profile
    page.goto("https://www.instagram.com/alice/")
    page.wait_for_timeout(500)
    check("profile: Reels tab hidden", hidden(page, "#tab-reels"))
    check("profile: Posts tab visible", not hidden(page, "#tab-posts"))
    check("profile: highlights hidden (stories off)", hidden(page, "#hl"))
    page.goto("https://www.instagram.com/alice/reels/")
    page.wait_for_timeout(700)
    check("profile /reels/ redirects to profile", page.url == "https://www.instagram.com/alice/")

    # Turn Reels blocking off -> reels allowed
    page.evaluate("localStorage.setItem('instaclean:settings', JSON.stringify({hideReels:false}))")
    page.goto("https://www.instagram.com/")
    page.wait_for_timeout(500)
    check("reels off-switch: reel post visible", not hidden(page, "#post-reel"))
    check("reels off-switch: nav Reels visible", not hidden(page, "#nav-reels"))

    # Hidden gear + #instaclean restores it
    page.evaluate("localStorage.setItem('instaclean:settings', JSON.stringify({showGear:false}))")
    page.goto("https://www.instagram.com/")
    page.wait_for_timeout(300)
    check("gear can be hidden", not page.locator("#instaclean-gear").is_visible())
    page.goto("https://www.instagram.com/#instaclean")
    page.wait_for_timeout(400)
    check("#instaclean reopens settings", page.locator("#instaclean-panel").is_visible() and page.locator("#instaclean-gear").is_visible())

    check("no page errors", not errors)
    if errors: print(errors)
    b.close()

print(f"\n{len(fails)} failures")
sys.exit(1 if fails else 0)
