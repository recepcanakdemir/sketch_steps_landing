import { defaultArticleToken } from "@/lib/campaign";
import type { Article } from "@/lib/blog/types";

/** The article's English App Store campaign token (lib/campaign.ts). */
export function articleCampaignToken(article: Article): string {
  return article.campaignToken ?? defaultArticleToken(article.id);
}
