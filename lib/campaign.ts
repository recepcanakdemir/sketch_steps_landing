import { APP_STORE_ID, APP_STORE_PROVIDER_TOKEN } from "@/lib/site";

/**
 * App Store campaign tokens per page (App Store Connect → Analytics →
 * Acquisition → Campaigns), so downloads, paying users and proceeds can be
 * read per page. See docs/attribution.md.
 *
 * Framework-free: used by the client store buttons and by the server-side
 * token map (lib/campaign-tokens.ts).
 *
 * - Every App Store link carries `ct=<token for the current page>`.
 * - A visitor who arrived through a tagged link (`?s=<code>`, utm tags,
 *   /tiktok, /instagram; lib/attribution) keeps that link's token instead,
 *   so social links stay measurable exactly as before.
 * - English tokens are the plain names below; other languages add
 *   `_<locale>` (e.g. `web_home_ja`).
 * - Articles: `campaignToken` in the article file, or `blog_<id>` without a
 *   leading "how-to-" and without "a/an/the". The build checks that every
 *   token is valid and unique (lib/blog/index.ts).
 */

/** Official App Store campaign link base (App Store Connect Campaign Link Generator). */
export const APP_STORE_CAMPAIGN_BASE = `https://apps.apple.com/app/apple-store/id${APP_STORE_ID}`;

/** Apple's limit for `ct`. */
export const CAMPAIGN_TOKEN_MAX = 30;
export const CAMPAIGN_TOKEN_PATTERN = /^[a-z0-9_]{1,30}$/;

/** Tokens for site pages (English paths, without locale prefix). */
export const PAGE_CAMPAIGN_TOKENS: Record<string, string> = {
  "/": "web_home",
  "/blog": "web_blog",
  "/support": "web_support",
  "/ios-privacy-policy": "web_ios_privacy",
  "/android-privacy-policy": "web_android_privacy",
  "/account-deletion": "web_account_deletion",
  // Legacy social pages: same tokens their visitors already get as a source
  // (lib/attribution LEGACY_PATHS), so the server HTML matches.
  "/tiktok": "tiktok",
  "/instagram": "instagram",
};

/** Any page not in the token map (e.g. a 404 page). */
export const FALLBACK_CAMPAIGN_TOKEN = "web_other";

/** Token for an article without an explicit `campaignToken`. */
export function defaultArticleToken(articleId: string): string {
  const words = articleId
    .replace(/^how-to-/, "")
    .split("-")
    .filter((w) => w && !["a", "an", "the"].includes(w));
  return `blog_${words.join("_")}`;
}

/** English tokens are plain; other languages add `_<locale>`. */
export function localizedToken(token: string, locale: string): string {
  // Tokens stay lowercase letters, digits and underscores: "pt-br" -> "ptbr"
  // (web_home_ptbr). Existing locale codes have no hyphen, so their tokens
  // are unchanged.
  return locale === "en" ? token : `${token}_${locale.replace(/-/g, "")}`;
}

/** The App Store campaign link for a token. */
export function appStoreCampaignUrl(token: string): string {
  return `${APP_STORE_CAMPAIGN_BASE}?${new URLSearchParams({
    pt: APP_STORE_PROVIDER_TOKEN,
    ct: token,
    mt: "8",
  })}`;
}

/** "/blog/" -> "/blog"; query and hash are not part of a pathname. */
export function normalizePath(pathname: string): string {
  const p = pathname.replace(/\/+$/, "");
  return p === "" ? "/" : p;
}
