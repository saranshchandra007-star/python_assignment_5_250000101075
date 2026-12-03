# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 27

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        print("Current pointer position:", file.tell())
        file.read(5)
        print("After reading 5 characters:", file.tell())
except FileNotFoundError:
    print("File not found.")
