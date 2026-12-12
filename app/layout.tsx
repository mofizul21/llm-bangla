import type { Metadata, Viewport } from "next";
import { Geist_Mono, Noto_Sans_Bengali } from "next/font/google";
import { JsonLd, siteGraph } from "@/components/json-ld";
import { SiteFooter, SiteHeader } from "@/components/site-frame";
import { Sidebar } from "@/components/sidebar";
import { author, siteDescription, siteName, siteUrl } from "@/components/site";
import "./globals.css";

const bengali = Noto_Sans_Bengali({
  variable: "--font-bengali",
  subsets: ["bengali", "latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: { default: siteName, template: `%s | ${siteName}` },
  description: siteDescription,
  applicationName: siteName,
  authors: [author],
  creator: author.name,
  verification: { google: "hs_e2PE9YaNOcXL7ARBGWUMXwVYaZEn5fvnV4h0XK-k" },
};

export const viewport: Viewport = {
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#ffffff" },
    { media: "(prefers-color-scheme: dark)", color: "#14171d" },
  ],
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="bn" className={`${bengali.variable} ${geistMono.variable}`}>
      <body>
        <JsonLd graph={siteGraph} />
        <SiteHeader />
        <div className="shell">
          <Sidebar />
          <div className="shell-content">
            {children}
            <SiteFooter />
          </div>
        </div>
      </body>
    </html>
  );
}
