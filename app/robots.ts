import type { MetadataRoute } from "next";
import { siteUrl } from "@/components/site";

// Every crawler is welcome, including the ones that feed AI answers.
export default function robots(): MetadataRoute.Robots {
  return { rules: { userAgent: "*", allow: "/" }, sitemap: `${siteUrl}/sitemap.xml` };
}
