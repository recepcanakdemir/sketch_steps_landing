import { Analytics } from "@vercel/analytics/next";
import type { AbstractIntlMessages } from "next-intl";
import { NextIntlClientProvider } from "next-intl";
import { getMessages } from "next-intl/server";

import { SiteAnalytics } from "@/components/analytics";
import { CampaignTokensProvider } from "@/components/campaign-tokens";
import { SourceTracking } from "@/components/source-tracking";
import type { Locale } from "@/i18n/config";
import { pageCampaignTokenMap } from "@/lib/campaign-tokens";
import { fontVariables } from "@/lib/fonts";

/**
 * The <html>/<body> shell shared by every root layout (English at the root,
 * other locales under /[locale]). Keeping it in one place guarantees that all
 * locales get the same analytics (Vercel Analytics, plus GA4 after consent),
 * providers and document structure.
 *
 * Only the "Client" message namespace is sent to the browser. Page copy is
 * rendered on the server, so it is not serialized a second time.
 */
export async function RootDocument({
  locale,
  headScript,
  children,
}: Readonly<{
  locale: Locale;
  /** Inline script run in <head>, before the page renders. */
  headScript?: string;
  children: React.ReactNode;
}>) {
  const messages = (await getMessages()) as AbstractIntlMessages;
  const clientMessages = messages.Client
    ? { Client: messages.Client }
    : {};

  return (
    <html lang={locale} className={fontVariables}>
      {headScript ? (
        // eslint-disable-next-line @next/next/no-head-element -- App Router root layout: a plain <head> is the supported way to add an inline script that runs before the body renders (the rule targets pages/).
        <head>
          <script dangerouslySetInnerHTML={{ __html: headScript }} />
        </head>
      ) : null}
      <body>
        <NextIntlClientProvider messages={clientMessages}>
          <CampaignTokensProvider tokens={pageCampaignTokenMap()}>{children}</CampaignTokensProvider>
          <SiteAnalytics />
        </NextIntlClientProvider>
        <Analytics />
        {/* After <Analytics />, so its queue exists before the first event. */}
        <SourceTracking />
      </body>
    </html>
  );
}
