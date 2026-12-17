import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client()
start = time.perf_counter()
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain what an API is in one sentence.",
    config=types.GenerateContentConfig(
        system_instruction="You are a concise teacher. Answer in at most 15 words.",
        thinking_config=types.ThinkingConfig(thinking_level="low"),
    ),
)

elapsed = time.perf_counter() - start

print(response.text)
print("Seconds:", round(elapsed, 2))
print("Thinking tokens:", response.usage_metadata.thoughts_token_count or 0)
print(response.usage_metadata)

# The first four lines are the same as in list_models.py: load the key, then build the client.
# client.models.generate_content(...) sends your prompt to Google and waits for the full answer. It's
# an ordinary blocking HTTP call, like RestTemplate in Java.
# model picks which model answers. The name works with or without the models/ prefix.
# contents is your prompt.
# response.text is the answer as a plain string. The response object holds more than text, such as token counts.

# types.GenerateContentConfig holds the settings for one request, like an options object in Java.
# system_instruction sets standing rules for the model's role and style, separate from the user's question.
# temperature controls randomness. 0 gives the most predictable answer, and higher values give more varied
# ones. It makes output more repeatable, but doesn't guarantee identical text.
# The contents line is unchanged. The prompt stays the same and only the setup differs.
"""Note: The temperature setting is REMOVED. so the default applies. Refer Below comments"""

# time.perf_counter() is a precise stopwatch, like System.nanoTime() in Java. The difference between
# two readings is the elapsed time.
# ThinkingConfig(thinking_level="low") limits how much the model reasons before answering.
# types.GenerateContentConfig now has no temperature, so the default applies.
# thoughts_token_count or 0 prints 0 if the field is empty (None), instead of printing None.

"""(thinking_level="high/low/minimal")"""