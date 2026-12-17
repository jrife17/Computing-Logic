# Justin Rife
# Module 7 - Arrays Exercise 1-1
# Purpose: This program allows the user to enter 20 numbers,
# then displays them in the reverse order of entry

numbers = []

for count in range(20):
    number = float(input("Enter a number: "))
    numbers.append(number)

print("Numbers in reverse order:")

for index in range(len(numbers) -1, -1, -1):
    print(numbers[index])
