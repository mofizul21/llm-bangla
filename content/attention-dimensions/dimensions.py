import numpy as np

rng = np.random.default_rng(0)


def trace(T, d_model, d_k):
    X = rng.normal(size=(T, d_model))
    W_q, W_k, W_v = (rng.normal(size=(d_model, d_k)) for _ in range(3))
    Q, K, V = X @ W_q, X @ W_k, X @ W_v
    scores = Q @ K.T
    out = scores @ V                    # শুধু আকার দেখার জন্য, softmax বাদ
    print(f"T={T} d_model={d_model} d_k={d_k}")
    print("   X", X.shape, " W_q", W_q.shape, " Q", Q.shape)
    print("   স্কোর", scores.shape, " আউটপুট", out.shape)
    print(f"   শেখার মতো সংখ্যা: {3 * W_q.size:,}")


trace(T=4, d_model=16, d_k=8)
trace(T=9, d_model=16, d_k=8)           # বাক্য বড়, ওয়েট একই
trace(T=4, d_model=768, d_k=64)         # GPT-2 small-এর এক হেড

print("\nস্কোরের ঘর কয়টি?")
for T in (4, 1024, 2048):
    print(f"   T={T}: {T * T:,}")
