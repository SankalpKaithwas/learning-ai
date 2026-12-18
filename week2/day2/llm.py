import time

import httpx

OLLAMA_URL = "http://localhost:11434/api/generate"
# OLLAMA_URL is a module-level constant, like private static final in Java.

def ask_local(prompt: str, model: str = "gemma3:1b") -> str:
    start =time.perf_counter()
    payload = {"model": model, "prompt": prompt, "stream": False}
    response = httpx.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    print("response time:",  round((time.perf_counter()-start), 2))
    return response.json()["response"]

# def ask_local(prompt: str, model: str = "gemma3:1b") -> str: takes a prompt, plus a model name that
# defaults to gemma3:1b (a default parameter, like your create helper).
# : str and -> str are type hints. Python doesn't enforce them, but they document the types.
# return response.json()["response"] returns only the answer text.

if __name__ == "__main__":
    print(ask_local("Explain what an API is in one sentence."))

# if __name__ == "__main__": runs the print only when this file is executed directly. Other
# files can import ask_local without triggering it.
# a file's __name__ is "llm" only when it's imported, and it's "__main__" when you run it directly.