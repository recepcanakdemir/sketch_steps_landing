import { appStoreCampaignUrl } from "@/lib/campaign";
import { APP_STORE_PROVIDER_TOKEN, APP_STORE_URL, GOOGLE_PLAY_URL } from "@/lib/site";

/**
 * Which link sent a visitor, so store clicks and installs can be counted per
 * link. See docs/attribution.md.
 *
 * - Links carry a short opaque code: `?s=<code>`. The site never knows what
 *   a code stands for (this repository is public); the code-to-account table
 *   is kept privately by the owner. Standard `utm_source` / `utm_campaign`
 *   tags work too, for links where the source can be public.
 * - Read from the address bar once and kept in memory for this page load.
 *   Nothing is stored on the device, so no consent is needed. The code is
 *   left in the address bar: rewriting the URL makes Vercel count a second
 *   page view.
 * - The legacy /tiktok and /instagram pages count as "tiktok" / "instagram".
 * - Store links carry the source on to the stores: Google Play referrer and
 *   App Store campaign token, so Play Console and App Store Connect report
 *   installs per link. Without a source, App Store links carry the current
 *   page's token instead (lib/campaign.ts).
 */

export const SOURCE_PARAM = "s";

const LEGACY_PATHS: Record<string, string> = {
  "/tiktok": "tiktok",
  "/instagram": "instagram",
};

/** Lowercase, safe characters only, short (App Store ct allows 30 chars). */
function clean(value: string | null, max = 30) {
  return (value ?? "")
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9._-]+/g, "_")
    .slice(0, max);
}

let cached: string | null | undefined;

/**
 * This page load's source ("k7", "tiktok", "newsletter/may"...), or null
 * for untagged visits. Client only.
 */
export function getSource(): string | null {
  if (cached !== undefined) return cached;
  const params = new URLSearchParams(window.location.search);
  const code = clean(params.get(SOURCE_PARAM), 20);
  const utmSource = clean(params.get("utm_source"));
  const utmCampaign = clean(params.get("utm_campaign"));
  const utm = utmSource && utmCampaign ? `${utmSource}/${utmCampaign}` : utmSource;
  cached = (code || utm || LEGACY_PATHS[window.location.pathname] || "").slice(0, 30) || null;

  return cached;
}

export type StoreUrls = { appStore: string; googlePlay: string };

/**
 * Store URLs for a visit. App Store: the tagged link's token when the visitor
 * came through one, otherwise the current page's token (lib/campaign).
 * Google Play: carries the tagged link's code as before; untagged visits get
 * the plain listing URL.
 */
export function storeUrls(source: string | null, pageToken: string): StoreUrls {
  const sourceToken = source ? source.replace(/\//g, "_") : null;

  const appStore = APP_STORE_PROVIDER_TOKEN
    ? appStoreCampaignUrl(sourceToken ?? pageToken)
    : APP_STORE_URL;

  if (!sourceToken) return { appStore, googlePlay: GOOGLE_PLAY_URL };
  const referrer = new URLSearchParams({
    utm_source: "sketchsteps.app",
    utm_medium: "referral",
    utm_campaign: sourceToken,
  }).toString();
  const googlePlay = `${GOOGLE_PLAY_URL}&${new URLSearchParams({ referrer })}`;

  return { appStore, googlePlay };
}
