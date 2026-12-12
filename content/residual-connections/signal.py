import numpy as np

rng = np.random.default_rng(0)
d, depth = 32, 24
layers = [rng.normal(0, 0.5 / np.sqrt(d), (d, d)) for _ in range(depth)]


def run(x, residual):
    for W in layers:
        change = np.tanh(W @ x)
        x = x + change if residual else change
    return x


def effect(residual, eps=1e-4):
    """ইনপুট একটু নাড়ালে শেষ আউটপুট কতটা নড়ে"""
    x = rng.normal(size=d)
    nudge = rng.normal(size=d)
    nudge *= eps / np.linalg.norm(nudge)
    moved = run(x + nudge, residual) - run(x, residual)
    return np.linalg.norm(moved) / eps


print("২৪ স্তর পেরিয়ে পৌঁছানো সংকেত")
print(f"   রেসিডুয়াল ছাড়া: {effect(False):.10f}")
print(f"   রেসিডুয়াল সহ:   {effect(True):.2f}")

# দুটি ভিন্ন শব্দ দিলে শেষে কি আলাদা থাকে?
a, b = rng.normal(size=d), rng.normal(size=d)
print("\nদুই শব্দের দূরত্ব (শুরুতে", f"{np.linalg.norm(a - b):.2f})")
for residual in (False, True):
    gap = np.linalg.norm(run(a, residual) - run(b, residual))
    print(f"   {'রেসিডুয়াল সহ' if residual else 'রেসিডুয়াল ছাড়া'}: {gap:.7f}")

# একটি স্তর কিছুই না শিখলে
x = np.array([1.0, 2.0, 3.0])
nothing = np.zeros((3, 3))
print("\nশূন্য ওয়েটের স্তর")
print("   রেসিডুয়াল ছাড়া:", nothing @ x)
print("   রেসিডুয়াল সহ:  ", x + nothing @ x)
