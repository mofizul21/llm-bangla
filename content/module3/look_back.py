import numpy as np

# ঘরগুলো: [সময়, সকাল(+)/রাত(-), মানুষ, যোজক]
words = {
    "সকালে": [1.0, 1.0, 0.0, 0.0],
    "রাতে": [1.0, -1.0, 0.0, 0.0],
    "মিনা": [0.0, 0.0, 1.0, 0.0],
    "আর": [0.0, 0.0, 0.0, 1.0],
    "রাজু": [0.0, 0.0, 1.0, 0.0],
}


def last_word_only(text):
    """মডিউল ২: শুধু শেষ শব্দের ভেক্টর"""
    return np.array(words[text.split()[-1]])


def with_context(text, weights):
    """মডিউল ৩: আগের শব্দগুলোর ভেক্টর ওজন দিয়ে মেশানো"""
    X = np.array([words[w] for w in text.split()])
    return weights @ X


weights = np.array([0.85, 0.05, 0.05, 0.05])    # আপাতত হাতে বসানো
for text in ["সকালে মিনা আর রাজু", "রাতে মিনা আর রাজু"]:
    print(text)
    print("   শুধু শেষ শব্দ:", last_word_only(text))
    print("   প্রসঙ্গসহ:   ", with_context(text, weights).round(2))
