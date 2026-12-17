from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain what an API is in one sentence.",
)

print(response.text)
print(response.usage_metadata)

# The first four lines are the same as in list_models.py: load the key, then build the client.
# client.models.generate_content(...) sends your prompt to Google and waits for the full answer. It's
# an ordinary blocking HTTP call, like RestTemplate in Java.
# model picks which model answers. The name works with or without the models/ prefix.
# contents is your prompt.
# response.text is the answer as a plain string. The response object holds more than text, such as token counts.