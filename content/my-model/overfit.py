from train import load, train

val = load("val.txt")
for count in (50, None):                # None মানে সব গল্প
    data = load("train.txt", count)
    print(f"{len(data):,}টি গল্প দিয়ে শেখা")
    train(data, val, 600, (100, 300, 600))
