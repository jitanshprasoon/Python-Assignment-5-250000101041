# Q38: Convert lowercase letters in one file to uppercase in another file.
source = input("Enter source file path: ")
destination = input("Enter destination file path: ")
try:
    with open(source, "r", encoding="utf-8") as file:
        contents = file.read()
    with open(destination, "w", encoding="utf-8") as file:
        file.write(contents.upper())
    print("Uppercase content saved to", destination)
except FileNotFoundError:
    print("Source file not found.")
except OSError as error:
    print("File operation failed:", error)
