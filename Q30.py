# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 30

filename = input("Enter file name: ")
file = open(filename, "w")
file.write("Checking close method.")
file.close()
print("Is file closed?", file.closed)
