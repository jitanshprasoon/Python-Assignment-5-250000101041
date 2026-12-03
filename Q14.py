# Q14: Accept text from the user and store it in a file.
print("Enter text (type END on a separate line to finish):")
lines = []
while True:
    line = input()
    if line == "END":
        break
    lines.append(line)
with open("user_text.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(lines))
    if lines:
        file.write("\n")
print("Text saved in user_text.txt.")
