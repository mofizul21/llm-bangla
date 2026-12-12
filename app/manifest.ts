import type { MetadataRoute } from "next";
import { siteDescription, siteName } from "@/components/site";

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: siteName,
    short_name: "LLM শিখি",
    description: siteDescription,
    lang: "bn",
    start_url: "/",
    display: "browser",
    background_color: "#ffffff",
    theme_color: "#0b62b8",
    icons: [
      { src: "/icon-192.png", sizes: "192x192", type: "image/png" },
      { src: "/icon-512.png", sizes: "512x512", type: "image/png" },
    ],
  };
}
