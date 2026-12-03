# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 28

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        file.seek(5)
        print("Content from position 5:", file.read())
except FileNotFoundError:
    print("File not found.")
