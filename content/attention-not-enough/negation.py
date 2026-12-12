import numpy as np

# [শব্দটি ভালো?, পরে "না" আছে?] -> প্রশংসা কি না
phrases = ["খারাপ", "খারাপ না", "ভালো", "ভালো না"]
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([0, 1, 1, 0], dtype=float)

# সবচেয়ে ভালো সরল (linear) উত্তর: score = w1*ভালো + w2*না + b
A = np.column_stack([X, np.ones(4)])
w = np.linalg.lstsq(A, y, rcond=None)[0]
print("সেরা সরল মডেলের উত্তর")
for phrase, guess, true in zip(phrases, A @ w, y):
    print(f"   {phrase}: {guess:.2f}  (ঠিক উত্তর {true:.0f})")

# দুটি সরল স্তর একের পর এক বসালে?
rng = np.random.default_rng(0)
W1, W2 = rng.normal(size=(2, 8)), rng.normal(size=(8, 1))
print("\nদুই স্তর = এক স্তর?", np.allclose(X @ W1 @ W2, X @ (W1 @ W2)))
print("জোড়া ম্যাট্রিক্সের আকার:", (W1 @ W2).shape)

# ওজন স্থির থাকলে অ্যাটেনশনও সরল: f(a + b) = f(a) + f(b)
weights = np.array([[1.0, 0.0], [0.3, 0.7]])
W_v = rng.normal(size=(4, 4))
mix = lambda x: weights @ x @ W_v
a, b = rng.normal(size=(2, 4)), rng.normal(size=(2, 4))
print("অ্যাটেনশনের মেশানো অংশ সরল?", np.allclose(mix(a + b), mix(a) + mix(b)))
