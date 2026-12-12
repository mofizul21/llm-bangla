import numpy as np


def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


class NextWordPredictor:
    def __init__(self, vocab, d=4, seed=0):
        rng = np.random.default_rng(seed)
        self.vocab = vocab
        self.table = rng.normal(0, 0.1, size=(len(vocab), d))   # এমবেডিং
        self.W = rng.normal(0, 0.1, size=(d, len(vocab)))       # আউটপুট ম্যাট্রিক্স
        self.b = np.zeros(len(vocab))                           # বায়াস

    def encode(self, text):
        return np.array([self.vocab.index(word) for word in text.split()])

    def forward(self, ids):
        x = self.table[ids]             # (T,)   -> (T, d)
        logits = x @ self.W + self.b    # (T, d) -> (T, V)
        return softmax(logits)          # (T, V), প্রতি সারির যোগফল ১

    def predict(self, text):
        probs = self.forward(self.encode(text))[-1]     # শুধু শেষ শব্দের সারি
        best = int(probs.argmax())
        return self.vocab[best], float(probs[best])


if __name__ == "__main__":
    vocab = ["সকালে", "রাতে", "মিনা", "রাজু", "চা", "দুধ", "খায়", "।"]
    model = NextWordPredictor(vocab)
    ids = model.encode("সকালে মিনা চা")
    probs = model.forward(ids)
    print("আইডি     ", ids)
    print("সম্ভাবনা  ", probs.shape, " সারির যোগফল", probs.sum(axis=-1).round(2))
    print("শেষ সারি ", probs[-1].round(2))
    word, p = model.predict("সকালে মিনা চা")
    print("অনুমান    ", word, f"({p:.0%})")
    print("প্যারামিটার", model.table.size + model.W.size + model.b.size)
