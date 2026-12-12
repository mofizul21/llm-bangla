"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useRef } from "react";
import { lessons, sections } from "./lessons";

/** Fixed column on wide screens; a popover drawer over the page on narrow ones. */
export function Sidebar() {
  const pathname = usePathname();
  const drawer = useRef<HTMLElement>(null);

  return (
    <>
      <div className="sidebar-bar">
        <button type="button" popoverTarget="lesson-sidebar">☰ সূচিপত্র</button>
      </div>
      <nav ref={drawer} id="lesson-sidebar" popover="auto" className="sidebar" aria-label="সূচিপত্র">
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
                      {lesson.title}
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
