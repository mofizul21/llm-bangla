import numpy as np

text = "সকালে মিনা চা খায় । রাতে রাজু দুধ খায় ।".split()
vocab = sorted(set(text))
ids = np.array([vocab.index(w) for w in text])
inputs, targets = ids[:-1], ids[1:]     # প্রতিটি শব্দের উত্তর তার পরের শব্দ

W = np.zeros((len(vocab), len(vocab)))  # শুরুতে মডেল কিছুই জানে না
rows = np.arange(len(inputs))


def forward(W, token_ids):
    """ফরোয়ার্ড পাস: শব্দ -> সম্ভাবনা। ট্রেনিং ও ইনফারেন্স দুটোতেই লাগে"""
    scores = W[token_ids]
    e = np.exp(scores - scores.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


print("ট্রেনিং")
for step in range(201):
    probs = forward(W, inputs)
    loss = -np.log(probs[rows, targets]).mean()     # ভুলের পরিমাপ
    if step in (0, 10, 50, 200):
        print(f"   ধাপ {step:>3}  loss = {loss:.2f}")

    # ব্যাকওয়ার্ড পাস: কোন ওয়েট কোন দিকে কতটা সরালে ভুল কমবে
    error = probs.copy()
    error[rows, targets] -= 1
    gradient = np.zeros_like(W)
    np.add.at(gradient, inputs, error / len(inputs))
    W -= 5.0 * gradient                             # ওয়েট একটু বদলাই

print("ইনফারেন্স (W আর বদলাচ্ছে না)")
for word in ["মিনা", "দুধ"]:
    p = forward(W, vocab.index(word))
    print(f"   {word} -> {vocab[int(p.argmax())]} ({p.max():.0%})")
