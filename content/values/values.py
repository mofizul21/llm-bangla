import numpy as np

# রাজুর সারি, আগের লেসন থেকে: সকালে মিনা আর রাজু
weights = np.array([0.85, 0.05, 0.05, 0.05])

# [সময়, সকাল(+)/রাত(-), মানুষ, যোজক]
morning = np.array([1.0, 1.0, 0.0, 0.0])
night = np.array([1.0, -1.0, 0.0, 0.0])
rest = np.array([[0.0, 0.0, 1.0, 0.0],      # মিনা
                 [0.0, 0.0, 0.0, 1.0],      # আর
                 [0.0, 0.0, 1.0, 0.0]])     # রাজু

W_k = np.array([[1.0, 0.0], [0.0, 0.0], [0.0, 1.0], [0.0, 0.0]])
W_v = np.array([[1.0, 1.0], [1.0, -1.0], [0.0, 0.0], [0.0, 0.0]])   # [চা, দুধ]

print("Key:   সকালে", morning @ W_k, " রাতে", night @ W_k)
print("Value: সকালে", morning @ W_v, " রাতে", night @ W_v)

for name, first in [("সকালে", morning), ("রাতে", night)]:
    X = np.vstack([first, rest])
    V = X @ W_v
    print(f"\n{name} মিনা আর রাজু")
    print("   V মেশালে:", (weights @ V).round(2), " <- [চা, দুধ]")
    print("   K মেশালে:", (weights @ (X @ W_k)).round(2))
