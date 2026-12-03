# Q42: Display file name and other available information.
import os

filename = input("Enter file path: ")
if os.path.exists(filename):
    print("Name:", os.path.basename(filename))
    print("Absolute path:", os.path.abspath(filename))
    print("Size in bytes:", os.path.getsize(filename))
    print("Is a file:", os.path.isfile(filename))
    print("Is a directory:", os.path.isdir(filename))
else:
    print("The specified path does not exist.")
