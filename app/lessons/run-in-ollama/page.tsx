import type { Metadata } from "next";
import { Lesson, Quiz, Table, lessonTitle } from "@/components/lesson";
import { Terminal, VSCode } from "@/components/vscode";

const href = "/lessons/run-in-ollama";
export const metadata: Metadata = { title: lessonTitle(href) };

export default function Page() {
  return (
    <Lesson
      href={href}
      lead="শেষ ধাপ। দুটি কমান্ড, আর আপনার নিজের হাতে বানানো মডেল চলবে সেই একই প্রোগ্রামে, যেখানে মানুষ Llama বা Gemma চালায়।"
    >
      <h2>আগে দেখে নিন</h2>
      <p>
        Ollama ইনস্টল করা আছে তো? না থাকলে <a href="https://ollama.com/download">ollama.com/download</a>। অ্যাপটি একবার খুলুন, সে পেছনে চলতে থাকবে। তারপর টার্মিনালে{" "}
        <code>my-model</code> ফোল্ডারে যান, যেখানে <code>model.gguf</code> আর <code>Modelfile</code> আছে।
      </p>

      <h2>মডেল তৈরি ও চালানো</h2>
      <p>আমাদের কম্পিউটারে যা হয়েছে:</p>
      <div className="wide"><Terminal file="my-model/session.out.txt" /></div>
      <p>
        <code>ollama create</code> ফাইলটি পড়ে <code>golpo</code> নামে একটি মডেল জমা করে। <code>ollama run</code> সেটি চালায়। Ollama শুধু নতুন অংশটুকু দেখায়, তাই আপনার দেওয়া শুরুর সঙ্গে
        মিলিয়ে পড়ুন: সকালে মিনা <strong>স্কুলে গেল।</strong> আবার চালালে অন্য গল্প আসবে।
      </p>

      <h2>কী লিখে শুরু করবেন?</h2>
      <Table
        head={["বাংলা", "English"]}
        rows={[
          ["সকালে মিনা", "One morning Mina"],
          ["একদিন বিকেলে করিম মেলায়", "Once upon a time"],
          ["হাসান", "Hasan went to school"],
        ]}
      />
      <p>
        মডেল মাত্র আটটি নাম চেনে: মিনা, রাজু, রিনা, করিম, সুমি, হাসান, তুলি, রনি। নিজের নাম শেখাতে চাইলে <code>data.py</code>-তে যোগ করে আবার ট্রেনিং দিন।
      </p>

      <h2>সত্যিই কি একই মডেল?</h2>
      <p>
        পরীক্ষা করেছি। temperature ০ রেখে বাংলা আর ইংরেজি মিলিয়ে নয়টি আলাদা শুরু দিয়েছি পাইথনের <code>generate.py</code>-কে আর Ollama-কে। নয়টিতেই লেখা অক্ষরে অক্ষরে এক, টোকেনের সংখ্যাও এক। মানে
        ওয়েট, টোকেনাইজার আর নকশা তিনটিই ঠিকমতো পৌঁছেছে।
      </p>

      <h2>কথোপকথনের মতো চালালে</h2>
      <p>
        শুধু <code>ollama run golpo</code> লিখলে একটি <code>&gt;&gt;&gt;</code> চিহ্ন আসে, সেখানে লেখা যায়। একটি সাবধানতা: Ollama আগের লেখাগুলোও প্রতিবার মডেলকে পাঠায়। আমাদের মডেল
        একটিই গল্প লিখতে শিখেছে, তাই দ্বিতীয়বার সে গুলিয়ে ফেলে। প্রতিটি নতুন গল্পের আগে লিখুন <code>/clear</code>। বের হতে <code>/bye</code>।
      </p>

      <h2>নিজের প্রোগ্রাম থেকে ডাকা</h2>
      <p>Ollama চললে আপনার কম্পিউটারে একটি ছোট API-ও চলে। পাইথন দিয়ে ডাকা যায়, বাড়তি কোনো লাইব্রেরি ছাড়াই:</p>
      <div className="wide"><VSCode lesson="my-model" file="ask.py" /></div>
      <p>
        একই পথে ওয়েবসাইট বা অ্যাপ থেকেও নিজের মডেল ব্যবহার করা যায়। ইন্টারনেট লাগে না, লেখাও কম্পিউটারের বাইরে যায় না।
      </p>

      <h2>সমস্যা হলে</h2>
      <Table
        head={["যা দেখছেন", "যা করবেন"]}
        rows={[
          ["could not connect", "Ollama অ্যাপ খুলুন, বা আরেকটি টার্মিনালে ollama serve চালান"],
          ["Modelfile পাওয়া যাচ্ছে না", "my-model ফোল্ডারে আছেন কি না দেখুন, export.py চালিয়েছেন কি না দেখুন"],
          ["গল্প এলোমেলো", "ডেটার মতো করে শুরু করুন, যেমন “বিকেলে সুমি” বা “One evening Raju”, বড় হাতের অক্ষরসহ। কথোপকথনে থাকলে আগে /clear"],
          ["generate.py-তে ঠিক, Ollama-তে ভুল", "export.py-র “bloom” আর Modelfile-এর TEMPLATE মেলান, তারপর আবার create"],
          ["পুরোনো মডেলের মতো লিখছে", "নতুন ট্রেনিংয়ের পরে export.py আর ollama create দুটিই আবার চালান"],
        ]}
      />
      <p>মডেলটি মুছতে চাইলে <code>ollama rm golpo</code>। আপনার ফোল্ডারের ফাইল তাতে মুছবে না।</p>

      <h2>এবার নিজের মতো বদলান</h2>
      <p>প্রতিবার <code>data.py</code> থেকে শুরু করে ক্রম ধরে সব আবার চালাবেন। সহজ থেকে কঠিন:</p>
      <ol>
        <li><strong>নতুন নাম আর জায়গা:</strong> <code>data.py</code>-তে নিজের বন্ধুদের নাম, নিজের এলাকার জায়গা।</li>
        <li><strong>নতুন ধরনের গল্প:</strong> আরও বাক্য, আরও মোড়। গল্প লম্বা হলে <code>max_len</code> আর <code>num_ctx</code> দুটিই বাড়ান।</li>
        <li><strong>ছোট প্রশ্নোত্তর:</strong> ডেটায় &ldquo;প্রশ্ন: কলার রং কী? উত্তর: হলুদ।&rdquo; ধরনের অনেক লাইন দিন, আর TEMPLATE-এ একই ছাঁচ বসান।</li>
        <li><strong>আসল বাংলা লেখা:</strong> কপিরাইটমুক্ত বই বা উইকিপিডিয়া। তখন শব্দভান্ডার কয়েক হাজার, মডেল আরও বড়, আর GPU লাগবে। Google Colab দিয়ে শুরু করা যায়।</li>
      </ol>

      <h2>আপনি একটি ভাষা-মডেল বানিয়েছেন</h2>
      <p>
        কোর্সের প্রথম পাতায় একটি প্রোগ্রাম শুধু আগের শব্দ গুনে পরেরটি বলছিল। এখন আপনার নিজের ডেটা, নিজের টোকেনাইজার, নিজের ট্রান্সফর্মার, আর সেটি চলছে আপনার কম্পিউটারে। মডেলটি ছোট। কিন্তু পরের বার কেউ
        কোনো বড় মডেলের কথা বললে আপনি জানবেন ভেতরে কী চলছে, কারণ আপনি নিজে একটি বানিয়েছেন।
      </p>

      <h2>নিজেকে যাচাই করুন</h2>
      <Quiz question="ট্রেনিং থেকে Ollama পর্যন্ত ফাইলগুলোর ক্রম কী?">train.txt, tokenizer.json, model.pt, model.gguf আর Modelfile, তারপর ollama create।</Quiz>
      <Quiz question="golpo-কে “তুমি কেমন আছো?” লিখলে কী হবে?">এলোমেলো কিছু আসবে। সে কথোপকথন শেখেনি, শুধু গল্পের পরের শব্দ অনুমান করতে শিখেছে।</Quiz>
      <Quiz question="Ollama কি মডেলটিকে আরও শেখায়?">না। Ollama শুধু চালায়, ওয়েট বদলায় না। শেখাতে হলে আবার train.py।</Quiz>
    </Lesson>
  );
}
