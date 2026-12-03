# Q22: Demonstrate opening a file in write mode (w).
filename = "write_mode_demo.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write("This file was opened in write mode.\n")
    file.write("Write mode creates a file or overwrites its contents.\n")
print("Data written to", filename)
