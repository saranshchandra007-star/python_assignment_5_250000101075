# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 50

import os
filename = "temporary_demo.txt"
with open(filename, "w") as file:
    file.write("This is a file handling demonstration.")
with open(filename, "r") as file:
    print("File contents:", file.read())
# The with statement closes the file automatically.
os.remove(filename)
print("File closed and deleted.")
