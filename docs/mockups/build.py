"""Builds the illustration images in docs/images/ for the README.

These are original, simplified mockups (made-up accounts, generic icons),
not screenshots of Instagram.

    pip install playwright && python -m playwright install chromium
    python docs/mockups/build.py
"""
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "images")
CHROME = os.environ.get("CHROME_PATH")

# ---------------------------------------------------------------- icons ----
def icon(name, size=22):
    paths = {
        "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
        "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
        "reels": '<rect x="3" y="3" width="18" height="18" rx="5"/><path d="M3 8h18M8 3l3 5M14 3l3 5"/><path d="M10 12l5 3-5 3z" fill="currentColor"/>',
        "send": '<path d="M21 3L3 10l7 3 3 7z"/><path d="M10 13l11-10"/>',
        "heart": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
        "plus": '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8v8M8 12h8"/>',
        "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3H9a1.6 1.6 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8V9a1.6 1.6 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1z"/>',
        "play": '<path d="M8 5l11 7-11 7z" fill="currentColor"/>',
        "hash": '<path d="M5 9h14M5 15h14M10 4L8 20M16 4l-2 16"/>',
        "pin": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
        "at": '<circle cx="12" cy="12" r="4"/><path d="M16 12v1.5a2.5 2.5 0 0 0 5 0V12a9 9 0 1 0-4 7.5"/>',
        "grid": '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/>',
        "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
        "x": '<path d="M6 6l12 12M18 6L6 18"/>',
        "check": '<path d="M5 12l5 5 9-10"/>',
    }
    return (f'<svg class="i" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</svg>')

PALETTE = ["#f4a261", "#2a9d8f", "#e76f51", "#8ab17d", "#6d6875", "#e9c46a", "#457b9d", "#b5838d"]

def avatar(i, size=34):
    c = PALETTE[i % len(PALETTE)]
    return f'<div class="av" style="width:{size}px;height:{size}px;background:{c}"></div>'

def art(i, h=210):
    a, b = PALETTE[i % 8], PALETTE[(i + 3) % 8]
    return (f'<div class="art" style="height:{h}px;background:linear-gradient(135deg,{a},{b})">'
            f'<div class="hill"></div><div class="sun"></div></div>')

def blocked(inner, label):
    return f'<div class="blk">{inner}<div class="chip">{icon("x",11)} {label}</div></div>'

# ------------------------------------------------------------- pieces ----
def topbar(title="Home", right=True):
    r = f'<span class="tb-r">{icon("plus")}{icon("heart")}</span>' if right else ""
    return f'<div class="topbar"><b>{title}</b>{r}</div>'

def stories(people, hide_others=False, show_hidden=False):
    out = []
    for i, (name, own) in enumerate(people):
        ring = "" if own else " ring"
        plus = '<span class="plus">+</span>' if own else ""
        bubble = f'<div class="sb"><div class="sr{ring}">{avatar(i+1,46)}{plus}</div><span>{name}</span></div>'
        if not own and hide_others:
            if show_hidden:
                bubble = f'<div class="blk tight">{bubble}</div>'
            else:
                continue
        out.append(bubble)
    row = '<div class="stories">' + "".join(out) + "</div>"
    if hide_others and show_hidden:
        row = f'<div class="relchip">{row}<div class="chip c2">{icon("x",11)} Stories</div></div>'
    return row

def post(i, name, kind="photo", h=170):
    extra = ""
    if kind == "reel":
        extra = f'<div class="badge">{icon("play",12)} Reel</div><div class="playbig">{icon("play",34)}</div>'
    head_right = '<span class="follow">Follow</span>' if kind in ("suggested", "ad") else '<span class="dots">···</span>'
    sub = {"suggested": "Suggested for you", "ad": "Sponsored"}.get(kind, "")
    sub_html = f'<small>{sub}</small>' if sub else ""
    return (f'<div class="post"><div class="ph">{avatar(i,28)}<div class="pn"><b>{name}</b>{sub_html}</div>{head_right}</div>'
            f'<div class="pmedia">{art(i,h)}{extra}</div>'
            f'<div class="pa">{icon("heart",18)}{icon("send",18)}</div></div>')

def caught_up():
    return ('<div class="caught"><div class="ccheck">' + icon("check", 18) + '</div><b>You\'re all caught up</b>'
            '<small>You\'ve seen all new posts</small></div><div class="sugh">Suggested posts</div>')

def bottombar(middle="reels", show_hidden=False):
    if middle == "reels":
        mid = f'<span class="nb">{icon("reels",24)}</span>'
        if show_hidden:
            mid = f'<span class="nb blk tight round">{icon("reels",24)}</span>'
    else:
        mid = f'<span class="nb gear">{icon("gear",24)}</span>'
    return (f'<div class="bottombar"><span class="nb">{icon("home",24)}</span><span class="nb">{icon("search",24)}</span>'
            f'{mid}<span class="nb">{icon("send",24)}</span><span class="nb">{avatar(0,24)}</span></div>')

def phone(label, body, bar, kind):
    return (f'<div class="col"><div class="label {kind}">{label}</div><div class="phone"><div class="notch"></div>'
            f'<div class="screen"><div class="scroll">{body}</div>{bar}</div></div></div>')

def figure(title, subtitle, phones):
    return f'<div class="fig"><div class="fh"><h1>{title}</h1><p>{subtitle}</p></div><div class="row">{"".join(phones)}</div></div>'

PEOPLE = [("Your story", True), ("maya.k", False), ("dev_r", False), ("lena", False), ("omar", False)]

# ------------------------------------------------------------- scenes ----
def home():
    before = (topbar() + stories(PEOPLE, hide_others=True, show_hidden=True)
              + post(1, "maya.k")
              + blocked(post(2, "clips.daily", "reel"), "Reels")
              + blocked(post(3, "random.page", "suggested"), "Suggested posts"))
    after = topbar() + stories(PEOPLE, hide_others=True) + post(1, "maya.k") + post(5, "dev_r")
    return figure("Home", "Reels, suggested posts and other people's stories are removed. Your story and posts from people you follow stay.",
                  [phone("Without Instaclean", before, bottombar("reels", True), "bad"),
                   phone("With Instaclean", after, bottombar("gear"), "good")])

def feed_off():
    before = (topbar() + stories(PEOPLE) + post(1, "maya.k", h=120)
              + blocked(caught_up() + post(4, "random.page", "suggested", h=90), "Endless suggested posts"))
    note = '<div class="note">Home feed is off ⚙️</div>'
    after = topbar() + stories(PEOPLE) + note
    return figure("Home feed off", "Optional switch: no posts on Home at all. No “caught up” screen, no suggested posts, nothing loading in the background.",
                  [phone("Without Instaclean", before, bottombar("reels", True), "bad"),
                   phone("With “Hide home feed” on", after, bottombar("gear"), "good")])

def search():
    sbar = f'<div class="sbar">{icon("search",16)}<span>cats</span></div>'
    acct = lambda i, n, sub: f'<div class="res">{avatar(i,36)}<div class="pn"><b>{n}</b><small>{sub}</small></div></div>'
    tagr = lambda ic, n, sub: f'<div class="res"><div class="ri">{icon(ic,18)}</div><div class="pn"><b>{n}</b><small>{sub}</small></div></div>'
    accounts = acct(2, "cats.of.berkeley", "Cat photos · 12k followers") + acct(6, "catcafe_sf", "Cafe")
    junk = tagr("hash", "#cats", "Hashtag · reels and posts") + tagr("pin", "Cat Town", "Place") + tagr("search", "cats", "See all results")
    tiles = "".join(
        f'<div class="tile">{art(i,92)}' + (f'<div class="tplay">{icon("play",14)}</div>' if i % 2 == 0 else "") + "</div>"
        for i in range(9))
    grid = f'<div class="grid">{tiles}</div>'
    before = sbar + accounts + blocked(junk, "Hashtags, places, keyword results") + blocked(grid, "Explore grid (mostly Reels)")
    after = sbar + accounts + '<div class="empty-hint">Only accounts. No grid to scroll.</div>'
    return figure("Search", "Search still finds people. The Explore grid and the results that lead to Reels are gone.",
                  [phone("Without Instaclean", before, bottombar("reels", True), "bad"),
                   phone("With Instaclean", after, bottombar("gear"), "good")])

def profile(threads_hidden):
    def body(show_hidden):
        threads = f'<span class="threads">{icon("at",14)}</span>'
        if show_hidden:
            threads = f'<span class="blk tight round inline">{threads}</span>'
        elif threads_hidden:
            threads = ""
        head = (f'<div class="prof">{avatar(3,72)}<div class="stats"><div><b>48</b><small>posts</small></div>'
                f'<div><b>612</b><small>followers</small></div><div><b>530</b><small>following</small></div></div></div>'
                f'<div class="pname"><b>Lena Ortiz</b>{threads}</div><div class="bio">photos, coffee, bay area</div>')
        hl = '<div class="hls">' + "".join(f'<div class="sb"><div class="sr">{avatar(i+2,46)}</div><span>{n}</span></div>'
                                           for i, n in enumerate(["Trips", "Food", "2026"])) + "</div>"
        if show_hidden:
            hl = blocked(hl, "Highlights (with Hide Stories)")
        elif threads_hidden:
            hl = ""
        tabs_items = [("grid", True), ("reels", False), ("tag", False)]
        tabs = '<div class="tabs">'
        for ic, active in tabs_items:
            t = f'<span class="tab{" on" if active else ""}">{icon(ic,20)}</span>'
            if ic == "reels":
                if show_hidden:
                    t = f'<span class="tab blk tight">{icon(ic,20)}</span>'
                elif threads_hidden:
                    continue
            tabs += t
        tabs += "</div>"
        grid = '<div class="grid">' + "".join(f'<div class="tile">{art(i+4,92)}</div>' for i in range(6)) + "</div>"
        return topbar("lena.o", right=False) + head + hl + tabs + grid
    return figure("Profiles", "The Reels tab and the Threads badge are removed. With Hide Stories on, highlights go too.",
                  [phone("Without Instaclean", body(True), bottombar("reels", True), "bad"),
                   phone("With Instaclean", body(False), bottombar("gear"), "good")])

def settings():
    rows = [("Hide Reels", "Reels tab, Reels in your feed and Reels links", True),
            ("Hide Stories", "Other people's stories and highlights. Your story stays", True),
            ("Hide Explore grid", "Search still works, the grid below it is hidden", True),
            ("Hide home feed", "No posts on Home. Stories, DMs, search and profiles still work", False),
            ("Hide suggested posts & ads", "Home only shows posts from people you follow", True),
            ("Accounts-only search", "No hashtags, places or keyword results", True)]
    panel = '<div class="panel"><div class="phead"><b>Instaclean</b><span>×</span></div>'
    for name, desc, on in rows:
        panel += (f'<div class="prow"><div><b>{name}</b><small>{desc}</small></div>'
                  f'<span class="sw{" on" if on else ""}"><i></i></span></div>')
    panel += '<div class="pfoot"><span>v1.2 · GitHub</span><span>Copy debug info</span></div></div>'
    body = topbar() + stories(PEOPLE, hide_others=True) + post(1, "maya.k") + '<div class="dim"></div>' + panel
    tap = '<div class="tap">Tap ⚙️</div>'
    return figure("Settings", "The ⚙️ button takes the Reels spot in the bottom bar. Every switch applies instantly.",
                  [phone("", body + tap, bottombar("gear"), "none")])

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0d1117;font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#e6edf3}
.fig{padding:28px 30px 34px;display:inline-block}
.fh{max-width:640px;margin-bottom:18px}
.fh h1{font-size:26px;letter-spacing:-.3px}
.fh p{font-size:14px;color:#9aa4ae;margin-top:6px;line-height:1.4}
.row{display:flex;gap:34px;align-items:flex-start}
.col{display:flex;flex-direction:column;align-items:center;gap:10px}
.label{font-size:13px;font-weight:700;padding:5px 12px;border-radius:999px}
.label.bad{background:#3b1d22;color:#ff8f8f}.label.good{background:#16332a;color:#6ee7b7}.label.none{display:none}
.phone{width:300px;height:620px;border-radius:44px;background:#000;padding:10px;box-shadow:0 0 0 2px #30363d,0 20px 50px rgba(0,0,0,.5);position:relative}
.notch{position:absolute;top:18px;left:50%;transform:translateX(-50%);width:84px;height:22px;border-radius:12px;background:#000;z-index:5}
.screen{width:100%;height:100%;border-radius:34px;overflow:hidden;background:#0b0d10;position:relative;display:flex;flex-direction:column}
.scroll{flex:1;overflow:hidden;padding-top:38px;position:relative}
.i{display:block}
.av{border-radius:50%;flex:0 0 auto}
.topbar{display:flex;justify-content:space-between;align-items:center;padding:4px 14px 8px;font-size:19px}
.tb-r{display:flex;gap:14px}
.stories{display:flex;gap:10px;padding:4px 12px 10px;overflow:hidden;border-bottom:1px solid #1e2329}
.sb{display:flex;flex-direction:column;align-items:center;gap:4px;width:56px;flex:0 0 auto}
.sb span{font-size:10px;color:#c9d1d9;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:56px}
.sr{position:relative;padding:3px;border-radius:50%}
.sr.ring{background:linear-gradient(135deg,#38bdf8,#22c55e)}
.sr .av{border:2px solid #0b0d10}
.plus{position:absolute;right:0;bottom:0;width:17px;height:17px;border-radius:50%;background:#3b82f6;color:#fff;font-size:13px;line-height:15px;text-align:center;border:2px solid #0b0d10}
.post{border-bottom:1px solid #1e2329;padding-bottom:6px}
.ph{display:flex;align-items:center;gap:8px;padding:8px 12px}
.pn{display:flex;flex-direction:column;flex:1;min-width:0}
.pn b{font-size:12.5px}.pn small{font-size:10.5px;color:#8b949e}
.follow{font-size:11px;font-weight:700;background:#3b82f6;color:#fff;padding:4px 10px;border-radius:7px}
.dots{color:#8b949e;font-weight:700}
.pmedia{position:relative}
.art{position:relative;overflow:hidden}
.art .hill{position:absolute;left:-10%;right:-10%;bottom:-40%;height:70%;border-radius:50%;background:rgba(0,0,0,.18)}
.art .sun{position:absolute;right:18%;top:18%;width:28px;height:28px;border-radius:50%;background:rgba(255,255,255,.55)}
.badge{position:absolute;left:10px;top:10px;font-size:10px;font-weight:700;background:rgba(0,0,0,.55);padding:3px 7px;border-radius:6px;display:flex;gap:4px;align-items:center}
.playbig{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.9)}
.pa{display:flex;gap:14px;padding:8px 12px 2px}
.bottombar{height:58px;display:flex;justify-content:space-around;align-items:center;border-top:1px solid #1e2329;background:#0b0d10;padding-bottom:6px;position:relative;z-index:3}
.nb{display:flex;align-items:center;justify-content:center;width:40px;height:40px;color:#e6edf3}
.nb.gear{color:#6ee7b7}
.blk{position:relative;outline:2px dashed #ff6b6b;outline-offset:-2px;background:rgba(255,80,80,.06)}
.blk>*:not(.chip){opacity:.55}
.blk.tight{outline-offset:-1px}
.blk.round{border-radius:10px}
.blk.inline{display:inline-flex;border-radius:6px}
.chip{position:absolute;right:8px;top:8px;z-index:4;display:flex;align-items:center;gap:4px;font-size:10.5px;font-weight:700;color:#fff;background:#e5484d;padding:3px 8px;border-radius:999px;box-shadow:0 2px 6px rgba(0,0,0,.4);opacity:1!important}
.relchip{position:relative}
.chip.c2{top:auto;bottom:4px;right:10px}
.caught{display:flex;flex-direction:column;align-items:center;gap:3px;padding:12px 0 8px}
.caught b{font-size:13px}.caught small{font-size:10.5px;color:#8b949e}
.ccheck{width:32px;height:32px;border-radius:50%;border:2px solid #22c55e;color:#22c55e;display:flex;align-items:center;justify-content:center}
.sugh{font-size:12px;font-weight:700;padding:6px 12px;color:#c9d1d9}
.note{margin:26px 16px;padding:18px;border:1px solid #30363d;border-radius:14px;text-align:center;font-weight:700;color:#9aa4ae;font-size:15px}
.sbar{margin:2px 12px 10px;background:#1c2128;border-radius:10px;padding:8px 10px;display:flex;gap:8px;align-items:center;font-size:13px;color:#c9d1d9}
.res{display:flex;gap:10px;align-items:center;padding:7px 12px}
.ri{width:36px;height:36px;border-radius:50%;border:1px solid #30363d;display:flex;align-items:center;justify-content:center;flex:0 0 auto}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:2px;margin-top:6px}
.tile{position:relative}
.tplay{position:absolute;right:5px;top:5px;color:#fff}
.empty-hint{margin:22px 16px;text-align:center;font-size:12px;color:#6b7280}
.prof{display:flex;align-items:center;gap:18px;padding:4px 14px}
.stats{display:flex;gap:16px;text-align:center}
.stats b{display:block;font-size:14px}.stats small{font-size:10px;color:#8b949e}
.pname{display:flex;align-items:center;gap:6px;padding:8px 14px 0;font-size:13px}
.threads{display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;border-radius:6px;background:#1c2128}
.bio{font-size:11.5px;color:#9aa4ae;padding:2px 14px 8px}
.hls{display:flex;gap:10px;padding:6px 12px 10px}
.hls .sr{border:1px solid #30363d}
.tabs{display:flex;justify-content:space-around;border-top:1px solid #1e2329;padding:8px 0;color:#6b7280}
.tab{display:flex;justify-content:center;flex:1;padding:2px 0}
.tab.on{color:#e6edf3}
.dim{position:absolute;inset:0;background:rgba(0,0,0,.55);z-index:2}
.panel{position:absolute;left:10px;right:10px;bottom:8px;z-index:3;background:#1c1c1e;border-radius:16px;padding:12px 12px 8px;box-shadow:0 10px 40px rgba(0,0,0,.6)}
.phead{display:flex;justify-content:space-between;font-size:15px;margin-bottom:4px}.phead span{color:#8b949e}
.prow{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:7px 0;border-top:1px solid rgba(255,255,255,.08)}
.prow:first-of-type{border-top:0}
.prow b{font-size:12px;display:block}.prow small{font-size:9.5px;color:#8b949e;display:block;margin-top:1px}
.sw{flex:0 0 auto;width:36px;height:22px;border-radius:11px;background:#48484a;position:relative}
.sw i{position:absolute;top:2px;left:2px;width:18px;height:18px;border-radius:50%;background:#fff}
.sw.on{background:#34c759}.sw.on i{left:16px}
.pfoot{display:flex;justify-content:space-between;font-size:9.5px;color:#8b949e;border-top:1px solid rgba(255,255,255,.08);padding-top:6px;margin-top:2px;text-decoration:underline}
.tap{position:absolute;bottom:62px;left:50%;transform:translateX(-50%);z-index:4;font-size:10px;font-weight:700;background:#6ee7b7;color:#062b1e;padding:3px 8px;border-radius:999px;display:none}
"""

SCENES = {"home": home(), "home-feed-off": feed_off(), "search": search(),
          "profile": profile(True), "settings": settings()}

def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"]) if CHROME else p.chromium.launch()
        page = b.new_page(device_scale_factor=2, viewport={"width": 760, "height": 800})
        for name, html in SCENES.items():
            page.set_content(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{html}</body></html>")
            page.locator(".fig").screenshot(path=os.path.join(OUT, f"{name}.png"))
            print("wrote", name)
        b.close()

if __name__ == "__main__":
    main()
