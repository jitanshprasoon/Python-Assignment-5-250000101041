# Q01: Open an existing text file in read mode and display its contents.
filename = input("Enter the name/path of an existing text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found.")
