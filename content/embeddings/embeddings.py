import numpy as np

# হাতে বানানো এমবেডিং: [রাজকীয়, পুরুষ, নারী, শিশু]
words = ["রাজা", "রানী", "পুরুষ", "নারী", "রাজপুত্র", "ছেলে"]
table = np.array([
    [0.9, 0.9, 0.0, 0.0],   # রাজা
    [0.9, 0.0, 0.9, 0.0],   # রানী
    [0.0, 0.9, 0.0, 0.0],   # পুরুষ
    [0.0, 0.0, 0.9, 0.0],   # নারী
    [0.9, 0.9, 0.0, 0.8],   # রাজপুত্র
    [0.0, 0.9, 0.0, 0.8],   # ছেলে
])
print("টেবিলের আকার (V, d):", table.shape)

ids = [words.index(w) for w in ["রাজা", "পুরুষ"]]
print("লুকআপ", ids, "->", table[ids].shape)


def nearest(vec, exclude):
    sims = table @ vec / (np.linalg.norm(table, axis=1) * np.linalg.norm(vec))
    order = [i for i in np.argsort(-sims) if words[i] not in exclude]
    return words[order[0]], round(float(sims[order[0]]), 2)


def vec(w):
    return table[words.index(w)]


print("\nরাজা - পুরুষ + নারী  =", nearest(vec("রাজা") - vec("পুরুষ") + vec("নারী"), {"রাজা", "পুরুষ", "নারী"}))
print("রাজপুত্র - রাজা + পুরুষ =", nearest(vec("রাজপুত্র") - vec("রাজা") + vec("পুরুষ"), {"রাজপুত্র", "রাজা", "পুরুষ"}))
