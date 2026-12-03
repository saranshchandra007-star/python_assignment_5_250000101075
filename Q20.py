# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 20

with open("natural_numbers.txt", "w") as file:
    for number in range(1, 101):
        file.write(str(number) + "\n")
print("First 100 natural numbers saved.")
