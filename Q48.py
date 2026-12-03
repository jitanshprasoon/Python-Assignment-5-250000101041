# Q48: Demonstrate os.path.exists() and os.path.getsize().
import os

path = input("Enter file or directory path: ")
if os.path.exists(path):
    print("Path exists.")
    if os.path.isfile(path):
        print("Size in bytes:", os.path.getsize(path))
    else:
        print("The path is not a regular file.")
else:
    print("Path does not exist.")
