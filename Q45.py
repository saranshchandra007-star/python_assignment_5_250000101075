# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 45

import os
directory = input("Enter new directory name: ")
if not os.path.exists(directory):
    os.mkdir(directory)
    print("Directory created.")
else:
    print("Directory already exists.")
