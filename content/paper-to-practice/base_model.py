d, d_ff, layers, vocab = 512, 2048, 6, 37000

attention = 4 * d * d
ffn = (d * d_ff + d_ff) + (d_ff * d + d)
norm = 2 * d

encoder = layers * (attention + ffn + 2 * norm)
decoder = layers * (2 * attention + ffn + 3 * norm)     # বাড়তি ক্রস-অ্যাটেনশন
table = vocab * d                                       # তিন জায়গায় একই টেবিল
print("মূল ট্রান্সফর্মার (base)")
for name, n in [("এনকোডার", encoder), ("ডিকোডার", decoder), ("টেবিল", table)]:
    print(f"   {name}: {n / 1e6:.1f}M")
print(f"   মোট: {(encoder + decoder + table) / 1e6:.1f}M")


def gpt2(d=768, layers=12, vocab=50257, max_len=1024):
    block = 4 * (d * d + d) + (d * 4 * d + 4 * d) + (4 * d * d + d) + 2 * 2 * d
    return vocab * d + max_len * d + layers * block + 2 * d


print(f"\nGPT-2 small: {gpt2():,}")


def rate(step, warmup=4000):
    return d**-0.5 * min(step**-0.5, step * warmup**-1.5)


print("\nশেখার গতি")
for step in (100, 1000, 4000, 16000, 100000):
    print(f"   ধাপ {step:>6}: {rate(step):.6f}")
