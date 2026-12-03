# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 02

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        contents = file.read()
        print(contents)
except FileNotFoundError:
    print("File not found.")
