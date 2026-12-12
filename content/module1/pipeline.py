import numpy as np

text = "বিড়াল দুধ খায়"

# ধাপ ১: লেখা -> টোকেন
tokens = text.split()

# ধাপ ২: টোকেন -> আইডি
vocab = {"<UNK>": 0, "বিড়াল": 1, "কুকুর": 2, "দুধ": 3, "খায়": 4}
ids = [vocab.get(t, 0) for t in tokens]

# ধাপ ৩: আইডি -> ভেক্টর (এখানে হাতে বসানো, আসলে শেখা)
table = np.array([
    [0.0, 0.0, 0.0],    # <UNK>
    [0.9, 0.1, 0.3],    # বিড়াল
    [0.9, 0.1, 0.4],    # কুকুর
    [0.1, 0.9, 0.0],    # দুধ
    [0.2, 0.5, 0.1],    # খায়
])
vectors = table[ids]

# ধাপ ৪: ভেক্টর -> মিল
def cosine(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

print("টোকেন ", tokens)
print("আইডি   ", ids)
print("ভেক্টর ", vectors.shape)
print("বিড়াল ~ কুকুর", round(float(cosine(table[1], table[2])), 2))
print("বিড়াল ~ দুধ  ", round(float(cosine(table[1], table[3])), 2))
