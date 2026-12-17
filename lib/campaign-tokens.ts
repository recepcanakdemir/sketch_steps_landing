import { PREFIXED_LIVE_LOCALES, localizePath, type Locale } from "@/i18n/config";
import { getBlogEntries } from "@/lib/blog";
import { PAGE_CAMPAIGN_TOKENS, localizedToken } from "@/lib/campaign";
import { articleCampaignToken } from "@/lib/blog/campaign";

/**
 * Public path -> App Store campaign token for every page of the site
 * (lib/campaign.ts). Built on the server and passed to the store buttons, so
 * article content is never sent to the browser for this.
 */
export function pageCampaignTokenMap(): Record<string, string> {
  const map: Record<string, string> = { ...PAGE_CAMPAIGN_TOKENS };
  for (const locale of PREFIXED_LIVE_LOCALES) {
    for (const path of ["/", "/blog"]) {
      map[localizePath(locale, path)] = localizedToken(PAGE_CAMPAIGN_TOKENS[path], locale);
    }
  }
  for (const locale of ["en", ...PREFIXED_LIVE_LOCALES] as Locale[]) {
    for (const entry of getBlogEntries(locale)) {
      map[entry.href] = localizedToken(articleCampaignToken(entry.article), locale);
    }
  }
  return map;
}
