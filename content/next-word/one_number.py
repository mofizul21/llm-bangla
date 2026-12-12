import numpy as np

vocab = ["সকালে", "রাতে", "মিনা", "রাজু", "চা", "দুধ", "খায়", "।"]

# ধরি "রাজু"-র পরে দুবার এসেছে "চা" (আইডি ৪), দুবার "খায়" (আইডি ৬)
seen = np.array([4, 6, 4, 6])

# চেষ্টা ১: ভাড়ার মতো একটিই সংখ্যা, অর্থাৎ আইডি অনুমান
guesses = np.arange(0, 8, 0.5)
errors = [((g - seen) ** 2).mean() for g in guesses]
best = guesses[int(np.argmin(errors))]
print(f"একটি সংখ্যা: {best} -> {vocab[int(best)]}")
print("এই শব্দ কি কখনো এসেছে?", bool(best in seen))

# চেষ্টা ২: প্রতিটি শব্দের জন্য আলাদা সংখ্যা
share = np.bincount(seen, minlength=len(vocab)) / len(seen)
print("\nআটটি সংখ্যা:")
for word, p in zip(vocab, share):
    print(f"   {p:.2f} {word}")
