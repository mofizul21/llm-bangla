import numpy as np

cat = np.array([0.9, 0.1, 0.3])
big_cat = cat * 3                           # একই দিক, তিন গুণ লম্বা
rice = np.array([0.0, 1.0, 0.2])


def euclidean(a, b):
    return np.sqrt(np.sum((a - b) ** 2))


def magnitude(a):
    return np.sqrt(a @ a)                   # = np.linalg.norm(a)


def cosine(a, b):
    return a @ b / (magnitude(a) * magnitude(b))


print(f"{'':<16}{'দূরত্ব':>8}{'ডট':>8}{'কোসাইন':>9}")
for name, other in [("বিড়াল, বড় বিড়াল", big_cat), ("বিড়াল, ভাত", rice)]:
    print(f"{name:<16}{euclidean(cat, other):>8.2f}{cat @ other:>8.2f}{cosine(cat, other):>9.2f}")

# অনেক শব্দের সঙ্গে একবারে মিল: আগে সব ভেক্টরকে দৈর্ঘ্য ১ করে নিই
words = ["বিড়াল", "কুকুর", "বাঘ", "ভাত", "রুটি", "দুধ"]
E = np.array([
    [0.9, 0.1, 0.3], [0.9, 0.1, 0.4], [0.9, 0.0, 0.8],
    [0.0, 1.0, 0.2], [0.0, 0.9, 0.3], [0.2, 0.9, 0.0],
])
unit = E / np.linalg.norm(E, axis=1, keepdims=True)
sims = unit @ unit.T                        # (6, 6): সবার সঙ্গে সবার কোসাইন

print("\nসবচেয়ে কাছের প্রতিবেশী:")
for i, w in enumerate(words):
    j = np.argsort(-sims[i])[1]             # [0] সে নিজেই
    print(f"   {w:<6} -> {words[j]:<6} {sims[i, j]:.2f}")
