import numpy as np
from autograd import Tensor


class GPT:
    def __init__(self, V, d=16, heads=2, n_layers=2, max_len=8, seed=0):
        rng = np.random.default_rng(seed)
        self.d, self.heads, self.n_layers = d, heads, n_layers
        self.max_len = max_len
        sizes = {"table": (V, d), "position": (max_len, d)}
        for i in range(n_layers):
            for name in ("W_q", "W_k", "W_v", "W_o"):
                sizes[f"{name}{i}"] = (d, d)
            sizes[f"W1_{i}"], sizes[f"W2_{i}"] = (d, 4 * d), (4 * d, d)
            sizes[f"b1_{i}"], sizes[f"b2_{i}"] = (4 * d,), (d,)
        self.p = {k: Tensor(rng.normal(0, 0.1, s)) for k, s in sizes.items()}
        for i in range(2 * n_layers + 1):           # ব্লকে দুটি, শেষে একটি
            self.p[f"gain{i}"] = Tensor(np.ones(d))
            self.p[f"shift{i}"] = Tensor(np.zeros(d))

    def norm(self, x, i):
        return x.normalize() * self.p[f"gain{i}"] + self.p[f"shift{i}"]

    def attention(self, x, i):
        B, T, d = x.data.shape
        size = d // self.heads

        def split(name):
            M = x @ self.p[f"{name}{i}"]
            return M.reshape(B, T, self.heads, size).swap(1, 2)

        Q, K, V = split("W_q"), split("W_k"), split("W_v")
        scale = Tensor(np.full((T, T), 1 / np.sqrt(size)))
        mask = Tensor(np.triu(np.full((T, T), -1e9), k=1))
        weights = ((Q @ K.swap(-1, -2)) * scale + mask).softmax()
        return (weights @ V).swap(1, 2).reshape(B, T, d) @ self.p[f"W_o{i}"]

    def feed_forward(self, x, i):
        wide = (x @ self.p[f"W1_{i}"] + self.p[f"b1_{i}"]).relu()
        return wide @ self.p[f"W2_{i}"] + self.p[f"b2_{i}"]

    def __call__(self, ids):                        # ids: (বাক্য, শব্দ)
        x = self.p["table"].pick(ids)
        x = x + self.p["position"].pick(np.arange(ids.shape[1]))
        for i in range(self.n_layers):
            x = x + self.attention(self.norm(x, 2 * i), i)
            x = x + self.feed_forward(self.norm(x, 2 * i + 1), i)
        return self.norm(x, 2 * self.n_layers) @ self.p["table"].swap(0, 1)

    def size(self):
        return sum(t.data.size for t in self.p.values())


if __name__ == "__main__":
    model = GPT(V=16)
    logits = model(np.array([[0, 4, 14, 5]]))
    print("logits", logits.data.shape, " প্যারামিটার", f"{model.size():,}")
