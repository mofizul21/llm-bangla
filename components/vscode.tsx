import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { CopyButton } from "./copy-button";

const KEYWORDS = new Set(
  "and as assert class def else False for from if import in is lambda None not or return True while with".split(" "),
);
const BUILTINS = new Set("dict float int len list print range round str sum zip".split(" "));

// Triple-quoted strings must come before single-line ones.
const TOKEN =
  /(#.*)|([rbf]?"""[\s\S]*?"""|[rbf]?"(?:\\.|[^"\\\n])*")|(\b\d+(?:\.\d+)?\b)|([A-Za-z_]\w*)/g;

function highlight(code: string) {
  const lines: { text: string; kind?: string }[][] = [[]];
  const push = (text: string, kind?: string) => {
    text.split("\n").forEach((part, i) => {
      if (i > 0) lines.push([]);
      if (part) lines[lines.length - 1].push({ text: part, kind });
    });
  };

  let last = 0;
  let previousWord = "";
  for (const match of code.matchAll(TOKEN)) {
    const [text, comment, string, number, word] = match;
    push(code.slice(last, match.index));
    last = match.index + text.length;

    let kind: string | undefined;
    if (comment) kind = "comment";
    else if (string) kind = "string";
    else if (number) kind = "number";
    else if (KEYWORDS.has(word)) kind = "keyword";
    else if (previousWord === "def" || code[last] === "(" || BUILTINS.has(word)) kind = "function";
    else kind = "variable";
    previousWord = word ?? "";
    push(text, kind);
  }
  push(code.slice(last));
  return lines;
}

/** Shows a real file from content/<lesson>/ with its saved output (<name>.out.txt). */
export function VSCode({ lesson, file }: { lesson: string; file: string }) {
  const dir = join(process.cwd(), "content", lesson);
  const files = readdirSync(dir).filter((name) => name.endsWith(".py")).sort();
  const code = readFileSync(join(dir, file), "utf8").trimEnd();
  const output = readFileSync(join(dir, file.replace(/\.py$/, ".out.txt")), "utf8").trimEnd();
  const lines = highlight(code);
  // Stories wrap; tables and arrays keep their columns and scroll.
  const longOutput = output.split("\n").some((line) => line.length > 100);

  return (
    <figure className="vsc" aria-label={`${file} ফাইলের কোড`}>
      <div className="vsc-title">
        <span className="vsc-dots" aria-hidden="true"><i /><i /><i /></span>
        <span>{file} — learn-llm</span>
        <CopyButton text={code} />
      </div>
      <div className="vsc-main">
        <div className="vsc-explorer" aria-hidden="true">
          <p>EXPLORER</p>
          <p className="vsc-folder">⌄ {lesson}</p>
          {files.map((name) => (
            <p key={name} className={name === file ? "vsc-file active" : "vsc-file"}>
              <b>py</b> {name}
            </p>
          ))}
        </div>
        <div className="vsc-editor">
          <div className="vsc-tabs"><span><b>py</b> {file}</span></div>
          <pre tabIndex={0}>
            <code>
              {lines.map((line, i) => (
                <span className="vsc-line" key={i}>
                  <span className="vsc-number" aria-hidden="true">{i + 1}</span>
                  <span>
                    {line.map((token, j) => (
                      <span key={j} className={token.kind && `tok-${token.kind}`}>{token.text}</span>
                    ))}
                    {"\n"}
                  </span>
                </span>
              ))}
            </code>
          </pre>
          <div className="vsc-terminal">
            <p>TERMINAL</p>
            <pre tabIndex={0} className={longOutput ? "wrap" : undefined}><span className="tok-function">$</span> python {file}{"\n"}{output}</pre>
          </div>
        </div>
      </div>
      <div className="vsc-status" aria-hidden="true">
        <span>main</span><span>UTF-8 &nbsp; Python</span>
      </div>
    </figure>
  );
}

/** A plain terminal: `text` is shown as is; lines starting with "$ " are commands. `file` reads a saved session from content/. */
export function Terminal({ title = "Terminal", text, file }: { title?: string; text?: string; file?: string }) {
  const body = (text ?? readFileSync(join(process.cwd(), "content", file!), "utf8")).trimEnd();
  const commands = body.split("\n").filter((line) => line.startsWith("$ ")).map((line) => line.slice(2));

  return (
    <figure className="vsc" aria-label={title}>
      <div className="vsc-title">
        <span className="vsc-dots" aria-hidden="true"><i /><i /><i /></span>
        <span>{title}</span>
        <CopyButton text={commands.length ? commands.join("\n") : body} />
      </div>
      <pre className="vsc-session" tabIndex={0}>
        {body.split("\n").map((line, i) => (
          <span key={i} className={line.startsWith("$ ") ? "tok-function" : undefined}>{line}{"\n"}</span>
        ))}
      </pre>
    </figure>
  );
}
