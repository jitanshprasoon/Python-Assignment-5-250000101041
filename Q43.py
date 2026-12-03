# Q43: Rename an existing file using the os module.
import os

old_name = input("Enter current file name/path: ")
new_name = input("Enter new file name/path: ")
if os.path.isfile(old_name):
    try:
        os.rename(old_name, new_name)
        print("File renamed successfully.")
    except OSError as error:
        print("Could not rename file:", error)
else:
    print("The specified file does not exist.")
