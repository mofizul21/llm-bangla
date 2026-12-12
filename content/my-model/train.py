import torch
from gpt import GPT, config
from tokenizer import END
from tokenizers import Tokenizer
from torch.nn import functional as F

device = "cuda" if torch.cuda.is_available() else "cpu"
tok = Tokenizer.from_file("tokenizer.json")
end = tok.token_to_id(END)


def load(path, limit=None):
    """প্রতি সারিতে একটি গল্প, ছোট হলে বাকিটা -১ দিয়ে ভরা"""
    stories = open(path, encoding="utf-8").read().split("\n")[:limit]
    ids = [tok.encode(s).ids + [end] for s in stories]
    data = torch.full((len(ids), max(map(len, ids))), -1)
    for row, story in zip(data, ids):
        row[:len(story)] = torch.tensor(story)
    return data.to(device)


def get_loss(model, batch):
    inputs, targets = batch[:, :-1], batch[:, 1:]
    logits = model(inputs.clamp(min=0))
    return F.cross_entropy(logits.flatten(0, 1), targets.flatten(),
                           ignore_index=-1)         # ভরাট অংশ গোনা হয় না


def train(data, val, steps, report, batch_size=32, rate=1e-3):
    torch.manual_seed(0)
    model = GPT(**config).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=rate)
    for step in range(1, steps + 1):
        batch = data[torch.randint(len(data), (batch_size,))]
        loss = get_loss(model, batch)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        if step in report:
            with torch.no_grad():
                seen = get_loss(model, data[:200])
                unseen = get_loss(model, val[:200])
            print(f"   ধাপ {step:>4}: ট্রেনিং {seen:.3f}  যাচাই {unseen:.3f}")
    return model


if __name__ == "__main__":
    data, val = load("train.txt"), load("val.txt")
    print("ডেটা", tuple(data.shape))
    model = train(data, val, 2000, (1, 100, 300, 600, 1000, 2000))
    torch.save(model.state_dict(), "model.pt")
    print("model.pt সেভ হয়েছে")
