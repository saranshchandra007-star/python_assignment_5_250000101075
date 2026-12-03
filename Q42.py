# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 42

import os
filename = input("Enter file name: ")
if os.path.exists(filename):
    print("Name:", os.path.basename(filename))
    print("Absolute path:", os.path.abspath(filename))
    print("Size in bytes:", os.path.getsize(filename))
else:
    print("File does not exist.")
