# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 36

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        words = file.read().split()
    if words:
        print("Longest word:", max(words, key=len))
    else:
        print("File is empty.")
except FileNotFoundError:
    print("File not found.")
