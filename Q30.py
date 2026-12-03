# Q30: Demonstrate close() and check whether a file is closed.
file = open("close_demo.txt", "w", encoding="utf-8")
file.write("Demonstrating the close() method.")
print("Before close, file.closed:", file.closed)
file.close()
print("After close, file.closed:", file.closed)
