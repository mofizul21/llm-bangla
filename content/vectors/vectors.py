import numpy as np

# প্রতিটি শব্দের তিনটি বৈশিষ্ট্য: [প্রাণী?, খাবার?, আকার]
cat = np.array([0.9, 0.1, 0.3])
elephant = np.array([0.9, 0.0, 1.0])
rice = np.array([0.0, 1.0, 0.2])

print("বিড়াল    ", cat)
print("আকার      ", cat.shape, "মাত্রা", cat.ndim, "ধরন", cat.dtype)

# ঘর গোনা শুরু ০ থেকে
print("প্রাণী?    ", cat[0])
print("আকার      ", cat[-1])         # শেষ ঘর
print("প্রথম দুটি ", cat[:2])

# লিস্ট আর অ্যারের পার্থক্য
print("লিস্ট × ২ ", [0.9, 0.1] * 2)
print("অ্যারে × ২", np.array([0.9, 0.1]) * 2)

# GPT-2-এর একটি শব্দের ভেক্টর দেখতে এমন: ৭৬৮টি সংখ্যা
rng = np.random.default_rng(0)
big = rng.normal(size=768).round(2)
print("৭৬৮-মাত্রা ", big.shape, big[:4], "...")
