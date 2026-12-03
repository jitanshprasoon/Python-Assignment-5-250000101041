# Q20: Store the first 100 natural numbers in a text file.
with open("natural_numbers.txt", "w", encoding="utf-8") as file:
    for number in range(1, 101):
        file.write(f"{number}\n")
print("Numbers 1 to 100 saved in natural_numbers.txt.")
