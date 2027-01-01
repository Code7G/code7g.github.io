# Publish notes

What to do once this branch is merged into `main` and GitHub Pages has rebuilt (usually a minute or two).

## Privacy policy URLs for Play Console

Paste each one into Play Console > the app > Policy and programs > App content > Privacy policy.

| App | Privacy policy URL |
|---|---|
| Motivational Alarm | https://code7g.github.io/apps/motivational-alarm/privacy/ |
| G7Keyboard | https://code7g.github.io/apps/g7keyboard/privacy/ |
| Square Race | https://code7g.github.io/apps/square-race/privacy/ |
| The Brotherhood | https://code7g.github.io/apps/the-brotherhood/privacy/ |
| The Sisterhood | https://code7g.github.io/apps/the-sisterhood/privacy/ |
| 7GLauncher | https://code7g.github.io/apps/7glauncher/privacy/ |
| WakeWay | https://code7g.github.io/apps/wakeway/privacy/ |
| Billhook (not on Play yet, new) | https://code7g.github.io/apps/billhook/privacy/ |
| ReadMD | https://code7g.github.io/apps/readmd/privacy/ |
| ShareWave | https://code7g.github.io/apps/sharewave/privacy/ |

All privacy policies are listed at https://code7g.github.io/privacy/.

## Terms of Service URLs (added 16 November 2026)

Each app has its own terms page, effective 16 November 2026. Play Console has no required terms field for most apps; use these wherever a terms link is asked for (for example the subscription or store listing details, or in the app's About or Settings screen). All are listed at https://code7g.github.io/terms/.

| App | Terms of Service URL |
|---|---|
| Motivational Alarm | https://code7g.github.io/apps/motivational-alarm/terms/ |
| G7Keyboard | https://code7g.github.io/apps/g7keyboard/terms/ |
| Square Race | https://code7g.github.io/apps/square-race/terms/ |
| The Brotherhood | https://code7g.github.io/apps/the-brotherhood/terms/ |
| The Sisterhood | https://code7g.github.io/apps/the-sisterhood/terms/ |
| 7GLauncher | https://code7g.github.io/apps/7glauncher/terms/ |
| WakeWay | https://code7g.github.io/apps/wakeway/terms/ |
| Billhook (not on Play yet) | https://code7g.github.io/apps/billhook/terms/ |
| ReadMD | https://code7g.github.io/apps/readmd/terms/ |
| ShareWave | https://code7g.github.io/apps/sharewave/terms/ |

## Addresses for App Store Connect (added 27 December 2026)

These pages are for the iPhone versions only (Billhook and ReadMD: iPhone and iPad). Play Console keeps the addresses in the tables above.

| App | Privacy policy URL | Terms of Service URL |
|---|---|---|
| Billhook | https://code7g.github.io/apps/billhook/privacy/ios/ | https://code7g.github.io/apps/billhook/terms/ios/ |
| ReadMD | https://code7g.github.io/apps/readmd/privacy/ios/ | https://code7g.github.io/apps/readmd/terms/ios/ |
| Motivational Alarm | https://code7g.github.io/apps/motivational-alarm/privacy/ios/ | https://code7g.github.io/apps/motivational-alarm/terms/ios/ |
| Square Race | https://code7g.github.io/apps/square-race/privacy/ios/ | https://code7g.github.io/apps/square-race/terms/ios/ |
| The Brotherhood | https://code7g.github.io/apps/the-brotherhood/privacy/ios/ | https://code7g.github.io/apps/the-brotherhood/terms/ios/ |
| The Sisterhood | https://code7g.github.io/apps/the-sisterhood/privacy/ios/ | https://code7g.github.io/apps/the-sisterhood/terms/ios/ |

- The privacy policy address goes in the app's Privacy Policy URL field.
- Apple's own standard licence agreement applies to an app unless a custom one is entered in App Store Connect. The terms pages of Billhook and ReadMD were written to follow Apple's minimum terms for a custom one. Those of Motivational Alarm, Square Race, The Brotherhood and The Sisterhood name Apple's standard agreement as the licence and link to it, so enter no custom one for these four.
- Apple's minimum terms ask for the developer's name, address, phone number and email. The pages give the name Code7G and the email address only.
- The pages of Billhook and ReadMD are dated December 27, 2026, those of the other four apps January 1, 2027. If they go live on another day, change the date on each.
- The privacy pages of Motivational Alarm, Square Race, The Brotherhood and The Sisterhood say that the iPhone app has no ads, analytics or crash reports. If an iPhone version gets any of these, update its page before that version is released.

## When an app goes live on the App Store

1. Open `https://apps.apple.com/app/id<number>` in a private browser window and check that the app's page opens. The number is the app's Apple ID in App Store Connect.
2. Check that the app has its iPhone policy and terms pages. If it doesn't, make them first (README, "Adding iPhone pages and pictures to an app"); the check in step 4 fails without them.
3. In `assets/js/site.js`, put the address between the quotes on the app's line in `APP_STORE`, for example `"billhook": "https://apps.apple.com/app/id1234567890"`. No other file has to change for the button, labels, pictures and links to appear.
4. Run `python tools/check_links.py`. It must end with "No problems found." and name the app after "On the App Store:".
5. Read the app's page once for sentences that speak only of Android. The home page's introduction says "makes Android apps" and counts the apps on Google Play; change it by hand when it no longer fits.
6. Commit and publish, then open the app's page and the apps page on a phone and press the button.

To take the button away again, set the line back to `""`.

**When Billhook goes live on Google Play:** on its page, replace the "Coming soon" label with "On Google Play" (without the `data-app-store-off` attribute), add the "Get it on Google Play" button before the App Store template, and remove "It isn't on Google Play yet." On its cards in `apps/index.html` and `index.html`, change the label the same way. In `apps/index.html` also move the card to the released apps and remove its `data-app-store-move` attribute.

## Website field in Play Console

Optional: each app's store listing contact details can point to its page here, for example https://code7g.github.io/apps/g7keyboard/.

## Before publishing

- Run `python tools/check_links.py` (should end with "No problems found.").
- Open the pages once on a phone after the deploy; the layout was checked in code, not on a real screen, for the G7Keyboard and Square Race policy pages.

## Points to check

- G7Keyboard's policy is new. It was written from the app's manifest (only the input method and vibration permissions, no internet, backup turned off) and its docs (encryption, clipboard history, Super Logging). Read it once before linking it in Play Console.
- G7Keyboard's page says "One-time purchase", taken from its store listing draft. Change it if the app's price model is different.
- Square Race's policy is the August 30, 2026 text with the contact address filled in. The app links Firestore, but no app code uses it, so the policy doesn't mention it. If Square Race starts using Firestore or another service, update the policy.
- Motivational Alarm's app page and terms still give its own support address, contact.motivationalalarm@gmail.com. Its privacy policy uses coder.7g@gmail.com since 18 November 2026, like every other page.

## Points to check for the terms and the new pages (16 November 2026)

The terms were written from each app's repo, not by a lawyer. Read each one once before linking it. In particular:

- **All apps:** governing law is Slovenia, with EU consumers keeping their own country's mandatory rights. Liability is capped at what the user paid in the last 12 months or 50 euros, whichever is more. Change these if you want different terms.
- **Motivational Alarm:** the terms use its own address, contact.motivationalalarm@gmail.com, like its privacy policy. They say "get paid to get up" means Motivation and XP only, never real money.
- **G7Keyboard:** described as a paid app with a one-time price and no in-app purchases (from its listing). Change it if that's wrong.
- **Square Race:** the terms describe the Gem packs, the Square Race VIP subscription, Square Chests and where the drop rates are shown in the game ("Drop rates" in the chest opening screen, and the chests sheet from the world map or the shop), and the fixed-contents chests in countries that require them. The game's **privacy policy doesn't mention the VIP subscription yet**; consider adding a line, as the other apps' policies have.
- **The Brotherhood and The Sisterhood:** the terms mention Premium (monthly or yearly, with a possible 7-day trial), Premium Lifetime, single programs, Discipline packs and bundles, rewarded ads only, and the health, fasting and (Sisterhood) cycle disclaimers. Their in-app ad notice still says interstitial ads are shown; the apps no longer show them.
- **7GLauncher:** described as a paid app with a one-time price once on Play, no in-app purchases. The price isn't decided yet; change the text if it ends up free.
- **WakeWay (new privacy policy and terms):** written from the app's code. The app has no Firebase (removed), so the policy says there is no analytics or crash reporting. Its in-app "Privacy & Data Usage" text still says it uses Firebase, and needs fixing in the app before release. The ad unit ids are still Google's test ids. No support email was found in the repo; the pages use coder.7g@gmail.com. The app page has the icon (drawn from the app's vector icon), and since 23 November the v2 store screenshots and feature graphic.
- **Billhook (new privacy policy and terms):** the website policy matches the policy text shipped in the app (dated 9 November) and adds the permission list and contact. The in-app text says the contact is "the developer email address shown on Billhook's Google Play listing"; make that coder.7g@gmail.com in Play Console, or change the pages. The name Billhook is still a working name.
- WakeWay and Billhook show as "Coming soon". When they go live on Play, change their status and add the Google Play button, as for the other apps.

## Four more apps on Google Play, and videos (16 December 2026)

- 7GLauncher, WakeWay, ReadMD and ShareWave have the "On Google Play" status and the Google Play button. Older notes below that call them "Coming soon" describe the site as it was then. Billhook and AGTA are still "Coming soon".
- The nine live apps' pages show their listing video. Nothing is requested from YouTube until the visitor presses play.
- Terms of 7GLauncher, WakeWay and ShareWave (effective December 16, 2026, owner's yes): the "isn't on Google Play yet" sentence is gone and 7GLauncher's terms call it a paid app on Google Play; make the same change in each app's own terms file. No privacy page was changed.

## Settings paths and ReadMD terms (6 December 2026)

- **Privacy pages of Motivational Alarm, The Brotherhood, The Sisterhood and WakeWay (dated December 6, 2026):** the apps' Settings are now one screen with sections, so the analytics and crash switches and "Privacy Options" are given as in Settings, under Privacy & Data, with the old path for versions still in use (Motivational Alarm and WakeWay: Settings > Settings; The Brotherhood and The Sisterhood: Settings > Preferences & Privacy). Motivational Alarm's page now names the switches as the app shows them ("Share encrypted app-based usage analytics", "Share encrypted app-crash reports data"). Copy the new paths into Motivational Alarm's, The Brotherhood's and WakeWay's own policy files (The Sisterhood's already has them). Once no older version is in use, the "in older versions" parts can go.
- **ReadMD terms (effective December 6, 2026):** the paragraph about changes now ends with "If you don't agree with them, you can stop using the app.", like every other app's terms (owner's yes, 6 December 2026).

## Terms update (5 December 2026)

Terms written from each app's code and docs on its default branch (Square Race, G7Keyboard, The Brotherhood and The Sisterhood: `A1`; WakeWay: `main`). Effective December 5, 2026:

- **Square Race:** what a chest is, the published odds ("Drop rates"), no chance at all in Belgium, Brazil and Spain ("How chests work here", meters instead of drop chances), the no-paid-chance rule for a Google Play country of Australia or an unknown one, how the country is found, promo and tester codes, Firestore, Settings > Licences. From `docs/loot-box-compliance.md`, `docs/promo-codes.md`, `docs/testers.md`, `docs/licences.md`, `views/setupView/ChestUi.kt`.
- **The Brotherhood and The Sisterhood:** what Premium unlocks today, tester codes (Premium features for set days, no monthly gift, extended only by a new code), the Wear OS watch app (needs the phone app), Health Connect as an optional link, the one opt-in rewarded ad. Each from its own `docs/premium.md`, tester doc, `docs/wear.md`, `docs/health-connect.md`, `docs/economy.md`.
- **WakeWay:** Firebase (Analytics with consent in the EEA, UK and Switzerland; Firestore for promo codes) and promo codes (Light Gems only). From `docs/promo-codes.md` and `docs/website-drafts.md`.
- **G7Keyboard:** tester codes (checked on the phone, a thank-you line only), Join the beta and Send feedback, and a corrected Super Logging sentence. The privacy page (now dated December 5, 2026) got the same sentence.
- **Super Logging and passwords:** the keyboard leaves out the text of fields whose input type is text password, visible password, web password or number password (`isPasswordField`, `utils/fieldAdaptation/FieldTypeChecks.kt`), decided once per field from its type when it gets focus. A field not marked as a password field is logged in full, including a password a web page shows by turning the field into a plain text field. Both pages now say this instead of "except in password fields". Copy the sentence into the app's own policy and terms files.
- **No advance notice of changes (owner's decision, 5 December 2026):** the terms of every app no longer promise that a significant change is announced in the app or on Google Play (ReadMD: its store listing) before it takes effect. Each now says the current version, with its effective date, is always on its page, as Motivational Alarm's does. Effective December 5, 2026 on G7Keyboard, Square Race, The Brotherhood, The Sisterhood, 7GLauncher, WakeWay, Billhook, ReadMD and ShareWave. Make the same change in each app's own terms file.

## Privacy and terms update (4 December 2026)

Brought up to date with each app's newest policy on its default branch, and with the code where the policy file lags behind it:

- **Privacy changed:** Motivational Alarm, G7Keyboard, Square Race, The Brotherhood, The Sisterhood (dated December 4, 2026), WakeWay (its policy of November 25, 2026: promo codes) and ShareWave (rating and share request counters).
- **Terms changed:** Motivational Alarm only (rewarded ads now give 15 Motivation, up to 3 a day; tester codes; the beta). Effective December 4, 2026.
- **Unchanged:** every other terms page (no app repo has newer terms text), and the 7GLauncher, Billhook and ReadMD privacy policies (already match their repos).
- Several of the new paragraphs (tester codes, Join the beta, feedback email, ad offer events) were written from the apps' code because the apps' own policy files don't have them yet. Copy them back into each app's policy file.
- The ReadMD note below about three Firebase console settings is out of date: the page no longer promises them.

## Points to check for ReadMD (17 November 2026)

- **Privacy policy:** the text of the app's `assets/privacy-policy/privacy-policy.md` (17 November 2026), unchanged. It promises three Firebase console settings: data retention 2 months, Google signals off, data sharing settings off. Set them in the Firebase project before this page goes live and before the app ships with analytics.
- **Terms:** from ReadMD's `docs/website-drafts.md`, effective 17 November 2026. If the pages go live on a later day, change the effective date. Liability is capped at 50 euros (the app is free), governing law is Slovenia like the others.
- **App page:** "Coming soon", no store buttons. Screenshots are the v2 phone set, cut to 9:16 from the bottom (the originals are 1:2) so the web layout doesn't crop the top bar. When it goes live on Play or the Microsoft Store, change the status and add the store button.

## Points to check for ShareWave (17 November 2026)

- **Privacy policy:** based on the app's `assets/privacy-policy/privacy-policy.md` (15 October 2026), checked against the current code (version 1.0.1) and brought up to date. It names the local-network discovery (mDNS) and what the pairing QR code contains, because a privacy policy has to; it leaves out the encryption details (no TLS versions), since the design stays private for now. It covers the Android app only and says the policy will be updated before the Windows app ships. Update the app's own `privacy-policy.md` to match this page.
- **Terms:** new, effective 17 November 2026, same structure and Slovenian law as the others. The app is free, so liability is capped at 50 euros.
- **App page:** "Coming soon", no store button. It says a Windows app is planned, though the Play listing draft leaves Windows out until it ships. Screenshots are the v1 phone set (1080 x 1920, resized to 540 x 960). They show peers named "Desktop PC" and "Work laptop", `04_background` still has the old template icon, and `05_pairing` shows a full pairing link from an emulator. Replace them when the store screenshots are re-captured.
