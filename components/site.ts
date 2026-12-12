import type { Metadata } from "next";

export const siteUrl = "https://llm-bangla.vercel.app";
export const siteName = "বাংলায় LLM শিখি";
export const siteDescription =
  "লার্জ ল্যাঙ্গুয়েজ মডেল (LLM) কীভাবে কাজ করে, একদম শুরু থেকে সহজ বাংলায়। টোকেন, অ্যাটেনশন, ট্রান্সফর্মার হয়ে নিজের ছোট মডেল বানানো পর্যন্ত, চালানো যায় এমন পাইথন কোডসহ। বিনামূল্যে।";
export const author = { name: "Mofizul", url: "https://mofizul.com" };

/** Title, description, canonical URL and share cards for one page. */
export function pageMetadata({ href, title, description, type = "website" }: {
  href: string;
  /** A plain title gets " | site name" added in the browser tab. */
  title: string | { absolute: string };
  description: string;
  type?: "website" | "article";
}): Metadata {
  const shareTitle = typeof title === "string" ? title : title.absolute;
  // A page's openGraph replaces the parent's whole object, so it must be complete here.
  return {
    title,
    description,
    alternates: { canonical: href },
    openGraph: {
      type,
      url: href,
      siteName,
      locale: "bn_BD",
      title: shareTitle,
      description,
      images: [{ url: "/og.png", width: 1200, height: 630, alt: `${siteName}: শূন্য থেকে নিজের ছোট্ট ভাষা মডেল` }],
    },
    twitter: { card: "summary_large_image", title: shareTitle, description, images: ["/og.png"] },
  };
}
