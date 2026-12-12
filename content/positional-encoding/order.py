import numpy as np

rng = np.random.default_rng(0)
d = 8
words = {w: rng.normal(size=d) for w in ["বাঘ", "মানুষ", "খায়"]}
W_q, W_k, W_v = (rng.normal(size=(d, d)) for _ in range(3))
positions = rng.normal(size=(10, d))    # প্রতিটি জায়গার জন্য একটি ভেক্টর


def last_output(text, use_position):
    X = np.array([words[w] for w in text.split()])
    if use_position:
        X = X + positions[: len(X)]
    q = X[-1] @ W_q                     # শেষ শব্দ সবাইকে দেখে
    scores = (X @ W_k) @ q / np.sqrt(d)
    weights = np.exp(scores - scores.max())
    return weights / weights.sum() @ (X @ W_v)


for use_position in (False, True):
    a = last_output("বাঘ মানুষ খায়", use_position)
    b = last_output("মানুষ বাঘ খায়", use_position)
    print("পজিশনসহ" if use_position else "পজিশন ছাড়া")
    print("   বাঘ মানুষ খায়:", a[:3].round(2))
    print("   মানুষ বাঘ খায়:", b[:3].round(2))
    print("   একই?", np.allclose(a, b))
