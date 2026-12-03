# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 5 - Question 14

text = input("Enter text to save: ")
with open("user_text.txt", "w") as file:
    file.write(text)
print("Text saved.")
