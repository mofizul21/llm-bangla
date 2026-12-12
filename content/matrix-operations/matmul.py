import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[10, 20], [30, 40]])
print("যোগ\n", A + B)
print("স্কেল\n", A * 0.5)
print("ঘরে ঘরে গুণ (*)\n", A * B)
print("ম্যাট্রিক্স গুণ (@)\n", A @ B)


def matmul(A, B):
    """তিন লুপে ম্যাট্রিক্স গুণ: প্রতিটি ঘর একটি ডট প্রোডাক্ট"""
    rows, inner = A.shape
    inner2, cols = B.shape
    assert inner == inner2, f"মাঝের সংখ্যা মেলেনি: {inner} বনাম {inner2}"
    C = np.zeros((rows, cols))
    for i in range(rows):
        for j in range(cols):
            C[i, j] = A[i, :] @ B[:, j]
    return C


print("নিজের ফাংশনে একই ফল?", np.array_equal(matmul(A, B), A @ B))

# ম্যাট্রিক্স × ভেক্টর: তিনটি বৈশিষ্ট্য থেকে দুটি নতুন সংখ্যা
W = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, -1.0]])    # (3, 2)
x = np.array([0.9, 0.1, 0.3])                           # বিড়াল
print("\n(3,) @ (3, 2) =", (x @ W).shape, x @ W)

# আইডেন্টিটি: কিছুই বদলায় না
print("I @ A == A ?", np.array_equal(np.eye(2) @ A, A))

# এমবেডিং টেবিল থেকে সারি তোলা আসলে একটি গুণ
table = np.array([[0.9, 0.1, 0.3], [0.0, 1.0, 0.2], [0.1, 0.4, 0.0]])
one_hot = np.array([0, 1, 0])                            # ২ নম্বর শব্দ
print("\none_hot @ table", one_hot @ table, "  table[1]", table[1])

# সব মিলিয়ে একটি স্তর: X @ W + b, চারটি শব্দ একসঙ্গে
X = np.random.default_rng(0).normal(size=(4, 3))
b = np.array([0.5, -0.5])
print("স্তরের আউটপুট আকার", (X @ W + b).shape)
