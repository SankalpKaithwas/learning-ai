from pathlib import Path

# from pathlib import Path imports a class for working with file paths. It's like Java's java.nio.file.Path

file_path = Path(__file__).parent / "sample.txt"
# Path(__file__).parent / "sample.txt.txt" builds the path to sample.txt.txt in the same folder as this script.
# __file__ is the path of the current script, .parent is its folder, and the / operator joins path pieces.
# This avoids a common problem: a plain "sample.txt.txt" only works if the program runs from the right working directory.

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()
# open(file_path, "r", encoding="utf-8") opens the file for reading ("r"). Setting the encoding explicitly as utf-8.
# with ... as file: is a context manager. It closes the file automatically when the block ends,even if an
# error happens. Java's equivalent is try-with-resources.
# file.read() returns the whole file as one string,
print(content)
print()

with open(file_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=4):
        print(line_number, line.split())
# Looping over file directly gives one line at a time, so large files don't have to fit in memory.
# enumerate(file, start=4) adds line numbers starting at 4 instead of 0.
# line.strip() removes the newline at the end of each line, plus any spaces.
# Explanation - The blank lines: each line read from a file ends with a newline
# character (\n), and print() adds its own newline. So you get two per line,
# and .strip() removes the one that came from the file.