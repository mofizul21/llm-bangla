import type { Metadata } from "next";
import { Geist_Mono, Noto_Sans_Bengali } from "next/font/google";
import { Sidebar } from "@/components/sidebar";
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
  title: { default: "বাংলায় LLM শিখি", template: "%s | বাংলায় LLM শিখি" },
  description: "একদম শুরু থেকে বাংলায় লার্জ ল্যাঙ্গুয়েজ মডেল শেখার নোট।",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="bn" className={`${bengali.variable} ${geistMono.variable}`}>
      <body>
        <div className="shell">
          <Sidebar />
          <div className="shell-content">{children}</div>
        </div>
      </body>
    </html>
  );
}
