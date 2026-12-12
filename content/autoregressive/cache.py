import numpy as np

rng = np.random.default_rng(0)
d, T = 8, 6
X = rng.normal(size=(T, d))                     # একে একে আসা ৬টি টোকেন
W_q, W_k, W_v = (rng.normal(size=(d, d)) for _ in range(3))


def attend(q, K, V):
    scores = K @ q / np.sqrt(d)
    e = np.exp(scores - scores.max())
    return e / e.sum() @ V


# ক্যাশ ছাড়া: প্রতি ধাপে সব টোকেনের K আর V আবার বানাই
plain, plain_work = [], 0
for t in range(1, T + 1):
    K, V = X[:t] @ W_k, X[:t] @ W_v
    plain_work += t
    plain.append(attend(X[t - 1] @ W_q, K, V))

# ক্যাশ সহ: শুধু নতুন টোকেনের K আর V বানিয়ে জমাই
K_cache, V_cache = np.zeros((0, d)), np.zeros((0, d))
cached, cached_work = [], 0
for x in X:
    K_cache = np.vstack([K_cache, x @ W_k])
    V_cache = np.vstack([V_cache, x @ W_v])
    cached_work += 1
    cached.append(attend(x @ W_q, K_cache, V_cache))

print("একই ফল?", np.allclose(plain, cached))
print(f"কত টোকেনের K, V বানাতে হলো: {plain_work} বনাম {cached_work}")
n = 1000
print(f"{n} টোকেনে: {n * (n + 1) // 2:,} বনাম {n:,}")
