# Q21: Demonstrate opening a file in read mode (r).
filename = "read_mode_demo.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write("This file demonstrates read mode.\n")
with open(filename, "r", encoding="utf-8") as file:
    print("File opened in read mode:")
    print(file.read())
