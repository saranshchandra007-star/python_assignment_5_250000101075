# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 16

with open("mode_demo.txt", "w") as file:
    file.write("This text is written in write mode.\n")
with open("mode_demo.txt", "a") as file:
    file.write("This text is added in append mode.\n")
with open("mode_demo.txt", "r") as file:
    print(file.read())
