import numpy as np

# শব্দের ভেক্টরগুলো সারি হিসেবে সাজালে ম্যাট্রিক্স
sentence = ["বিড়াল", "ভাত", "খায়", "না"]
X = np.array([
    [0.9, 0.1, 0.3],
    [0.0, 1.0, 0.2],
    [0.1, 0.4, 0.0],
    [0.0, 0.0, 0.1],
])
print("আকার (সারি, কলাম)", X.shape)
print("দ্বিতীয় শব্দ     ", X[1])
print("সব শব্দের আকার   ", X[:, 2])
print("এক ঘর [0, 2]     ", X[0, 2])

# একই ছয়টি সংখ্যা, তিন রকম আকার
v = np.array([1, 2, 3, 4, 5, 6])
print("\n", v.shape, "->", v.reshape(2, 3).shape, "->", v.reshape(3, 2).shape)
print("ট্রান্সপোজ", X.T.shape)

# ভেক্টর বনাম এক সারির বা এক কলামের ম্যাট্রিক্স
row = np.array([[1, 2, 3]])
col = np.array([[1], [2], [3]])
print("\n", np.array([1, 2, 3]).shape, row.shape, col.shape)

# সবচেয়ে চেনা ত্রুটি: মাঝের সংখ্যা মেলেনি
W = np.ones((4, 2))
try:
    X @ W
except ValueError as error:
    print("\n(4, 3) @ (4, 2) ত্রুটি:\n", error)

W = np.ones((3, 2))
print("(4, 3) @ (3, 2) =", (X @ W).shape)
