import numpy as np

V, d = 50257, 768                       # GPT-2 small
separate = V * d + d * V                # ঢোকার টেবিল + বেরোনোর ম্যাট্রিক্স
tied = V * d                            # একটিই টেবিল দুবার ব্যবহার
print(f"আলাদা: {separate:,}")
print(f"ভাগাভাগি: {tied:,}")

# ছোট উদাহরণে: W-র বদলে টেবিলটিই উল্টে (transpose) ব্যবহার
words = ["চা", "দুধ", "মিনা"]
table = np.array([[0.9, 0.1], [0.8, 0.2], [0.0, 1.0]])
h = np.array([1.0, 0.0])                # মডেলের শেষ ভেক্টর: "পানীয় আসবে"
logits = h @ table.T
print("\n", h.shape, "@", table.T.shape, "=", logits.shape)
for word, score in zip(words, logits):
    print(f"   {score:.1f} {word}")
