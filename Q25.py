# Q25: Demonstrate opening a file in write and read mode (w+).
filename = "wplus_demo.txt"
with open(filename, "w+", encoding="utf-8") as file:
    file.write("Data written using w+ mode.")
    file.seek(0)
    print("Read from the same file:", file.read())
