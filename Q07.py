# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 07

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        print("Total lines:", len(file.readlines()))
except FileNotFoundError:
    print("File not found.")
