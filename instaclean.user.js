// ==UserScript==
// @name         Instaclean
// @namespace    https://github.com/SmaranKudapa/Instaclean
// @version      1.2.2
// @description  Instagram without Reels. Keeps your feed, DMs, profiles and account search. Stories, Explore and the home feed can be switched on or off.
// @author       Smaran Kudapa
// @license      MIT
// @match        https://www.instagram.com/*
// @match        https://instagram.com/*
// @run-at       document-start
// @inject-into  content
// @grant        none
// @homepageURL  https://github.com/SmaranKudapa/Instaclean
// @supportURL   https://github.com/SmaranKudapa/Instaclean/issues
// @updateURL    https://raw.githubusercontent.com/SmaranKudapa/Instaclean/main/instaclean.user.js
// @downloadURL  https://raw.githubusercontent.com/SmaranKudapa/Instaclean/main/instaclean.user.js
// ==/UserScript==

(function () {
  "use strict";

  // Run once per page, even if the extension injects twice.
  if (window.__instaclean) return;
  window.__instaclean = true;

  const VERSION = "1.2.2";
  const REPO_URL = "https://github.com/SmaranKudapa/Instaclean";
  const STORAGE_KEY = "instaclean:settings";

  // ---------------------------------------------------------------------------
  // Settings
  // ---------------------------------------------------------------------------

  const DEFAULTS = {
    hideReels: true, // Reels tab, Reel posts in the feed, profile Reels tabs, /reel/ links
    hideStories: false, // stories row, highlights, /stories/ links
    hideExplore: true, // the Explore grid under the search bar
    hideFeed: false, // every post on the Home page
    hideSuggested: false, // suggested posts and ads on Home (keeps people you follow)
    accountsOnlySearch: true, // search shows accounts only (no hashtags, places, keyword grids)
    showGear: true, // the floating settings button
  };

  const LABELS = {
    hideReels: ["Hide Reels", "Reels tab, Reels in your feed and Reels links"],
    hideStories: ["Hide Stories", "Other people's stories and highlights. Your story stays"],
    hideExplore: ["Hide Explore grid", "Search still works, the grid below it is hidden"],
    hideFeed: ["Hide home feed", "No posts on Home. Stories, DMs, search and profiles still work"],
    hideSuggested: ["Hide suggested posts & ads", "Home only shows posts from people you follow"],
    accountsOnlySearch: ["Accounts-only search", "No hashtags, places or keyword results"],
  };

  function loadSettings() {
    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
      return Object.assign({}, DEFAULTS, saved);
    } catch (_) {
      return Object.assign({}, DEFAULTS);
    }
  }

  function saveSettings() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(settings));
    } catch (_) {
      /* private mode or storage full: settings last until the page reloads */
    }
  }

  let settings = loadSettings();

  // ---------------------------------------------------------------------------
  // CSS: elements get tagged with data-ic-hide="reels|stories|explore|search";
  // the <html> element carries which categories are switched on.
  // Toggling a setting is therefore instant and needs no re-scan.
  // ---------------------------------------------------------------------------

  const CSS = `
html[data-ic-reels="on"] [data-ic-hide~="reels"],
html[data-ic-stories="on"] [data-ic-hide~="stories"],
html[data-ic-search="on"] [data-ic-hide~="search"],
html[data-ic-explore="on"][data-ic-page="explore"] [data-ic-hide~="explore"],
html[data-ic-feed="on"][data-ic-page="home"] main article,
html[data-ic-feed="on"][data-ic-page="home"] [role="main"] article,
html[data-ic-feed="on"][data-ic-page="home"] [data-ic-hide~="feed"],
html[data-ic-feed="on"][data-ic-page="home"] [data-ic-cutoff],
html[data-ic-feed="on"][data-ic-page="home"] [data-ic-cutoff] ~ *,
html[data-ic-suggested="on"][data-ic-page="home"] [data-ic-hide~="suggested"],
html[data-ic-suggested="on"][data-ic-page="home"] [data-ic-cutoff] ~ *,
[data-ic-hide~="threads"] {
  display: none !important;
}

/* Safety nets: these apply the instant Instagram adds something to the page,
   before the script has even looked at it, so nothing flashes. */
html[data-ic-reels="on"] a[href="/reels/"],
html[data-ic-reels="on"] a[href^="/reels/"],
html[data-ic-reels="on"] article:has(a[href*="/reel/"]),
html[data-ic-reels="on"] li:has(> a[href*="/reel/"]),
html[data-ic-explore="on"][data-ic-page="explore"] main a[href^="/p/"],
html[data-ic-explore="on"][data-ic-page="explore"] main a[href*="/reel/"],
html[data-ic-feed="on"][data-ic-page="home"] main article,
html[data-ic-stories="on"] [data-ic-tray] [aria-label^="Story by" i],
html[data-ic-suggested="on"][data-ic-page="home"] article:has(header [aria-label="Follow" i]) {
  display: none !important;
}

#instaclean-feed-note { display: none; cursor: pointer; }
#instaclean-navgear {
  display: flex !important;
  align-items: center;
  justify-content: center;
  flex: 1 1 0;
  min-height: 44px;
  cursor: pointer;
  color: inherit;
  -webkit-tap-highlight-color: transparent;
}
#instaclean-navgear svg { width: 26px; height: 26px; display: block; }
html[data-ic-navgear="on"] #instaclean-gear { display: none !important; }
html[data-ic-navgear="on"] #instaclean-panel .ic-foot button:not(.ic-debug) { display: none; }
html[data-ic-navgear="on"] #instaclean-panel {
  left: 50%;
  right: auto;
  transform: translateX(-50%);
  bottom: calc(env(safe-area-inset-bottom, 0px) + 64px);
}
html[data-ic-feed="on"][data-ic-page="home"] #instaclean-feed-note {
  display: block;
  margin: 28px 16px;
  padding: 18px 16px;
  border-radius: 14px;
  text-align: center;
  font: 14px/1.4 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  color: inherit;
  opacity: 0.7;
  border: 1px solid rgba(127, 127, 127, 0.3);
  font-size: 16px;
  font-weight: 600;
}

#instaclean-gear, #instaclean-panel, #instaclean-toast {
  all: initial;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  box-sizing: border-box;
}
#instaclean-gear {
  position: fixed;
  right: 12px;
  bottom: calc(env(safe-area-inset-bottom, 0px) + 72px);
  z-index: 2147483646;
  width: 38px;
  height: 38px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(20, 20, 20, 0.72);
  color: #fff;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.25);
  cursor: pointer;
  opacity: 0.8;
  -webkit-tap-highlight-color: transparent;
  touch-action: manipulation;
}
#instaclean-gear:hover { opacity: 1; }
#instaclean-gear svg { width: 20px; height: 20px; display: block; }

#instaclean-panel {
  position: fixed;
  right: 12px;
  left: auto;
  bottom: calc(env(safe-area-inset-bottom, 0px) + 118px);
  z-index: 2147483647;
  width: min(320px, calc(100vw - 24px));
  max-height: calc(100vh - 140px);
  overflow-y: auto;
  padding: 14px 14px 10px;
  border-radius: 16px;
  background: #ffffff;
  color: #111;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.28);
  display: none;
  font-size: 14px;
  line-height: 1.35;
}
#instaclean-panel[data-open="true"] { display: block; }
#instaclean-panel .ic-head {
  display: flex; align-items: center; justify-content: space-between;
  margin: 0 0 6px;
}
#instaclean-panel .ic-title { font-weight: 700; font-size: 16px; }
#instaclean-panel .ic-close {
  all: unset; cursor: pointer; font-size: 22px; line-height: 1; padding: 2px 6px;
  color: inherit; opacity: 0.6;
}
#instaclean-panel .ic-row {
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
  padding: 10px 0; border-top: 1px solid rgba(0, 0, 0, 0.08);
  cursor: pointer;
}
#instaclean-panel .ic-row:first-of-type { border-top: 0; }
#instaclean-panel .ic-name { font-weight: 600; display: block; }
#instaclean-panel .ic-desc { font-size: 12px; opacity: 0.65; display: block; margin-top: 2px; }
#instaclean-panel .ic-switch {
  position: relative; flex: 0 0 auto; width: 46px; height: 28px; border-radius: 14px;
  background: #ccc; transition: background 0.15s;
}
#instaclean-panel .ic-switch::after {
  content: ""; position: absolute; top: 3px; left: 3px; width: 22px; height: 22px;
  border-radius: 50%; background: #fff; box-shadow: 0 1px 3px rgba(0,0,0,0.3);
  transition: transform 0.15s;
}
#instaclean-panel .ic-row[aria-checked="true"] .ic-switch { background: #34c759; }
#instaclean-panel .ic-row[aria-checked="true"] .ic-switch::after { transform: translateX(18px); }
#instaclean-panel .ic-foot {
  display: flex; justify-content: space-between; align-items: center; gap: 8px;
  margin-top: 6px; padding-top: 8px; border-top: 1px solid rgba(0, 0, 0, 0.08);
  font-size: 12px; opacity: 0.7;
}
#instaclean-panel .ic-foot a { color: inherit; text-decoration: underline; cursor: pointer; }
#instaclean-panel .ic-foot button {
  all: unset; cursor: pointer; text-decoration: underline;
}

#instaclean-toast {
  position: fixed;
  left: 50%;
  bottom: calc(env(safe-area-inset-bottom, 0px) + 80px);
  transform: translateX(-50%);
  z-index: 2147483647;
  padding: 9px 14px;
  border-radius: 999px;
  background: rgba(20, 20, 20, 0.9);
  color: #fff;
  font-size: 13px;
  pointer-events: none;
  opacity: 0;
  transition: opacity 0.2s;
  white-space: nowrap;
}
#instaclean-toast[data-show="true"] { opacity: 1; }

@media (prefers-color-scheme: dark) {
  #instaclean-panel { background: #1c1c1e; color: #f2f2f2; }
  #instaclean-panel .ic-row, #instaclean-panel .ic-foot { border-color: rgba(255, 255, 255, 0.12); }
  #instaclean-panel .ic-switch { background: #48484a; }
}
`;

  function injectStyle() {
    if (document.getElementById("instaclean-style")) return;
    const style = document.createElement("style");
    style.id = "instaclean-style";
    style.textContent = CSS;
    const parent = document.head || document.documentElement;
    if (parent) parent.appendChild(style);
  }

  function applySettingsToRoot() {
    const root = document.documentElement;
    if (!root) return;
    root.setAttribute("data-ic-reels", settings.hideReels ? "on" : "off");
    root.setAttribute("data-ic-stories", settings.hideStories ? "on" : "off");
    root.setAttribute("data-ic-explore", settings.hideExplore ? "on" : "off");
    root.setAttribute("data-ic-feed", settings.hideFeed ? "on" : "off");
    root.setAttribute("data-ic-suggested", settings.hideSuggested ? "on" : "off");
    root.setAttribute("data-ic-search", settings.accountsOnlySearch ? "on" : "off");
  }

  // ---------------------------------------------------------------------------
  // URL rules: which pages are blocked, and where to send the user instead.
  // ---------------------------------------------------------------------------

  // Top-level paths that are Instagram pages, not usernames.
  const RESERVED = new Set([
    "explore", "direct", "accounts", "stories", "reels", "reel", "p", "tv",
    "about", "legal", "developer", "web", "challenge", "emails", "session",
    "graphql", "api", "static", "topics", "directory", "lite", "privacy",
  ]);

  function blockedRedirect(pathname) {
    const path = pathname || "/";

    if (settings.hideReels) {
      // /reels/, /reels/ID/, /reel/ID/
      if (/^\/reels?(\/|$)/i.test(path)) return { to: "/", why: "Reels are off" };
      // /username/reels/ (profile Reels tab)
      const m = path.match(/^\/([^/]+)\/reels\/?$/i);
      if (m && !RESERVED.has(m[1].toLowerCase())) {
        return { to: "/" + m[1] + "/", why: "Reels are off" };
      }
    }

    if (settings.hideStories && /^\/stories(\/|$)/i.test(path) && !isOwnStoryPath(path)) {
      return { to: "/", why: "Stories are off" };
    }

    if (settings.accountsOnlySearch && /^\/explore\/search\/keyword/i.test(path)) {
      return { to: "/explore/", why: "Keyword results are off" };
    }

    return null;
  }

  // Your own username, read from the Profile link in Instagram's navigation.
  // Used so your own story keeps working when Stories are hidden.
  let myUsername = (function () {
    try {
      return localStorage.getItem("instaclean:me") || null;
    } catch (_) {
      return null;
    }
  })();

  function detectMyUsername() {
    const navs = document.querySelectorAll("nav, [role='navigation'], [role='tablist']");
    for (const nav of navs) {
      for (const a of nav.querySelectorAll("a[href]")) {
        const m = (a.getAttribute("href") || "").match(/^\/([A-Za-z0-9._]+)\/?$/);
        if (!m || RESERVED.has(m[1].toLowerCase())) continue;
        const looksLikeProfile =
          a.querySelector("img") || /profile/i.test(a.getAttribute("aria-label") || a.textContent || "");
        if (!looksLikeProfile) continue;
        if (myUsername !== m[1]) {
          myUsername = m[1];
          try {
            localStorage.setItem("instaclean:me", myUsername);
          } catch (_) {}
        }
        return;
      }
    }
  }

  function isOwnStoryPath(path) {
    if (!myUsername) return false;
    return new RegExp("^/stories/" + myUsername.replace(/\./g, "\\.") + "(/|$)", "i").test(path);
  }

  function pageType(pathname) {
    if (pathname === "/" || pathname === "") return "home";
    if (/^\/explore\/?$/i.test(pathname) || /^\/explore\/search\/?$/i.test(pathname)) {
      return "explore";
    }
    return "other";
  }

  function hrefPath(a) {
    try {
      const url = new URL(a.getAttribute("href"), location.origin);
      if (url.origin !== location.origin && !/(^|\.)instagram\.com$/i.test(url.hostname)) return null;
      return url.pathname;
    } catch (_) {
      return null;
    }
  }

  let lastPath = null;

  function checkLocation() {
    const path = location.pathname;
    const root = document.documentElement;
    if (root) root.setAttribute("data-ic-page", pageType(path));

    if (path === lastPath) return;
    lastPath = path;

    const hit = blockedRedirect(path);
    if (hit) {
      try {
        sessionStorage.setItem("instaclean:toast", hit.why);
      } catch (_) {}
      location.replace(hit.to);
      return;
    }
    scheduleScan();
  }

  // Stop taps on blocked links before Instagram's router sees them.
  function onClickCapture(event) {
    if (event.defaultPrevented || event.button > 0) return;
    const target = event.target;
    if (!target || !target.closest) return;
    if (target.closest("#instaclean-panel, #instaclean-gear, #instaclean-navgear")) return;
    const a = target.closest("a[href]");
    if (!a) return;
    const path = hrefPath(a);
    if (!path) return;
    const hit = blockedRedirect(path);
    if (!hit) return;
    event.preventDefault();
    event.stopPropagation();
    event.stopImmediatePropagation();
    toast(hit.why);
  }

  // ---------------------------------------------------------------------------
  // Tagging: find things on the page and mark them with data-ic-hide.
  // Instagram's class names are random and change often, so everything here
  // works from link targets, ARIA labels and page structure instead.
  // ---------------------------------------------------------------------------

  function tag(el, category) {
    if (!el || el === document.body || el === document.documentElement) return;
    const current = (el.getAttribute("data-ic-hide") || "").split(/\s+/).filter(Boolean);
    if (current.includes(category)) return;
    current.push(category);
    el.setAttribute("data-ic-hide", current.join(" "));
  }

  // Walk up from `el` while the parent has no other visible content, so that
  // hiding a link also hides the empty box around it (icon + label wrappers).
  function soleWrapper(el, maxLevels) {
    let node = el;
    for (let i = 0; i < maxLevels; i++) {
      const parent = node.parentElement;
      if (!parent || parent === document.body || parent.tagName === "NAV") break;
      if (parent.matches("main, [role='main'], [role='navigation'], [role='tablist'], ul, ol")) break;
      const visibleChildren = Array.from(parent.children).filter(
        (c) => c.tagName !== "SCRIPT" && c.tagName !== "STYLE"
      );
      if (visibleChildren.length !== 1) break;
      node = parent;
    }
    return node;
  }

  // Highest ancestor of `el` (below `stop`) that does not contain `keep`.
  function highestWithout(el, stop, keepSelector) {
    let node = el;
    while (node.parentElement && node.parentElement !== stop) {
      const parent = node.parentElement;
      if (parent === document.body || parent === document.documentElement) break;
      if (keepSelector && parent.querySelector(keepSelector)) break;
      node = parent;
    }
    return node;
  }

  function isReelPath(path) {
    return /^\/reels?(\/|$)/i.test(path) || /^\/[^/]+\/reels?\//i.test(path);
  }

  function scanReels(root) {
    const links = root.querySelectorAll(
      'a[href*="/reel/"]:not([data-ic-r]), a[href*="/reels"]:not([data-ic-r])'
    );
    for (const a of links) {
      a.setAttribute("data-ic-r", "1");
      const path = hrefPath(a);
      if (!path || !isReelPath(path)) continue;

      // 1) Navigation items: the Reels tab / sidebar link, profile Reels tab.
      if (/^\/reels\/?$/i.test(path) || /^\/[^/]+\/reels\/?$/i.test(path)) {
        const tab = a.closest('[role="tab"]');
        tag(tab ? soleWrapper(tab, 2) : soleWrapper(a, 4), "reels");
        continue;
      }

      // 2) A Reel inside a feed post: hide the whole post.
      const article = a.closest("article");
      if (article) {
        tag(article, "reels");
        continue;
      }

      // 3) Reel tiles elsewhere (suggested Reels rows, grids): hide the tile.
      const cell = a.closest("li, [role='listitem'], [role='gridcell']");
      tag(cell || soleWrapper(a, 3), "reels");
    }

    // Icons labelled "Reels" that are not links (e.g. tab-bar buttons).
    const icons = root.querySelectorAll('svg[aria-label="Reels" i]:not([data-ic-r])');
    for (const svg of icons) {
      svg.setAttribute("data-ic-r", "1");
      const clickable = svg.closest("a, button, [role='button'], [role='tab'], [role='link']");
      if (clickable && !clickable.closest("article")) tag(soleWrapper(clickable, 3), "reels");
    }
  }

  const STORY_ITEM_SELECTOR = [
    'a[href^="/stories/"]',
    '[aria-label^="Story by" i]',
    '[aria-label*="\'s story" i]',
    '[aria-label*="your story" i]',
    '[aria-label*="add to story" i]',
    '[aria-label^="Highlight" i]',
  ].join(", ");

  function isOwnStory(item) {
    const label = (item.getAttribute("aria-label") || "") + " " + (item.textContent || "");
    if (/your story|add to (your )?story/i.test(label)) return true;
    if (item.querySelector('[aria-label*="your story" i], [aria-label*="add to story" i]')) return true;
    if (myUsername) {
      for (const a of item.querySelectorAll ? item.querySelectorAll("a[href]") : []) {
        if (isOwnStoryPath(a.getAttribute("href") || "")) return true;
      }
      if (item.matches && item.matches("a[href]") && isOwnStoryPath(item.getAttribute("href") || "")) return true;
    }
    return false;
  }

  // The row that holds story bubbles (a list or a sideways-scrolling box).
  function storyRow(el) {
    const known = el.closest("[data-ic-tray]");
    if (known) return known;
    let node = el;
    for (let i = 0; i < 8 && node.parentElement; i++) {
      node = node.parentElement;
      if (node === document.body || node.matches("main, [role='main'], article, nav")) break;
      if (node.matches("ul, ol, [role='menu'], [role='list'], [role='listbox']")) return node;
      const style = window.getComputedStyle(node);
      if (style.overflowX === "auto" || style.overflowX === "scroll") return node;
    }
    return null;
  }

  // Leaf-ish elements whose text is your own bubble's label.
  function ownLabelNodes(scope) {
    const out = [];
    for (const n of scope.querySelectorAll("span, div, button")) {
      if (n.children.length > 1) continue;
      if (/^(your story|add to story)$/i.test((n.textContent || "").trim()) && !n.closest("article")) out.push(n);
    }
    return out;
  }

  function commonAncestor(nodes) {
    if (!nodes.length) return null;
    let anc = nodes[0];
    for (const n of nodes.slice(1)) {
      while (anc && !anc.contains(n)) anc = anc.parentElement;
    }
    return anc;
  }

  // The element whose children are the individual bubbles.
  function bubbleList(row, items) {
    let list = row;
    // Skip wrappers that hold only one child (scroller > inner > list).
    while (list.children.length === 1 && list.firstElementChild.children.length > 0) {
      list = list.firstElementChild;
    }
    // With two or more bubbles found, their closest shared parent is the list.
    if (items.length >= 2) {
      const lca = commonAncestor(items);
      if (lca && list.contains(lca) && lca !== list && !items.includes(lca)) list = lca;
    }
    return list;
  }

  function scanStories(root) {
    const candidates = Array.from(root.querySelectorAll(STORY_ITEM_SELECTOR))
      .concat(ownLabelNodes(root))
      .filter((el) => !el.closest("article"));

    // Group the bubbles by the row they sit in.
    const rows = new Map();
    for (const el of candidates) {
      const row = storyRow(el);
      if (!row) {
        if (!isOwnStory(el)) {
          tag(el.closest("li, [role='menuitem'], [role='listitem']") || soleWrapper(el, 3), "stories");
        }
        continue;
      }
      if (!rows.has(row)) rows.set(row, []);
      rows.get(row).push(el);
    }

    for (const [row, items] of rows) {
      row.setAttribute("data-ic-tray", "1");
      const list = bubbleList(row, items);
      // Every bubble is checked on each pass, because Instagram adds bubbles
      // as you scroll sideways and re-renders the row now and then.
      for (const bubble of list.children) {
        if (bubble.id && bubble.id.startsWith("instaclean")) continue;
        const own = isOwnStory(bubble);
        const tags = (bubble.getAttribute("data-ic-hide") || "").split(/\s+/).filter(Boolean);
        if (own) {
          if (tags.includes("stories")) {
            bubble.setAttribute("data-ic-hide", tags.filter((t) => t !== "stories").join(" "));
          }
        } else {
          tag(bubble, "stories");
        }
      }
    }
  }

  function scanExplore(root) {
    if (pageType(location.pathname) !== "explore") return;
    const main = document.querySelector("main, [role='main']") || document.body;
    const tiles = main.querySelectorAll(
      'a[href^="/p/"]:not([data-ic-e]), a[href*="/reel/"]:not([data-ic-e]), a[href^="/tv/"]:not([data-ic-e])'
    );
    for (const a of tiles) {
      a.setAttribute("data-ic-e", "1");
      // Hide the biggest block that holds grid tiles but not the search box.
      tag(highestWithout(a, main, "input"), "explore");
    }
  }

  function isSearchResultPath(path) {
    return (
      /^\/explore\/tags\//i.test(path) ||
      /^\/explore\/locations\//i.test(path) ||
      /^\/explore\/search\/keyword/i.test(path) ||
      /^\/explore\/audio\//i.test(path)
    );
  }

  function scanSearch(root) {
    const links = root.querySelectorAll(
      'a[href*="/explore/"]:not([data-ic-q])'
    );
    for (const a of links) {
      a.setAttribute("data-ic-q", "1");
      const path = hrefPath(a);
      if (!path || !isSearchResultPath(path)) continue;
      // Hashtags inside captions and comments are plain text links; only hide
      // result rows, which carry an icon or picture and sit outside posts.
      if (a.closest("article, h1")) continue;
      if (!a.querySelector("img, svg, canvas")) continue;
      const row = a.closest("li, [role='listitem'], [role='option'], [role='button']");
      tag(row && !row.matches("main, nav") ? row : a, "search");
    }
  }

  // Suggested posts and ads carry a "Follow" button, "Suggested for you" or
  // "Sponsored" near the top of the post. (English labels; Instagram's own
  // wording, so other languages are not detected.)
  const SUGGESTED_TEXT = /^(suggested for you|suggested posts?|sponsored|paid partnership)$/i;

  function scanSuggested(root) {
    if (pageType(location.pathname) !== "home") return;
    const posts = root.querySelectorAll("article:not([data-ic-sg])");
    for (const article of posts) {
      // Wait until the post has rendered its header before deciding.
      const header = article.querySelector("header") || article.firstElementChild;
      if (!header || !header.textContent.trim()) continue;
      article.setAttribute("data-ic-sg", "1");
      let suggested = false;
      for (const node of header.querySelectorAll("button, [role='button'], span, div, a")) {
        if (node.children.length > 1) continue;
        const text = (node.textContent || "").trim();
        if (!text || text.length > 40) continue;
        if (SUGGESTED_TEXT.test(text) || (/^follow$/i.test(text) && node.closest("button, [role='button']"))) {
          suggested = true;
          break;
        }
      }
      if (suggested) tag(article, "suggested");
    }
  }

  // "You're all caught up" marks where Instagram switches to suggested posts.
  const CAUGHT_UP_TEXT = /^(you['’]re all caught up|you have completely caught up|suggested posts)/i;

  // The block (child of the feed list) that holds `el`.
  function feedBlock(el) {
    let node = el;
    while (node.parentElement && !node.parentElement.querySelector("article")) {
      node = node.parentElement;
      if (node.matches("main, [role='main'], body")) return null;
    }
    return node.parentElement ? node : null;
  }

  function scanCaughtUp(root) {
    if (pageType(location.pathname) !== "home") return;
    const main = document.querySelector("main, [role='main']");
    if (!main) return;
    for (const node of main.querySelectorAll("span, h1, h2, h3, h4, div")) {
      if (node.children.length > 2) continue;
      const text = (node.textContent || "").trim();
      if (!text || text.length > 60 || !CAUGHT_UP_TEXT.test(text)) continue;
      if (node.closest("article, [data-ic-cutoff]")) continue;
      const block = feedBlock(node);
      // Everything from this block onward (via CSS "~") is suggested content.
      if (block) {
        block.setAttribute("data-ic-cutoff", "1");
        tag(block, "suggested");
      }
    }
  }

  // With the Home feed off, hide the whole feed column (posts, "caught up",
  // suggested posts and the loader), keeping the top bar and the stories row.
  const FEED_KEEP =
    '[data-ic-tray], #instaclean-feed-note, input, svg[aria-label="Instagram" i], ' +
    '[aria-label*="notification" i], [aria-label*="new post" i], [aria-label*="direct" i], ' +
    STORY_ITEM_SELECTOR;

  function scanFeed() {
    if (pageType(location.pathname) !== "home") return;
    const main = document.querySelector("main, [role='main']");
    if (!main) return;
    const firstPost = main.querySelector("article");
    if (!firstPost) return;
    const column = highestWithout(firstPost, main, FEED_KEEP);
    if (column === main) return;
    if (!column.hasAttribute("data-ic-feedcol")) {
      column.setAttribute("data-ic-feedcol", "1");
      tag(column, "feed");
    }
    // Note sits right before the feed column, so it shows where posts were.
    const note = document.getElementById("instaclean-feed-note");
    if (!note || note.nextElementSibling !== column) {
      const fresh = note || el("div", { id: "instaclean-feed-note", role: "button", tabindex: "0" });
      fresh.textContent = "Home feed is off ⚙️";
      if (!fresh.dataset.bound) {
        fresh.dataset.bound = "1";
        fresh.addEventListener("click", (e) => {
          e.stopPropagation();
          togglePanel(true);
        });
      }
      if (column.parentElement) column.parentElement.insertBefore(fresh, column);
    }
  }

  // The Threads badge/link on profiles.
  function scanThreads(root) {
    const items = root.querySelectorAll(
      'a[href*="threads.net"]:not([data-ic-t]), a[href*="threads.com"]:not([data-ic-t]), ' +
        'svg[aria-label="Threads" i]:not([data-ic-t])'
    );
    for (const item of items) {
      item.setAttribute("data-ic-t", "1");
      const target = item.matches("a") ? item : item.closest("a, button, [role='button'], [role='link']") || item;
      tag(soleWrapper(target, 2), "threads");
    }
  }

  // Settings button in the bottom bar, in the slot where Reels was.
  const NAV_GEAR_ID = "instaclean-navgear";

  function placeNavGear() {
    if (document.getElementById(NAV_GEAR_ID)?.isConnected) {
      document.documentElement.setAttribute("data-ic-navgear", "on");
      return;
    }
    let reelsItem = null;
    for (const a of document.querySelectorAll('a[href="/reels/"], a[href="/reels"]')) {
      if (a.closest("article")) continue;
      reelsItem = soleWrapper(a, 4);
      break;
    }
    if (!reelsItem || !reelsItem.parentElement) {
      document.documentElement.setAttribute("data-ic-navgear", "off");
      return;
    }
    const gear = el("div", {
      id: NAV_GEAR_ID,
      role: "button",
      tabindex: "0",
      "aria-label": "Instaclean settings",
      class: reelsItem.getAttribute("class") || "",
    });
    gear.innerHTML = GEAR_SVG;
    gear.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      togglePanel();
    });
    reelsItem.parentElement.insertBefore(gear, reelsItem.nextSibling);
    document.documentElement.setAttribute("data-ic-navgear", "on");
  }

  function scan() {
    scanQueued = false;
    if (!document.body) return;
    const root = document.body;
    try { detectMyUsername(); } catch (_) {}
    try { scanReels(root); } catch (e) { console.warn("[Instaclean] reels", e); }
    try { scanStories(root); } catch (e) { console.warn("[Instaclean] stories", e); }
    try { scanExplore(root); } catch (e) { console.warn("[Instaclean] explore", e); }
    try { scanSearch(root); } catch (e) { console.warn("[Instaclean] search", e); }
    try { scanSuggested(root); } catch (e) { console.warn("[Instaclean] suggested", e); }
    try { scanCaughtUp(root); } catch (e) { console.warn("[Instaclean] caught up", e); }
    try { scanFeed(); } catch (e) { console.warn("[Instaclean] feed", e); }
    try { scanThreads(root); } catch (e) { console.warn("[Instaclean] threads", e); }
    try { placeNavGear(); } catch (e) { console.warn("[Instaclean] nav gear", e); }
    ensureUI();
  }

  let scanQueued = false;
  function scheduleScan() {
    if (scanQueued) return;
    scanQueued = true;
    (window.requestAnimationFrame || setTimeout)(scan);
  }

  // ---------------------------------------------------------------------------
  // UI: gear button, settings panel, toast
  // ---------------------------------------------------------------------------

  const GEAR_SVG =
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" ' +
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
    '<circle cx="12" cy="12" r="3"></circle>' +
    '<path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 ' +
    '1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 ' +
    '1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 ' +
    '4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 ' +
    '1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06' +
    'A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>';

  function el(tagName, attrs, children) {
    const node = document.createElement(tagName);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (k === "text") node.textContent = v;
      else node.setAttribute(k, v);
    }
    for (const child of children || []) node.appendChild(child);
    return node;
  }

  function buildPanel() {
    const panel = el("div", {
      id: "instaclean-panel",
      role: "dialog",
      "aria-label": "Instaclean settings",
      "data-open": "false",
    });

    const close = el("button", { class: "ic-close", "aria-label": "Close", text: "×" });
    close.addEventListener("click", () => togglePanel(false));
    panel.appendChild(
      el("div", { class: "ic-head" }, [el("span", { class: "ic-title", text: "Instaclean" }), close])
    );

    for (const key of Object.keys(LABELS)) {
      const [name, desc] = LABELS[key];
      const row = el(
        "div",
        { class: "ic-row", role: "switch", tabindex: "0", "data-key": key, "aria-checked": String(!!settings[key]) },
        [
          el("span", {}, [
            el("span", { class: "ic-name", text: name }),
            el("span", { class: "ic-desc", text: desc }),
          ]),
          el("span", { class: "ic-switch", "aria-hidden": "true" }),
        ]
      );
      const flip = () => setSetting(key, !settings[key]);
      row.addEventListener("click", flip);
      row.addEventListener("keydown", (e) => {
        if (e.key === " " || e.key === "Enter") {
          e.preventDefault();
          flip();
        }
      });
      panel.appendChild(row);
    }

    const hideGear = el("button", { text: "Hide this button" });
    hideGear.addEventListener("click", () => {
      setSetting("showGear", false);
      togglePanel(false);
      toast("Open settings again: instagram.com/#instaclean");
    });
    const repo = el("a", { href: REPO_URL, target: "_blank", rel: "noopener", text: "v" + VERSION + " · GitHub" });
    const debug = el("button", { class: "ic-debug", text: "Copy debug info" });
    debug.addEventListener("click", (e) => {
      e.stopPropagation();
      copyDebugInfo();
    });
    panel.appendChild(el("div", { class: "ic-foot" }, [repo, debug, hideGear]));
    return panel;
  }

  function ensureUI() {
    if (!document.body) return;
    injectStyle();

    let gear = document.getElementById("instaclean-gear");
    if (!gear) {
      gear = el("div", {
        id: "instaclean-gear",
        role: "button",
        tabindex: "0",
        "aria-label": "Instaclean settings",
        title: "Instaclean settings",
      });
      gear.innerHTML = GEAR_SVG;
      gear.addEventListener("click", (e) => {
        e.stopPropagation();
        togglePanel();
      });
      document.body.appendChild(gear);
    }
    gear.style.display = settings.showGear ? "" : "none";

    if (!document.getElementById("instaclean-panel")) document.body.appendChild(buildPanel());
    if (!document.getElementById("instaclean-toast")) {
      document.body.appendChild(el("div", { id: "instaclean-toast", role: "status", "aria-live": "polite" }));
    }
  }

  function togglePanel(force) {
    const panel = document.getElementById("instaclean-panel");
    if (!panel) return;
    const open = typeof force === "boolean" ? force : panel.getAttribute("data-open") !== "true";
    panel.setAttribute("data-open", String(open));
  }

  function setSetting(key, value) {
    settings[key] = value;
    saveSettings();
    applySettingsToRoot();
    const row = document.querySelector('#instaclean-panel .ic-row[data-key="' + key + '"]');
    if (row) row.setAttribute("aria-checked", String(!!value));
    const gear = document.getElementById("instaclean-gear");
    if (gear) gear.style.display = settings.showGear ? "" : "none";
    // A newly blocked page should not stay open.
    lastPath = null;
    checkLocation();
  }

  // A text outline of the page structure (no post content, usernames hidden)
  // that people can paste into a bug report when Instagram's layout changes.
  function outline(node, depth, maxDepth, lines) {
    if (!node || depth > maxDepth || lines.length > 400) return;
    const KEEP = /^(stories|highlights|explore|tags|locations|search|keyword|direct|inbox|reels?|p|tv|accounts)$/i;
    const anon = (v) =>
      v
        .replace(/^(https?:\/\/[^/]+)?(\/[^?#]*)?.*$/, (all, host, path) =>
          all.startsWith("/") || host
            ? (host ? host.replace(/\/\/[^/]+/, "//HOST") : "") +
              (path || "").split("/").map((seg) => (!seg || KEEP.test(seg) ? seg : "X")).join("/")
            : all
        )
        .replace(/(story by )[^,]+/gi, "$1USER")
        .replace(/[^\s]+'s (story|profile picture)/gi, "USER's $1");
    const parts = [node.tagName.toLowerCase()];
    for (const attr of ["role", "aria-label", "href", "data-ic-hide", "data-ic-tray"]) {
      const v = node.getAttribute(attr);
      if (v) parts.push(attr + '="' + anon(v).slice(0, 60) + '"');
    }
    const ox = getComputedStyle(node).overflowX;
    if (ox && ox !== "visible") parts.push("overflowX=" + ox);
    const ownText = Array.from(node.childNodes)
      .filter((n) => n.nodeType === 3)
      .map((n) => n.textContent.trim())
      .join(" ")
      .trim();
    if (ownText) parts.push(/^(your story|add to story)$/i.test(ownText) ? "text=" + ownText : "text=…");
    if (node.children.length) parts.push("children=" + node.children.length);
    lines.push("  ".repeat(depth) + parts.join(" "));
    for (const child of node.children) outline(child, depth + 1, maxDepth, lines);
  }

  function copyDebugInfo() {
    const lines = [
      "Instaclean " + VERSION,
      "page: " + pageType(location.pathname) + " (" + location.pathname.replace(/^\/[^/]+\/$/, "/USER/") + ")",
      "ua: " + navigator.userAgent,
      "settings: " + JSON.stringify(settings),
      "",
    ];
    const first = Array.from(document.querySelectorAll(STORY_ITEM_SELECTOR))
      .concat(ownLabelNodes(document.body))
      .find((n) => !n.closest("article"));
    if (first) {
      let top = first.closest("[data-ic-tray]") || first;
      for (let i = 0; i < 2 && top.parentElement && !top.parentElement.matches("main, body"); i++) top = top.parentElement;
      lines.push("== stories row ==");
      outline(top, 0, 14, lines);
    } else {
      lines.push("== no story elements found ==");
      const main = document.querySelector("main, [role='main']");
      if (main) outline(main, 0, 6, lines);
    }
    const text = lines.join("\n");
    const done = () => toast("Debug info copied. Paste it to whoever is helping");
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, () => showDebugText(text));
    } else {
      showDebugText(text);
    }
  }

  function showDebugText(text) {
    const box = document.createElement("textarea");
    box.value = text;
    box.style.cssText =
      "position:fixed;inset:10% 5%;z-index:2147483647;width:90%;height:70%;font:11px monospace;";
    document.body.appendChild(box);
    box.focus();
    box.select();
    box.addEventListener("blur", () => box.remove());
    toast("Select all and copy, then tap outside");
  }

  let toastTimer = null;
  function toast(message) {
    const node = document.getElementById("instaclean-toast");
    if (!node) return;
    node.textContent = message;
    node.setAttribute("data-show", "true");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => node.setAttribute("data-show", "false"), 1800);
  }

  // Visiting instagram.com/#instaclean opens the settings panel (and brings
  // the gear back if it was hidden).
  function checkHash() {
    if (location.hash.toLowerCase() === "#instaclean") {
      if (!settings.showGear) setSetting("showGear", true);
      ensureUI();
      togglePanel(true);
      try {
        history.replaceState(history.state, "", location.pathname + location.search);
      } catch (_) {}
    }
  }

  // ---------------------------------------------------------------------------
  // Start
  // ---------------------------------------------------------------------------

  // At document-start the <html> element may not exist yet.
  function whenRoot(fn) {
    if (document.documentElement) return fn();
    const mo = new MutationObserver(() => {
      if (document.documentElement) {
        mo.disconnect();
        fn();
      }
    });
    mo.observe(document, { childList: true });
  }

  whenRoot(() => {
    applySettingsToRoot();
    injectStyle();
  });

  // Safari's "Open in the Instagram app" banner comes from this meta tag.
  // Removing it as early as possible stops Safari from showing the banner.
  function removeAppBanner() {
    document
      .querySelectorAll('meta[name="apple-itunes-app"], meta[property="apple-itunes-app"]')
      .forEach((m) => m.remove());
  }
  removeAppBanner();
  const bannerObserver = new MutationObserver(removeAppBanner);
  bannerObserver.observe(document, { childList: true, subtree: true });
  document.addEventListener(
    "DOMContentLoaded",
    () => {
      removeAppBanner();
      bannerObserver.disconnect();
    },
    { once: true }
  );
  checkLocation();

  window.addEventListener("click", onClickCapture, true);
  window.addEventListener("popstate", checkLocation);
  window.addEventListener("hashchange", checkHash);
  // Instagram changes pages with history.pushState, which fires no event the
  // content script can hear, so the URL is also checked on a short timer.
  setInterval(checkLocation, 400);

  // Close the panel when tapping outside it.
  document.addEventListener(
    "click",
    (e) => {
      const panel = document.getElementById("instaclean-panel");
      if (panel && panel.getAttribute("data-open") === "true" && !e.target.closest("#instaclean-panel, #instaclean-gear, #instaclean-navgear")) {
        togglePanel(false);
      }
    },
    true
  );

  // Pick up setting changes made in another tab.
  window.addEventListener("storage", (e) => {
    if (e.key !== STORAGE_KEY) return;
    settings = loadSettings();
    applySettingsToRoot();
    document.querySelectorAll("#instaclean-panel .ic-row").forEach((row) => {
      row.setAttribute("aria-checked", String(!!settings[row.getAttribute("data-key")]));
    });
  });

  function start() {
    injectStyle();
    ensureUI();
    scan();
    checkHash();
    try {
      const pending = sessionStorage.getItem("instaclean:toast");
      if (pending) {
        sessionStorage.removeItem("instaclean:toast");
        toast(pending);
      }
    } catch (_) {}
    // Runs as a microtask right after Instagram changes the page, which is
    // before the browser paints, so nothing hidden is ever shown, even for
    // a frame (e.g. when switching back to Home or Search from another tab).
    new MutationObserver(() => {
      checkLocation();
      scanQueued = false;
      scan();
    }).observe(document.body, { childList: true, subtree: true });
  }

  if (document.body) start();
  else document.addEventListener("DOMContentLoaded", start, { once: true });
})();
