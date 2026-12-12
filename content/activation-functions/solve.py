import numpy as np

phrases = ["খারাপ", "খারাপ না", "ভালো", "ভালো না"]
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])      # [ভালো?, না?]

# হাতে বসানো দুই স্তর
W1 = np.array([[1, 1],
               [1, 1]])
b1 = np.array([0, -1])
W2 = np.array([1, -2])

relu = lambda z: np.maximum(0, z)
for name, act in [("ReLU ছাড়া", lambda z: z), ("ReLU সহ", relu)]:
    print(name)
    middle = act(X @ W1 + b1)
    for phrase, row, out in zip(phrases, middle, middle @ W2):
        print(f"   {phrase}: মাঝখানে {row} -> {out}")
