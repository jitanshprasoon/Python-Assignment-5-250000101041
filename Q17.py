# Q17: Copy contents of one text file into another.
source = input("Enter source file path: ")
destination = input("Enter destination file path: ")
try:
    with open(source, "r", encoding="utf-8") as src:
        contents = src.read()
    with open(destination, "w", encoding="utf-8") as dst:
        dst.write(contents)
    print("File copied successfully.")
except FileNotFoundError:
    print("Source file not found.")
except OSError as error:
    print("File operation failed:", error)
