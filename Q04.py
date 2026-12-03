# Q04: Read a file line by line using readline().
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        while True:
            line = file.readline()
            if line == "":
                break
            print(line, end="")
except FileNotFoundError:
    print("File not found.")
