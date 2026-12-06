text = "the cat and the dog and the bird"
words = text.split()
# text.split() with no argument splits on any whitespace and gives a list of words.

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
print(counts)

long_counts = [word for word in words if len(word) > 3]
print(long_counts)
print(f"Number of Words longer than 3 letters: {len(long_counts)}")
# Or better below -
long_count = {}
for word in words:
    if len(word) > 3:
        long_count[word] = long_count.get(word, 0) + 1
print(long_count)

word = "mississippi"
letters = {}
for letter in word:
    letters[letter] = letters.get(letter, 0) + 1
print(letters)
