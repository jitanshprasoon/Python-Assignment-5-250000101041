# Q46: Display all filenames present in a specified directory.
import os

directory = input("Enter directory path: ")
if os.path.isdir(directory):
    for name in os.listdir(directory):
        if os.path.isfile(os.path.join(directory, name)):
            print(name)
else:
    print("Directory does not exist.")
