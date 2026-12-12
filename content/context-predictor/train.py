import numpy as np
from model import encode, forward, init, vocab

sentences = np.array([encode(s) for s in [
    "সকালে মিনা চা খায় ।", "রাতে মিনা দুধ খায় ।",
    "সকালে রাজু চা খায় ।", "রাতে রাজু দুধ খায় ।",
]])
inputs, targets = sentences[:, :-1], sentences[:, 1:]


def loss(p, look_back):
    probs, _ = forward(p, inputs, look_back)
    return -np.log(np.take_along_axis(probs, targets[..., None], axis=-1)).mean()


def train(look_back, steps=400, rate=1.0, eps=1e-4):
    p = init()
    for _ in range(steps):
        slopes = {}
        for name, value in p.items():               # প্রতিটি সংখ্যা একটু নাড়িয়ে
            slopes[name] = np.zeros_like(value)     # দেখি লস কতটা বদলায়
            for i in np.ndindex(value.shape):
                old = value[i]
                value[i] = old + eps
                up = loss(p, look_back)
                value[i] = old - eps
                down = loss(p, look_back)
                value[i] = old
                slopes[name][i] = (up - down) / (2 * eps)
        for name in p:                              # তারপর সবাইকে একসঙ্গে সরাই
            p[name] -= rate * slopes[name]
    return p


for look_back in (False, True):
    p = train(look_back)
    name = "পেছনে তাকায়" if look_back else "শুধু নিজেকে দেখে"
    print(f"{name}: loss = {loss(p, look_back):.2f}")
    for text in ["সকালে মিনা", "রাতে মিনা"]:
        probs, weights = forward(p, encode(text), look_back)
        tea, milk = probs[-1, vocab.index("চা")], probs[-1, vocab.index("দুধ")]
        print(f"   {text} -> চা {tea:.0%}, দুধ {milk:.0%}")
        print(f"      মনোযোগ {weights[-1].round(2)}")

# শেষ মডেলটি দিয়ে বাক্য লেখা
print()
for start in ["সকালে রাজু", "রাতে রাজু"]:
    words = start.split()
    while words[-1] != "।":
        probs, _ = forward(p, encode(" ".join(words)))
        words.append(vocab[int(probs[-1].argmax())])
    print("  ", " ".join(words))
