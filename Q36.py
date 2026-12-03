# Q36: Find the longest word in a text file.
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        words = file.read().split()
    if words:
        longest = max(words, key=len)
        print("Longest word:", longest)
        print("Length:", len(longest))
    else:
        print("The file contains no words.")
except FileNotFoundError:
    print("File not found.")
