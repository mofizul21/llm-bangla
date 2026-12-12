import type { ReactNode } from "react";
import { JsonLd, breadcrumbs } from "./json-ld";

/** A page outside the course: about, contact, privacy, terms. */
export function InfoPage({ href, title, lead, children }: {
  href: string;
  title: string;
  lead: string;
  children: ReactNode;
}) {
  return (
    <main>
      <JsonLd graph={[breadcrumbs([{ title, href }])]} />
      <article className="lesson">
        <h1>{title}</h1>
        <p className="lead">{lead}</p>
        {children}
      </article>
    </main>
  );
}
