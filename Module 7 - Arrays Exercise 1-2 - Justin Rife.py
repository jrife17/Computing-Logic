# Justin Rife
# Module 7 - Arrays Exercise 1-2
# Purpose: This program allows the user to enter any number
# of values up to 20 until the sentinel value -999 is entered,
# then displays the values in the reverse order of entry

numbers = []

while len(numbers) < 20:
    number = float(input("Enter a number (-999 to stop): "))

    if number == -999:
        break

    numbers.append(number)

print("Numbers in reverse order:")

for index in range(len(numbers) - 1, -1, -1):
    print(numbers[index])
    
