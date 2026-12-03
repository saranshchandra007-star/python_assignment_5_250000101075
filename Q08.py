# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 08

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        words = file.read().split()
    print("Total words:", len(words))
except FileNotFoundError:
    print("File not found.")
