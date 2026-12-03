# Q08: Count the total number of words in a text file.
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        word_count = len(file.read().split())
    print("Total words:", word_count)
except FileNotFoundError:
    print("File not found.")
