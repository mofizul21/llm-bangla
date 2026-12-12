import type { Metadata } from "next";
import { Flow, Lesson, Table, lessonTitle } from "@/components/lesson";
import { Terminal } from "@/components/vscode";

const href = "/lessons/module-5";
export const metadata: Metadata = { title: lessonTitle(href) };

export default function Page() {
  return (
    <Lesson
      href={href}
      lead="এতদিন মডেলকে টুকরো টুকরো করে দেখেছি। এবার নিজের একটি মডেল বানাব: ডেটা তৈরি থেকে ট্রেনিং, আর শেষে Llama-র মতো মডেল যেভাবে চালান, ঠিক সেভাবে Ollama-তে চালাব।"
    >
      <h2>শেষে কী পাবেন?</h2>
      <p>একটি ছোট মডেল, নাম <code>golpo</code>। গল্পের শুরুটা দিলে সে বাকিটা লেখে। শুরু বাংলায় হলে বাংলায়, ইংরেজিতে হলে ইংরেজিতে। নিচের লেখাটি সত্যিই এই মডিউলের মডেলের:</p>
      <div className="wide"><Terminal text={`$ ollama run golpo "সকালে মিনা"
 স্কুলে গেল। সেখানে সে একটি নীল বই পেল। একটু পরে হাসানের সঙ্গে দেখা হলো। হঠাৎ মিনার বইটি হারিয়ে গেল। হাসান বইটি খুঁজে আনল। মিনা বলল, ধন্যবাদ হাসান! সেদিন মিনা খুব খুশি ছিল।

$ ollama run golpo "One morning Mina"
 went to the garden. The sky was cloudy. There Mina saw a red flower. Soon Mina met Rina. Mina showed the flower to Rina. Rina said, what a nice red flower! Then they went home together.`} /></div>
      <p>
        খেয়াল করুন, বই হারিয়েছে মিনার, ধন্যবাদও দিয়েছে মিনা। ইংরেজি গল্পের লাল ফুল শেষেও লাল। কেউ তাকে এই নিয়ম বলে দেয়নি।
      </p>

      <h2>কতটা আশা করবেন?</h2>
      <Table
        head={["পারবে", "পারবে না"]}
        rows={[
          ["শেখানো ধরনের ছোট গল্প লেখা, দুই ভাষায়", "প্রশ্নের উত্তর দেওয়া বা গল্পগুজব করা"],
          ["নতুন জোড়া বানানো, যা ডেটায় হুবহু ছিল না", "ডেটার বাইরের বিষয় নিয়ে লেখা"],
          ["সাধারণ ল্যাপটপে চলা", "ChatGPT-র ধারেকাছে যাওয়া"],
        ]}
      />
      <p>
        পার্থক্যটা নকশায় যতটা, তার চেয়ে অনেক বেশি মাপে আর ডেটায়। আমাদের মডেলে প্রায় ৯ লাখ সংখ্যা, বড় মডেলে থাকে শত শত কোটি। পথটা কিন্তু একই।
      </p>

      <h2>পুরো পথ</h2>
      <Flow
        steps={[
          { name: "১. data.py", text: "গল্প তৈরি → train.txt, val.txt" },
          { name: "২. tokenizer.py", text: "গল্প থেকে টোকেন শেখা → tokenizer.json" },
          { name: "৩. gpt.py", text: "মডেলের নকশা" },
          { name: "৪. train.py", text: "শেখানো → model.pt", mark: true },
          { name: "৫. generate.py", text: "পাইথনেই পরীক্ষা" },
          { name: "৬. export.py", text: "Ollama-র চেনা ফাইল → model.gguf, Modelfile" },
          { name: "৭. Ollama", text: <><code>ollama create</code>, তারপর <code>ollama run</code></> },
        ]}
        caption="প্রতিটি ধাপ আগের ধাপের ফাইল ব্যবহার করে, তাই ক্রম মেনে চালাতে হবে।"
      />

      <h2>প্রস্তুতি</h2>
      <p>
        <code>my-model</code> নামে একটি ফোল্ডার বানান। এই মডিউলের প্রতিটি ফাইল সেখানে রাখবেন, কোডের ওপরের &ldquo;কপি&rdquo; বোতাম দিয়ে। Mac বা Linux-এ:
      </p>
      <div className="wide"><Terminal text={`$ mkdir my-model
$ cd my-model
$ python3 -m venv env
$ source env/bin/activate
$ pip install torch numpy tokenizers gguf`} /></div>
      <p>Windows-এ (PowerShell):</p>
      <div className="wide"><Terminal title="PowerShell" text={`$ mkdir my-model
$ cd my-model
$ python -m venv env
$ env\\Scripts\\Activate.ps1
$ pip install torch numpy tokenizers gguf
$ $env:PYTHONUTF8 = "1"`} /></div>
      <p>
        <code>$</code> চিহ্নটি লিখতে হবে না, ওটি শুধু বোঝায় যে এটি একটি কমান্ড। &ldquo;কপি&rdquo; চাপলে সেটি বাদ দিয়েই কপি হয়। Windows-এর শেষ লাইনটি বাংলা লেখা ঠিকমতো পড়া আর
        দেখানোর জন্য। নতুন টার্মিনাল খুললে <code>activate</code> লাইনটি আবার চালাবেন, Windows-এ শেষ লাইনটিও।
      </p>
      <p>
        Ollama নামিয়ে নিন <a href="https://ollama.com/download">ollama.com/download</a> থেকে। সেটি লাগবে একদম শেষ লেসনে।
      </p>

      <h2>কত সময় লাগবে?</h2>
      <p>
        একটি Apple M4 Pro-তে শুধু CPU দিয়ে ট্রেনিং লেগেছে এক মিনিটের কম। পুরোনো ল্যাপটপে কয়েক মিনিট লাগতে পারে। এখানকার ফল এসেছে PyTorch 2.15, tokenizers 0.23, gguf 0.19 আর
        Ollama 0.40 দিয়ে। আপনার সংস্করণ বা কম্পিউটার আলাদা হলে সংখ্যা আর গল্প সামান্য আলাদা হতে পারে, সেটি স্বাভাবিক।
      </p>
    </Lesson>
  );
}
