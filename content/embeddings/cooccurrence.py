import numpy as np

# কেউ কোনো বৈশিষ্ট্য বলে দেয়নি; শুধু লেখা
corpus = """
বিড়াল দুধ খায় । কুকুর দুধ খায় । বিড়াল ঘুমায় । কুকুর ঘুমায় ।
বিড়াল দৌড়ায় । কুকুর দৌড়ায় । মানুষ ভাত খায় । মানুষ বই পড়ে ।
শিশু দুধ খায় । শিশু ঘুমায় । মানুষ ঘুমায় । শিশু বই পড়ে ।
""".split()
vocab = sorted(set(corpus) - {"।"})
index = {w: i for i, w in enumerate(vocab)}

# প্রতিটি শব্দের ঠিক পাশের শব্দগুলো গুনি (বাক্যের ভেতরে)
M = np.zeros((len(vocab), len(vocab)))
for a, b in zip(corpus, corpus[1:]):
    if "।" not in (a, b):
        M[index[a], index[b]] += 1
        M[index[b], index[a]] += 1

# প্রতিটি সারিই এখন একটি শব্দের ভেক্টর: সে কাদের পাশে বসে
unit = M / np.linalg.norm(M, axis=1, keepdims=True)
sims = unit @ unit.T

for word in ["বিড়াল", "দুধ"]:
    row = sims[index[word]]
    ranked = [(vocab[i], round(float(row[i]), 2)) for i in np.argsort(-row) if vocab[i] != word]
    print(f"{word} এর কাছের শব্দ:", ranked[:3])
