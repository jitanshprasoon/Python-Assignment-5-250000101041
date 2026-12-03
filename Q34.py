# Q34: Count occurrences of a particular word in a text file.
filename = input("Enter the name/path of a text file: ")
word = input("Enter the word to count: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        words = file.read().split()
    count = sum(1 for item in words if item.strip(".,!?;:\"'()[]{}").casefold() == word.casefold())
    print("Occurrences:", count)
except FileNotFoundError:
    print("File not found.")
