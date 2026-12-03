# Q27: Display current file pointer position using tell().
filename = "tell_demo.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write("Python file handling")
with open(filename, "r", encoding="utf-8") as file:
    print("Initial position:", file.tell())
    file.read(6)
    print("Position after reading 6 characters:", file.tell())
