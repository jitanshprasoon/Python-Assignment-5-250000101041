# Q13: Write multiple lines into a file using writelines().
lines = [
    "Python is easy to learn.\n",
    "It is a popular programming language.\n",
    "Files can store information permanently.\n"
]
with open("multiple_lines.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
print("Lines written to multiple_lines.txt.")
