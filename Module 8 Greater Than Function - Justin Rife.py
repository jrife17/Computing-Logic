# Justin Rife
# Purpose: This program uses a function to compare two numbers.
# It displays True if the first number is greater than the second
# number and False otherwise

def greater_than(x, y):
    if x > y:
        return True
    else:
        return False

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

result = greater_than(a, b)

print("The statement " + str(a) + " is greater than " +str(b) + " is " + str(result) + ".")


    
