# Q06: Count the total number of characters in a text file.
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        contents = file.read()
    print("Total characters:", len(contents))
except FileNotFoundError:
    print("File not found.")
