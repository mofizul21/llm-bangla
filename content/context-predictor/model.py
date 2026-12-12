import numpy as np

vocab = ["সকালে", "রাতে", "মিনা", "রাজু", "চা", "দুধ", "খায়", "।"]


def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def init(d=4, max_len=5, seed=0):
    rng = np.random.default_rng(seed)
    V = len(vocab)
    shapes = {"table": (V, d), "position": (max_len, d),
              "W_q": (d, d), "W_k": (d, d), "W_v": (d, d),
              "W": (d, V), "b": (V,)}
    return {name: rng.normal(0, 0.5, size) for name, size in shapes.items()}


def forward(p, ids, look_back=True):
    """ids: (..., T) -> সম্ভাবনা (..., T, V) আর মনোযোগ (..., T, T)"""
    T = ids.shape[-1]
    x = p["table"][ids] + p["position"][:T]
    Q, K, V = x @ p["W_q"], x @ p["W_k"], x @ p["W_v"]
    scores = Q @ K.swapaxes(-1, -2) / np.sqrt(K.shape[-1])
    allowed = np.tril(np.ones((T, T))) if look_back else np.eye(T)
    weights = softmax(np.where(allowed == 1, scores, -np.inf))
    x = x + weights @ V                 # নিজের তথ্যের সঙ্গে প্রসঙ্গ যোগ
    return softmax(x @ p["W"] + p["b"]), weights


def encode(text):
    return np.array([vocab.index(w) for w in text.split()])


if __name__ == "__main__":
    p = init()
    probs, weights = forward(p, encode("সকালে মিনা"))
    print("সম্ভাবনা", probs.shape, " মনোযোগ", weights.shape)
    for name, value in p.items():
        print(f"   {value.size:>3} {name}")
    print("মোট", sum(value.size for value in p.values()))
