#Justin Rife
#12/10/26
#Create a list of 15 numbers and identify each as odd or even
#This program uses a for loop to go through a list of 15 numbers
#and prints whether each number is odd or even

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

for number in numbers:
    if number % 2 == 0:
        print(str(number) + " is even")
    else:
        print(str(number) + " is odd")
