import numpy as np

words = {
    "বিড়াল": np.array([0.9, 0.1, 0.3]),
    "কুকুর": np.array([0.9, 0.1, 0.4]),
    "হাতি": np.array([0.9, 0.0, 1.0]),
    "ভাত": np.array([0.0, 1.0, 0.2]),
}

# ১. যোগ: শব্দের অর্থ + তার অবস্থানের তথ্য
position_2 = np.array([0.0, 0.0, 0.1])
print("যোগ      ", words["বিড়াল"] + position_2)

# ২. স্কেলার গুণ: দিক একই, মাপ বদলায়
print("অর্ধেক    ", words["হাতি"] * 0.5)

# ৩. ডট প্রোডাক্ট: ঘরে ঘরে গুণ, তারপর যোগফল
a, b = words["বিড়াল"], words["কুকুর"]
print("হাতে হিসাব", sum(x * y for x, y in zip(a, b)).round(2), "  NumPy", (a @ b).round(2))

print("\nবিড়াল কার সঙ্গে কতটা মেলে?")
for name, vec in words.items():
    print(f"   {name:<6} {words['বিড়াল'] @ vec:.2f}")



def cosine(a, b):
    """দৈর্ঘ্যের প্রভাব বাদ দিয়ে শুধু দিকের মিল: -১ থেকে ১"""
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


print("\nদৈর্ঘ্য: বিড়াল", np.linalg.norm(words["বিড়াল"]).round(2), " হাতি", np.linalg.norm(words["হাতি"]).round(2))
print("কোসাইন মিল:")
for name, vec in words.items():
    print(f"   {name:<6} {cosine(words['বিড়াল'], vec):.2f}")

# ৪. সব মিলিয়ে: ভারযুক্ত গড়, অ্যাটেনশনের প্রাণ
weights = np.array([0.7, 0.2, 0.1])                 # যোগফল ১
mix = weights[0] * words["বিড়াল"] + weights[1] * words["কুকুর"] + weights[2] * words["ভাত"]
print("\nভারযুক্ত গড়", mix.round(2))
