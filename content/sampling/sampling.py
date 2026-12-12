import numpy as np

words = ["চা", "কফি", "দুধ", "পানি", "রুটি", "জুতা"]     # "সকালে মিনা ___"
logits = np.array([3.0, 2.0, 1.5, 1.0, 0.0, -2.0])


def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()


def top_k(logits, k):
    limit = np.sort(logits)[-k]
    return np.where(logits >= limit, logits, -np.inf)


def top_p(logits, p):
    order = np.argsort(-logits)
    before = np.cumsum(softmax(logits)[order]) - softmax(logits)[order]
    keep = order[before < p]                # p পূর্ণ হওয়া পর্যন্ত রাখি
    kept = np.full_like(logits, -np.inf)
    kept[keep] = logits[keep]
    return kept


def show(name, z):
    print(f"{name:<8}" + "".join(f"{p:>7.1%}" for p in softmax(z)))


print("        " + "".join(f"{w:>7}" for w in words))
show("T=0.5", logits / 0.5)
show("T=1.0", logits)
show("T=2.0", logits / 2.0)
show("k=3", top_k(logits, 3))
show("p=0.9", top_p(logits, 0.9))

# p নিজে থেকে মানিয়ে নেয়
sure = np.array([8.0, 2.0, 1.5, 1.0, 0.0, -2.0])
print("\np=0.9-এ টেকে কয়টি শব্দ")
for name, z in [("ওপরের স্কোরে", logits), ("মডেল নিশ্চিত হলে", sure)]:
    print(f"   {name}: {np.isfinite(top_p(z, 0.9)).sum()}")

rng = np.random.default_rng(0)
print("\n১০০০ বার বাছাই")
choices = {"greedy": None, "T=1.0": logits, "p=0.9": top_p(logits, 0.9)}
for name, z in choices.items():
    if z is None:
        picks = np.full(1000, logits.argmax())
    else:
        picks = rng.choice(len(words), size=1000, p=softmax(z))
    count = np.bincount(picks, minlength=len(words))
    print(f"   {name:<7}", {w: int(c) for w, c in zip(words, count)})
