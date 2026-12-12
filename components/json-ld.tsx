import { Children, isValidElement, type ReactNode } from "react";
import { lessons, sections, type LessonHref } from "./lessons";
import { author, siteDescription, siteName, siteUrl } from "./site";

const ids = { site: `${siteUrl}/#website`, course: `${siteUrl}/#course`, author: `${siteUrl}/#author` };

type Thing = Record<string, unknown>;

/** Structured data for search engines and answer engines. */
export function JsonLd({ graph }: { graph: Thing[] }) {
  const json = JSON.stringify({ "@context": "https://schema.org", "@graph": graph });
  return <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: json.replace(/</g, "\\u003c") }} />;
}

export const absoluteUrl = (href: string) => (href === "/" ? siteUrl : siteUrl + href);

export const siteGraph: Thing[] = [
  {
    "@type": "WebSite",
    "@id": ids.site,
    url: siteUrl,
    name: siteName,
    alternateName: ["LLM Bangla", "Learn LLM in Bangla"],
    description: siteDescription,
    inLanguage: "bn",
    publisher: { "@id": ids.author },
  },
  { "@type": "Person", "@id": ids.author, ...author },
];

const course: Thing = {
  "@type": "Course",
  "@id": ids.course,
  url: siteUrl,
  name: siteName,
  description: siteDescription,
  image: `${siteUrl}/og.png`,
  inLanguage: "bn",
  isAccessibleForFree: true,
  educationalLevel: "Beginner",
  coursePrerequisites: "পাইথনের ফাংশন, লুপ, লিস্ট ও ডিকশনারি",
  teaches: ["টোকেনাইজেশন", "এমবেডিং", "অ্যাটেনশন", "ট্রান্সফর্মার", "PyTorch দিয়ে মডেল ট্রেনিং", "Ollama-তে মডেল চালানো"],
  provider: { "@id": ids.author },
  author: { "@id": ids.author },
  syllabusSections: sections.map((name, i) => ({
    "@type": "Syllabus",
    name,
    position: i + 1,
    url: absoluteUrl(lessons.find((lesson) => lesson.section === i)!.href),
  })),
};

export function breadcrumbs(items: { title: string; href: string }[]): Thing {
  return {
    "@type": "BreadcrumbList",
    itemListElement: [{ title: siteName, href: "/" }, ...items].map(({ title, href }, i) => ({
      "@type": "ListItem",
      position: i + 1,
      name: title,
      item: absoluteUrl(href),
    })),
  };
}

export function lessonGraph({ href, description, quiz }: {
  href: LessonHref;
  description: string;
  quiz: { question: string; answer: string }[];
}): Thing[] {
  const index = lessons.findIndex((lesson) => lesson.href === href);
  const lesson = lessons[index];
  // Only modules have an intro page of their own to sit between the home page and the lesson.
  const intro = lessons.find((other) => other.section === lesson.section && other.title === sections[lesson.section]);
  const trail = intro && intro !== lesson ? [intro, lesson] : [lesson];

  const article: Thing = {
    "@type": ["Article", "LearningResource"],
    "@id": `${absoluteUrl(href)}#lesson`,
    url: absoluteUrl(href),
    mainEntityOfPage: absoluteUrl(href),
    headline: lesson.title,
    name: lesson.title,
    description,
    image: `${siteUrl}/og.png`,
    inLanguage: "bn",
    isAccessibleForFree: true,
    learningResourceType: "Lesson",
    educationalLevel: "Beginner",
    position: index + 1,
    author: { "@id": ids.author },
    publisher: { "@id": ids.author },
    isPartOf: { "@id": ids.course },
  };
  if (quiz.length > 0) {
    article.hasPart = {
      "@type": "Quiz",
      name: "নিজেকে যাচাই করুন",
      about: lesson.title,
      hasPart: quiz.map(({ question, answer }) => ({
        "@type": "Question",
        name: question,
        acceptedAnswer: { "@type": "Answer", text: answer },
      })),
    };
  }

  return [
    article,
    // The full course is described once, on the home page; lessons point back to it.
    ...(href === "/" ? [course] : [{ "@type": "Course", "@id": ids.course, url: siteUrl, name: siteName, description: siteDescription, provider: { "@id": ids.author } }, breadcrumbs(trail)]),
  ];
}

/** The plain text inside a piece of JSX. */
export function textOf(node: ReactNode): string {
  return Children.toArray(node)
    .map((child) => (isValidElement<{ children?: ReactNode }>(child) ? textOf(child.props.children) : String(child)))
    .join("")
    .replace(/\s+/g, " ");
}
