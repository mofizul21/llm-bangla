import type { Metadata } from "next";
import { Lesson, Quiz, Table, lessonTitle } from "@/components/lesson";
import { VSCode } from "@/components/vscode";

const href = "/lessons/pytorch-basics";
export const metadata: Metadata = { title: lessonTitle(href) };

export default function Page() {
  return (
    <Lesson
      href={href}
      lead="মডিউল ৪-এ ঢাল বের করতে আমরা ১০০ লাইনের বেশি লিখেছিলাম। PyTorch সেই কাজ করে দেয় এক লাইনে। বাকি প্রায় সবকিছু আপনার চেনা NumPy-র মতোই।"
    >
      <h2>চারটি জিনিস জানলেই চলবে</h2>
      <div className="wide"><VSCode lesson="pytorch-basics" file="basics.py" /></div>

      <h2>১. টেনসর</h2>
      <p>
        <code>torch.tensor</code> মানে NumPy-র অ্যারে, সঙ্গে দুটি বাড়তি ক্ষমতা: GPU-তে চলতে পারে, আর নিজের হিসাবের ইতিহাস মনে রাখতে পারে। <code>@</code>, <code>.shape</code>,
        স্লাইস, সব আগের মতো।
      </p>

      <h2>২. autograd</h2>
      <p>
        <code>requires_grad=True</code> মানে &ldquo;এই সংখ্যাটির ঢাল লাগবে&rdquo;। হাতে মেলাই। w = 3 হলে (3 × 2 − 10)² = 16। ঢাল 2 × (6 − 10) × 2 = −16। PyTorch-ও তাই বলেছে।
        ঢাল ঋণাত্মক, মানে w বাড়ালে লস কমবে। সত্যিই তো, w = 5 হলে লস শূন্য।
      </p>
      <p>
        <code>loss.backward()</code>-এর ভেতরে যা হয়, তা আমাদের <code>autograd.py</code>-এর মতোই: প্রতিটি কাজের উল্টো নিয়ম শেষ থেকে শুরুর দিকে চলে।
      </p>

      <h2>৩. nn.Module</h2>
      <p>
        ওয়েট আর হিসাব এক ক্লাসে রাখার ছাঁচ। <code>__init__</code>-এ বলি কী কী অংশ আছে, <code>forward</code>-এ বলি ইনপুট কোন পথে যাবে।{" "}
        <code>nn.Linear(16, 64)</code> মানে <code>x @ W + b</code>, ওয়েট আর bias সে নিজেই বানায়। প্যারামিটার ২,১২৮, মডিউল ৪-এর ফিড-ফরোয়ার্ড লেসনে d = 16-এর জন্য ঠিক এই
        সংখ্যাই পেয়েছিলাম।
      </p>

      <h2>৪. শেখার লুপ</h2>
      <Table
        head={["লাইন", "কাজ"]}
        rows={[
          [<code key="a">loss = cross_entropy(model(X), y)</code>, "অনুমান করে ভুল মাপা। সফটম্যাক্স এর ভেতরেই আছে।"],
          [<code key="b">optimizer.zero_grad()</code>, "আগের ধাপের ঢাল মোছা। না মুছলে নতুন ঢাল পুরোনোর সঙ্গে যোগ হতে থাকে।"],
          [<code key="c">loss.backward()</code>, "প্রতিটি ওয়েটের ঢাল বের করা"],
          [<code key="d">optimizer.step()</code>, "ওয়েট সরানো"],
        ]}
      />
      <p>
        এই চার লাইনে খুদে মডেল থেকে বিশাল LLM, সবাই শেখে। এখানে শেখালাম &ldquo;ভালো না&rdquo;-র ধাঁধা। মডিউল ৪-এ ওয়েট হাতে বসিয়েছিলাম, এবার মডেল নিজেই খুঁজে নিল। লস ০.৭০৪০ থেকে
        ০.০০১২, উত্তর [0, 1, 1, 0], চারটিই ঠিক।
      </p>
      <p>
        <strong>AdamW</strong> হলো মডিউল ৪-এর Adam, সঙ্গে একটি ছোট নিয়ম: ওয়েটকে প্রতি ধাপে সামান্য শূন্যের দিকে টানে, যাতে অকারণে বড় না হয়।
      </p>

      <h2>নিজেকে যাচাই করুন</h2>
      <Quiz question="cross_entropy-তে সম্ভাবনা না দিয়ে logits দিই কেন?">
        সফটম্যাক্স তার ভেতরেই আছে। আগে নিজে সফটম্যাক্স করে দিলে কাজটি দুবার হয়, আর মডেল খারাপ শেখে।
      </Quiz>
      <Quiz question="nn.Linear(128, 512)-এ কত প্যারামিটার?">128 × 512 + 512 = ৬৬,০৪৮।</Quiz>
      <Quiz question="zero_grad() লিখতে ভুলে গেলে কি এরর আসবে?">না, সেটাই বিপদ। কোড চলবে, কিন্তু পুরোনো ঢাল জমতে থাকায় শেখা এলোমেলো হবে।</Quiz>
    </Lesson>
  );
}
