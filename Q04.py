# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 04

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        line = file.readline()
        while line:
            print(line, end="")
            line = file.readline()
except FileNotFoundError:
    print("File not found.")
