word = "বিজ্ঞান"

# ১. অক্ষর-স্তর: পাইথনের চোখে একটি "অক্ষর" মানে একটি ইউনিকোড কোড পয়েন্ট
chars = list(word)
print("কোড পয়েন্ট", len(chars), chars)
print("UTF-8 বাইট ", len(word.encode("utf-8")), "  (English 'science':", len("science".encode()), ")")

# ২. শব্দ-স্তর: ট্রেনিং লেখা থেকে শব্দভান্ডার
training = "আমি ভাত খাই । তুমি ভাত খাও । আমি বই পড়ি ।"
special = ["<PAD>", "<UNK>", "<END>"]
vocab = {tok: i for i, tok in enumerate(special + sorted(set(training.split())))}
print("\nশব্দভান্ডার", len(vocab), "টি:", list(vocab))


def encode(text):
    return [vocab.get(w, vocab["<UNK>"]) for w in text.split()] + [vocab["<END>"]]


def decode(ids):
    names = {i: w for w, i in vocab.items()}
    return " ".join(names[i] for i in ids)


for sentence in ["আমি ভাত খাই", "আমি ভাত খেলাম", "তুমি মাছ খাও"]:
    ids = encode(sentence)
    print(f"{sentence:<14} -> {ids} -> {decode(ids)}")

# ৩. ব্যাচে সব বাক্য সমান লম্বা হতে হয়: <PAD> দিয়ে ভরাট
batch = [encode("আমি ভাত খাই"), encode("বই পড়ি")]
width = max(len(ids) for ids in batch)
print("\nপ্যাডিং:", [ids + [vocab["<PAD>"]] * (width - len(ids)) for ids in batch])
