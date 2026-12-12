import numpy as np

rng = np.random.default_rng(0)
d, V = 16, 8
W = rng.normal(size=(d, V))             # একটিই ওয়েট, সবার জন্য

word = rng.normal(size=(d,))            # একটি শব্দ
sentence = rng.normal(size=(5, d))      # ৫ শব্দের বাক্য
batch = rng.normal(size=(2, 5, d))      # এমন ২টি বাক্য

for name, x in [("শব্দ", word), ("বাক্য", sentence), ("ব্যাচ", batch)]:
    print(name, x.shape, "@", W.shape, "=", (x @ W).shape)

# লুপে এক এক করে, আর একবারে: ফল একই
one_by_one = np.array([[w @ W for w in s] for s in batch])
print("একই ফল?", np.allclose(one_by_one, batch @ W))


def multiplications(tokens, d, outputs):
    return tokens * d * outputs


print(f"খুদে মডেল, ৫ শব্দ: {multiplications(5, 16, 8):,} গুণ")
print(f"GPT-2 small, ১ টোকেন: {multiplications(1, 768, 50257):,} গুণ")
