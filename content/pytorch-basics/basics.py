import torch
from torch import nn

torch.manual_seed(0)

# ১. টেনসর: NumPy অ্যারের মতোই
X = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
print("আকার", tuple(X.shape), " গুণফল", (X @ X).tolist())

# ২. autograd: ঢাল নিজেই বের করে
w = torch.tensor(3.0, requires_grad=True)
loss = (w * 2 - 10) ** 2
loss.backward()
print(f"loss {loss.item():.0f}, ঢাল {w.grad.item():.0f}")


# ৩. nn.Module: ওয়েট আর হিসাব এক জায়গায়
class FeedForward(nn.Module):
    def __init__(self, d):
        super().__init__()
        self.up = nn.Linear(d, 4 * d)
        self.down = nn.Linear(4 * d, d)

    def forward(self, x):
        return self.down(torch.relu(self.up(x)))


ffn = FeedForward(16)
print("আউটপুট", tuple(ffn(torch.randn(4, 16)).shape))
print("প্যারামিটার", sum(p.numel() for p in ffn.parameters()))

# ৪. শেখার লুপ: "ভালো না"-র ধাঁধা, এবার হাতে ওয়েট না বসিয়ে
X = torch.tensor([[0.0, 0], [0, 1], [1, 0], [1, 1]])    # [ভালো?, না?]
y = torch.tensor([0, 1, 1, 0])                          # প্রশংসা?
model = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 2))
optimizer = torch.optim.AdamW(model.parameters(), lr=0.05)
print()
for step in range(1, 201):
    loss = nn.functional.cross_entropy(model(X), y)     # ভুল মাপো
    optimizer.zero_grad()                               # আগের ঢাল মোছো
    loss.backward()                                     # নতুন ঢাল বের করো
    optimizer.step()                                    # ওয়েট সরাও
    if step in (1, 20, 200):
        print(f"ধাপ {step:>3}: loss {loss.item():.4f}")
print("উত্তর", model(X).argmax(dim=-1).tolist())
