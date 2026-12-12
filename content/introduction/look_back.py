import numpy as np


def softmax(scores):
    """যেকোনো স্কোরকে এমন সংখ্যায় বদলায় যাদের যোগফল ১"""
    e = np.exp(scores - np.max(scores))
    return e / e.sum()


drinks = ["চা", "দুধ"]

# প্রতিটি শব্দ: (কতটা প্রাসঙ্গিক, [চা-র পক্ষে, দুধের পক্ষে])
# এখানে সংখ্যাগুলো হাতে বসানো; আসল মডেল এগুলো নিজে শেখে
words = {
    "সকালে": (3.0, [4.0, 0.0]),
    "রাতে": (3.0, [0.0, 4.0]),
    "মিনা": (0.0, [0.0, 0.0]),
}


def predict(context, temperature=1.0):
    relevance = np.array([words[w][0] for w in context])
    votes = np.array([words[w][1] for w in context])
    attention = softmax(relevance)      # কোন শব্দে কতটা মনোযোগ
    scores = attention @ votes          # মনোযোগ অনুযায়ী ভোট মেশানো
    return attention, softmax(scores / temperature)


for context in (["সকালে", "মিনা"], ["রাতে", "মিনা"]):
    attention, probs = predict(context)
    print(" ".join(context), "...")
    print("   মনোযোগ:", {w: round(float(a), 2) for w, a in zip(context, attention)})
    print("   পরের শব্দ:", {d: round(float(p), 2) for d, p in zip(drinks, probs)})

print("\nসকালে মিনা ... (temperature বদলালে)")
for t in (0.5, 1.0, 3.0):
    _, probs = predict(["সকালে", "মিনা"], t)
    print(f"   {t}:", {d: round(float(p), 2) for d, p in zip(drinks, probs)})
