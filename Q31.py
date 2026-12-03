# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 31

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        text = file.read().lower()
    count = sum(1 for ch in text if ch in "aeiou")
    print("Vowels:", count)
except FileNotFoundError:
    print("File not found.")
