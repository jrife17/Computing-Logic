# Justin Rife
# Module 7 - Exercise 2
# Purpose: This program collects star ratings from 0 to 4 for the
# Hollywood Movie Rating Guide, reprompts the user for invalid ratings,
# stops when a negative number is entered, and displays the average rating.

totalstars = 0
count = 0

rating = int(input("Enter a star rating from 0 to 4, or a negative number to quit: "))

while rating >= 0:
    while rating > 4:
        print("Invalid rating. Please enter a value from 0 to 4.")
        rating = int(input("Enter a star rating from 0 to 4, or a negative number to quit: "))
        


    if rating >= 0:
        totalstars= totalstars + rating
        count = count + 1
        rating = int(input("Enter a star rating from 0 to 4, or a negative number to quit: "))


if count > 0:
    average = totalstars / count
    print("The average star rating is", average)
else:
    print("No ratings were entered.")
