import numpy as np

# চারটি রিকশা যাত্রা: দূরত্ব (কিমি) আর আসল ভাড়া (টাকা)
km = np.array([1.0, 2.0, 3.0, 5.0])
fare = np.array([30.0, 45.0, 55.0, 90.0])


def predict(km, w, b):
    return w * km + b


def mse(w, b):
    """গড় বর্গ ভুল: প্রতিটি ভুলের বর্গ নিয়ে গড়"""
    return ((predict(km, w, b) - fare) ** 2).mean()


print("হাতে আন্দাজ")
for w, b in [(5, 5), (10, 20), (20, 10)]:
    print(f"   w={w} b={b} -> {predict(km, w, b)}  ভুল {mse(w, b):.2f}")

print("ট্রেনিং")
w, b = 0.0, 0.0
for step in range(2001):
    if step in (0, 10, 100, 2000):
        print(f"   ধাপ {step}: w={w:.2f} b={b:.2f}  ভুল {mse(w, b):.2f}")
    error = predict(km, w, b) - fare
    w -= 0.05 * 2 * (error * km).mean()     # w কোন দিকে সরালে ভুল কমে
    b -= 0.05 * 2 * error.mean()            # b কোন দিকে সরালে ভুল কমে

print(f"নতুন যাত্রা, ৪ কিমি -> {predict(4, w, b):.0f} টাকা")
