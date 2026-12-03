# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 26

filename = input("Enter file name: ")
with open(filename, "a+") as file:
    file.write("New appended line.\n")
    file.seek(0)
    print(file.read())
