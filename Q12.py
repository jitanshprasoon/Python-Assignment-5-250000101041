# Q12: Write five student names into a text file.
names = []
for i in range(5):
    names.append(input(f"Enter student name {i + 1}: "))
with open("student_names.txt", "w", encoding="utf-8") as file:
    for name in names:
        file.write(name + "\n")
print("Five student names saved in student_names.txt.")
