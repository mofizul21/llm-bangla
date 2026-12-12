import numpy as np

rng = np.random.default_rng(0)
vocab = ["সকালে", "রাতে", "মিনা", "রাজু", "চা", "দুধ", "খায়", "।"]
d_model = 16        # প্রতিটি শব্দের জন্য কয়টি সংখ্যা
max_len = 10        # সর্বোচ্চ কয়টি টোকেন দেখা যাবে

# এলোমেলো ওয়েট: মডেল এখনো কিছুই শেখেনি
token_table = rng.normal(size=(len(vocab), d_model))
position_table = rng.normal(size=(max_len, d_model))
output_matrix = rng.normal(size=(d_model, len(vocab))) * 0.1


def block(x):
    """আপাতত ফাঁকা; পরের লেসনে ভেতরটা বানাব"""
    return x


ids = [vocab.index(w) for w in "সকালে মিনা চা".split()]
print("১. টোকেন আইডি      ", ids)

x = token_table[ids] + position_table[: len(ids)]
print("২. এমবেডিং + পজিশন ", x.shape)

for _ in range(2):
    x = block(x)
print("৩. দুটি ব্লকের পরে   ", x.shape)

logits = x @ output_matrix
print("৪. স্কোর            ", logits.shape)

last = logits[-1]                       # শুধু শেষ শব্দের সারি দরকার
probs = np.exp(last) / np.exp(last).sum()
print("৫. সম্ভাবনা         ", probs.shape, "যোগফল", round(float(probs.sum()), 2))
print("৬. অনুমান           ", vocab[int(probs.argmax())], f"({probs.max():.0%})")
