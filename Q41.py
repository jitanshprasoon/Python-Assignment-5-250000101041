# Q41: Check whether a specified file exists.
import os

filename = input("Enter file path: ")
if os.path.isfile(filename):
    print("The file exists.")
else:
    print("The file does not exist.")
