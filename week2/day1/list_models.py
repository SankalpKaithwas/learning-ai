from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

for model in client.models.list():
    if "flash" in model.name:
        print(model.name)


# from google import genai imports the SDK. The package is installed as google-genai, but you import it as genai.
# load_dotenv() runs first, so the key is in the environment before the client is created.
# genai.Client() builds the client and finds the key by itself, like building an SDK client with a
# builder in Java. Your code never mentions the key.
# client.models.list() makes a real network call to Google and returns the available models.
# if "flash" in model.name is a substring check. It keeps the output short by showing only the "flash" models
# (the fast, cheap tier).