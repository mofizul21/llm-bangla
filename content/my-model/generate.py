import torch
from gpt import GPT, config
from tokenizer import END
from tokenizers import Tokenizer

tok = Tokenizer.from_file("tokenizer.json")
end = tok.token_to_id(END)
model = GPT(**config)
model.load_state_dict(torch.load("model.pt", map_location="cpu"))
model.eval()


@torch.no_grad()
def generate(prompt, temperature=0.8, seed=0):
    torch.manual_seed(seed)
    ids = tok.encode(prompt).ids
    while len(ids) < model.max_len:
        logits = model(torch.tensor([ids]))[0, -1]
        if temperature == 0:
            new = int(logits.argmax())
        else:
            new = int(torch.multinomial((logits / temperature).softmax(-1), 1))
        if new == end:
            break
        ids.append(new)
    return tok.decode(ids)


if __name__ == "__main__":
    known = set(open("train.txt", encoding="utf-8").read().split("\n"))
    for prompt in ["সকালে মিনা", "One morning Mina", "Once upon a time"]:
        for seed in (0, 1):
            text = generate(prompt, seed=seed)
            print(text)
            print("   ট্রেনিংয়ে হুবহু ছিল?", text in known, "\n")
    print("temperature 0:", generate("সকালে মিনা", temperature=0), "\n")
    print("অচেনা শুরু:", generate("What is your name?", temperature=0))
