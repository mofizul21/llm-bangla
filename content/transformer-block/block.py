import numpy as np

rng = np.random.default_rng(1)
d_model, n_heads = 16, 2
d_head = d_model // n_heads             # প্রতি হেডে ৮টি সংখ্যা

W_q, W_k, W_v, W_o = (rng.normal(size=(d_model, d_model)) * 0.3 for _ in range(4))
W_up = rng.normal(size=(d_model, 4 * d_model)) * 0.1
W_down = rng.normal(size=(4 * d_model, d_model)) * 0.1


def softmax(x):
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def norm(x):
    return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)


def gelu(x):
    return 0.5 * x * (1 + np.tanh(np.sqrt(2 / np.pi) * (x + 0.044715 * x**3)))


def attention(x):
    n = len(x)
    # (শব্দ, 16) -> (হেড, শব্দ, 8)
    q, k, v = ((x @ W).reshape(n, n_heads, d_head).swapaxes(0, 1) for W in (W_q, W_k, W_v))
    scores = q @ k.swapaxes(1, 2) / np.sqrt(d_head)
    future = np.triu(np.ones((n, n), dtype=bool), k=1)
    weights = softmax(np.where(future, -np.inf, scores))    # সামনের শব্দ বন্ধ
    mixed = (weights @ v).swapaxes(0, 1).reshape(n, d_model)
    return mixed @ W_o, weights


def feed_forward(x):
    return gelu(x @ W_up) @ W_down


def block(x):
    attended, weights = attention(norm(x))
    x = x + attended                    # রেসিডুয়াল ১
    x = x + feed_forward(norm(x))       # রেসিডুয়াল ২
    return x, weights


x = rng.normal(size=(4, d_model))       # ৪টি শব্দ
out, weights = block(x)
print("ইনপুট", x.shape, "-> আউটপুট", out.shape)
print("প্রথম হেডের মনোযোগ (সারি = কে দেখছে, কলাম = কাকে):")
print(weights[0].round(2))

# শেষ শব্দ বদলালে আগের শব্দগুলোর ফল বদলায় কি?
changed = x.copy()
changed[3] = rng.normal(size=d_model)
out2, _ = block(changed)
print("অপরিবর্তিত সারি:", [bool(np.allclose(a, b)) for a, b in zip(out, out2)])
