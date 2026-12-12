def count(vocab, max_len, d_model, n_layers):
    """GPT-2 ধাঁচের মডেলে শেখার মতো সংখ্যা কয়টি, অংশ ধরে হিসাব"""
    d_ff = 4 * d_model
    attention = 4 * (d_model * d_model + d_model)           # Q, K, V, O + বায়াস
    feed_forward = (d_model * d_ff + d_ff) + (d_ff * d_model + d_model)
    norms = 2 * (2 * d_model)                               # ব্লকে দুটি নর্ম
    return {
        "টোকেন এমবেডিং": vocab * d_model,
        "পজিশন এমবেডিং": max_len * d_model,
        "সব অ্যাটেনশন": n_layers * attention,
        "সব ফিড-ফরোয়ার্ড": n_layers * feed_forward,
        "সব নর্ম": n_layers * norms + 2 * d_model,          # + শেষ নর্ম
    }


models = {
    "আমাদের খুদে মডেল": dict(vocab=8, max_len=10, d_model=16, n_layers=2),
    "GPT-2 small": dict(vocab=50257, max_len=1024, d_model=768, n_layers=12),
}

for name, config in models.items():
    parts = count(**config)
    total = sum(parts.values())
    print(f"{name}: মোট {total:,}")
    for part, size in parts.items():
        print(f"   {size:>12,}  {size / total:>4.0%}  {part}")
