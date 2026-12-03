# Q28: Change the file pointer position using seek().
filename = "seek_demo.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write("ABCDEFGHIJKLMN")
with open(filename, "r", encoding="utf-8") as file:
    file.seek(5)
    print("Contents from position 5:", file.read())
