import type { MetadataRoute } from "next";
import { absoluteUrl } from "@/components/json-ld";
import { lessons } from "@/components/lessons";

export default function sitemap(): MetadataRoute.Sitemap {
  return [...lessons.map((lesson) => lesson.href), "/about", "/contact", "/privacy", "/terms"].map((href) => ({
    url: absoluteUrl(href),
  }));
}
