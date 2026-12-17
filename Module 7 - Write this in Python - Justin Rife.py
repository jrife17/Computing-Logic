# Justin Rife
# Module 7 - Exercise 1
# Purpose: This program allows the user to continually enter numbers
# until 0 is entered, then displays the sum of the numbers entered

total = 0

number = int(input("Enter a number, or 0 to quit: "))

while number != 0:
    total = total + number
    number = int(input("Enter a number, or 0 to quit: "))

print("The sum is", total)
