import Link from "next/link";
import { Logo } from "./logo";
import { author, siteName } from "./site";

const pages = [
  { href: "/about", title: "পরিচিতি" },
  { href: "/contact", title: "যোগাযোগ" },
  { href: "/privacy", title: "গোপনীয়তা নীতি" },
  { href: "/terms", title: "ব্যবহারের শর্ত" },
] as const;

export function SiteHeader() {
  return (
    <header className="site-header">
      <Link href="/" className="brand"><Logo />{siteName}</Link>
      <nav aria-label="প্রধান মেনু">
        <Link href="/">কোর্স</Link>
        {pages.slice(0, 2).map((page) => <Link key={page.href} href={page.href}>{page.title}</Link>)}
      </nav>
      <button type="button" popoverTarget="lesson-sidebar">☰ সূচিপত্র</button>
    </header>
  );
}

export function SiteFooter() {
  return (
    <footer className="site-footer">
      <nav aria-label="ফুটার মেনু">
        <ul>
          {pages.map((page) => <li key={page.href}><Link href={page.href}>{page.title}</Link></li>)}
        </ul>
      </nav>
      <p lang="en">
        Made with <span role="img" aria-label="love">♥</span> by <a href={author.url}>{author.name}</a>
      </p>
    </footer>
  );
}
