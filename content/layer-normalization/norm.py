import numpy as np


def layer_norm(x, gain=1.0, shift=0.0, eps=1e-5):
    mean = x.mean(axis=-1, keepdims=True)       # প্রতিটি শব্দের নিজের গড়
    var = x.var(axis=-1, keepdims=True)
    return gain * (x - mean) / np.sqrt(var + eps) + shift


words = ["সকালে", "মিনা", "রাজু"]
X = np.array([[2.0, 4.0, 6.0, 8.0],
              [200.0, 400.0, 600.0, 800.0],     # একই ধাঁচ, ১০০ গুণ বড়
              [0.3, 0.1, 0.4, 0.2]])
Y = layer_norm(X)

print("আগে")
for word, row in zip(words, X):
    print(f"   {word}: {row}  গড় {row.mean():.2f}, বিস্তার {row.std():.2f}")
print("পরে")
for word, row in zip(words, Y):
    print(f"   {word}: {row.round(2)}")

# একটি শব্দের মাপ কি অন্য শব্দের ওপর নির্ভর করে?
alone = layer_norm(X[:1])
print("একা দিলেও একই ফল?", np.allclose(alone[0], Y[0]))

# শেখার মতো দুটি ভেক্টর: মডেল চাইলে মাপ বদলে নিতে পারে
gain = np.array([1.0, 1.0, 1.0, 3.0])
shift = np.array([0.0, 0.0, 0.0, 0.5])
print("gain ও shift-এর পরে:", layer_norm(X[0], gain, shift).round(2))
