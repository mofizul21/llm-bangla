import numpy as np


def softmax(z):
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


tokens = ["সকালে", "মিনা", "আর", "রাজু"]
keys = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 1, 0]])   # [সময়, মানুষ, যোজক]


def attend(query):
    return softmax(keys @ query / np.sqrt(3)).round(2)


time_q = np.array([4, 0, 0])            # কখন?
join_q = np.array([0, 0, 4])            # কার সঙ্গে জোড়া?

print("     ", tokens)
print("এক হেডে দুই প্রশ্ন:", attend(time_q + join_q))
print("হেড ১, সময়:     ", attend(time_q))
print("হেড ২, যোজক:    ", attend(join_q))
