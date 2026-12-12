import numpy as np

rng = np.random.default_rng(0)
d, depth = 64, 24
start = rng.normal(size=d)
layers = [rng.normal(0, 1 / np.sqrt(d), (d, d)) for _ in range(depth)]


def normalize(x):
    return (x - x.mean()) / x.std()


def run(strength, full_block):
    x = start
    sizes = []
    for W in layers:
        if full_block:
            x = x + strength * W @ normalize(x)     # মডিউল ৪-এর নকশা
        else:
            x = strength * W @ x                    # শুধু স্তরের পর স্তর
        sizes.append(np.abs(x).mean())
    return sizes


print("গড় মান      স্তর ১      স্তর ১২      স্তর ২৪")
for name, full_block in [("খালি স্তর", False), ("পুরো ব্লক", True)]:
    print(name)
    for strength in (0.5, 2.0):
        s = run(strength, full_block)
        print(f"   জোর {strength}: {s[0]:>8.2f} {s[11]:>12.5f} {s[23]:>14.7f}")
