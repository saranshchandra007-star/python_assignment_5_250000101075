# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 24

filename = input("Enter file name: ")
with open(filename, "w") as file:
    file.write("Original text.\n")
with open(filename, "r+") as file:
    print("Existing:", file.read())
    file.write("Added using r+ mode.\n")
print("Read and write operation completed.")
