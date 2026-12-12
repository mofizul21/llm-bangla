import numpy as np
from gpt import GPT

food = {"সকালে": "চা", "দুপুরে": "ভাত", "বিকেলে": "মুড়ি", "রাতে": "দুধ"}
names = ["মিনা", "রাজু", "রিনা", "করিম", "সুমি", "হাসান"]
vocab = [*food, *names, *food.values(), "খায়", "।"]
hidden = [("সকালে", "করিম"), ("দুপুরে", "মিনা"), ("বিকেলে", "হাসান"), ("রাতে", "রিনা")]

pairs = [(t, n) for t in food for n in names if (t, n) not in hidden]
data = np.array([[vocab.index(w) for w in (t, n, food[t], "খায়", "।")]
                 for t, n in pairs])
inputs, targets = data[:, :-1], data[:, 1:]

model = GPT(len(vocab))
print(f"বাক্য {len(data)}, শব্দ {len(vocab)}, প্যারামিটার {model.size():,}\n")

# Adam: প্রতিটি সংখ্যার জন্য আলাদা মাপের ধাপ
speed = {k: np.zeros_like(t.data) for k, t in model.p.items()}
power = {k: np.zeros_like(t.data) for k, t in model.p.items()}
for step in range(1, 301):
    for t in model.p.values():
        t.grad = np.zeros_like(t.data)
    loss = model(inputs).cross_entropy(targets)
    loss.backward()
    for k, t in model.p.items():
        speed[k] = 0.9 * speed[k] + 0.1 * t.grad
        power[k] = 0.99 * power[k] + 0.01 * t.grad ** 2
        s, w = speed[k] / (1 - 0.9 ** step), power[k] / (1 - 0.99 ** step)
        t.data -= 0.01 * s / (np.sqrt(w) + 1e-8)
    if step in (1, 25, 50, 100, 300):
        print(f"ধাপ {step:>3}: loss {loss.data:.3f}")


def generate(text, max_new=5):
    words = text.split()
    for _ in range(max_new):
        ids = np.array([[vocab.index(w) for w in words]])
        p = model(ids[:, -model.max_len:]).softmax().data[0, -1]
        if len(words) == 2:
            sure = p.max()
        words.append(vocab[int(p.argmax())])
        if words[-1] == "।":
            break
    return " ".join(words), sure


print("\nযে জোড়াগুলো ট্রেনিংয়ে ছিল না")
for time, name in hidden:
    sentence, sure = generate(f"{time} {name}")
    print(f"   {sentence}  ({sure:.0%})")
