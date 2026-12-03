# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 15

text = input("Enter text to append: ")
with open("user_text.txt", "a") as file:
    file.write("\n" + text)
print("Text appended.")
