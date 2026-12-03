# Q40: Merge contents of two text files into a third file.
first = input("Enter first source file path: ")
second = input("Enter second source file path: ")
destination = input("Enter destination file path: ")
try:
    with open(first, "r", encoding="utf-8") as file:
        content1 = file.read()
    with open(second, "r", encoding="utf-8") as file:
        content2 = file.read()
    with open(destination, "w", encoding="utf-8") as file:
        file.write(content1)
        if content1 and not content1.endswith("\n"):
            file.write("\n")
        file.write(content2)
    print("Files merged into", destination)
except FileNotFoundError:
    print("One of the source files was not found.")
except OSError as error:
    print("File operation failed:", error)
