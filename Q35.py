# Q35: Search for a specific word in a file and report whether it exists.
filename = input("Enter the name/path of a text file: ")
word = input("Enter the word to search for: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        words = file.read().split()
    found = any(item.strip(".,!?;:\"'()[]{}").casefold() == word.casefold() for item in words)
    print("Word exists in the file." if found else "Word does not exist in the file.")
except FileNotFoundError:
    print("File not found.")
