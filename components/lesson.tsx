import Link from "next/link";
import { Children, isValidElement, type ReactNode } from "react";
import { JsonLd, lessonGraph, textOf } from "./json-ld";
import { lessons, type LessonHref } from "./lessons";
import { pageMetadata } from "./site";

export function lessonTitle(href: LessonHref) {
  return lessons.find((lesson) => lesson.href === href)!.title;
}

/** The lead doubles as the description that search results and share cards show. */
export function lessonMetadata(href: LessonHref, lead: string) {
  return pageMetadata({ href, title: lessonTitle(href), description: lead, type: "article" });
}

/** Each `Quiz` must be a direct child of `Lesson` to be included in the structured data. */
export function Lesson({ href, lead, children }: { href: LessonHref; lead: string; children: ReactNode }) {
  const index = lessons.findIndex((lesson) => lesson.href === href);
  const previous = lessons[index - 1];
  const next = lessons[index + 1];
  const quiz = Children.toArray(children).flatMap((child) =>
    isValidElement<QuizProps>(child) && child.type === Quiz
      ? [{ question: child.props.question, answer: textOf(child.props.children) }]
      : [],
  );

  return (
    <main>
      <JsonLd graph={lessonGraph({ href, description: lead, quiz })} />
      <article className="lesson">
        <h1>{lessons[index].title}</h1>
        <p className="lead">{lead}</p>
        {children}
        <nav className="pager" aria-label="আগের ও পরের লেসন">
          {previous ? <Link href={previous.href}>← {previous.title}</Link> : <span />}
          {next && <Link href={next.href}>{next.title} →</Link>}
        </nav>
        <footer>
          এটি একটি স্বতন্ত্র বাংলা নোট। বিষয়ের ক্রম ঠিক করতে AlgoMonster-এর{" "}
          <a href="https://algo.monster/courses/llm/llm_course_introduction">Build a (Tiny) LLM from Scratch</a>{" "}
          কোর্স অনুসরণ করা হয়েছে। এখানকার লেখা, ডায়াগ্রাম ও কোড নতুন করে তৈরি।
        </footer>
      </article>
    </main>
  );
}

export function Flow({ steps, caption }: {
  steps: { name: string; text: ReactNode; mark?: boolean }[];
  caption: string;
}) {
  return (
    <figure className="flow">
      <ol>
        {steps.map((step) => (
          <li key={step.name} className={step.mark ? "repeat" : undefined}>
            <strong>{step.name}</strong>
            <span>{step.text}</span>
          </li>
        ))}
      </ol>
      <figcaption>{caption}</figcaption>
    </figure>
  );
}

export function Table({ head, rows }: { head: string[]; rows: ReactNode[][] }) {
  return (
    <div className="table-scroll">
      <table>
        <thead><tr>{head.map((cell) => <th key={cell}>{cell}</th>)}</tr></thead>
        <tbody>
          {rows.map((row, i) => (
            <tr key={i}>{row.map((cell, j) => <td key={j}>{cell}</td>)}</tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

type QuizProps = { question: string; children: ReactNode };

export function Quiz({ question, children }: QuizProps) {
  return <details><summary>{question}</summary><p>{children}</p></details>;
}
