import json
from urllib.request import Request, urlopen


def ask(prompt, **options):
    body = {"model": "golpo", "prompt": prompt,
            "stream": False, "options": options}
    request = Request("http://localhost:11434/api/generate",
                      json.dumps(body).encode(),
                      {"Content-Type": "application/json"})
    return json.load(urlopen(request))


for prompt in ["বিকেলে সুমি বাজারে", "One evening Raju", "Karim went to the garden"]:
    answer = ask(prompt, temperature=0.8, seed=1)
    print(prompt + answer["response"])
    print(f"   ইনপুট {answer['prompt_eval_count']} টোকেন, "
          f"লেখা {answer['eval_count']} টোকেন\n")
