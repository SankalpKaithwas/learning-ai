import os

from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")
if key:
    print("Key loaded, length:", len(key))
else:
    print("Key NOT found")


# import os gives you access to environment variables, like System.getenv in Java.
# load_dotenv() reads .env and puts its lines into the process's environment variables. It looks
# in the script's folder, then each parent folder, so it finds the .env in your project root.
# os.getenv("GEMINI_API_KEY") returns the value, or None if the variable isn't set.
# if key: is true for a non-empty string. None and "" are both false (truthiness, from Day 1).
# The script prints the key's length, never the key. Printing secrets into logs is how they leak.