# Q39: Write file contents into another file in reverse character order.
source = input("Enter source file path: ")
destination = input("Enter destination file path: ")
try:
    with open(source, "r", encoding="utf-8") as file:
        contents = file.read()
    with open(destination, "w", encoding="utf-8") as file:
        file.write(contents[::-1])
    print("Reversed contents saved to", destination)
except FileNotFoundError:
    print("Source file not found.")
except OSError as error:
    print("File operation failed:", error)
