from tokenizers import (Regex, Tokenizer, decoders, models, pre_tokenizers,
                        trainers)

END = "<|end|>"                                     # গল্প শেষের চিহ্ন
BANGLA = " ?[^(\\s|.,!?…。,、।۔،)]+"                  # শব্দ ভাগের নিয়ম


def splitter(pattern):
    return pre_tokenizers.Sequence([
        pre_tokenizers.Split(Regex(pattern), "isolated"),
        pre_tokenizers.ByteLevel(add_prefix_space=False, use_regex=False),
    ])


def train(pre, size=800):
    tok = Tokenizer(models.BPE())
    tok.pre_tokenizer = pre
    tok.decoder = decoders.ByteLevel()
    tok.train(["train.txt"], trainers.BpeTrainer(
        vocab_size=size, special_tokens=[END], show_progress=False,
        initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
    return tok


if __name__ == "__main__":
    texts = ["সকালে মিনা বাজারে গেল।", "One morning Mina went to school."]
    gpt2 = train(pre_tokenizers.ByteLevel(add_prefix_space=False))
    ours = train(splitter(BANGLA))
    for name, tok in [("GPT-2-র নিয়ম", gpt2), ("বাংলার নিয়ম", ours)]:
        print(name)
        for text in texts:
            ids = tok.encode(text).ids
            print(f"   {len(ids)} টোকেন")
            print("     ", [tok.decode([i]) for i in ids])

    ours.save("tokenizer.json")
    print("\nশব্দভান্ডার", ours.get_vocab_size(), " শেষ-চিহ্নের আইডি",
          ours.token_to_id(END))
    print("ফিরিয়ে আনলে একই?", all(ours.decode(ours.encode(t).ids) == t
                                   for t in texts))
    new = "ঢাকায় জোনাকি!"                            # ট্রেনিংয়ে ছিল না
    print(f"অচেনা লেখা: {len(ours.encode(new).ids)} টোকেন, ফিরে আসে:",
          ours.decode(ours.encode(new).ids))
