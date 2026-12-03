# Q19: Store the multiplication table of a number in a text file.
number = int(input("Enter a number: "))
filename = f"table_{number}.txt"
with open(filename, "w", encoding="utf-8") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number * i}\n")
print(f"Multiplication table saved in {filename}.")
