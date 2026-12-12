import numpy as np


def sinusoidal(length, d):
    pos = np.arange(length)[:, None]                # (length, 1)
    speed = 1 / 10000 ** (np.arange(0, d, 2) / d)   # (d/2,): দ্রুত থেকে ধীর
    table = np.zeros((length, d))
    table[:, 0::2] = np.sin(pos * speed)            # জোড় ঘর
    table[:, 1::2] = np.cos(pos * speed)            # বিজোড় ঘর
    return table


P = sinusoidal(50, 8)
print("আকার", P.shape, " সীমা", P.min().round(2), "থেকে", P.max().round(2))
print("প্রথম চার জায়গা:")
print(P[:4].round(2))


def similarity(a, b):
    return float(P[a] @ P[b] / (np.linalg.norm(P[a]) * np.linalg.norm(P[b])))


print("\nদূরত্ব বাড়লে মিল")
for gap in (0, 1, 2, 3):
    print(f"   {gap} ঘর: {similarity(5, 5 + gap):.2f}  {similarity(30, 30 + gap):.2f}")
