# Q15: Append additional text to an existing file.
filename = input("Enter the name/path of the file to append to: ")
text = input("Enter the text to append: ")
try:
    with open(filename, "a", encoding="utf-8") as file:
        file.write(text + "\n")
    print("Text appended successfully.")
except OSError as error:
    print("Could not write to file:", error)
