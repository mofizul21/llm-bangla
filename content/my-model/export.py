import json

import gguf
import torch
from gpt import config
from tokenizer import END

weights = torch.load("model.pt", map_location="cpu")
out = gguf.GGUFWriter("model.gguf", "gpt2")         # আমাদের নকশা GPT-2-র মতো

# ১. মডেলের মাপ
out.add_name("golpo")
out.add_context_length(config["max_len"])
out.add_embedding_length(config["d"])
out.add_feed_forward_length(4 * config["d"])
out.add_block_count(config["layers"])
out.add_head_count(config["heads"])
out.add_layer_norm_eps(1e-5)

# ২. টোকেনাইজার
saved = json.load(open("tokenizer.json", encoding="utf-8"))["model"]
tokens = sorted(saved["vocab"], key=saved["vocab"].get)
kinds = [gguf.TokenType.CONTROL if t == END else gguf.TokenType.NORMAL
         for t in tokens]
out.add_tokenizer_model("gpt2")                     # BPE
out.add_tokenizer_pre("bloom")                      # আমাদের শব্দ ভাগের নিয়ম
out.add_token_list(tokens)
out.add_token_types(kinds)
out.add_token_merges([" ".join(pair) for pair in saved["merges"]])
out.add_eos_token_id(tokens.index(END))
out.add_add_bos_token(False)

# ৩. ওয়েট, GGUF যে নামে চেনে
names = {"table": "token_embd", "position": "position_embd",
         "norm": "output_norm"}
parts = {"norm1": "attn_norm", "qkv": "attn_qkv", "out": "attn_output",
         "norm2": "ffn_norm", "up": "ffn_up", "down": "ffn_down"}
for key, value in weights.items():
    *path, kind = key.split(".")                    # blocks.0.qkv.weight
    if path[0] == "blocks":
        name = f"blk.{path[1]}.{parts[path[2]]}"
    else:
        name = names[path[0]]
    out.add_tensor(f"{name}.{kind}", value.numpy())

out.write_header_to_file()
out.write_kv_data_to_file()
out.write_tensors_to_file()
out.close()

with open("Modelfile", "w", encoding="utf-8") as f:
    f.write('''FROM ./model.gguf
TEMPLATE "{{ .Prompt }}"
PARAMETER num_ctx 128
PARAMETER temperature 0.8
PARAMETER repeat_penalty 1
''')

check = gguf.GGUFReader("model.gguf")
print(f"model.gguf: {len(check.tensors)} টেনসর, "
      f"{sum(int(t.n_elements) for t in check.tensors):,} সংখ্যা")
for t in check.tensors[:5]:
    print("  ", t.name, t.shape.tolist())
