import numpy as np

# ঘরগুলো: [সময়, সকাল(+)/রাত(-), মানুষ, যোজক]
words = {
    "সকালে": [1.0, 1.0, 0.0, 0.0], "রাতে": [1.0, -1.0, 0.0, 0.0],
    "মিনা": [0.0, 0.0, 1.0, 0.0], "রাজু": [0.0, 0.0, 1.0, 0.0],
    "আর": [0.0, 0.0, 0.0, 1.0],
}


def vectors(text):
    return np.array([words[w] for w in text.split()])


print("সাধারণ গড়")
for text in ["সকালে মিনা", "রাতে মিনা", "সকালে মিনা আর রাজু আর মিনা আর রাজু"]:
    mean = vectors(text).mean(axis=0)
    print(f"   {mean.round(2)}  {text}")

# গড় আসলে সমান ওজনের যোগফল
X = vectors("সকালে মিনা আর রাজু")
equal = np.full(4, 1 / 4)
print("\nগড় == সমান ওজন ?", np.allclose(X.mean(axis=0), equal @ X))

print("\nওজন দিয়ে যোগ")
focus = np.array([0.85, 0.05, 0.05, 0.05])
print("   সমান ওজন  ", (equal @ X).round(2))
print("   সকালে-তে বেশি", (focus @ X).round(2))

# একই স্থির ওজন অন্য বাক্যে বসালে
other = vectors("মিনা আর রাজু সকালে")
print("   অন্য বাক্যে ", (focus @ other).round(2))
