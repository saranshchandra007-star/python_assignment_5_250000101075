# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 05

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        lines = file.readlines()
        print(lines)
except FileNotFoundError:
    print("File not found.")
