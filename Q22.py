# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 22

filename = input("Enter file name: ")
with open(filename, "w") as file:
    file.write("This file was opened in write mode.\n")
print("Data written to file.")
