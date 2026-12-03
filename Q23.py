# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 23

filename = input("Enter file name: ")
text = input("Enter text to append: ")
with open(filename, "a") as file:
    file.write(text + "\n")
print("Data appended.")
