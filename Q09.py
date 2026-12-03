# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 09

filename = input("Enter file name: ")
word = input("Enter word to search: ")
try:
    with open(filename, "r") as file:
        for line in file:
            if word.lower() in line.lower():
                print(line, end="")
except FileNotFoundError:
    print("File not found.")
