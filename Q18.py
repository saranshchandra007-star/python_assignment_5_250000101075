# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 18

name = input("Enter student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")
with open("student_details.txt", "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Roll Number: " + roll + "\n")
    file.write("Marks: " + marks + "\n")
print("Student details saved.")
