import numpy as np

words = ["চা", "দুধ", "খায়", "রাতে"]
logits = np.array([3.0, 2.0, 1.0, -1.0])


def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))       # বড় সংখ্যায় উপচে পড়া ঠেকায়
    return e / e.sum(axis=-1, keepdims=True)


# হাতে, ধাপে ধাপে
e = np.exp(logits)
print("১. exp   ", e.round(2))
print("২. যোগফল", round(float(e.sum()), 2))
print("৩. ভাগ   ", (e / e.sum()).round(3))
print("ফাংশন   ", softmax(logits).round(3))

# শুধু ভাগ করলে কেন হয় না
print("\nexp ছাড়া", (logits / logits.sum()).round(2))

# সবার সঙ্গে ১০০ যোগ করলে কিছু বদলায় না, ২ দিয়ে গুণ করলে বদলায়
print("+১০০    ", softmax(logits + 100).round(3))
print("×২      ", softmax(logits * 2).round(3))

print("\ntemperature")
for t in (0.5, 1.0, 2.0):
    print(f"   {t}: {softmax(logits / t).round(2)}")
