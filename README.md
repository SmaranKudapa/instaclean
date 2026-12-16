<p align="center">
  <img src="app/Resources/Assets.xcassets/AppIcon.appiconset/icon-1024.png" width="96" alt="Instaclean icon">
</p>

<h1 align="center">Instaclean</h1>

<p align="center"><b>Instagram without Reels.</b><br>
Keep your feed, DMs, profiles and search. Lose Reels, Explore and the endless suggested posts.<br>
Free and open source. No Mac needed.</p>

<p align="center">
  <a href="#-pick-how-you-want-to-use-it">Get started</a> ·
  <a href="#-see-what-it-hides">See it</a> ·
  <a href="#-settings">Settings</a> ·
  <a href="#-faq--troubleshooting">Help</a>
</p>

---

## 🧭 Pick how you want to use it

There are **two ways** to use Instaclean. Both run the exact same code and get the same features and fixes.

| | 🧭 **Method 1: Safari** | 📱 **Method 2: The app** |
|---|---|---|
| **What it is** | A script that runs on instagram.com in Safari | A full-screen iPhone app with Instaclean built in |
| **Setup time** | ~3 minutes, all on your phone | ~20 minutes, needs a computer once (Windows is fine) |
| **Safari toolbar** | Stays visible | ✅ None, it looks like a real app |
| **"Open in the Instagram app" banner** | Shows if the Instagram app is installed | ✅ Never |
| **Updates** | Tap *Update* in Userscripts | ✅ Feature fixes download by themselves; new app versions show up in SideStore |
| **Catch** | Toolbar stays | Apple makes free sideloaded apps re-sign every 7 days (SideStore does it for you automatically) |
| **Cost** | Free | Free |

👉 **Not sure?** Start with **Method 1**. You can switch to the app later; nothing is lost.

<details>
<summary><b>🧭 Method 1: Safari (tap to open the steps)</b></summary>

<br>

You need Safari and the free [Userscripts](https://apps.apple.com/app/userscripts/id1463298887) app (open source, by quoid).

1. **Install Userscripts** from the App Store and open it once. When it asks for a scripts folder, pick or create any folder (for example *On My iPhone › Userscripts*).
2. **Turn on the extension:** Settings › Apps › Safari › Extensions › Userscripts → on. Under permissions, set **All Websites** to **Allow** (it needs raw.githubusercontent.com to install the script and instagram.com to run it).
3. **Install Instaclean:** in Safari, open
   ```
   https://raw.githubusercontent.com/SmaranKudapa/Instaclean/main/instaclean.user.js
   ```
   Tap the **ᴀA** (or puzzle-piece) icon in the address bar › **Userscripts**. If Safari asks, tap **Always Allow on This Website**. Then tap **Install**.
4. **Open instagram.com in a normal Safari tab** and log in. Reels are gone and a ⚙️ button replaces Reels in the bottom bar.

**Put it on your Home Screen**

1. On instagram.com, tap **Share › Add to Home Screen**.
2. **Turn off "Open as Web App"**, then tap Add. Safari extensions don't run inside Home Screen web apps, so with the toggle on, Instaclean won't load (and you'll get logged out).

*Custom icon:* Shortcuts app › new shortcut › *Open URLs* › `https://www.instagram.com/` › Add to Home Screen.

**Updating:** in Safari tap **ᴀA › Userscripts › Update** (circular arrows), then reload Instagram. Or open the install link again and tap **Install**.

</details>

<details>
<summary><b>📱 Method 2: The app (tap to open the steps)</b></summary>

<br>

The app isn't on the App Store, so you install it yourself with **SideStore**, a free tool that installs apps with your normal Apple ID. No developer account, no payment.

**One-time setup**

1. **Install SideStore on your iPhone** by following the official guide at **[docs.sidestore.io](https://docs.sidestore.io)**. This is the only part that needs a computer (Windows, Mac or Linux).
2. **Add the Instaclean source.** In SideStore, go to **Sources › +** and paste:
   ```
   https://github.com/SmaranKudapa/Instaclean/releases/latest/download/source.json
   ```
3. **Install Instaclean.** Open the Instaclean source (or the Browse tab), tap **Instaclean**, then **Free / Install**.
4. **Open Instaclean** and log in to Instagram. That's it.

**How updates work**

- **Feature fixes** (anything in the script) download automatically when you open the app, at most once an hour. Nothing to do.
- **New app versions** show up in SideStore's **My Apps** tab with an **Update** button.
- **The 7-day thing:** Apple only lets free accounts install apps for 7 days at a time. SideStore re-signs Instaclean in the background so it keeps working. If it ever stops opening, open SideStore and tap **Refresh**.

**Other ways to install**

Prefer AltStore or Sideloadly? Grab **`Instaclean.ipa`** from the [latest release](https://github.com/SmaranKudapa/Instaclean/releases/latest). AltStore can use the same source link above for updates; with Sideloadly you install the .ipa from your computer and refresh it every 7 days.

**Want no 7-day limit?** With a paid Apple Developer account ($99/year), apps you install last a year.

</details>

<details>
<summary><b>💻 Computer or Android</b></summary>

<br>

- **Chrome, Edge, Firefox, Safari (Mac):** install [Tampermonkey](https://www.tampermonkey.net/) or [Violentmonkey](https://violentmonkey.github.io/), open the install link from Method 1, and click Install. Updates are automatic.
- **Android:** Firefox for Android supports Tampermonkey and Violentmonkey. Install one, then open the install link.

Instagram's desktop layout differs from its phone layout, so a few things may look slightly different there.

</details>

---

## 👀 See what it hides

*Illustrations, not real screenshots: original mockups with made-up accounts and generated pictures. Red dashed boxes show what Instaclean removes.*

<details open>
<summary><b>Home</b></summary>
<br>
<img src="docs/images/home.png" alt="Home before and after: Reels, suggested posts, ads and other people's stories are removed" width="680">
</details>

<details>
<summary><b>Home feed off (optional)</b></summary>
<br>
<img src="docs/images/home-feed-off.png" alt="With Hide home feed on, Home shows only the stories row and a 'Home feed is off' note" width="680">
</details>

<details>
<summary><b>Search</b></summary>
<br>
<img src="docs/images/search.png" alt="Search before and after: the Explore grid and hashtag, place and keyword results are removed; accounts stay" width="680">
</details>

<details>
<summary><b>Profiles</b></summary>
<br>
<img src="docs/images/profile.png" alt="Profile before and after: Reels tab, Threads badge and highlights are removed" width="680">
</details>

<details>
<summary><b>Settings</b></summary>
<br>
<img src="docs/images/settings.png" alt="The settings menu opened from the gear button in the bottom bar" width="440">
</details>

---

## ⚙️ Settings

Tap **⚙️** in the middle of the bottom bar (where Reels used to be) or the "Home feed is off ⚙️" message. Changes apply instantly and are saved on your device.

| Switch | What it does | Default |
|---|---|---|
| **Hide Reels** | Reels tab, Reels in your feed, suggested Reels rows, the Reels tab on profiles. Reel links send you back home. | On |
| **Hide Stories** | Other people's stories and highlights. Your own "Your story" bubble stays so you can still post. | Off |
| **Hide Explore grid** | The grid under the search bar. Search still works. | On |
| **Hide home feed** | Every post on Home, plus "You're all caught up" and suggested posts. Stories, DMs, search and profiles still work. | Off |
| **Hide suggested posts & ads** | Home only shows people you follow. Stops at "You're all caught up". | Off |
| **Accounts-only search** | No hashtag, place or keyword results (they lead to Reels grids). | On |

Always on: the Threads badge on profiles is removed. Settings can also be opened from **instagram.com/#instaclean**.

---

## ❓ FAQ & troubleshooting

<details>
<summary><b>Safari: there's no ⚙️ button</b></summary>
<br>

The script isn't running. Check in order:

- **Home Screen web app?** Extensions don't run there (and it keeps a separate login, which is why it asks "Save login info?" every time). Delete the icon and add it again with *Open as Web App* off.
- **Permission:** on instagram.com tap **ᴀA › Userscripts › Always Allow on This Website**, then reload.
- **Installed?** Tap **ᴀA › Userscripts** and look for *Instaclean*. If it's missing, the install prompt never appeared, usually because Userscripts wasn't allowed on raw.githubusercontent.com.
- **Private Browsing?** Extensions are off in private tabs unless you turn on *Allow in Private Browsing* for Userscripts. Settings and login reset when private tabs close.
</details>

<details>
<summary><b>Something isn't hidden that should be</b></summary>
<br>

Instagram changes its website often. Open ⚙️ settings, tap **Copy debug info**, and paste it into a [new issue](https://github.com/SmaranKudapa/Instaclean/issues). It only describes the page's structure: no posts, and usernames are replaced with placeholders.
</details>

<details>
<summary><b>Safari: can I get rid of the "Open in the Instagram app" banner or the toolbar?</b></summary>
<br>

No website or extension can remove either. The banner appears because the Instagram app is installed, so deleting the Instagram app removes it. For no toolbar and no banner at all, use **Method 2: the app**.
</details>

<details>
<summary><b>Does it get notifications?</b></summary>
<br>

No. Both methods use Instagram's website, which doesn't send push notifications on iPhone.
</details>

<details>
<summary><b>Is my login safe?</b></summary>
<br>

Instaclean never sees your password and has no analytics. The Safari script makes no network requests. The app only downloads one thing besides Instagram itself: the latest `instaclean.user.js` from this repo, so fixes arrive without reinstalling.
</details>

<details>
<summary><b>Known limitations</b></summary>
<br>

- Suggested-post detection reads English labels ("Suggested for you", "Sponsored", "Follow"). In other languages, use *Hide home feed*.
- Instaclean hides posts that link to a Reel. Ordinary video posts stay.
- A few app-only Instagram features aren't on the website.
</details>

---

## 🛠️ For developers

<details>
<summary><b>How the project is laid out</b></summary>
<br>

| Path | What |
|---|---|
| [`instaclean.user.js`](instaclean.user.js) | The script. All hiding logic lives here; both methods run it. |
| [`app/`](app) | The iPhone app: a full-screen `WKWebView` that injects the script and auto-updates it ([`ScriptStore.swift`](app/Sources/ScriptStore.swift)). |
| [`.github/workflows/build-app.yml`](.github/workflows/build-app.yml) | Builds the app on GitHub's free Mac runners and publishes `Instaclean.ipa` + `source.json` as a release. |
| [`tests/`](tests) | Runs the script against mock pages in headless Chromium. |
| [`docs/mockups/`](docs/mockups) | Generates the README illustrations. |

</details>

<details>
<summary><b>Making a change</b></summary>
<br>

1. Edit `instaclean.user.js` and bump `@version` (and `VERSION` in the code). Userscripts, Tampermonkey and the app all compare this number to decide whether to update.
2. Run the tests:
   ```bash
   pip install playwright && python -m playwright install chromium
   python tests/test_instaclean.py
   ```
3. Push to `main`. GitHub Actions rebuilds the app automatically when `app/` or the script changes; bump `app/VERSION` for a bigger app release.
4. Rebuild the illustrations if the UI changed: `python docs/mockups/build.py`.
</details>

---

## Disclaimer

Instaclean is an independent project. It is not affiliated with, endorsed by, or connected to Instagram or Meta. It doesn't use any Instagram API; it only changes how instagram.com looks on your own device.

## License

[MIT](LICENSE)
