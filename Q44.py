# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 44

import os
filename = input("Enter file name to delete: ")
if os.path.isfile(filename):
    os.remove(filename)
    print("File deleted.")
else:
    print("File does not exist.")
