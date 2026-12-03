# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 46

import os
directory = input("Enter directory path: ")
if os.path.isdir(directory):
    for name in os.listdir(directory):
        print(name)
else:
    print("Directory does not exist.")
