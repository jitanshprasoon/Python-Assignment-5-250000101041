# Q05: Read all lines of a file using readlines().
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    for line in lines:
        print(line, end="")
except FileNotFoundError:
    print("File not found.")
