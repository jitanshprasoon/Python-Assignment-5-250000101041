# Q26: Demonstrate opening a file in append and read mode (a+).
filename = "aplus_demo.txt"
with open(filename, "a+", encoding="utf-8") as file:
    file.write("Added using a+ mode.\n")
    file.seek(0)
    print("Complete file contents:")
    print(file.read())
