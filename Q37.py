# Q37: Display lines that start with a particular character.
filename = input("Enter the name/path of a text file: ")
character = input("Enter the starting character: ")
if len(character) != 1:
    print("Please enter exactly one character.")
else:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                if line.startswith(character):
                    print(line, end="")
    except FileNotFoundError:
        print("File not found.")
