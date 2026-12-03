# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 40

first = input("Enter first file: ")
second = input("Enter second file: ")
destination = input("Enter output file: ")
try:
    with open(first, "r") as file:
        text1 = file.read()
    with open(second, "r") as file:
        text2 = file.read()
    with open(destination, "w") as file:
        file.write(text1 + "\n" + text2)
    print("Files merged.")
except FileNotFoundError:
    print("One of the input files was not found.")
