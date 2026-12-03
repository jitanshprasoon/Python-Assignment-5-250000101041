# Q02: Read the entire contents of a file using read().
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        contents = file.read()
    print("File contents:")
    print(contents)
except FileNotFoundError:
    print("File not found.")
