import numpy as np

np.seterr(all="ignore")


def naive(z):
    return np.exp(z) / np.exp(z).sum()


def softmax(z, axis=-1):
    e = np.exp(z - z.max(axis=axis, keepdims=True))
    return e / e.sum(axis=axis, keepdims=True)


big = np.array([1000.0, 999.0, 998.0])
print("সরল   ", naive(big))
print("নিরাপদ", softmax(big).round(2))

# দুটি শব্দ, তিনটি করে স্কোর: কোন দিকে যোগফল ১ হবে?
logits = np.array([[2.0, 1.0, 0.0], [0.0, 0.0, 3.0]])
for axis in (-1, 0):
    probs = softmax(logits, axis)
    print(f"\naxis={axis}")
    print(probs.round(2))
    print("সারির যোগফল", probs.sum(axis=1).round(2))
