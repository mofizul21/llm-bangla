import random
from collections import Counter, defaultdict

sentences = [
    "আমি ভাত খাই।",
    "আমি ভাত রাঁধি।",
    "আমি ভাত খাই।",
    "আমি বই পড়ি।",
    "তুমি বই পড়ো।",
]

# "শেখা": কোন শব্দের পরে কী আসে, গুনে রাখা
follows = defaultdict(Counter)
for sentence in sentences:
    words = sentence.split()
    for current, following in zip(words, words[1:]):
        follows[current][following] += 1


def generate(start, pick):
    words = [start]
    while words[-1] in follows:             # পরে কিছু জানা না থাকলে থামি
        options = follows[words[-1]]
        words.append(pick(options))         # নতুন শব্দ জুড়ে আবার শুরু
    return " ".join(words)


def greedy(options):
    return options.most_common(1)[0][0]


def sample(options):
    return random.choices(list(options), weights=options.values())[0]


random.seed(60)
print("সবচেয়ে সম্ভাব্য শব্দ নিলে:")
for _ in range(2):
    print("  ", generate("আমি", greedy))

print("সম্ভাবনা অনুযায়ী বাছলে:")
for _ in range(5):
    print("  ", generate("আমি", sample))
