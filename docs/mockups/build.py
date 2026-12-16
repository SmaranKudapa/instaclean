"""Builds the before/after illustrations in docs/images/ for the README.

These are original mockups: the interface is drawn from scratch with generic
icons and its own colors, and every picture in them is painted by code
(photos.py). They show where Instaclean removes things; they are not
screenshots of Instagram.

    pip install playwright numpy pillow && python -m playwright install chromium
    python docs/mockups/build.py
"""
import os

from playwright.sync_api import sync_playwright

import photos

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "images")
CHROME = os.environ.get("CHROME_PATH")

# --------------------------------------------------------------- pictures ---
_cache = {}


def pic(name, size=None):
    key = (name, size)
    if key not in _cache:
        img = photos.SCENES[name]()
        if size:
            img = img.resize(size)
        _cache[key] = photos.to_data_uri(img)
    return _cache[key]


def face(i):
    key = ("face", i)
    if key not in _cache:
        _cache[key] = photos.to_data_uri(photos.avatar(i * 7 + 3))
    return _cache[key]


# ------------------------------------------------------------------ icons ---
ICONS = {
    "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "reels": '<rect x="3" y="3" width="18" height="18" rx="5"/><path d="M3 8h18M8 3l3 5M14 3l3 5"/><path d="M10 12l5 3-5 3z" fill="currentColor"/>',
    "send": '<path d="M21 3L3 10l7 3 3 7z"/><path d="M10 13l11-10"/>',
    "heart": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
    "comment": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
    "bookmark": '<path d="M6 3h12v18l-6-4-6 4z"/>',
    "plus": '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8v8M8 12h8"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3H9a1.6 1.6 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8V9a1.6 1.6 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1z"/>',
    "play": '<path d="M8 5l11 7-11 7z" fill="currentColor"/>',
    "mute": '<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9l4 6M21 9l-4 6"/>',
    "hash": '<path d="M5 9h14M5 15h14M10 4L8 20M16 4l-2 16"/>',
    "pin": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
    "at": '<circle cx="12" cy="12" r="4"/><path d="M16 12v1.5a2.5 2.5 0 0 0 5 0V12a9 9 0 1 0-4 7.5"/>',
    "grid": '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/>',
    "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
    "chev": '<path d="M9 6l6 6-6 6"/>',
}


def icon(name, size=22, cls=""):
    return (f'<svg class="i {cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


VERIFIED = '<span class="ver">' + icon("check", 9) + "</span>"


def av(i, size=32, ring=False):
    img = f'<img class="av" src="{face(i)}" style="width:{size}px;height:{size}px">'
    return f'<span class="ring">{img}</span>' if ring else img


def removed(inner, label, cls=""):
    return f'<div class="rm {cls}">{inner}<div class="chip">{icon("x", 11)} {label}</div></div>'


# ------------------------------------------------------------------ pieces ---
def statusbar():
    return '<div class="status"><b>9:41</b><span class="sicons"><i></i><i></i><i class="bat"></i></span></div>'


def topbar(title="Home"):
    return (f'<div class="topbar"><b class="brand">{title}</b>'
            f'<span class="tb-r">{icon("plus", 24)}<span class="dot-wrap">{icon("heart", 24)}<i class="reddot"></i></span></span></div>')


PEOPLE = [("Your story", True, 0), ("maya.k", False, 1), ("dev_r", False, 2), ("lena.o", False, 3), ("omar.j", False, 4), ("kai", False, 5)]


def stories(mode="all"):
    """mode: all | others-removed | mine-only"""
    items = []
    for name, own, i in PEOPLE:
        plus = '<span class="plus">+</span>' if own else ""
        bubble = (f'<div class="sb"><div class="sr{" ring2" if not own else ""}">'
                  f'<img class="av" src="{face(i)}" style="width:54px;height:54px">{plus}</div><span>{name}</span></div>')
        if not own and mode == "others-removed":
            bubble = f'<div class="rm tight">{bubble}</div>'
        if not own and mode == "mine-only":
            continue
        items.append(bubble)
    row = '<div class="stories">' + "".join(items) + "</div>"
    if mode == "others-removed":
        row = f'<div class="rel">{row}<div class="chip low">{icon("x", 11)} Other people\'s stories</div></div>'
    return row


def post(i, user, scene, caption, likes, comments, when, kind="normal", h=300, verified=False, dots=0):
    right = '<span class="follow">Follow</span>' if kind in ("suggested", "ad") else '<span class="more">•••</span>'
    sub = {"suggested": "Suggested for you", "ad": "Sponsored", "reel": "Original audio"}.get(kind, "")
    sub_html = f"<small>{sub}</small>" if sub else ""
    overlay = ""
    if kind == "reel":
        overlay = (f'<div class="reeltag">{icon("reels", 13)} Reels</div><div class="mute">{icon("mute", 13)}</div>'
                   f'<div class="bigplay">{icon("play", 30)}</div><div class="prog"><i></i></div>')
    cta = '<div class="cta">Shop now ' + icon("chev", 14) + "</div>" if kind == "ad" else ""
    dots_html = ""
    if dots:
        dots_html = '<div class="cdots">' + "".join(f'<i class="{"on" if k == 0 else ""}"></i>' for k in range(dots)) + "</div>"
        overlay += f'<div class="count">1/{dots}</div>'
    ver = VERIFIED if verified else ""
    return f"""
<div class="post">
  <div class="ph">{av(i, 32, ring=(kind == 'normal'))}<div class="pn"><b>{user}{ver}</b>{sub_html}</div>{right}</div>
  <div class="media" style="height:{h}px"><img src="{pic(scene)}">{overlay}</div>{cta}
  <div class="actions">{icon("heart", 23)}{icon("comment", 22)}{icon("send", 22)}{dots_html}<span class="grow"></span>{icon("bookmark", 22)}</div>
  <div class="likes">{likes} likes</div>
  <div class="cap"><b>{user}</b> {caption}</div>
  <div class="ccount">View all {comments} comments</div>
  <div class="when">{when}</div>
</div>"""


def caught_up():
    return (f'<div class="caught"><div class="ccheck">{icon("check", 22)}</div><b>You\'re all caught up</b>'
            '<small>You\'ve seen all new posts from the past 3 days.</small><a>View older posts</a></div>'
            '<div class="sugh"><b>Suggested posts</b><a>View all</a></div>')


def bottombar(middle="reels", flag=False):
    if middle == "reels":
        mid = f'<span class="nb">{icon("reels", 25)}</span>'
        if flag:
            mid = f'<span class="nb rm round">{icon("reels", 25)}</span>'
    else:
        mid = f'<span class="nb gear">{icon("gear", 25)}</span>'
    return (f'<div class="bottombar"><span class="nb">{icon("home", 25)}</span><span class="nb">{icon("search", 25)}</span>'
            f'{mid}<span class="nb dm">{icon("send", 25)}<i class="badge">3</i></span>'
            f'<span class="nb">{av(0, 26)}</span></div><div class="homeind"></div>')


def phone(label, body, bar, kind, height=700):
    lab = f'<div class="label {kind}">{label}</div>' if label else ""
    return (f'<div class="col">{lab}<div class="phone" style="height:{height}px"><div class="island"></div>'
            f'<div class="screen">{statusbar()}<div class="scroll">{body}</div>{bar}</div></div></div>')


def figure(title, subtitle, phones):
    return (f'<div class="fig"><div class="fh"><h1>{title}</h1><p>{subtitle}</p></div>'
            f'<div class="row">{"".join(phones)}</div></div>')


BEFORE, AFTER = "BEFORE · Instagram", "AFTER · with Instaclean"

# ------------------------------------------------------------------ scenes ---
P_FRIEND = lambda h=300: post(1, "maya.k", "mountains", "golden hour at the lake 🌅", "1,284", 42, "2 hours ago", h=h, dots=3)
P_FRIEND2 = lambda h=300: post(3, "lena.o", "coffee", "sunday mornings ☕️", "318", 9, "5 hours ago", h=h)


def home():
    before = (topbar() + stories("others-removed") + P_FRIEND(220)
              + removed(post(6, "clips.daily", "city", "wait for the end 😳 #viral", "88.2K", "1,041", "1 day ago", kind="reel", h=260, verified=True), "Reels")
              + removed(post(7, "wanderlust.co", "beach", "save this for your summer trip", "12.9K", 233, "3 days ago", kind="suggested", h=200), "Suggested post")
              + removed(post(8, "trailgear", "forest", "Built for every trail.", "4,410", 57, "Sponsored", kind="ad", h=180), "Ad"))
    after = topbar() + stories("mine-only") + P_FRIEND(220) + P_FRIEND2(220) + post(2, "dev_r", "lake_day", "first swim of the year 🥶", "502", 17, "Yesterday", h=220)
    return figure("Home", "Reels, suggested posts, ads and other people's stories are removed. Your story and posts from people you follow stay.",
                  [phone(BEFORE, before, bottombar("reels", True), "bad", 1720),
                   phone(AFTER, after, bottombar("gear"), "good", 1720)])


def feed_off():
    before = (topbar() + stories() + P_FRIEND(220)
              + removed(caught_up() + post(7, "wanderlust.co", "beach", "save this for your summer trip", "12.9K", 233, "3 days ago", kind="suggested", h=200),
                        "Endless suggested posts"))
    after = topbar() + stories() + '<div class="note">Home feed is off ⚙️</div>'
    return figure("Home feed off (optional)",
                  "Turn the whole feed off: no posts, no “caught up” screen, no suggested posts loading in the background. Stories and DMs still work.",
                  [phone(BEFORE, before, bottombar("reels", True), "bad", 1180),
                   phone("AFTER · “Hide home feed” on", after, bottombar("gear"), "good", 1180)])


def search():
    sbar = f'<div class="sbar">{icon("search", 16)}<span>trails</span><i class="cancel">Cancel</i></div>'
    acct = lambda i, n, sub, v=False: (f'<div class="res">{av(i, 44)}<div class="pn"><b>{n}{VERIFIED if v else ""}</b>'
                                       f'<small>{sub}</small></div></div>')
    tagr = lambda ic, n, sub: f'<div class="res"><div class="ri">{icon(ic, 20)}</div><div class="pn"><b>{n}</b><small>{sub}</small></div></div>'
    accounts = acct(9, "trails.collective", "Trails Collective · 48.1K followers", True) + acct(10, "sam.hikes", "Sam Rivera · Followed by maya.k")
    junk = tagr("hash", "#trails", "2.3M posts") + tagr("pin", "Muir Woods", "Mill Valley, California") + tagr("search", "trail running", "See results")
    scenes = ["forest", "mountains", "lake_day", "dunes", "beach", "city", "coffee", "forest", "lake_day"]
    tiles = "".join(f'<div class="tile"><img src="{pic(s, (300, 300))}">' + (f'<span class="tplay">{icon("reels", 15)}</span>' if k % 3 != 1 else "") + "</div>"
                    for k, s in enumerate(scenes))
    before = (sbar + accounts + removed(junk, "Hashtags, places, keywords")
              + removed(f'<div class="grid">{tiles}</div>', "Explore grid (mostly Reels)"))
    after = sbar + accounts + acct(11, "trailrunner.ana", "Ana Lima") + acct(12, "bay.trails", "Bay Area Trails")
    return figure("Search", "Search still finds people. The Explore grid and the results that lead to Reels are gone.",
                  [phone(BEFORE, before, bottombar("reels", True), "bad"),
                   phone(AFTER, after, bottombar("gear"), "good")])


def profile():
    def body(before):
        threads = f'<span class="threads">{icon("at", 15)}</span>'
        if before:
            threads = f'<span class="rm round inline">{threads}</span>'
        else:
            threads = ""
        head = (f'<div class="ptop"><b>lena.o</b>{threads}<span class="grow"></span>{icon("plus", 22)}</div>'
                f'<div class="prof">{av(3, 82, ring=True)}<div class="stats"><div><b>48</b><small>posts</small></div>'
                f'<div><b>612</b><small>followers</small></div><div><b>530</b><small>following</small></div></div></div>'
                f'<div class="pname"><b>Lena Ortiz</b></div><div class="bio">photos, coffee, bay area ☕️<br><span class="link">lenaortiz.photo</span></div>'
                f'<div class="pbtns"><span>Following</span><span>Message</span></div>')
        hls = '<div class="hls">' + "".join(
            f'<div class="sb"><div class="sr hl"><img class="av" src="{pic(s, (120, 120))}" style="width:56px;height:56px"></div><span>{n}</span></div>'
            for s, n in [("beach", "Summer"), ("coffee", "Cafés"), ("mountains", "Tahoe"), ("city", "NYC")]) + "</div>"
        if before:
            hls = removed(hls, "Highlights (Hide Stories)")
        else:
            hls = ""
        tabs = f'<div class="tabs"><span class="tab on">{icon("grid", 22)}</span>'
        if before:
            tabs += f'<span class="tab rm tight">{icon("reels", 22)}</span>'
        tabs += f'<span class="tab">{icon("tag", 22)}</span></div>'
        scenes = ["coffee", "mountains", "beach", "city", "forest", "dunes"]
        grid = '<div class="grid">' + "".join(f'<div class="tile"><img src="{pic(s, (300, 300))}"></div>' for s in scenes) + "</div>"
        return head + hls + tabs + grid
    return figure("Profiles", "The Reels tab and the Threads badge are removed. With Hide Stories on, highlights go too.",
                  [phone(BEFORE, body(True), bottombar("reels", True), "bad"),
                   phone(AFTER, body(False), bottombar("gear"), "good")])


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
    body = topbar() + stories("mine-only") + P_FRIEND() + '<div class="dim"></div>' + panel
    return figure("Settings", "Tap ⚙️ (where Reels used to be) to switch anything on or off. Changes apply instantly.",
                  [phone("", body, bottombar("gear"), "none")])


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0d1117;font-family:-apple-system,"SF Pro Text","Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#f2f2f2}
.fig{padding:30px 32px 36px;display:inline-block}
.fh{max-width:680px;margin-bottom:20px}
.fh h1{font-size:28px;letter-spacing:-.4px}
.fh p{font-size:14.5px;color:#9aa4ae;margin-top:6px;line-height:1.45}
.row{display:flex;gap:40px;align-items:flex-start}
.col{display:flex;flex-direction:column;align-items:center;gap:12px}
.label{font-size:12.5px;font-weight:800;letter-spacing:.6px;padding:6px 14px;border-radius:999px}
.label.bad{background:#3b1d22;color:#ff9b9b}.label.good{background:#123a2d;color:#6ee7b7}
.phone{width:330px;height:700px;border-radius:52px;background:#1a1a1c;padding:11px;box-shadow:0 0 0 2px #3a3f47,0 24px 60px rgba(0,0,0,.55);position:relative}
.island{position:absolute;top:22px;left:50%;transform:translateX(-50%);width:96px;height:28px;border-radius:16px;background:#000;z-index:6}
.screen{width:100%;height:100%;border-radius:42px;overflow:hidden;background:#000;position:relative;display:flex;flex-direction:column}
.status{height:50px;display:flex;justify-content:space-between;align-items:flex-end;padding:0 26px 6px 34px;font-size:14px;flex:0 0 auto}
.sicons{display:flex;gap:5px;align-items:center}.sicons i{width:15px;height:10px;border-radius:2px;background:#f2f2f2;display:block}
.sicons i.bat{width:22px;height:11px;border-radius:3px}
.scroll{flex:1;overflow:hidden;position:relative}
.i{display:block;flex:0 0 auto}
.av{border-radius:50%;object-fit:cover;display:block;flex:0 0 auto}
.ring{padding:2px;border-radius:50%;background:linear-gradient(135deg,#2dd4bf,#3b82f6);display:inline-block;flex:0 0 auto}
.ring .av{border:2px solid #000}
.grow{flex:1}
.topbar{display:flex;justify-content:space-between;align-items:center;padding:6px 14px 8px}
.brand{font-size:22px;font-weight:800;letter-spacing:-.3px}
.tb-r{display:flex;gap:18px}
.dot-wrap{position:relative}.reddot{position:absolute;right:-1px;top:0;width:8px;height:8px;border-radius:50%;background:#ff3b5c}
.stories{display:flex;gap:12px;padding:4px 12px 10px;overflow:hidden}
.sb{display:flex;flex-direction:column;align-items:center;gap:5px;width:66px;flex:0 0 auto}
.sb span{font-size:11px;color:#e6e6e6;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:66px}
.sr{position:relative;padding:3px;border-radius:50%}
.sr.ring2{background:linear-gradient(135deg,#2dd4bf,#3b82f6)}
.sr .av{border:2.5px solid #000}
.sr.hl{border:1px solid #333}
.plus{position:absolute;right:1px;bottom:1px;width:19px;height:19px;border-radius:50%;background:#3b82f6;color:#fff;font-size:15px;line-height:16px;text-align:center;border:2px solid #000;font-weight:700}
.post{padding-bottom:12px}
.ph{display:flex;align-items:center;gap:9px;padding:8px 12px}
.pn{display:flex;flex-direction:column;flex:1;min-width:0}
.pn b{font-size:13.5px;display:flex;align-items:center;gap:4px}.pn small{font-size:11.5px;color:#a8a8a8}
.ver{display:inline-flex;width:13px;height:13px;border-radius:50%;background:#3b82f6;color:#fff;align-items:center;justify-content:center}
.follow{font-size:12.5px;font-weight:700;background:#3b82f6;color:#fff;padding:6px 14px;border-radius:8px}
.more{color:#e6e6e6;font-size:10px;letter-spacing:1px}
.media{position:relative;overflow:hidden;background:#111}
.media img{width:100%;height:100%;object-fit:cover;display:block}
.reeltag{position:absolute;left:10px;top:10px;font-size:11px;font-weight:700;background:rgba(0,0,0,.5);padding:4px 8px;border-radius:7px;display:flex;gap:5px;align-items:center}
.mute{position:absolute;right:10px;bottom:14px;width:26px;height:26px;border-radius:50%;background:rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center}
.bigplay{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.88)}
.prog{position:absolute;left:0;right:0;bottom:0;height:3px;background:rgba(255,255,255,.25)}.prog i{display:block;width:38%;height:100%;background:#fff}
.count{position:absolute;right:10px;top:10px;font-size:11px;font-weight:600;background:rgba(0,0,0,.55);padding:3px 8px;border-radius:999px}
.cta{display:flex;justify-content:space-between;align-items:center;padding:10px 12px;background:#1f6feb;font-size:13px;font-weight:700}
.actions{display:flex;gap:16px;align-items:center;padding:10px 12px 4px;position:relative}
.cdots{position:absolute;left:50%;transform:translateX(-50%);display:flex;gap:4px}
.cdots i{width:6px;height:6px;border-radius:50%;background:#555;display:block}.cdots i.on{background:#3b82f6}
.likes{font-size:13px;font-weight:700;padding:2px 12px}
.cap{font-size:13px;padding:3px 12px;line-height:1.35}
.ccount{font-size:12.5px;color:#a8a8a8;padding:3px 12px}
.when{font-size:10.5px;color:#a8a8a8;padding:3px 12px;text-transform:none}
.bottombar{height:56px;display:flex;justify-content:space-around;align-items:center;border-top:1px solid #222;background:#000;position:relative;z-index:3;flex:0 0 auto}
.homeind{height:22px;background:#000;position:relative;flex:0 0 auto}.homeind::after{content:"";position:absolute;left:50%;top:8px;transform:translateX(-50%);width:120px;height:5px;border-radius:3px;background:#f2f2f2}
.nb{display:flex;align-items:center;justify-content:center;width:44px;height:42px;color:#f2f2f2;position:relative}
.nb.gear{color:#5eead4}
.badge{position:absolute;right:2px;top:2px;min-width:17px;height:17px;border-radius:9px;background:#ff3b5c;font-size:10.5px;font-style:normal;font-weight:700;display:flex;align-items:center;justify-content:center;border:2px solid #000}
.rm{position:relative;outline:2.5px dashed #ff5c5c;outline-offset:-3px}
.rm>*:not(.chip){opacity:.42;filter:saturate(.6)}
.rm.tight{outline-offset:-1px;border-radius:12px}
.rm.round{border-radius:12px}
.rm.inline{display:inline-flex;border-radius:8px;margin-left:4px}
.chip{position:absolute;right:10px;top:10px;z-index:4;display:flex;align-items:center;gap:5px;font-size:11.5px;font-weight:800;color:#fff;background:#e5484d;padding:4px 10px;border-radius:999px;box-shadow:0 3px 10px rgba(0,0,0,.5);opacity:1!important;white-space:nowrap}
.rel{position:relative}.chip.low{top:auto;bottom:2px}
.caught{display:flex;flex-direction:column;align-items:center;gap:4px;padding:18px 0 12px;border-top:1px solid #222}
.caught b{font-size:15px}.caught small{font-size:11.5px;color:#a8a8a8}.caught a{font-size:12.5px;color:#4c9aff;font-weight:600;margin-top:4px}
.ccheck{width:44px;height:44px;border-radius:50%;border:2px solid #2dd4bf;color:#2dd4bf;display:flex;align-items:center;justify-content:center;margin-bottom:4px}
.sugh{display:flex;justify-content:space-between;font-size:14px;padding:8px 12px}.sugh a{color:#4c9aff;font-weight:600;font-size:12.5px}
.note{margin:28px 16px;padding:20px;border:1px solid #2a2f36;border-radius:16px;text-align:center;font-weight:700;color:#a8a8a8;font-size:16px}
.sbar{margin:2px 12px 10px;display:flex;gap:10px;align-items:center;font-size:14px}
.sbar span{flex:1;background:#262626;border-radius:10px;padding:9px 10px}.sbar svg{position:absolute;margin-left:10px;color:#a8a8a8}
.sbar span{padding-left:34px}.cancel{font-style:normal;font-size:13.5px}
.res{display:flex;gap:12px;align-items:center;padding:8px 14px}
.ri{width:44px;height:44px;border-radius:50%;border:1px solid #333;display:flex;align-items:center;justify-content:center;flex:0 0 auto}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:2px;margin-top:4px}
.tile{position:relative;aspect-ratio:1/1.25;overflow:hidden}.tile img{width:100%;height:100%;object-fit:cover;display:block}
.tplay{position:absolute;right:6px;top:6px;color:#fff;filter:drop-shadow(0 1px 2px rgba(0,0,0,.6))}
.ptop{display:flex;align-items:center;gap:6px;padding:6px 14px 10px;font-size:20px}
.threads{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:8px;background:#262626}
.prof{display:flex;align-items:center;gap:22px;padding:0 14px}
.stats{display:flex;gap:18px;text-align:center}.stats b{display:block;font-size:16px}.stats small{font-size:12px;color:#e6e6e6}
.pname{padding:10px 14px 0;font-size:13.5px}
.bio{font-size:13px;padding:2px 14px 10px;line-height:1.4}.bio .link{color:#9bc4ff}
.pbtns{display:flex;gap:6px;padding:0 14px 10px}.pbtns span{flex:1;text-align:center;background:#262626;border-radius:8px;padding:7px 0;font-size:13px;font-weight:600}
.hls{display:flex;gap:12px;padding:2px 12px 12px}
.tabs{display:flex;justify-content:space-around;border-top:1px solid #222;padding:9px 0;color:#777}
.tab{display:flex;justify-content:center;flex:1;padding:2px 0}.tab.on{color:#f2f2f2;box-shadow:inset 0 -1px 0 #f2f2f2}
.dim{position:absolute;inset:0;background:rgba(0,0,0,.6);z-index:2}
.panel{position:absolute;left:12px;right:12px;bottom:10px;z-index:3;background:#1c1c1e;border-radius:18px;padding:14px 14px 10px;box-shadow:0 12px 40px rgba(0,0,0,.6)}
.phead{display:flex;justify-content:space-between;font-size:16px;margin-bottom:4px}.phead span{color:#8b949e;font-size:20px;line-height:1}
.prow{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:8px 0;border-top:1px solid rgba(255,255,255,.08)}
.prow:first-of-type{border-top:0}
.prow b{font-size:13px;display:block}.prow small{font-size:10.5px;color:#8b949e;display:block;margin-top:2px}
.sw{flex:0 0 auto;width:42px;height:26px;border-radius:13px;background:#48484a;position:relative}
.sw i{position:absolute;top:2px;left:2px;width:22px;height:22px;border-radius:50%;background:#fff}
.sw.on{background:#34c759}.sw.on i{left:18px}
.pfoot{display:flex;justify-content:space-between;font-size:10.5px;color:#8b949e;border-top:1px solid rgba(255,255,255,.08);padding-top:7px;margin-top:2px;text-decoration:underline}
"""

SCENES = {"home": home, "home-feed-off": feed_off, "search": search, "profile": profile, "settings": settings}


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"]) if CHROME else p.chromium.launch()
        page = b.new_page(device_scale_factor=2, viewport={"width": 820, "height": 2000})
        for name, fn in SCENES.items():
            page.set_content(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{fn()}</body></html>")
            page.wait_for_timeout(150)
            path = os.path.join(OUT, f"{name}.png")
            page.locator(".fig").screenshot(path=path)
            print("wrote", path)
        b.close()


if __name__ == "__main__":
    main()
