# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 17

source = input("Enter source file: ")
destination = input("Enter destination file: ")
try:
    with open(source, "r") as first:
        contents = first.read()
    with open(destination, "w") as second:
        second.write(contents)
    print("File copied.")
except FileNotFoundError:
    print("Source file not found.")
