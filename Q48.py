# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 48

import os
path = input("Enter path: ")
if os.path.exists(path):
    print("Path exists.")
    print("Size in bytes:", os.path.getsize(path))
else:
    print("Path does not exist.")
