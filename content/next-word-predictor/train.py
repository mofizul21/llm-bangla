import numpy as np
from predictor import NextWordPredictor

vocab = ["সকালে", "রাতে", "মিনা", "রাজু", "চা", "দুধ", "খায়", "।"]
text = ("সকালে মিনা চা খায় । রাতে মিনা দুধ খায় । "
        "সকালে রাজু চা খায় । রাতে রাজু দুধ খায় । সকালে")

model = NextWordPredictor(vocab)
ids = model.encode(text)
inputs, targets = ids[:-1], ids[1:]
rows = np.arange(len(inputs))

for step in range(3001):
    probs = model.forward(inputs)
    if step in (0, 100, 500, 3000):
        loss = -np.log(probs[rows, targets]).mean()
        print(f"ধাপ {step}: loss = {loss:.2f}")

    error = probs.copy()
    error[rows, targets] -= 1               # অনুমান - সঠিক উত্তর
    error /= len(inputs)
    x = model.table[inputs]
    table_step = error @ model.W.T          # এমবেডিংয়ের দায়
    model.W -= 1.0 * x.T @ error
    model.b -= 1.0 * error.sum(axis=0)
    np.add.at(model.table, inputs, -1.0 * table_step)

print("\nকোন শব্দের পরে কী")
for word in ["সকালে", "মিনা", "চা", "দুধ", "খায়"]:
    probs = model.forward(model.encode(word))[-1]
    top = np.argsort(-probs)[:2]
    print(f"   {word} ->", ", ".join(f"{vocab[i]} {probs[i]:.0%}" for i in top))

print("\nআগের শব্দ বদলালে কি কিছু হয়?")
a = model.forward(model.encode("সকালে মিনা"))[-1]
b = model.forward(model.encode("রাতে মিনা"))[-1]
print("   সকালে মিনা == রাতে মিনা ?", np.allclose(a, b))


def cosine(p, q):
    p, q = model.table[vocab.index(p)], model.table[vocab.index(q)]
    return p @ q / (np.linalg.norm(p) * np.linalg.norm(q))


print("\nশেখা এমবেডিংয়ের মিল")
for p, q in [("মিনা", "রাজু"), ("চা", "দুধ"), ("মিনা", "চা")]:
    print(f"   {p} ~ {q}: {cosine(p, q):.2f}")
