import numpy as np


def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def attention_head(X, W_q, W_k, W_v):
    Q, K, V = X @ W_q, X @ W_k, X @ W_v             # ১. তিনটি রূপ
    scores = Q @ K.T / np.sqrt(K.shape[-1])         # ২. মিল, স্কেলসহ
    future = np.triu(np.ones(scores.shape, dtype=bool), k=1)
    scores = np.where(future, -np.inf, scores)      # ৩. ভবিষ্যৎ আড়াল
    weights = softmax(scores)                       # ৪. ওজন
    return weights @ V, weights                     # ৫. তথ্য মেশানো


words = {                                           # [সময়, সকাল/রাত, মানুষ, যোজক]
    "সকালে": [1, 1, 0, 0], "রাতে": [1, -1, 0, 0],
    "মিনা": [0, 0, 1, 0], "রাজু": [0, 0, 1, 0], "আর": [0, 0, 0, 1],
}
W_q = np.array([[0, 0], [0, 0], [4, 0], [0, 4]])    # মানুষ -> সময়, যোজক -> মানুষ
W_k = np.array([[1, 0], [0, 0], [0, 1], [0, 0]])
W_v = np.array([[1, 1], [1, -1], [0, 0], [0, 0]])   # [চা, দুধ]


def run(text):
    return attention_head(np.array([words[w] for w in text.split()]), W_q, W_k, W_v)


for text in ["সকালে মিনা আর রাজু", "রাতে মিনা আর রাজু"]:
    out, weights = run(text)
    print(text)
    print("   ওজন", weights.shape, " আউটপুট", out.shape)
    print("   রাজুর মনোযোগ:", weights[-1].round(2))
    print("   রাজুর আউটপুট:", out[-1].round(2))

# সামনের শব্দ বদলালে আগের আউটপুট বদলায় কি?
a, _ = run("সকালে মিনা আর রাজু")
b, _ = run("সকালে মিনা আর রাতে")
print("\nপ্রথম তিন সারি একই?", np.allclose(a[:3], b[:3]))
