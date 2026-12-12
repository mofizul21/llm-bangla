export const sections = ["কোর্স পরিচিতি", "মূল ধারণা", "লিনিয়ার অ্যালজেবরার ভিত্তি", "মডিউল ১: লেখা থেকে সংখ্যা", "মডিউল ২: পরের শব্দের অনুমান"] as const;

export const lessons = [
  { href: "/", section: 0, title: "শূন্য থেকে একটি ছোট্ট LLM" },
  { href: "/lessons/what-is-llm", section: 1, title: "LLM আসলে কী?" },
  { href: "/lessons/transformer-overview", section: 1, title: "ট্রান্সফর্মার: পুরো ছবিটা" },
  { href: "/lessons/transformer-block", section: 1, title: "ট্রান্সফর্মার ব্লকের ভেতরে" },
  { href: "/lessons/training-vs-inference", section: 1, title: "ট্রেনিং আর ইনফারেন্স" },
  { href: "/lessons/components-map", section: 1, title: "সব অংশের মানচিত্র" },
  { href: "/lessons/vectors", section: 2, title: "ভেক্টর: সংখ্যার তালিকা" },
  { href: "/lessons/vector-operations", section: 2, title: "ভেক্টরের যোগ, গুণ আর ডট প্রোডাক্ট" },
  { href: "/lessons/matrices", section: 2, title: "ম্যাট্রিক্স ও আকার" },
  { href: "/lessons/matrix-operations", section: 2, title: "ম্যাট্রিক্সের হিসাব" },
  { href: "/lessons/module-1", section: 3, title: "মডিউল ১: লেখা থেকে সংখ্যা" },
  { href: "/lessons/tokenization", section: 3, title: "টোকেনাইজেশনের গোড়ার কথা" },
  { href: "/lessons/bpe", section: 3, title: "সাবওয়ার্ড টোকেনাইজেশন (BPE)" },
  { href: "/lessons/embeddings", section: 3, title: "এমবেডিং: শব্দ যখন ভেক্টর" },
  { href: "/lessons/similarity", section: 3, title: "ভেক্টরের মিল মাপা" },
  { href: "/lessons/module-2", section: 4, title: "মডিউল ২: পরের শব্দের অনুমান" },
  { href: "/lessons/learnable-parameters", section: 4, title: "শেখার মতো সংখ্যাওয়ালা ফাংশন" },
  { href: "/lessons/matrix-multiplication", section: 4, title: "ম্যাট্রিক্স গুণ: মডেলের ইঞ্জিন" },
  { href: "/lessons/next-word-prediction", section: 4, title: "ভাড়া থেকে শব্দ: পরের শব্দ অনুমান" },
  { href: "/lessons/embeddings-to-logits", section: 4, title: "এমবেডিং থেকে স্কোর (logits)" },
  { href: "/lessons/softmax", section: 4, title: "সফটম্যাক্স: স্কোর থেকে সম্ভাবনা" },
  { href: "/lessons/next-word-predictor", section: 4, title: "নিজের হাতে পরের শব্দের মডেল" },
] as const;

export type LessonHref = (typeof lessons)[number]["href"];
