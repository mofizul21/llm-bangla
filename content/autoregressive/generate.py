from collections import Counter, defaultdict
import random

text = """সকালে মিনা চা খায় । রাতে মিনা দুধ খায় ।
সকালে রাজু চা খায় । রাতে রাজু দুধ খায় ।
সকালে মিনা স্কুলে যায় । রাতে রাজু বই পড়ে ।""".split()

# মডেলের জায়গায় একটি সহজ বিকল্প: আগের দুই শব্দ দেখে গণনা
WINDOW = 2
counts = defaultdict(Counter)
for i in range(WINDOW, len(text)):
    counts[tuple(text[i - WINDOW:i])][text[i]] += 1


def next_word_probs(context):
    seen = counts[tuple(context[-WINDOW:])]     # জানালার বাইরের শব্দ বাদ
    total = sum(seen.values())
    return {word: n / total for word, n in seen.items()}


def generate(prompt, max_new=6, greedy=True, seed=0, show=False):
    rng = random.Random(seed)
    words = prompt.split()
    for _ in range(max_new):
        probs = next_word_probs(words)                          # ১. মডেল
        if greedy:
            word = max(probs, key=probs.get)                    # ২. বাছাই
        else:
            word = rng.choices(list(probs), probs.values())[0]
        words.append(word)                                      # ৩. জোড়া
        if show:
            print(f"   {' '.join(words[:-1])} -> {word} ({probs[word]:.0%})")
        if word == "।":                                         # ৪. থামা
            break
    return " ".join(words)


print("ধাপে ধাপে")
generate("সকালে মিনা", show=True)

print("\nস্যাম্পলিং, আলাদা seed")
for seed in range(4):
    print(f"   {seed}: {generate('রাতে রাজু', greedy=False, seed=seed)}")

print("\nmax_new = 2 হলে:", generate("সকালে মিনা", max_new=2))
