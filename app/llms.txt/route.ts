import { absoluteUrl } from "@/components/json-ld";
import { lessons, sections } from "@/components/lessons";
import { author, siteDescription, siteName } from "@/components/site";

/** A plain-text map of the site for AI assistants: https://llmstxt.org */
export function GET() {
  const course = sections.map((section, i) => {
    const links = lessons
      .filter((lesson) => lesson.section === i)
      .map((lesson) => `- [${lesson.title}](${absoluteUrl(lesson.href)})`);
    return `## ${section}\n\n${links.join("\n")}`;
  });

  const text = `# ${siteName}

> ${siteDescription}

A free course in Bangla (Bengali) on how large language models work, from vectors and tokenization to a full transformer in NumPy, then a small story model trained in PyTorch and run in Ollama. ${lessons.length} lessons, meant to be read in order. Written by ${author.name} (${author.url}).

${course.join("\n\n")}

## সাইট সম্পর্কে

- [পরিচিতি](${absoluteUrl("/about")})
- [যোগাযোগ](${absoluteUrl("/contact")})
`;
  return new Response(text, { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
