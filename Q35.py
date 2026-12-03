# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 35

filename = input("Enter file name: ")
word = input("Enter word to search: ")
try:
    with open(filename, "r") as file:
        found = word.lower() in file.read().lower().split()
    print("Word exists." if found else "Word does not exist.")
except FileNotFoundError:
    print("File not found.")
