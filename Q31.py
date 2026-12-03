# Q31: Count the number of vowels in a text file.
filename = input("Enter the name/path of a text file: ")
try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()
    count = sum(1 for ch in text if ch.lower() in "aeiou")
    print("Number of vowels:", count)
except FileNotFoundError:
    print("File not found.")
