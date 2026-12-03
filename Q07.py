# Q07: Count the total number of lines in a text file.
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        line_count = sum(1 for _ in file)
    print("Total lines:", line_count)
except FileNotFoundError:
    print("File not found.")
