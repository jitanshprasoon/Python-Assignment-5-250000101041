# Q11: Create a new text file and write a welcome message.
filename = "welcome.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write("Welcome to Python Programming!")
print(f"Welcome message written to {filename}.")
