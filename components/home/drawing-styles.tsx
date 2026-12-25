import Image from "next/image";
import { getTranslations } from "next-intl/server";

import { STYLE_TILE, styleTiles } from "@/components/home/assets";
import { SCREEN_QUALITY, SectionHeading } from "@/components/home/primitives";

type StyleItem = { label: string; alt: string };

/**
 * "What would you like to draw?" strip (Option C, owner-approved 2026-12-24).
 * Sits after the interactive portrait demo so portraits and the Loomis method
 * stay first; each tile is the real final step of an iOS 2.1.0 tutorial in
 * that style. Tiles are not links: there is no page to send them to yet.
 * The images carry no UI text, so every language uses the same files.
 * Layout: a 3×2 grid on mobile (all six visible, no scrolling) and one row
 * of 120 px tiles from md up (owner-approved, 2026-12-24).
 */
export async function DrawingStyles() {
  const t = await getTranslations("Home.drawingStyles");
  const items = t.raw("items") as StyleItem[];

  return (
    <section
      id="drawing-styles"
      aria-labelledby="drawing-styles-title"
      className="py-14 sm:py-16"
    >
      <div className="mx-auto max-w-7xl px-5 sm:px-6 lg:px-8">
        <SectionHeading
          id="drawing-styles-title"
          eyebrow={t("eyebrow")}
          title={t("title")}
          lead={t("lead")}
        />
        <ul className="mx-auto mt-8 grid max-w-[340px] grid-cols-3 gap-x-3 gap-y-5 md:flex md:max-w-none md:justify-center md:gap-6">
          {items.map((item, i) => (
            <li
              key={item.label}
              className="flex flex-col items-center gap-2 md:w-[138px]"
            >
              <div className="overflow-hidden rounded-[20px] border border-[#efe4da] bg-white shadow-[0_8px_20px_-14px_rgba(39,21,10,0.45)] md:rounded-[24px]">
                <Image
                  src={styleTiles[i]}
                  alt={item.alt}
                  width={STYLE_TILE}
                  height={STYLE_TILE}
                  sizes="(min-width: 768px) 120px, 84px"
                  quality={SCREEN_QUALITY}
                  className="block h-[84px] w-[84px] md:h-[120px] md:w-[120px]"
                />
              </div>
              <span className="text-center text-sm font-bold leading-tight text-ink">
                {item.label}
              </span>
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
