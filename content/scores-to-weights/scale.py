import numpy as np

rng = np.random.default_rng(0)


def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


# এলোমেলো Q আর K: ১০,০০০ বার, প্রতিবার ৮টি শব্দের স্কোর
for d_k in (4, 64, 1024):
    q = rng.normal(size=(10_000, 1, d_k))
    k = rng.normal(size=(10_000, 8, d_k))
    scores = (q * k).sum(axis=-1)
    scaled = scores / np.sqrt(d_k)
    print(f"d_k={d_k}")
    print(f"   স্কোরের বিস্তার: {scores.std():.1f} -> {scaled.std():.1f}")
    print(f"   সবচেয়ে বড় ওজন: {softmax(scores).max(-1).mean():.2f}"
          f" -> {softmax(scaled).max(-1).mean():.2f}")
