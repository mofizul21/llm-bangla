@AGENTS.md

# বাংলায় LLM শিখি

A personal-study site (Next.js App Router) that teaches how LLMs work, in Bangla.
Topic order follows AlgoMonster's "Build a (Tiny) LLM from Scratch":
https://algo.monster/courses/llm/llm_course_introduction

## Content rules

- Lessons are original, not translations. The course is copyrighted, so use only its page order and headings to set scope; write our own text, examples, diagrams and code.
- Lesson text is in simple Bangla. Keep the standard English term in Bangla script or code (টোকেন, এমবেডিং, `softmax`).
- Use Bangla examples in code. Python identifiers stay in English.
- Every lesson ends with "নিজেকে যাচাই করুন" (`Quiz`), except module intros. It must be a direct child of `Lesson`, or it is left out of the structured data. `Lesson` adds the course credit and previous/next links.
- Numbers quoted in the text must match the real code output.

## Layout

- `components/lessons.ts`: sections and ordered lesson list. Drives the sidebar and previous/next links.
- `components/lesson.tsx`: `Lesson`, `Flow` (step diagram), `Table`, `Quiz`, `lessonMetadata`. `lead` is a plain string because it is also the page's meta description.
- `components/vscode.tsx`: VS Code style view. Reads `content/<folder>/<name>.py` and its saved output `<name>.out.txt`.
- `components/sidebar.tsx`: fixed column from 64rem, popover drawer below that, opened by the button in the header. It must never push the page content.
- `components/site.ts`: site URL, name, description and `pageMetadata` (canonical, share cards). Change `siteUrl` here if the domain changes.
- `components/site-frame.tsx`: header and footer. `components/info-page.tsx`: wrapper for about, contact, privacy, terms.
- `components/json-ld.tsx`: structured data. `app/sitemap.ts`, `app/robots.ts` and `app/llms.txt/route.ts` build from `lessons.ts`; add new non-lesson pages to the sitemap by hand.
- `app/contact/actions.ts`: emails the form through Resend. Needs `RESEND_API_KEY` and `CONTACT_TO_EMAIL` (see README). The repo is public, so never put the address in code.
- Logo: `app/icon.svg`, repeated in `components/logo.tsx`; `favicon.ico`, `apple-icon.png` and `public/icon-*.png`, `public/og.png` are rendered from it.
- `public/google1961079af646c24f.html` is the Google Search Console verification file. Keep it: Google rechecks it. It replaced a meta tag, so do not add one back.
- The privacy page says there are no cookies, analytics or database. Update it if that changes.
- `app/page.tsx` is lesson 1; the rest are `app/lessons/<slug>/page.tsx`.
- `app/globals.css`: all styles. Avoid class names that are Tailwind utilities (`table`, `contents`); they clash.

## Adding a lesson

1. Write `content/<folder>/<name>.py`, run it, and save stdout to `<name>.out.txt`. Never hand-write output. Most scripts need NumPy, which the system `python3` lacked; use a venv outside the repo.
2. Add the entry to `components/lessons.ts` (new module: add to `sections` too).
3. Create `app/lessons/<slug>/page.tsx`, using an existing lesson as the pattern. Wrap `VSCode` in `<div className="wide">`.
4. Run `npx eslint .` and `npx next build`, then check the page at desktop and mobile widths.

## Status: all 53 pages done and pushed

- 44 pages follow the AlgoMonster course: intro, fundamentals (5), linear algebra (4), Modules 1-4 (5, 7, 11, 11).
- Module 5 (9) is our own addition. Course goal: the student trains a tiny story model (`golpo`, Bangla and English) and runs it in Ollama.
- Now: the owner is studying the full course from lesson 1, and will build the model in Module 5 after that. No pages are pending.
- The site is live at https://llm-bangla.vercel.app; a push to `main` deploys it. Header, footer, info pages, contact form and SEO were added on 2026-12-12.
- The contact form sends nothing until the owner sets its two variables in Vercel. Not confirmed as done yet.
- Ollama 0.40.22 is installed on the owner's Mac, with a tested `golpo` already in it. `ollama create golpo` in Module 5 will replace it with the owner's own.

## Finishing work

After any notable change (new page, feature, service, setting, file that must stay, or owner decision), update this file in the same commit. Keep it short and fix lines that are no longer true.

When a change is done and lint, build and page checks pass, commit and push to `main` without asking.

## Module 5 scripts

- `content/my-model/` is one project; run in order: `data.py`, `tokenizer.py`, `gpt.py`, `train.py`, `overfit.py`, `generate.py`, `export.py`, then `ollama create golpo -f Modelfile`, then `ask.py`. Needs `torch numpy tokenizers gguf`.
- Changing any of them means rerunning everything after it and updating the numbers quoted in the lessons. `session.out.txt` is a saved real Ollama session.
- The GPT-2 layout, the `bloom` pre-tokenizer name and `vocab` = tokenizer size are what make Ollama's output match PyTorch. After changes, compare both at temperature 0.
- `Terminal` in `components/vscode.tsx` shows commands or a saved session.
