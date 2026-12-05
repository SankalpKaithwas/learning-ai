text = "  Hello, Python World  "

print(text.strip())  # strip() removes spaces from both ends, like Java's trim().
print(text.lower())
print(text.replace("Python", "Java"))

words = "apple,banana,cherry".split(",")
print(words)
print("-".join(words))
# ".join(words) does the reverse and glues a list into one string, with - between items.
# In Java that's String.join("-", words)

word = "python"
print(word[0])
print(word[-1])
print(word[0:3])
# (including, excluding) same as range. Java's equivalent is substring(0, 3).
print(word[::-1])
# word[::-1] reverses the string. The (::-1) step means "walk backwards". Java has no one-liner for this.

sentence = "the quick brown fox"
print(sentence.upper())

upperJoined = [word.capitalize() for word in sentence.split(" ")]
print("-".join(upperJoined))

lang = "programming language"
vowels = [vowel for vowel in lang if
          vowel == "a" or vowel == "e" or vowel == "i" or vowel == "o" or vowel == "u"]
print(vowels)
print(f"Count of vowels is {len(vowels)}")

string = "madam"
pal = string[::-1] == string
print(pal)

if [False]:
    print("this prints")
#Python treats any non-empty list as truthy, whatever is inside it.
# [False] is non-empty, so the if condition satisfies, and we get "this prints" printed
if False:
    print("this prints") # this will not execute


lang = "programming language"
letters = [letter for letter in lang ] # print each letter
# print(letters)