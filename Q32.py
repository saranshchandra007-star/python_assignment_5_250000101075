# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 32

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        text = file.read()
    upper = sum(1 for ch in text if ch.isupper())
    lower = sum(1 for ch in text if ch.islower())
    print("Uppercase:", upper)
    print("Lowercase:", lower)
except FileNotFoundError:
    print("File not found.")
