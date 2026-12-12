import numpy as np


class Tensor:
    """একটি অ্যারে, যে মনে রাখে কোন হিসাব থেকে এসেছে।"""

    def __init__(self, data, parents=(), back=None):
        self.data, self.parents, self.back = np.asarray(data), parents, back
        self.grad = np.zeros_like(self.data, dtype=float)

    def __add__(self, other):
        return Tensor(self.data + other.data, (self, other), lambda g: (g, g))

    def __mul__(self, other):
        return Tensor(self.data * other.data, (self, other),
                      lambda g: (g * other.data, g * self.data))

    def __matmul__(self, other):
        return Tensor(self.data @ other.data, (self, other),
                      lambda g: (g @ other.data.swapaxes(-1, -2),
                                 self.data.swapaxes(-1, -2) @ g))

    def relu(self):
        return Tensor(np.maximum(0, self.data), (self,),
                      lambda g: (g * (self.data > 0),))

    def reshape(self, *shape):
        return Tensor(self.data.reshape(shape), (self,),
                      lambda g: (g.reshape(self.data.shape),))

    def swap(self, a, b):
        return Tensor(self.data.swapaxes(a, b), (self,),
                      lambda g: (g.swapaxes(a, b),))

    def pick(self, ids):                            # এমবেডিং টেবিলের সারি
        def back(g):
            full = np.zeros_like(self.data)
            np.add.at(full, ids, g)
            return (full,)
        return Tensor(self.data[ids], (self,), back)

    def softmax(self):
        e = np.exp(self.data - self.data.max(-1, keepdims=True))
        s = e / e.sum(-1, keepdims=True)
        return Tensor(s, (self,),
                      lambda g: (s * (g - (g * s).sum(-1, keepdims=True)),))

    def normalize(self):                            # লেয়ার নর্মের মূল অংশ
        centered = self.data - self.data.mean(-1, keepdims=True)
        std = np.sqrt(self.data.var(-1, keepdims=True) + 1e-5)
        y = centered / std

        def back(g):
            return ((g - g.mean(-1, keepdims=True)
                     - y * (g * y).mean(-1, keepdims=True)) / std,)
        return Tensor(y, (self,), back)

    def cross_entropy(self, targets):
        p = self.softmax().data
        hit = np.take_along_axis(p, targets[..., None], -1)
        one_hot = np.eye(p.shape[-1])[targets]
        return Tensor(-np.log(hit).mean(), (self,),
                      lambda g: (g * (p - one_hot) / targets.size,))

    def backward(self):
        order, seen = [], set()

        def visit(t):
            if id(t) not in seen:
                seen.add(id(t))
                for parent in t.parents:
                    visit(parent)
                order.append(t)
        visit(self)
        self.grad = np.ones_like(self.data)
        for t in reversed(order):                   # শেষ থেকে শুরুর দিকে
            if t.back:
                for parent, g in zip(t.parents, t.back(t.grad)):
                    extra = g.ndim - parent.data.ndim
                    parent.grad += g.sum(axis=tuple(range(extra)))


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    W = Tensor(rng.normal(size=(4, 5)))
    x, targets = Tensor(rng.normal(size=(3, 4))), np.array([0, 2, 4])

    def loss():
        return ((x @ W).normalize().relu()).cross_entropy(targets)

    loss().backward()
    eps = 1e-5                                      # মডিউল ৩-এর নাড়িয়ে দেখা
    W.data[1, 2] += eps
    up = loss().data
    W.data[1, 2] -= 2 * eps
    down = loss().data
    print(f"ব্যাকপ্রোপাগেশন: {W.grad[1, 2]:.6f}")
    print(f"নাড়িয়ে দেখা:     {(up - down) / (2 * eps):.6f}")
