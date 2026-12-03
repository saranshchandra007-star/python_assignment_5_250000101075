# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 19

number = int(input("Enter number: "))
with open("table.txt", "w") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number * i}\n")
print("Multiplication table saved.")
