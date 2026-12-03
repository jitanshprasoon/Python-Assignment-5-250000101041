# Q10: Display file contents in reverse order of lines.
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    for line in reversed(lines):
        print(line, end="")
except FileNotFoundError:
    print("File not found.")
