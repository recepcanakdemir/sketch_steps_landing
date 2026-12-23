import Image from "next/image";
import Link from "next/link";

import { focusRing } from "@/components/home/primitives";
import type { Locale } from "@/i18n/config";
import type { BlogEntry } from "@/lib/blog";
import { cn } from "@/lib/utils";

/** "18 November 2026" in the page's language; dates are calendar days (UTC). */
export function formatDate(date: string, locale: Locale) {
  return new Intl.DateTimeFormat(locale, { dateStyle: "long", timeZone: "UTC" }).format(
    new Date(`${date}T00:00:00Z`),
  );
}

/**
 * Blog listing card: the whole card is one link to the article.
 *
 * `imageFit="contain"` shows the whole hero image instead of cropping it to
 * the 4:3 frame: wide diagrams (three heads with labels, three drawing
 * stages) fill the width on white, so no label or stage is cut off; upright
 * or square drawings use the full frame height, hair to chin, on a light
 * paper tone with softly faded side edges so the drawing's own paper blends
 * into it. Nothing is stretched.
 *
 * `summary` replaces the article excerpt on the card (the homepage uses
 * shorter, complete sentences that fit three lines).
 */
export function ArticleCard({
  entry,
  categoryLabel,
  headingLevel = 3,
  imageFit = "cover",
  summary,
}: {
  entry: BlogEntry;
  categoryLabel: string;
  headingLevel?: 2 | 3;
  imageFit?: "cover" | "contain";
  summary?: string;
}) {
  const { translation, locale } = entry;
  const Heading = headingLevel === 2 ? "h2" : "h3";
  const { width, height } = translation.heroImage;
  // Wider than the 4:3 frame: full width on white. Otherwise full height on
  // a paper tone close to the drawings' own background.
  const wide = width / height > 4 / 3;

  return (
    <article className="group relative flex flex-col overflow-hidden rounded-[28px] border border-line bg-white shadow-card transition hover:-translate-y-0.5">
      <div
        className={cn(
          "relative aspect-[4/3] overflow-hidden",
          imageFit === "contain"
            ? cn("border-b border-line", wide ? "bg-white" : "bg-[#f4f3f1]")
            : "bg-sand/40",
        )}
      >
        {imageFit === "contain" ? (
          <div className={cn("absolute inset-0", wide && "px-1 py-3")}>
            <div
              className={cn(
                "relative mx-auto h-full",
                wide
                  ? "w-full"
                  : "max-w-full [mask-image:linear-gradient(to_right,transparent,#000_6%,#000_94%,transparent)]",
              )}
              style={wide ? undefined : { aspectRatio: `${width} / ${height}` }}
            >
              <Image
                src={translation.heroImage.src}
                alt=""
                fill
                sizes="(min-width: 1024px) 380px, (min-width: 640px) 50vw, 100vw"
                className="object-contain transition duration-300 group-hover:scale-[1.02]"
              />
            </div>
          </div>
        ) : (
          <Image
            src={translation.heroImage.src}
            alt=""
            fill
            sizes="(min-width: 1024px) 380px, (min-width: 640px) 50vw, 100vw"
            className="object-cover object-top transition duration-300 group-hover:scale-[1.02]"
          />
        )}
      </div>
      <div className="flex flex-1 flex-col p-5 sm:p-6">
        <p className="text-xs font-bold uppercase tracking-[0.14em] text-crimson">
          {categoryLabel}
        </p>
        <Heading className="mt-2 text-balance font-display text-xl font-extrabold leading-snug text-ink">
          <Link
            href={entry.href}
            className={cn(
              "rounded-sm after:absolute after:inset-0 after:rounded-[28px] after:content-['']",
              focusRing,
            )}
          >
            {translation.title}
          </Link>
        </Heading>
        <p className="mt-2 line-clamp-3 text-pretty text-base leading-7 text-ink-soft">
          {summary ?? translation.excerpt ?? translation.description}
        </p>
        {translation.publishedAt ? (
          <p className="mt-auto pt-4 text-sm font-semibold text-ink-soft">
            <time dateTime={translation.publishedAt}>
              {formatDate(translation.publishedAt, locale)}
            </time>
          </p>
        ) : null}
      </div>
    </article>
  );
}
