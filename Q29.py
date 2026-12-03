# Q29: Read a file from a specified file pointer position.
filename = input("Enter the name/path of a text file: ")
position = int(input("Enter the character position to start reading from: "))
try:
    with open(filename, "r", encoding="utf-8") as file:
        file.seek(position)
        print("Contents from that position:")
        print(file.read())
except FileNotFoundError:
    print("File not found.")
except (ValueError, OSError) as error:
    print("Invalid position or file operation:", error)
