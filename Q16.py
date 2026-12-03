# Q16: Demonstrate the difference between write mode and append mode.
filename = "write_append_demo.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write("This text is written in write mode.\n")
print("Write mode creates or overwrites the file.")
with open(filename, "a", encoding="utf-8") as file:
    file.write("This text is added in append mode.\n")
print("Append mode adds text without removing existing content.")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read())
