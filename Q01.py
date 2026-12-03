# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 01

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found. Please enter an existing text file.")
