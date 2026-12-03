# Q32: Count uppercase and lowercase letters in a file.
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()
    uppercase = sum(1 for ch in text if ch.isupper())
    lowercase = sum(1 for ch in text if ch.islower())
    print("Uppercase letters:", uppercase)
    print("Lowercase letters:", lowercase)
except FileNotFoundError:
    print("File not found.")
