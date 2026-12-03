# Q24: Demonstrate opening a file in read and write mode (r+).
filename = "rplus_demo.txt"
# Create the file first so this example can run independently.
with open(filename, "w", encoding="utf-8") as file:
    file.write("Original text in the file.\n")
with open(filename, "r+", encoding="utf-8") as file:
    print("Initially:", file.read(), end="")
    file.seek(0)
    file.write("Updated")
    file.seek(0)
    print("After writing:", file.read())
