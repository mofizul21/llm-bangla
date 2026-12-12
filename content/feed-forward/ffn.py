import numpy as np

rng = np.random.default_rng(0)
T, d = 4, 16
d_ff = 4 * d

W1, b1 = rng.normal(0, 0.1, (d, d_ff)), np.zeros(d_ff)
W2, b2 = rng.normal(0, 0.1, (d_ff, d)), np.zeros(d)


def feed_forward(x):
    wide = np.maximum(0, x @ W1 + b1)       # ছড়াও, তারপর ReLU
    return wide @ W2 + b2                   # আবার আগের মাপে গোটাও


X = rng.normal(size=(T, d))
wide = np.maximum(0, X @ W1 + b1)
print("ইনপুট   ", X.shape)
print("ছড়ানো   ", wide.shape, f" শূন্য {np.mean(wide == 0):.0%}")
print("আউটপুট  ", feed_forward(X).shape)

# শব্দগুলো কি একে অন্যকে দেখে?
one_by_one = np.array([feed_forward(row) for row in X])
print("\nআলাদা করে দিলেও একই ফল?", np.allclose(feed_forward(X), one_by_one))
changed = X.copy()
changed[0] = 0
same = np.allclose(feed_forward(changed)[1:], feed_forward(X)[1:])
print("প্রথম শব্দ বদলালে বাকিরা একই?", same)

print("\nএক ব্লকে শেখার মতো সংখ্যা (bias সহ)")
print(f"{'d':>6} {'অ্যাটেনশন':>12} {'ফিড-ফরোয়ার্ড':>14} {'FFN-এর ভাগ':>10}")
for d in (16, 768):
    attn = 4 * (d * d + d)
    ffn = (d * 4 * d + 4 * d) + (4 * d * d + d)
    print(f"{d:>6} {attn:>12,} {ffn:>14,} {ffn / (attn + ffn):>10.0%}")
