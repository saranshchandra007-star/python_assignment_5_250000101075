# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 25

filename = input("Enter file name: ")
with open(filename, "w+") as file:
    file.write("Text written using w+ mode.")
    file.seek(0)
    print(file.read())
