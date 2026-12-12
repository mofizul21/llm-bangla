import numpy as np

vocab = ["সকালে", "রাতে", "মিনা", "রাজু", "আর", "চা", "দুধ", "খায়", "।"]
V, d, heads, n_layers, max_len = len(vocab), 16, 2, 3, 8
rng = np.random.default_rng(0)


def matrix(*shape):
    return rng.normal(0, 0.02, shape)


def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def layer_norm(x, p):
    mean, var = x.mean(-1, keepdims=True), x.var(-1, keepdims=True)
    return p["gain"] * (x - mean) / np.sqrt(var + 1e-5) + p["shift"]


def attention(x, p):
    T = len(x)
    split = lambda M: M.reshape(T, heads, d // heads).swapaxes(0, 1)
    Q, K, Val = (split(x @ p[name]) for name in ("W_q", "W_k", "W_v"))
    scores = Q @ K.swapaxes(-1, -2) / np.sqrt(d // heads)
    scores = np.where(np.tril(np.ones((T, T))) == 1, scores, -np.inf)
    return (softmax(scores) @ Val).swapaxes(0, 1).reshape(T, d) @ p["W_o"]


def new_norm():
    return {"gain": np.ones(d), "shift": np.zeros(d)}


table, position = matrix(V, d), matrix(max_len, d)
blocks = [{"norm": new_norm(),
           "attn": {n: matrix(d, d) for n in ("W_q", "W_k", "W_v", "W_o")}}
          for _ in range(n_layers)]
last_norm = new_norm()


def model(ids, show=False):
    x = table[ids] + position[:len(ids)]
    if show:
        print("এমবেডিং + পজিশন", x.shape)
    for i, block in enumerate(blocks, 1):
        x = x + attention(layer_norm(x, block["norm"]), block["attn"])
        if show:
            print(f"ব্লক {i}           ", x.shape)
    logits = layer_norm(x, last_norm) @ table.T     # একই টেবিল, উল্টো দিকে
    if show:
        print("logits           ", logits.shape)
    return logits


ids = np.array([vocab.index(w) for w in "সকালে মিনা আর রাজু চা".split()])
probs = softmax(model(ids, show=True))
targets = np.array([vocab.index(w) for w in "মিনা আর রাজু চা খায়".split()])
loss = -np.log(probs[np.arange(len(ids)), targets]).mean()
print(f"\nশেখার আগে লস {loss:.2f}, অন্ধ অনুমানের লস ln({V}) = {np.log(V):.2f}")

per_block = 4 * d * d + 2 * d
print(f"\nটেবিল {V * d} + পজিশন {max_len * d} + "
      f"{n_layers} ব্লক x {per_block} + শেষ নর্ম {2 * d}")
print("মোট", V * d + max_len * d + n_layers * per_block + 2 * d)
