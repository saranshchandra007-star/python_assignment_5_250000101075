# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 43

import os
old_name = input("Enter existing file name: ")
new_name = input("Enter new file name: ")
if os.path.isfile(old_name):
    os.rename(old_name, new_name)
    print("File renamed.")
else:
    print("File does not exist.")
