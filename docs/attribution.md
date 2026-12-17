# Link attribution

Which link (social account, post, campaign) sends visitors, store clicks and
installs. No cookies and nothing stored on the device, so no consent banner
is needed.

## Links

Use a short opaque code: `https://sketchsteps.app/?s=<code>`.

**Never put account names or a code-to-account table in this repository.**
It is public, and so is the site's JavaScript. The owner keeps the table
privately. Codes: 2–6 characters, lowercase letters and digits, never reused.

Standard tags also work where the source may be public:
`?utm_source=newsletter&utm_campaign=may` → source `newsletter/may`.
The old `/tiktok` and `/instagram` pages count as `tiktok` / `instagram`.

## How it works

1. `lib/attribution.ts` reads the code once per page load, in memory. It
   survives the language redirect (`/?s=k7` → `/es?s=k7`). It stays in the
   address bar: removing it with history.replaceState made Vercel count a
   second page view.
2. `components/source-tracking.tsx` sends two Vercel Web Analytics events:
   - `Visit` with `source` (the code), once per page load, tagged visits only;
   - `Store click` with `store` (`app_store` / `google_play`) and `source`
     (`(none)` when untagged).
3. Store links carry the code on to the stores:
   - **Google Play:** `&referrer=utm_source%3Dsketchsteps.app%26...%26utm_campaign%3D<code>`
     → Play Console acquisition reports.
   - **App Store:** `https://apps.apple.com/app/apple-store/id6763632360?pt=<provider token>&ct=<code>&mt=8`
     → App Store Connect → Analytics → Acquisition → Campaigns. Provider
     token in `lib/site.ts` (`APP_STORE_PROVIDER_TOKEN`). Codes are capped at
     30 characters (Apple's limit). A campaign shows only after installs from
     at least 5 Apple Accounts.

## Per-page App Store campaign tokens

Untagged visitors get the token of the page they are on, so App Store
Connect shows downloads, paying users and proceeds per page
(`lib/campaign.ts`). A tagged link's code (above) takes precedence.

| Page | Token |
|---|---|
| `/` | `web_home` |
| `/blog` | `web_blog` |
| `/blog/loomis-method` | `blog_loomis_method` |
| `/blog/how-to-draw-a-face` | `blog_draw_face` |
| `/blog/how-to-draw-a-realistic-eye` | `blog_realistic_eye` |
| `/blog/how-to-draw-a-self-portrait` | `blog_self_portrait` |
| `/blog/how-to-draw-a-turkey` | `blog_draw_turkey` |
| `/tiktok`, `/instagram` | `tiktok`, `instagram` (as before) |
| other pages | `web_support`, `web_ios_privacy`, `web_android_privacy`, `web_account_deletion`; anything else `web_other` |

- Other languages add `_<locale>`: `web_home_ja`, `blog_loomis_method_ja`.
- New article: set `campaignToken` in its file, or it gets `blog_<id>`
  without a leading "how-to-" and without "a/an/the". The build fails if a
  token is invalid, longer than 30 characters with the locale suffix, or
  already used. Never change a published article's token: reports are per
  token.
- The token map is built on the server (`lib/campaign-tokens.ts`) and read by
  every store button through `useStoreUrls()` (`components/home/store-buttons.tsx`),
  so it is already in the server HTML and follows client-side navigation.
- Google Play links are unchanged: plain, or with the tagged link's referrer.
- Structured data keeps the plain App Store listing URL.

## Where to read the numbers

- **Visits and store clicks per code:** Vercel → sketch-steps-landing →
  Analytics → Events → `Visit` / `Store click`, by `source`.
- **Installs per code:** Play Console (Android); App Store Connect →
  Analytics → Acquisition → Campaigns (iOS). Small numbers may be hidden by the stores'
  privacy thresholds.
- **Self-reported source** in the app's onboarding (`discovery_source`,
  PostHog) covers people who went straight to the store.
