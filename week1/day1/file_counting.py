from pathlib import Path
file_path = Path(__file__).parent / "sample.txt"

word_count = {}
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        words = line.split()
        all_word = [word.strip(".").lower() for word in words]
        for word in all_word:
            word_count[word] = word_count.get(word, 0) + 1

for word, count in word_count.items():
    print(f"{word}: {count}")
    #print(f"{word}: {word_count.get(word)}")
    # print(f"{word}: {word_count[word]}") #All are correct ways to get key: value

# Punctuation: strip(".") only removes periods at the ends of words.
# If your file had "language," or "too!", those would still be counted
# separately. You can strip several characters at once: word.strip(".,!?").