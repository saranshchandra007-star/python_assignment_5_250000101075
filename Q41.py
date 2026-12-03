# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 41

import os
filename = input("Enter file name: ")
if os.path.exists(filename):
    print("File exists.")
else:
    print("File does not exist.")
