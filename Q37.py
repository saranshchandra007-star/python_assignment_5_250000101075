# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 37

filename = input("Enter file name: ")
character = input("Enter starting character: ")
try:
    with open(filename, "r") as file:
        for line in file:
            if line.startswith(character):
                print(line, end="")
except FileNotFoundError:
    print("File not found.")
