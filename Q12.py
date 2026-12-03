# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 12

names = ["Aman", "Riya", "Rahul", "Neha", "Saransh"]
with open("students.txt", "w") as file:
    for name in names:
        file.write(name + "\n")
print("Five names written to students.txt")
