# Q49: Rename a text file and then display its contents.
import os

old_name = input("Enter current text file name/path: ")
new_name = input("Enter new text file name/path: ")
if os.path.isfile(old_name):
    try:
        os.rename(old_name, new_name)
        print("File renamed successfully.")
        with open(new_name, "r", encoding="utf-8") as file:
            print("File contents:")
            print(file.read())
    except (OSError, UnicodeError) as error:
        print("File operation failed:", error)
else:
    print("The specified file does not exist.")
