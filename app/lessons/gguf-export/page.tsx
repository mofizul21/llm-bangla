import type { Metadata } from "next";
import { Flow, Lesson, Quiz, Table, lessonTitle } from "@/components/lesson";
import { Terminal, VSCode } from "@/components/vscode";

const href = "/lessons/gguf-export";
export const metadata: Metadata = { title: lessonTitle(href) };

export default function Page() {
  return (
    <Lesson
      href={href}
      lead="আপনার মডেল এখন model.pt ফাইলে, যা বুঝতে আমাদের পাইথন কোড লাগে। Ollama আমাদের কোড চেনে না। সে চায় এক ফাইলে সবকিছু, নির্দিষ্ট নিয়মে সাজানো। সেই ফাইলের নাম GGUF।"
    >
      <h2>GGUF-এর ভেতরে কী থাকে?</h2>
      <Flow
        steps={[
          { name: "১. পরিচয় ও মাপ", text: "কোন ধরনের মডেল (gpt2), কত স্তর, কত হেড, d কত" },
          { name: "২. টোকেনাইজার", text: "সব টোকেন, জোড়া লাগানোর নিয়ম, শেষ-চিহ্ন কোনটি" },
          { name: "৩. ওয়েট", text: "প্রতিটি ম্যাট্রিক্স, নির্দিষ্ট নামে", mark: true },
        ]}
        caption="এই এক ফাইলেই মডেল চালানোর সব তথ্য। পাইথন লাগে না।"
      />
      <div className="wide"><VSCode lesson="my-model" file="export.py" /></div>

      <h2>নাম বদলানোই মূল কাজ</h2>
      <p>
        ওয়েটের সংখ্যায় হাত দিইনি। শুধু আমাদের দেওয়া নাম বদলে GGUF-এর নাম বসিয়েছি:
      </p>
      <Table
        head={["আমাদের নাম", "GGUF-এ"]}
        rows={[
          [<code key="a">table.weight</code>, <code key="a2">token_embd.weight</code>],
          [<code key="b">position.weight</code>, <code key="b2">position_embd.weight</code>],
          [<code key="c">blocks.0.qkv.weight</code>, <code key="c2">blk.0.attn_qkv.weight</code>],
          [<code key="d">blocks.0.up.weight</code>, <code key="d2">blk.0.ffn_up.weight</code>],
          [<code key="e">norm.weight</code>, <code key="e2">output_norm.weight</code>],
        ]}
      />
      <p>
        আউটপুটে এমবেডিংয়ের আকার [128, 770], অথচ আমাদেরটি (770, 128)। ভুল হয়নি, GGUF মাত্রাগুলো উল্টো ক্রমে লেখে।
      </p>

      <h2>যে লাইনগুলো ভুল হলে গল্প নষ্ট</h2>
      <ul>
        <li>
          <strong><code>&quot;gpt2&quot;</code>:</strong> Ollama এটি দেখে ঠিক করে হিসাব কোন পথে হবে। আমাদের নকশা GPT-2-র মতো বলেই এটি খাটে। অন্য নকশায় অন্য নাম লাগত।
        </li>
        <li>
          <strong><code>&quot;bloom&quot;</code>:</strong> শব্দ ভাগের নিয়ম। এখানে GPT-2-র নিয়ম দিলে Ollama বাংলা শব্দ কেটে ফেলত, আর মডেল পেত অচেনা সব টোকেন। পরীক্ষা করে দেখেছি: ফাইল ঠিকই খোলে, কোনো এরর আসে না, কিন্তু &ldquo;সকালে মিনা&rdquo; লিখলে গল্প আসে সুমিকে নিয়ে।
        </li>
        <li>
          <strong><code>add_bos_token(False)</code>:</strong> অনেক মডেল লেখার আগে একটি শুরু-চিহ্ন বসায়। আমাদেরটি শেখেনি, তাই বন্ধ।
        </li>
      </ul>

      <h2>Modelfile</h2>
      <p>স্ক্রিপ্টটি আরেকটি ছোট ফাইল বানায়। এটি Ollama-র জন্য নির্দেশনা:</p>
      <div className="wide"><Terminal title="Modelfile" text={`FROM ./model.gguf
TEMPLATE "{{ .Prompt }}"
PARAMETER num_ctx 128
PARAMETER temperature 0.8
PARAMETER repeat_penalty 1`} /></div>
      <Table
        head={["লাইন", "মানে"]}
        rows={[
          ["FROM", "মডেলের ফাইল"],
          ["TEMPLATE", "আপনি যা লিখবেন, হুবহু তাই মডেলে যাবে। চ্যাট মডেলে এখানে “প্রশ্নকর্তা”, “সহকারী” জাতীয় চিহ্ন থাকে।"],
          ["num_ctx", "একবারে সর্বোচ্চ কত টোকেন। আমাদের পজিশন টেবিলে ১২৮টিই সারি।"],
          ["temperature", "বাছাইয়ে কতটা সাহস"],
          ["repeat_penalty", "১ মানে একই শব্দ আবার এলে শাস্তি নেই। গল্পে একই নাম তো বারবার আসবেই।"],
        ]}
      />

      <h2>ফাইলটি কত বড়?</h2>
      <p>
        ৯,০৮,২৮৮টি সংখ্যা, প্রতিটি ৪ বাইট, টোকেনাইজার মিলিয়ে প্রায় ৩.৭ MB। ফোনে তোলা একটি ছবির মতো। বড় মডেলে প্রতিটি সংখ্যা ৪ বিট বা ৮ বিটে ছোট করে রাখা হয়, একে বলে <strong>quantization</strong>।
        আমাদের তা লাগবে না।
      </p>

      <h2>নিজেকে যাচাই করুন</h2>
      <Quiz question="৭০০ কোটি প্যারামিটার, প্রতিটি ৪ বাইট। ফাইল কত বড়?">প্রায় ২৮ GB। ৪ বিটে রাখলে প্রায় ৩.৫ GB। সেজন্যই quantization জনপ্রিয়।</Quiz>
      <Quiz question="নতুন করে ট্রেনিং দিলে আবার export.py চালাতে হবে?">হ্যাঁ। model.gguf-এ পুরোনো ওয়েট থেকে যায়। তারপর ollama create-ও আবার।</Quiz>
      <Quiz question="GGUF-এ টোকেনাইজার রাখতে হয় কেন?">মডেল শুধু আইডি চেনে। কোন আইডি কোন টুকরা, তা না জানলে লেখা ঢোকানো বা বের করা যায় না।</Quiz>
    </Lesson>
  );
}
