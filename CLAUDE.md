@AGENTS.md

# বাংলায় LLM শিখি

A personal-study site (Next.js App Router) that teaches how LLMs work, in Bangla.
Topic order follows AlgoMonster's "Build a (Tiny) LLM from Scratch":
https://algo.monster/courses/llm/llm_course_introduction

## Content rules

- Lessons are original, not translations. The course is copyrighted, so use only its page order and headings to set scope; write our own text, examples, diagrams and code.
- Lesson text is in simple Bangla. Keep the standard English term in Bangla script or code (টোকেন, এমবেডিং, `softmax`).
- Use Bangla examples in code. Python identifiers stay in English.
- Every lesson ends with "নিজেকে যাচাই করুন" (`Quiz`), except module intros. `Lesson` adds the footer credit and previous/next links.
- Numbers quoted in the text must match the real code output.

## Layout

- `components/lessons.ts`: sections and ordered lesson list. Drives the sidebar and previous/next links.
- `components/lesson.tsx`: `Lesson`, `Flow` (step diagram), `Table`, `Quiz`, `lessonTitle`.
- `components/vscode.tsx`: VS Code style view. Reads `content/<folder>/<name>.py` and its saved output `<name>.out.txt`.
- `components/sidebar.tsx`: fixed column from 64rem, popover drawer below that. It must never push the page content.
- `app/page.tsx` is lesson 1; the rest are `app/lessons/<slug>/page.tsx`.
- `app/globals.css`: all styles. Avoid class names that are Tailwind utilities (`table`, `contents`); they clash.

## Adding a lesson

1. Write `content/<folder>/<name>.py`, run it, and save stdout to `<name>.out.txt`. Never hand-write output. Most scripts need NumPy, which the system `python3` lacked; use a venv outside the repo.
2. Add the entry to `components/lessons.ts` (new module: add to `sections` too).
3. Create `app/lessons/<slug>/page.tsx`, using an existing lesson as the pattern. Wrap `VSCode` in `<div className="wide">`.
4. Run `npx eslint .` and `npx next build`, then check the page at desktop and mobile widths.

## Progress: 15 of 44 pages

Done: course intro, fundamentals (5), linear algebra (4), Module 1 (5).

Remaining, in order:

- Module 2 (7): introduction; functions with learnable parameters; matrix multiplication; predict next word; embeddings to logits; softmax; building a next-word predictor
- Module 3 (11): introduction; weighted context; queries and keys; Q and K matrices; attention dimensions; scores to weights; values; attention head end to end; multi-head attention; positional encoding; context-aware predictor
- Module 4 (11): introduction; layer normalization; residual connections; assembling the model; why attention alone isn't enough; activation functions; feed-forward networks; sampling strategies; autoregressive generation; the complete picture; "Attention Is All You Need" paper to practice

Not tested yet: the copy button in the VS Code view.
