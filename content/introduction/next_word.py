from collections import Counter, defaultdict

# আমাদের পুরো "ইন্টারনেট": মাত্র চারটি বাক্য
sentences = [
    "সকালে মিনা চা খায়",
    "সকালে রাজু চা খায়",
    "রাতে মিনা দুধ খায়",
    "রাতে রাজু দুধ খায়",
]

# কোন শব্দের ঠিক পরে কোন শব্দ কতবার এসেছে, গুনে রাখি
follows = defaultdict(Counter)
for sentence in sentences:
    words = sentence.split()
    for current, following in zip(words, words[1:]):
        follows[current][following] += 1


def predict(word):
    """গোনা সংখ্যাকে সম্ভাবনায় বদলাই"""
    counts = follows[word]
    total = sum(counts.values())
    return {w: c / total for w, c in counts.items()}


for word in ["চা", "মিনা"]:
    print(word, "->")
    for candidate, p in predict(word).items():
        print(f"   {candidate}: {p:.0%}")
