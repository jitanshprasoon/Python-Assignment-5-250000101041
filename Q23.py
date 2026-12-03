# Q23: Demonstrate opening a file in append mode (a).
filename = "append_mode_demo.txt"
with open(filename, "a", encoding="utf-8") as file:
    file.write("A new line was appended.\n")
print("Data appended to", filename)
with open(filename, "r", encoding="utf-8") as file:
    print(file.read())
