# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 33

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        text = file.read()
    digits = sum(1 for ch in text if ch.isdigit())
    special = sum(1 for ch in text if not ch.isalnum() and not ch.isspace())
    print("Digits:", digits)
    print("Special characters:", special)
except FileNotFoundError:
    print("File not found.")
