"use client";

import { usePathname } from "next/navigation";
import { createContext, useContext } from "react";

import { FALLBACK_CAMPAIGN_TOKEN, normalizePath } from "@/lib/campaign";

/**
 * Public path -> App Store campaign token for every page, built on the server
 * (lib/campaign-tokens.ts) and read by the store buttons.
 */
const CampaignTokensContext = createContext<Record<string, string>>({});

export function CampaignTokensProvider({
  tokens,
  children,
}: Readonly<{ tokens: Record<string, string>; children: React.ReactNode }>) {
  return <CampaignTokensContext.Provider value={tokens}>{children}</CampaignTokensContext.Provider>;
}

/** The App Store campaign token of the page being shown. */
export function usePageCampaignToken(): string {
  const tokens = useContext(CampaignTokensContext);
  const pathname = usePathname() ?? "/";
  return tokens[normalizePath(pathname)] ?? FALLBACK_CAMPAIGN_TOKEN;
}
