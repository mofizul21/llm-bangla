import random

# প্রতিটি জিনিস দুই ভাষায়: (বাংলা, English)
names = [("মিনা", "Mina"), ("রাজু", "Raju"), ("রিনা", "Rina"),
         ("করিম", "Karim"), ("সুমি", "Sumi"), ("হাসান", "Hasan"),
         ("তুলি", "Tuli"), ("রনি", "Roni")]
times = [("সকালে", "morning"), ("বিকেলে", "afternoon"), ("সন্ধ্যায়", "evening")]
weather = [("আকাশে তখন মেঘ ছিল।", "The sky was cloudy."),
           ("চারদিকে তখন রোদ ছিল।", "The sun was bright.")]

red, blue, white = ("লাল", "red"), ("নীল", "blue"), ("সাদা", "white")
yellow, green = ("হলুদ", "yellow"), ("সবুজ", "green")
places = [      # জায়গা, কী করল, {জিনিস: সম্ভাব্য রং}
    (("বাজারে", "the market"), ("কিনল", "bought"),
     {("আম", "mango"): [yellow, green], ("কলা", "banana"): [yellow]}),
    (("মেলায়", "the fair"), ("কিনল", "bought"),
     {("পুতুল", "doll"): [red, blue],
      ("বেলুন", "balloon"): [red, blue, yellow]}),
    (("মাঠে", "the field"), ("পেল", "found"),
     {("বল", "ball"): [red, blue, white], ("ঘুড়ি", "kite"): [red, yellow]}),
    (("স্কুলে", "school"), ("পেল", "found"),
     {("বই", "book"): [blue, green], ("কলম", "pen"): [red, blue]}),
    (("বাগানে", "the garden"), ("দেখল", "saw"),
     {("ফুল", "flower"): [red, white, yellow],
      ("পাখি", "bird"): [blue, yellow]}),
]


def of(name):       # মিনা -> মিনার, করিম -> করিমের
    return name + ("র" if name[-1] in "ািু" else "ের")


def bangla(a, b, time, place, verb, thing, color, sky, plot, start, end):
    return [
        [f"{time} {a} {place} গেল।", f"একদিন {time} {a} {place} গেল।",
         f"{a} {time} {place} গেল।"][start],
        sky,
        f"সেখানে সে একটি {color} {thing} {verb}।",
        f"একটু পরে {of(b)} সঙ্গে দেখা হলো।",
        {"share": f"{a} {thing}টি কেটে {b}কে অর্ধেক দিল। "
                  f"{b} বলল, {thing}টি খুব মিষ্টি!",
         "show": f"{a} {b}কে {thing}টি দেখাল। "
                 f"{b} বলল, কী সুন্দর {color} {thing}!",
         "lose": f"হঠাৎ {of(a)} {thing}টি হারিয়ে গেল। "
                 f"{b} {thing}টি খুঁজে আনল। {a} বলল, ধন্যবাদ {b}!"}[plot],
        [f"সেদিন {a} খুব খুশি ছিল।", "তারপর দুজনে একসঙ্গে বাড়ি ফিরল।"][end],
    ]


def english(a, b, time, place, verb, thing, color, sky, plot, start, end):
    return [
        [f"One {time} {a} went to {place}.",
         f"Once upon a time {a} went to {place}.",
         f"{a} went to {place} in the {time}."][start],
        sky,
        f"There {a} {verb} a {color} {thing}.",
        f"Soon {a} met {b}.",
        {"share": f"{a} gave {b} half of the {thing}. "
                  f"{b} said, this {thing} is very sweet!",
         "show": f"{a} showed the {thing} to {b}. "
                 f"{b} said, what a nice {color} {thing}!",
         "lose": f"Suddenly {a} lost the {thing}. "
                 f"{b} found the {thing}. {a} said, thank you {b}!"}[plot],
        [f"{a} was very happy that day.", "Then they went home together."][end],
    ]


def story(rng, lang):                               # lang: ০ বাংলা, ১ English
    a, b = rng.sample(names, 2)
    place, verb, things = rng.choice(places)
    thing = rng.choice(list(things))
    color = rng.choice(things[thing])
    sky = rng.choice(weather) if rng.random() < 0.4 else ("", "")
    if place[1] == "the market":
        plot = "share"
    else:
        plot = "show" if verb[1] == "saw" else rng.choice(["show", "lose"])

    time = rng.choice(times)
    parts = [p[lang] for p in (a, b, time, place, verb, thing, color, sky)]
    write = (bangla, english)[lang]
    lines = write(*parts, plot, rng.randrange(3), rng.randrange(2))
    return " ".join(line for line in lines if line)


if __name__ == "__main__":
    print(story(random.Random(7), 0))
    print(story(random.Random(7), 1), "\n")         # একই গল্প, অন্য ভাষায়

    rng = random.Random(0)
    stories = list(dict.fromkeys(story(rng, i % 2) for i in range(24000)))
    train, val = stories[:-1000], stories[-1000:]
    for name, part in [("train.txt", train), ("val.txt", val)]:
        with open(name, "w", encoding="utf-8") as f:
            f.write("\n".join(part))
    print(f"গল্প: ট্রেনিং {len(train):,}, যাচাই {len(val):,}")
    print(f"দুই ভাগেই আছে এমন গল্প: {len(set(train) & set(val))}")
    print(f"মোট অক্ষর {sum(map(len, stories)):,}")
    print(f"আলাদা শব্দ {len(set(' '.join(stories).split())):,}")
