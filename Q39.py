# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 39

source = input("Enter source file: ")
destination = input("Enter destination file: ")
try:
    with open(source, "r") as file:
        text = file.read()
    with open(destination, "w") as file:
        file.write(text[::-1])
    print("Reversed content saved.")
except FileNotFoundError:
    print("Source file not found.")
