import numpy as np


def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


# আগের লেসনের স্কোর। সারি = কে দেখছে, কলাম = কাকে
# সকালে মিনা আর রাজু
scores = np.array([
    [0.0, 0.0, 0.0, 0.0],
    [4.0, 0.0, 0.0, 0.0],
    [0.0, 4.0, 0.0, 4.0],
    [4.0, 0.0, 0.0, 0.0],
])
scaled = scores / np.sqrt(2)            # d_k = 2

print("মাস্ক ছাড়া\n", softmax(scaled).round(2))

future = np.triu(np.ones((4, 4), dtype=bool), k=1)
masked = np.where(future, -np.inf, scaled)
weights = softmax(masked)
print("\nমাস্ক বসানো স্কোর\n", masked.round(2))
print("\nওজন\n", weights.round(2))
print("সারির যোগফল", weights.sum(axis=-1).round(2))

# ভুল পথ: softmax-এর পরে শূন্য বসানো
wrong = np.where(future, 0, softmax(scaled))
print("\nপরে শূন্য বসালে যোগফল", wrong.sum(axis=-1).round(2))
