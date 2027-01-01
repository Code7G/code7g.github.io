# code7g.github.io

The Code7G website, served by GitHub Pages from `main`. Plain HTML and one CSS file, with no build step or trackers. Pages make no external requests; the only exception is an app's video, which loads from youtube-nocookie.com after the visitor presses play.

## Layout

- `index.html`: home page
- `apps/index.html`: all apps, one card each
- `apps/<app>/index.html`: one page per app
- `apps/<app>/privacy/index.html`: that app's privacy policy
- `privacy/index.html`: list of all privacy policies
- `apps/<app>/terms/index.html`: that app's terms of service, and `terms/index.html`: list of all terms pages (every footer links it)
- `apps/<app>/privacy/ios/index.html` and `apps/<app>/terms/ios/index.html`: the iPhone versions (Billhook and ReadMD: iPhone and iPad), for apps that have them (these two, Motivational Alarm, Square Race, The Brotherhood and The Sisterhood). The pages one level up are for Android (ReadMD: Android and Windows) and keep their addresses, because Play Console points at them. The two versions link to each other in the `.for-platform` line under the title, and both are in the lists.
- `404.html`: shown for any missing page (its links are absolute because it can be served at any depth)
- `assets/css/site.css`, `assets/js/site.js`, `assets/favicon.svg`: shared by every page
- `assets/img/code7g/`: the Code7G logo. `logo-source.png` is the original (460 px, the GitHub avatar); `apple-touch-icon.png` (180 px) is made from it and linked from every page. The favicon and the header mark are a "7G" tile in the logo's gradient, because the full "code7G" text can't be read at 16 to 30 px.
- `assets/img/<app>/`: `icon.webp` (256 px), store screenshots (540 x 960 WebP, from the newest phone set in the app's `assets/store-listing/v<N>/`) and `feature.webp` (1024 x 500, the Play feature graphic). G7Keyboard's icon is still PNG. AGTA is a terminal tool with no store listing: its screenshots are 1200 x 600 terminal captures (shown with `.shots-wide`), and its icon and feature image were drawn for the site.
- `assets/img/<app>/ios/`: iPhone screenshots, 540 px wide WebP at quality 82, like the others, in the iPhone's taller shape (540 x 1173). Only Billhook has them.
- Colours: sampled from the logo, aqua `#1ff2cb` (top-left) to purple `#b260ee` (bottom-right). These are `--logo-*` in `site.css` and the stops in `favicon.svg`, and are used only where nothing has to be read on them (logo mark, favicon, glows, card hover border, button glow). White text on a gradient uses `--grad-*` (`#08826b` to `#a23fea`), gradient text on the light background uses `--text-grad-*` (`#077c66` to `#9d35e9`) and light-mode links use `#8918dd`: deeper shades of the same two hues that pass WCAG AA. In dark mode the headline gradient and links use the logo colours themselves.
- Videos: each live app's page has a "Video" section after the screenshots. The panel is a link to the video on YouTube; `site.js` turns it into a button that swaps in the `youtube-nocookie.com` player, so nothing may be loaded from YouTube before that (no thumbnails from YouTube, no iframe in the HTML).
- Animations: scroll reveal (in `site.js`), hero headline shimmer, hero icon float, card and button hover. All of them are off when the visitor's system asks for reduced motion.
- `tools/check_links.py`: offline check of every link, image and anchor (see below)
- `PUBLISH-NOTES.md`: the public URL of each privacy policy and terms page, for Play Console and App Store Connect, and what to do when an app goes live on the App Store

Keep these files exactly as they are: `app-ads.txt` (AdMob), `google298c2faf006c294c.html` (Search Console) and `robots.txt`.

## The App Store switch

`APP_STORE` at the top of `assets/js/site.js` has one line per app. An empty value (`""`) is off. An address of the form `https://apps.apple.com/app/id<number>` turns that app on, on every page at once. `python tools/check_links.py` prints which apps are on.

The HTML never contains an App Store address. What depends on the switch is marked with these attributes, each with the app's folder name as its value unless noted:

- `<template data-app-store="<app>">`: shown when the app is on. A browser neither shows nor loads what is inside a template, so nothing appears when the app is off, the address is mistyped or JavaScript is disabled.
- `data-app-store-link` (no value): on the button inside a template. The script gives it the address.
- `data-app-store-off`: removed when the app is on, for example Billhook's "Coming soon".
- `data-app-store-move`: a card on `apps/index.html` that moves from "Coming soon" to the released apps when the app is on.
- `data-app-store-needs-pictures` (no value): on the iPhone picture row and the "Android" label above the other row. They appear only when the app is on and the iPhone row lists at least one picture.

The switch controls the "View on the App Store" button (on the app's page and on its card in `apps/index.html`), the "On the App Store" label, the iPhone picture row, the iPhone part of "Platform" and other wording where a page has it, and the app page's links to the iPhone policy and terms. The iPhone policy and terms pages, and their rows in the lists, do not depend on it: Apple asks for the address before it reviews an app.

On `apps/index.html` a card is a `<div class="card">`. The link in its heading (`.card-link`) covers the whole card, and the App Store button lies above it, because HTML doesn't allow a link inside a link.

To preview an app with its switch on, put its address in, open the page locally, and set the line back to `""` before committing.

## Adding iPhone pages and pictures to an app

1. **Policy and terms:** copy `apps/billhook/privacy/ios/` and `apps/billhook/terms/ios/` (an app with a one-time purchase), Motivational Alarm's (subscriptions and a virtual currency) or ReadMD's (a free app) to the same place under the app. Rewrite the text for what that app does on iPhone, and set the title, description, canonical address, `og:` tags and date. Keep the paragraphs Apple requires in the terms: the first paragraph of the licence section, the export paragraph under "Acceptable use", the last paragraph of "Third-party services", the "Apple" section and the contact details.
2. In the app's Android privacy and terms pages, add the `.for-platform` line as in Billhook's.
3. In `privacy/index.html` and `terms/index.html`, label the app's row with its platform and add an iPhone row below it, as Billhook has.
4. On the app's page, add the "For iPhone and iPad" line ("For iPhone" when the app has no iPad version) under the buttons and the iPhone part of "Platform", each in its template, as on Billhook's page.
5. **Pictures:** put them in `assets/img/<app>/ios/` at the size above and list them as `<img>` elements in the empty iPhone row on the app's page, with `alt`, `width="540" height="1173"`, `loading="lazy"` and `decoding="async"`.
6. Add the new addresses to `sitemap.xml` and `PUBLISH-NOTES.md`, then run `python tools/check_links.py`.

## Adding an app

1. Copy `apps/square-race/` to `apps/<new-app>/` and change the text, images and links.
2. Add its images to `assets/img/<new-app>/`, resized to the sizes above.
3. Add a card to `apps/index.html` and `index.html` (and its icon to the home page's `hero-art` block if it is live). Once it's on Google Play, set its status to `status-live` "On Google Play" and add the "Get it on Google Play" button on its page. If it has a listing video, copy the "Video" section from a live app's page and change the name and the video ID (it appears three times).
4. If it has a privacy policy, add `apps/<new-app>/privacy/index.html` (copy an existing one) and list it in `privacy/index.html`.
   Do the same for its terms of service: `apps/<new-app>/terms/index.html`, listed in `terms/index.html`.
5. Add the new URLs to `sitemap.xml`, and any new privacy policy URL to `PUBLISH-NOTES.md`.
6. Run `python tools/check_links.py` and fix anything it reports.

## Preview locally

From this folder: `python -m http.server 8000`, then open http://localhost:8000/.

## Checking links

`python tools/check_links.py` reads every `.html` file and reports links or images that point to a missing file, `#anchors` with no matching id, images without `alt` or `width`/`height`, unknown `mailto:` addresses, canonical addresses that don't match the page, and em-dashes. For the App Store switch it checks that every address in `APP_STORE` has the right form, that no App Store link or button stands outside the switch, that each app in the list has its button on both pages, and that an app that is on has its iPhone policy and terms, linked from its page, the lists and the Android pages. External links are only listed, not fetched. It exits with 1 when something is wrong.

## Updating images

Screenshots were last refreshed on 2026-11-17 (Motivational Alarm v7, G7Keyboard v6, Square Race v9, Billhook v3; ReadMD v2, cut to 9:16 from the bottom because its originals are 1:2; ShareWave v1; The Brotherhood v2 and The Sisterhood v3 were already current). They were resized with Pillow (Lanczos) and saved as WebP at quality 82. 7GLauncher (v6) and WakeWay (v2) were added on 2026-11-23, resized with ImageMagick (Lanczos, WebP quality 82). Any tool that writes 540 x 960 images works the same.

AGTA's screenshots (2026-11-23) are real AGTA sessions: the built app run in PowerShell inside a pseudo-terminal (node-pty), the screen read with @xterm/headless, drawn to HTML in a Cascadia Mono terminal frame and captured with headless Edge. The prompt is AGTA's test prompt (`PS > `) and PSReadLine's history prediction was turned off, so no real paths or history show. To redo them, capture the same commands again (`git commit -`, `l`, `tar -`, `agta explain "tar -xzvf archive.tgz"`) the same way.
