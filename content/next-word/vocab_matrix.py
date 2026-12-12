import numpy as np

vocab = ["সকালে", "রাতে", "মিনা", "রাজু", "চা", "দুধ", "খায়", "।"]
features = ["সময়", "মানুষ", "পানীয়", "কাজ"]
V, d = len(vocab), len(features)

W = np.zeros((d, V))                    # (৪, ৮): প্রতি শব্দের জন্য একটি কলাম
W[0, [2, 3]] = 3.0                      # সময়ের পরে মানুষ
W[1, [4, 5]] = 3.0                      # মানুষের পরে পানীয়
W[2, [6, 7]] = [4.0, 1.0]               # পানীয়ের পরে কাজ, কখনো দাঁড়ি
W[3, 7] = 4.0                           # কাজের পরে দাঁড়ি
b = np.zeros(V)

print("খায়-এর কলাম:", W[:, vocab.index("খায়")])

x = np.array([0.0, 0.9, 0.1, 0.0])      # "মিনা": মূলত মানুষ
scores = x @ W + b
print(x.shape, "@", W.shape, "+", b.shape, "=", scores.shape)
for i in np.argsort(-scores, kind="stable")[:4]:
    print(f"   {scores[i]:.1f} {vocab[i]}")
print("শেখার মতো সংখ্যা:", W.size + b.size)
