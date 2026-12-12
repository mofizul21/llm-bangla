from math import erf, exp, sqrt


def relu(z):
    return max(0.0, z)


def gelu(z):
    return z * 0.5 * (1 + erf(z / sqrt(2)))


def sigmoid(z):
    return 1 / (1 + exp(-z))


def slope(f, z, eps=1e-5):
    return (f(z + eps) - f(z - eps)) / (2 * eps)


points = [-6, -2, -0.5, 0.5, 2, 6]
print("z       " + "".join(f"{z:>7}" for z in points))
for f in (relu, gelu, sigmoid):
    print(f"{f.__name__:<8}" + "".join(f"{f(z):>7.2f}" for z in points))

print("\nঢাল (শেখার সংকেত)")
for f in (relu, gelu, sigmoid):
    print(f"{f.__name__:<8}" + "".join(f"{slope(f, z):>7.3f}" for z in points))

print("\n১২ স্তরে সবচেয়ে ভালো অবস্থাতেও কতটা সংকেত বাঁচে")
print(f"   sigmoid: {slope(sigmoid, 0) ** 12:.8f}")
print(f"   relu:    {slope(relu, 1) ** 12:.0f}")
