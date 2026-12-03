# Q44: Delete an existing file using the os module.
import os

filename = input("Enter file name/path to delete: ")
if os.path.isfile(filename):
    confirm = input(f"Delete '{filename}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        os.remove(filename)
        print("File deleted.")
    else:
        print("Deletion cancelled.")
else:
    print("The specified file does not exist.")
