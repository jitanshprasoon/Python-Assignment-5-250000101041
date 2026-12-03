# Q45: Create a new directory using the os module.
import os

directory = input("Enter the new directory name/path: ")
try:
    os.mkdir(directory)
    print("Directory created successfully.")
except FileExistsError:
    print("A file or directory with that name already exists.")
except OSError as error:
    print("Could not create directory:", error)
