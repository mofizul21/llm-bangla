import torch
from tokenizers import Tokenizer
from torch import nn
from torch.nn import functional as F

V = Tokenizer.from_file("tokenizer.json").get_vocab_size()     # দুটি যেন সমান থাকে
config = dict(vocab=V, d=128, heads=4, layers=4, max_len=128)


class Block(nn.Module):
    def __init__(self, d, heads):
        super().__init__()
        self.heads = heads
        self.norm1, self.norm2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.qkv, self.out = nn.Linear(d, 3 * d), nn.Linear(d, d)
        self.up, self.down = nn.Linear(d, 4 * d), nn.Linear(4 * d, d)

    def attention(self, x):
        B, T, d = x.shape
        Q, K, V = (m.view(B, T, self.heads, -1).transpose(1, 2)
                   for m in self.qkv(x).chunk(3, dim=-1))
        mixed = F.scaled_dot_product_attention(Q, K, V, is_causal=True)
        return self.out(mixed.transpose(1, 2).reshape(B, T, d))

    def forward(self, x):
        x = x + self.attention(self.norm1(x))
        wide = F.gelu(self.up(self.norm2(x)), approximate="tanh")
        return x + self.down(wide)


class GPT(nn.Module):
    def __init__(self, vocab, d, heads, layers, max_len):
        super().__init__()
        self.max_len = max_len
        self.table = nn.Embedding(vocab, d)
        self.position = nn.Embedding(max_len, d)
        self.blocks = nn.ModuleList(Block(d, heads) for _ in range(layers))
        self.norm = nn.LayerNorm(d)
        for name, p in self.named_parameters():
            if p.ndim == 2:                         # ছোট এলোমেলো শুরু
                nn.init.normal_(p, std=0.02)

    def forward(self, ids):
        x = self.table(ids) + self.position.weight[:ids.shape[1]]
        for block in self.blocks:
            x = block(x)
        return self.norm(x) @ self.table.weight.T


if __name__ == "__main__":
    torch.manual_seed(0)
    model = GPT(**config)
    ids = torch.randint(0, V, (2, 10))
    logits = model(ids)
    print("ইনপুট", tuple(ids.shape), "-> logits", tuple(logits.shape))
    print(f"প্যারামিটার {sum(p.numel() for p in model.parameters()):,}")

    loss = F.cross_entropy(logits[:, :-1].flatten(0, 1), ids[:, 1:].flatten())
    print(f"শেখার আগে লস {loss.item():.2f}, ln({V}) = "
          f"{torch.tensor(float(V)).log().item():.2f}")

    changed = ids.clone()
    changed[:, -1] = 0                              # শুধু শেষ টোকেন বদলাই
    same = torch.allclose(model(changed)[:, :-1], logits[:, :-1], atol=1e-5)
    print("মাস্ক ঠিক আছে?", same)
