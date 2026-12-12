"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef } from "react";
import { lessons, sections } from "./lessons";

/** Fixed column on wide screens; a popover drawer over the page on narrow ones. */
export function Sidebar() {
  const pathname = usePathname();
  const drawer = useRef<HTMLElement>(null);

  // The list is taller than most screens, so bring the current lesson into view.
  // Links already in view stay put, so clicking one never makes the list jump.
  function showCurrent() {
    const list = drawer.current;
    const link = list?.querySelector<HTMLElement>("[aria-current]");
    if (!list || !link) return;
    const top = link.offsetTop - list.scrollTop;
    if (top < 0 || top + link.offsetHeight > list.clientHeight) {
      list.scrollTop = link.offsetTop - list.clientHeight / 2;
    }
  }

  useEffect(showCurrent, [pathname]);

  return (
    <>
      <div className="sidebar-bar">
        <button type="button" popoverTarget="lesson-sidebar">☰ সূচিপত্র</button>
      </div>
      <nav ref={drawer} id="lesson-sidebar" popover="auto" className="sidebar" aria-label="সূচিপত্র" onToggle={showCurrent}>
        <p>সূচিপত্র</p>
        {sections.map((section, i) => (
          <div key={section}>
            <h2>{section}</h2>
            <ol>
              {lessons
                .filter((lesson) => lesson.section === i)
                .map((lesson) => (
                  <li key={lesson.href}>
                    <Link
                      href={lesson.href}
                      aria-current={lesson.href === pathname ? "page" : undefined}
                      onClick={() => drawer.current?.hidePopover()}
                    >
                      {/* A module intro has the module's own name, which is already the heading. */}
                      {lesson.title === section ? "ভূমিকা" : lesson.title}
                    </Link>
                  </li>
                ))}
            </ol>
          </div>
        ))}
      </nav>
    </>
  );
}
