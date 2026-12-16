# Instaclean

**Instagram without Reels.** Instaclean is a free, open-source userscript for instagram.com. It hides Reels everywhere and leaves the rest of Instagram alone: your feed, DMs, profiles, posting, comments and account search all keep working.

It runs in Safari on iPhone (no Mac, no sideloading, no developer account) and in desktop browsers too.

## What it does

| | |
|---|---|
| **Hides Reels** | The Reels tab, Reels in your home feed, suggested Reels rows, the Reels tab on profiles. Opening a Reel link sends you back home instead. |
| **Accounts-only search** | Search still finds people. Hashtag, place and keyword results (which lead to Reels grids) are hidden. |
| **Hides the Explore grid** | The search bar stays; the endless grid under it goes away. |
| **Home feed switches** | Hide suggested posts and ads so Home only shows people you follow (this also removes "You're all caught up" and everything after it), or turn the Home feed off completely. Stories, DMs, search and profiles keep working. |
| **Stories switch** | Hide other people's stories and highlights whenever you want. Your own "Your story" bubble stays so you can still post and view yours. |
| **No Threads icon** | The Threads badge on profiles is removed. |

Everything can be switched on or off from the ⚙️ button, which takes the Reels spot in the middle of the bottom bar.

Defaults: Reels hidden, Explore grid hidden, accounts-only search on, Stories and Home feed shown.

## See what it hides

*Illustrations with made-up accounts, not real screenshots. Red dashed boxes are what Instaclean removes.*

### Home
<img src="docs/images/home.png" alt="Home before and after: Reels post, suggested post, other people's stories and the Reels button are removed" width="640">

### Home feed off (optional)
<img src="docs/images/home-feed-off.png" alt="With Hide home feed on, Home shows only the stories row and a 'Home feed is off' note" width="640">

### Search
<img src="docs/images/search.png" alt="Search before and after: hashtag, place and keyword results and the Explore grid are removed; accounts stay" width="640">

### Profiles
<img src="docs/images/profile.png" alt="Profile before and after: Reels tab, Threads badge and highlights are removed" width="640">

### Settings
<img src="docs/images/settings.png" alt="The settings menu opened from the gear button in the bottom bar" width="420">

## Install on iPhone or iPad

You need Safari and the free [Userscripts](https://apps.apple.com/app/userscripts/id1463298887) app (open source, by quoid).

1. **Install Userscripts** from the App Store and open it once. When it asks for a scripts folder, pick or create any folder (for example *On My iPhone › Userscripts*).
2. **Turn on the extension:** Settings › Apps › Safari › Extensions › Userscripts → on. Under permissions, set **All Websites** to **Allow** (the extension needs access to both raw.githubusercontent.com, to install the script, and instagram.com, to run it).
3. **Install Instaclean:** in Safari, open
   `https://raw.githubusercontent.com/SmaranKudapa/Instaclean/main/instaclean.user.js`
   Tap the extensions button in the address bar (the puzzle piece or ᴀA icon) › **Userscripts**. If Safari asks for permission, tap **Always Allow on This Website**. Then tap **Install**.
4. **Check it installed:** on any page in Safari, tap the extensions button › **Userscripts**. *Instaclean* should be in the script list and switched on (the folder button there shows all your installed scripts).
5. **Open instagram.com in a normal Safari tab** and log in. Reels should be gone, and a ⚙️ button replaces Reels in the bottom bar. If Safari asks whether Userscripts can access instagram.com, tap **Always Allow on This Website**, then reload.

### Not working?

**Something not hidden that should be?** Instagram may have changed its layout. Open settings, tap **Copy debug info**, and paste it into a [new issue](https://github.com/SmaranKudapa/Instaclean/issues). It describes the page's structure only: no posts, and usernames are replaced with placeholders.

**No ⚙️ button means the script isn't running.** Check these in order:

- **Are you in a Home Screen web app?** Extensions don't run there. Test in a normal Safari tab first (see the Home Screen section below). A web app also keeps its own separate login, which is why it can act like a fresh install ("Save login info?" and so on). Delete the icon and add it again with *Open as Web App* off, or use the Shortcuts method.
- **Permission for instagram.com:** on instagram.com, tap the ᴀA / puzzle icon › Userscripts › **Always Allow on This Website**, then reload.
- **Is the script installed and on?** On instagram.com, tap the extensions button › Userscripts and look for *Instaclean* in the list. If it's missing, the install prompt never appeared, usually because Userscripts wasn't allowed on raw.githubusercontent.com. Allow it and redo step 3.
- **Extension on at all?** Settings › Apps › Safari › Extensions › Userscripts.
- **Private Browsing?** Extensions are off in private tabs unless you turn on *Allow in Private Browsing* for Userscripts (same Settings page). In a private tab your Instaclean settings and Instagram login reset when you close it, so a normal tab works better.

### Put it on your Home Screen

1. On instagram.com in Safari, tap **Share › Add to Home Screen**.
2. **Turn off "Open as Web App"**, then tap Add.

   This matters: Safari extensions don't run inside Home Screen web apps, so with the toggle on, Instaclean won't load. With it off, the icon opens Instagram in a Safari tab where Instaclean works.

**Seeing an "Open in the Instagram app" banner at the top?** Your iPhone adds it because the Instagram app is installed, and no website or extension can remove it. To get rid of it, delete the Instagram app. You can still post, DM and view stories through Instaclean in Safari, but you won't get push notifications.

**Want a custom icon?** Use the Shortcuts app instead: new shortcut › *Open URLs* › `https://www.instagram.com/` › Add to Home Screen, then pick any icon and name.

**Optional, if you keep the real Instagram app for notifications:** Shortcuts › Automation › *App* › Instagram › *Is Opened* › run a shortcut that opens `https://www.instagram.com/` in Safari. Opening the app then bounces you to the Reels-free version.

## Install on a computer or Android

Instaclean works with any userscript manager:

- **Chrome, Edge, Firefox, Safari (Mac):** install [Tampermonkey](https://www.tampermonkey.net/) or [Violentmonkey](https://violentmonkey.github.io/), then open the raw script link above and click Install.
- **Android:** Firefox for Android supports the Tampermonkey and Violentmonkey add-ons; install one, then open the raw script link.

Instagram's desktop layout is different from its phone layout, so a few things may look slightly different there.

## Settings

Tap the ⚙️ button in the bottom bar (or the "Home feed is off ⚙️" message) to open settings. Changes apply instantly and are saved in your browser.

On layouts without a bottom bar (like desktop), the ⚙️ button floats in the corner instead.

You can also open settings anytime by going to **instagram.com/#instaclean**.

## Updates

Instagram changes its website often, so update Instaclean now and then.

- **iPhone (Userscripts):** updates are manual. In Safari, tap the extensions button › **Userscripts**, then tap the **Update** button (circular arrows) at the top of the popup and update Instaclean. Or just open the raw script link again and tap **Install** to replace your copy. Reload instagram.com afterward.
- **Tampermonkey / Violentmonkey:** they check this repo for new versions automatically.

## Privacy

Instaclean makes no network requests of its own, has no analytics, and never sees your password. It only changes what's shown on instagram.com. Your settings are stored in your own browser.

## Limitations

- **Instagram's website changes.** Instaclean looks for links and labels rather than Instagram's random class names, which makes it sturdier, but a redesign can still break something. If Reels sneak back in, [open an issue](https://github.com/SmaranKudapa/Instaclean/issues).
- **Suggested-post detection reads English labels** ("Suggested for you", "Sponsored", a "Follow" button). With Instagram set to another language, use *Hide home feed* instead.
- **Some videos aren't marked as Reels.** Instaclean hides posts that link to a Reel. Ordinary video posts stay.
- **No push notifications.** It's the Instagram website, so you get what the website offers. A few app-only features aren't on the web.
- **Safari's address bar stays visible**, since Instaclean has to run inside Safari. Websites and extensions can't press Safari's *Hide Toolbar* button for you.
- **"Open in the Instagram app" banner:** iPhone shows this because the Instagram app is installed, and no website or extension can remove it. Deleting the Instagram app makes it go away (and removes the Reels temptation too).

## Contributing

Pull requests are welcome, especially fixes when Instagram changes its layout.

- All the logic is in [`instaclean.user.js`](instaclean.user.js). Hiding works by tagging elements with `data-ic-hide="reels|stories|explore|search"`; CSS hides tagged elements when that setting is on.
- The README illustrations are generated from [`docs/mockups/build.py`](docs/mockups/build.py) (run it to rebuild them after changes).
- Tests run the script against mock Instagram pages in headless Chromium:

  ```bash
  pip install playwright
  python -m playwright install chromium
  python tests/test_instaclean.py
  ```
- When you change the script, bump `@version` in the header (and `VERSION` in the code) so installed copies pick up the update.

## Disclaimer

Instaclean is an independent project. It is not affiliated with, endorsed by, or connected to Instagram or Meta. It doesn't use any Instagram API; it only changes how instagram.com looks in your own browser.

## License

[MIT](LICENSE)
