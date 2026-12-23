import Link from "next/link";
import { getLocale, getTranslations } from "next-intl/server";

import { ArticleCard } from "@/components/blog/article-card";
import { categoryKey } from "@/components/blog/blog-pages";
import { SectionHeading, focusRing } from "@/components/home/primitives";
import { localizePath, type Locale } from "@/i18n/config";
import { BLOG_PATH, featuredEntries } from "@/lib/blog";
import { cn } from "@/lib/utils";

/**
 * Homepage articles, in order of preference. Each language shows the first
 * three that are published (and indexable) in that language, so a new
 * translation appears here on its own; a language with none hides the
 * section. To feature a new article, add its id here.
 */
export const HOMEPAGE_ARTICLES = [
  "how-to-draw-a-face",
  "loomis-method",
  "how-to-draw-a-self-portrait",
  "how-to-draw-a-realistic-eye",
];

/** "Learn the Art of Portrait Drawing": article cards linking into the blog. */
export async function LearnSection({
  articleIds = HOMEPAGE_ARTICLES,
  limit = 3,
}: {
  articleIds?: string[];
  limit?: number;
} = {}) {
  const locale = (await getLocale()) as Locale;
  const entries = featuredEntries(locale, articleIds, limit);
  if (entries.length === 0) return null;

  const t = await getTranslations("Home.learn");
  const tBlog = await getTranslations("Blog");

  return (
    <section
      id="learn"
      aria-labelledby="learn-title"
      className="scroll-mt-4 bg-cream pb-20 pt-8 sm:pb-28 sm:pt-12"
    >
      <div className="mx-auto max-w-7xl px-5 sm:px-6 lg:px-8">
        <SectionHeading id="learn-title" eyebrow={t("eyebrow")} title={t("title")} lead={t("lead")} />
        <div
          className={cn(
            "mx-auto mt-12 grid gap-6 sm:grid-cols-2 lg:gap-8",
            entries.length >= 3 ? "lg:grid-cols-3" : "max-w-4xl",
            entries.length === 1 && "max-w-md sm:grid-cols-1",
          )}
        >
          {entries.map((entry) => (
            <ArticleCard
              key={entry.article.id}
              entry={entry}
              categoryLabel={tBlog(`categories.${categoryKey(entry.article.category)}`)}
              imageFit="contain"
              summary={
                t.has(`summaries.${entry.article.id}`)
                  ? t(`summaries.${entry.article.id}`)
                  : undefined
              }
            />
          ))}
        </div>
        <p className="mt-10 text-center">
          <Link
            href={localizePath(locale, BLOG_PATH)}
            className={cn(
              "inline-flex min-h-11 items-center gap-1.5 rounded-full px-2 text-base font-semibold text-ink underline decoration-crimson/40 underline-offset-4 transition hover:decoration-crimson",
              focusRing,
            )}
          >
            {t("all")}
            <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
              <path d="M5 12h14m0 0-6-6m6 6-6 6" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" />
            </svg>
          </Link>
        </p>
      </div>
    </section>
  );
}
