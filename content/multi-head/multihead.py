import numpy as np

rng = np.random.default_rng(0)
T, d_model, n_heads = 4, 16, 2
d_head = d_model // n_heads
X = rng.normal(size=(T, d_model))
W_q, W_k, W_v, W_o = (rng.normal(size=(d_model, d_model)) for _ in range(4))
future = np.triu(np.ones((T, T), dtype=bool), k=1)


def attend(Q, K, V):
    scores = Q @ K.swapaxes(-1, -2) / np.sqrt(d_head)
    scores = np.where(future, -np.inf, scores)
    e = np.exp(scores - scores.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True) @ V


# পথ ১: লুপে, প্রতিটি হেড নিজের কলামগুলো নেয়
outputs = []
for h in range(n_heads):
    part = slice(h * d_head, (h + 1) * d_head)
    outputs.append(attend(X @ W_q[:, part], X @ W_k[:, part], X @ W_v[:, part]))
print("প্রতি হেডের আউটপুট", outputs[0].shape)
joined = np.concatenate(outputs, axis=-1)
print("জোড়া দেওয়ার পরে  ", joined.shape)
loop = joined @ W_o
print("W_o-এর পরে       ", loop.shape)


# পথ ২: একবারে, reshape দিয়ে
def split(M):
    return M.reshape(T, n_heads, d_head).swapaxes(0, 1)     # (হেড, শব্দ, d_head)


Q, K, V = split(X @ W_q), split(X @ W_k), split(X @ W_v)
print("\nভাগ করা Q        ", Q.shape)
together = attend(Q, K, V).swapaxes(0, 1).reshape(T, d_model) @ W_o
print("দুই পথে একই ফল?  ", np.allclose(loop, together))

print("\nশেখার মতো সংখ্যা")
for heads in (1, 2, 4):
    size = 3 * heads * d_model * (d_model // heads) + d_model**2
    print(f"   {heads} হেড: {size:,}")
