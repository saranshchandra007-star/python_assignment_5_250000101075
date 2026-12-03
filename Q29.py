# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 29

filename = input("Enter file name: ")
position = int(input("Enter starting position: "))
try:
    with open(filename, "r") as file:
        file.seek(position)
        print(file.read())
except FileNotFoundError:
    print("File not found.")
