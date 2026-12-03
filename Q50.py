# Q50: Create a file, write data, read it, close it and finally delete it.
import os

filename = "temporary_demo.txt"
file = open(filename, "w+", encoding="utf-8")
file.write("This is sample data written to the file.\n")
file.seek(0)
print("File contents:")
print(file.read())
file.close()
print("Is file closed?", file.closed)

if os.path.exists(filename):
    os.remove(filename)
    print("File deleted successfully.")
