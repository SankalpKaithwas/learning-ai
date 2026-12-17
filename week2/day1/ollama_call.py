import time

import httpx

OLLAMA_URL = "http://localhost:11434/api/generate"

payload = {
    "model": "gemma3:1b",
    "prompt": "Explain what an API is in one sentence.",
    "stream": False,
}

start = time.perf_counter()
response = httpx.post(OLLAMA_URL, json=payload, timeout=120)
elapsed = time.perf_counter() - start

response.raise_for_status()
data = response.json()
print(data)
print(data["response"])
print("Seconds:", round(elapsed, 2))
print("Tokens generated:", data["eval_count"])

# OLLAMA_URL is the local endpoint, like http://localhost:8080 for your own Spring Boot service.
# payload is the request body: the model, the prompt, and "stream": False, which asks for the whole answer at once.
# httpx.post(..., json=payload) sends it as JSON, like RestTemplate.postForObject.
# timeout=120 matters here. The default of 5 seconds is too short, because a first call may have to load the model.
# raise_for_status() turns any non-2xx response into an exception.
# data["response"] is the answer text, and eval_count is the number of tokens it generated.
# Unlike with the Gemini SDK, you now see the raw HTTP call. The SDK was hiding this.
# data.keys() lists the dict's keys, and list(...) turns them into a list you can print.