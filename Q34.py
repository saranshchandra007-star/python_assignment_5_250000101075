# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 34

filename = input("Enter file name: ")
word = input("Enter word: ")
try:
    with open(filename, "r") as file:
        words = file.read().lower().split()
    print("Occurrences:", words.count(word.lower()))
except FileNotFoundError:
    print("File not found.")
