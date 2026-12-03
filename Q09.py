# Q09: Display only lines containing a particular word.
filename = input("Enter the name/path of a text file: ")
word = input("Enter the word to search for: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if word.casefold() in line.casefold():
                print(f"Line {line_number}: {line}", end="")
except FileNotFoundError:
    print("File not found.")
