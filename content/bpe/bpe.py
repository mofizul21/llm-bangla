from collections import Counter

corpus = "খেলা খেলি খেলে খেলা খেলি বলা বলি বলে বলা খেলা"

# প্রতিটি শব্দ শুরুতে অক্ষরের তালিকা; শব্দের শেষে "_" চিহ্ন
words = Counter(corpus.split())
splits = {w: list(w) + ["_"] for w in words}


def most_common_pair():
    pairs = Counter()
    for w, count in words.items():
        parts = splits[w]
        for a, b in zip(parts, parts[1:]):
            pairs[a, b] += count
    return pairs.most_common(1)[0]


def merge(pair):
    for w, parts in splits.items():
        out, i = [], 0
        while i < len(parts):
            if parts[i : i + 2] == list(pair):
                out.append(parts[i] + parts[i + 1])
                i += 2
            else:
                out.append(parts[i])
                i += 1
        splits[w] = out


merges = []
for step in range(1, 7):
    pair, count = most_common_pair()
    merge(pair)
    merges.append(pair)
    print(f"ধাপ {step}: {pair[0]} + {pair[1]} -> {pair[0] + pair[1]}  ({count} বার)")

print("\nশেখার পরে:", {w: splits[w] for w in ["খেলা", "বলি"]})


def encode(word):
    """নতুন শব্দে শেখা মার্জগুলো একই ক্রমে প্রয়োগ"""
    parts = list(word) + ["_"]
    for a, b in merges:
        i = 0
        while i < len(parts) - 1:
            if parts[i] == a and parts[i + 1] == b:
                parts[i : i + 2] = [a + b]
            else:
                i += 1
    return parts


print("\nনা-দেখা শব্দ:")
for w in ["খেলো", "বলো", "চলা"]:
    print(f"   {w} -> {encode(w)}")
